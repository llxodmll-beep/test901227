/* TAESTEP 관리자 모드 — 보기 전용(게스트) · 관리자
   · 관리자 비밀번호는 앱 화면에서 정한다. 원문은 어디에도 두지 않고, 소금을 섞어 느리게(PBKDF2-SHA256 60만 번) 바꾼 값의 해시만
     저장소의 taestep/admin.json 에 둔다(모든 기기가 같은 비밀번호를 쓰게).
   · 맞히면 이 기기에서 30일 동안 관리자. [잠그기] 로 바로 잠근다. 5번 틀리면 1분 기다린다.
   · 비밀번호를 정하기 · 바꾸기 · 잊었을 때 다시 정하기는 GitHub 토큰으로 admin.json 을 저장할 수 있어야 한다(= 저장소 주인).
   솔직한 한계: 확인은 브라우저 안에서 한다. 이 잠금은 "앱 화면의 편집 · 설정을 막는 문"이지 자료를 숨기는 금고가 아니다.
   저장소가 공개라 교안 파일은 주소를 알면 받을 수 있고, 실제로 저장하는 권한은 GitHub 토큰이 쥐고 있다.
   불러오는 순서: store.js → access.js → 화면 스크립트 */
'use strict';
const TSAccess = (() => {
  const FILE = 'admin.json', SK = 'taestep:admin', CK = 'taestep:adminfile', TK = 'taestep:tries', DAYS = 30, ITER = 600000, MAX = 5, WAIT = 60000, MINLEN = 8;
  let cfg = null, state = 'guest', unknown = false;
  const ls = { get(k) { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } }, set(k, v) { try { if (v == null) localStorage.removeItem(k); else localStorage.setItem(k, JSON.stringify(v)); } catch (e) { } } };
  const hex = u => Array.from(u, b => b.toString(16).padStart(2, '0')).join(''); const unhex = h => Uint8Array.from(String(h).match(/../g) || [], x => parseInt(x, 16));
  const can = () => !!(window.crypto && crypto.subtle);
  async function derive(pw, salt, iter) { const k = await crypto.subtle.importKey('raw', new TextEncoder().encode(String(pw)), 'PBKDF2', false, ['deriveBits']); return new Uint8Array(await crypto.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt: unhex(salt), iterations: iter }, k, 256)); }
  const sha = async u => hex(new Uint8Array(await crypto.subtle.digest('SHA-256', u)));
  /* admin.json: 배포된 것을 읽되, 이 기기에서 방금 저장한 것이 더 새것이면(배포를 기다리는 동안) 그것을 쓴다. 인터넷이 없으면 받아 둔 것 */
  async function loadCfg() {
    const mine = ls.get(CK); let got;
    try { const r = await fetch(FILE + '?t=' + Date.now(), { cache: 'no-store' }); if (r.ok) got = await r.json(); else if (r.status === 404) got = null; } catch (e) { got = undefined; }
    /* 읽지 못했으면(인터넷 끊김 · 막힘) 받아 둔 것으로. 받아 둔 것도 없으면 '모름' → 보기 전용으로 둔다(열어 주지 않는다) */
    if (got === undefined) { if (mine && mine.hash) return mine; if (!(mine && mine.unset)) unknown = true; return null; }
    if (mine && mine.hash && (!got || (mine.modified || '') > (got.modified || '')) && mine._saved && Date.now() - mine._saved < 20 * 60000) return mine;
    ls.set(CK, got && got.hash ? got : { unset: true }); return got && got.hash ? got : null;
  }
  const apply = () => { const h = document.documentElement; h.classList.toggle('is-guest', state === 'guest'); h.classList.toggle('is-admin', state !== 'guest'); };
  const ready = (async () => {
    cfg = await loadCfg();
    if (!cfg) state = unknown ? 'guest' : 'unset';
    else { const s = ls.get(SK); state = 'guest'; if (s && s.k && s.h === cfg.hash && s.at && Date.now() - s.at < DAYS * 864e5 && can()) { try { if (await sha(unhex(s.k)) === cfg.hash) state = 'admin'; } catch (e) { } } if (state !== 'admin' && s) ls.set(SK, null); }
    apply(); return state;
  })();
  const err = (m, o) => Object.assign(new Error(m), o);
  function waitLeft() { const t = ls.get(TK); return t && t.until > Date.now() ? Math.ceil((t.until - Date.now()) / 1000) : 0; }
  async function login(pw) {
    await ready; if (!cfg) throw err(unknown ? '관리자 설정을 읽지 못했습니다 — 인터넷 연결을 확인하고 다시 열어 주세요' : '관리자 비밀번호가 아직 정해지지 않았습니다');
    if (!can()) throw err('이 주소(http)에서는 비밀번호를 확인할 수 없습니다 — https 주소에서 열어 주세요');
    const w = waitLeft(); if (w) throw err(`여러 번 틀려 잠시 막았습니다 — ${w}초 뒤에 다시 해 주세요`, { wait: w });
    const key = await derive(pw, cfg.salt, cfg.iter || ITER);
    if (await sha(key) === cfg.hash) { ls.set(SK, { k: hex(key), h: cfg.hash, at: Date.now() }); ls.set(TK, null); state = 'admin'; apply(); return true; }
    const t = ls.get(TK) || { n: 0 }; t.n = (t.n || 0) + 1; if (t.n >= MAX) { ls.set(TK, { n: 0, until: Date.now() + WAIT }); throw err(`${MAX}번 틀렸습니다 — 1분 뒤에 다시 해 주세요`, { wait: WAIT / 1000 }); }
    ls.set(TK, t); throw err(`비밀번호가 맞지 않습니다 (${t.n} / ${MAX})`, { wrong: true });
  }
  /* 저장소에 admin.json 을 쓴다. GitHub 토큰이 없거나 권한이 없으면 실패한다 — 그것이 '정할 자격'의 확인이다 */
  async function write(next) { next.modified = new Date().toISOString(); await TSStore.filePut(FILE, JSON.stringify(next, null, 1) + '\n', 'TAESTEP 관리자 설정'); cfg = next; ls.set(CK, Object.assign({ _saved: Date.now() }, next)); }
  async function setPassword(pw) {
    await ready; pw = String(pw || ''); if (pw.length < MINLEN) throw err(`비밀번호는 ${MINLEN}자 이상으로 정해 주세요`);
    if (!can()) throw err('이 주소(http)에서는 비밀번호를 정할 수 없습니다 — https 주소에서 열어 주세요');
    const salt = hex(crypto.getRandomValues(new Uint8Array(16))); const key = await derive(pw, salt, ITER); const hash = await sha(key);
    await write({ v: 1, about: 'TAESTEP 관리자 모드 — 비밀번호 원문은 없고, 소금 + PBKDF2-SHA256 으로 바꾼 값의 해시만 있습니다', salt, iter: ITER, hash, locked: (cfg && cfg.locked) || [] });
    ls.set(SK, { k: hex(key), h: hash, at: Date.now() }); ls.set(TK, null); state = 'admin'; apply(); return true;
  }
  async function setLocked(list) { await ready; if (state !== 'admin' || !cfg) throw err('관리자만 폴더를 잠글 수 있습니다'); await write(Object.assign({}, cfg, { locked: [...new Set(list.map(String).filter(Boolean))] })); }
  const lock = () => { ls.set(SK, null); if (cfg) state = 'guest'; apply(); };
  const locked = () => (cfg && Array.isArray(cfg.locked) ? cfg.locked : []);
  const E = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  /* ---------- 창 (어느 화면에서나 쓰게 스스로 그린다) ---------- */
  function sheet(html) { let m = document.getElementById('accModal'); if (m) m.remove(); m = document.createElement('div'); m.id = 'accModal'; m.className = 'modal'; m.innerHTML = `<div class="sheet acc">${html}</div>`; document.body.appendChild(m); return m.firstChild; }
  const shut = () => { const m = document.getElementById('accModal'); if (m) m.remove(); };
  const tokenRow = () => { const c = TSStore.repo(); return c.token ? `<p class="muted small">저장소 <b>${E(c.owner)}/${E(c.repo)}</b> 에 연결된 이 기기의 GitHub 토큰으로 저장합니다.</p>` : `<label class="f"><span>GitHub 토큰 <small>이 기기에만 보관</small></span><input id="aTk" type="password" placeholder="github_pat_…" autocomplete="off"></label><p class="muted small">비밀번호를 정하려면 저장소에 저장할 수 있어야 합니다(저장소 주인 확인). 만드는 곳: github.com/settings/personal-access-tokens/new → 저장소 선택 → Contents: Read and write.</p>`; };
  /* 비밀번호 정하기 · 바꾸기 · 잊었을 때 다시 정하기 (같은 창) */
  function askSet(kind, done) {
    const title = { first: '관리자 비밀번호 정하기', change: '관리자 비밀번호 바꾸기', reset: '비밀번호를 잊었을 때 — 다시 정하기' }[kind];
    const sh = sheet(`<h3>${title}</h3>${kind === 'reset' ? '<p class="muted small">저장소 주인의 GitHub 토큰이 있으면 새 비밀번호로 바꿀 수 있습니다. 옛 비밀번호는 필요 없습니다.</p>' : ''}
      <label class="f"><span>새 비밀번호 <small>${MINLEN}자 이상</small></span><input id="aP1" type="password" autocomplete="new-password"></label>
      <label class="f"><span>한 번 더</span><input id="aP2" type="password" autocomplete="new-password"></label>${tokenRow()}
      <p class="muted small">비밀번호 원문은 저장하지 않습니다. 바꾼 값만 저장소의 taestep/admin.json 에 올라가고, 다른 기기에는 1~2분 뒤(배포 뒤)부터 적용됩니다.</p>
      <p class="acc-msg" id="aMsg" hidden></p><div class="row end"><button class="btn ghost" id="aNo">취소</button><button class="btn pri" id="aOk">저장</button></div>`);
    const msg = (t, bad) => { const o = sh.querySelector('#aMsg'); o.textContent = t; o.hidden = !t; o.classList.toggle('bad', !!bad); };
    sh.querySelector('#aNo').onclick = shut;
    sh.querySelector('#aOk').onclick = async () => { const a = sh.querySelector('#aP1').value, b = sh.querySelector('#aP2').value; if (a !== b) return msg('두 칸의 비밀번호가 다릅니다', true); const tk = sh.querySelector('#aTk'); if (tk && tk.value.trim()) TSStore.setToken(tk.value.trim());
      const bt = sh.querySelector('#aOk'); bt.disabled = true; msg('저장하는 중…');
      try { await setPassword(a); shut(); if (done) done(); } catch (e) { bt.disabled = false; msg(e.code === 'notoken' ? 'GitHub 토큰을 넣어 주세요' : (e.message || String(e)), true); } };
    sh.querySelector('#aP1').focus();
  }
  function askLogin(done) {
    if (!cfg && !unknown) return askSet('first', done);
    const sh = sheet(`<h3>관리자로 들어가기</h3><label class="f"><span>관리자 비밀번호</span><input id="aPw" type="password" autocomplete="current-password"></label>
      <p class="acc-msg" id="aMsg" hidden></p><div class="row end"><button class="btn ghost" id="aForgot" style="margin-right:auto">비밀번호를 잊었어요</button><button class="btn ghost" id="aNo">취소</button><button class="btn pri" id="aOk">들어가기</button></div>`);
    const msg = (t, bad) => { const o = sh.querySelector('#aMsg'); o.textContent = t; o.hidden = !t; o.classList.toggle('bad', !!bad); };
    const go = async () => { const bt = sh.querySelector('#aOk'); bt.disabled = true; msg('확인하는 중…'); try { await login(sh.querySelector('#aPw').value); shut(); if (done) done(); } catch (e) { bt.disabled = false; msg(e.message || String(e), true); sh.querySelector('#aPw').select(); } };
    sh.querySelector('#aNo').onclick = shut; sh.querySelector('#aOk').onclick = go; sh.querySelector('#aPw').onkeydown = e => { if (e.key === 'Enter') go(); };
    sh.querySelector('#aForgot').onclick = () => askSet('reset', done); const w = waitLeft(); if (w) msg(`여러 번 틀려 잠시 막았습니다 — ${w}초 뒤에 다시 해 주세요`, true); sh.querySelector('#aPw').focus();
  }
  /* 편집 화면처럼 관리자만 쓰는 화면: 게스트면 화면을 막고 비밀번호를 묻는다. 관리자면 true */
  async function gate(what) {
    await ready; if (state !== 'guest') return true;
    document.body.innerHTML = `<div class="empty-page acc-gate"><h1>관리자만 ${E(what || '쓸')} 수 있습니다</h1><p>지금은 보기 전용(게스트)입니다. 교안 보기와 발표는 그대로 할 수 있습니다.</p><p class="row" style="justify-content:center;gap:10px"><button class="btn pri" id="gIn">관리자로 들어가기</button><a class="btn ghost" href="./">목록으로</a></p></div>`;
    document.getElementById('gIn').onclick = () => askLogin(() => location.reload());
    return false;
  }
  return { ready, get state() { return state; }, get isAdmin() { return state !== 'guest'; }, get isGuest() { return state === 'guest'; }, get isSet() { return !!cfg; }, login, lock, setPassword, setLocked, locked, isLocked: f => !!f && locked().includes(f), askLogin, askSet, gate, waitLeft };
})();
