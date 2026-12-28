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
  let cfg = null, state = 'guest', unknown = false, dkRaw = null, dkKey = null;
  const ls = { get(k) { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } }, set(k, v) { try { if (v == null) localStorage.removeItem(k); else localStorage.setItem(k, JSON.stringify(v)); } catch (e) { } } };
  const hex = u => Array.from(u, b => b.toString(16).padStart(2, '0')).join(''); const unhex = h => Uint8Array.from(String(h).match(/../g) || [], x => parseInt(x, 16));
  const can = () => !!(window.crypto && crypto.subtle);
  const err = (m, o) => Object.assign(new Error(m), o);
  async function derive(pw, salt, iter) { const k = await crypto.subtle.importKey('raw', new TextEncoder().encode(String(pw)), 'PBKDF2', false, ['deriveBits']); return new Uint8Array(await crypto.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt: unhex(salt), iterations: iter }, k, 256)); }
  const sha = async u => hex(new Uint8Array(await crypto.subtle.digest('SHA-256', u)));
  /* ---------- 내용 암호화 (잠근 폴더의 교안) ----------
     자료 열쇠(DK, 무작위 256비트)로 교안을 AES-GCM 암호화한다. DK 는 비밀번호에서 나온 열쇠로 감싸 admin.json 에 둔다(dk).
     비밀번호를 바꿔도 DK 는 그대로라 교안을 다시 암호화하지 않아도 된다. 비밀번호를 잊으면 복구 키(= DK)가 있어야 잠긴 교안을 연다. */
  const b64 = u => { let t = ''; for (let i = 0; i < u.length; i += 0x8000) t += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000)); return btoa(t); }; const unb64 = t => Uint8Array.from(atob(String(t).replace(/\s/g, '')), c => c.charCodeAt(0));
  const aes = raw => crypto.subtle.importKey('raw', raw, 'AES-GCM', false, ['encrypt', 'decrypt']);
  const kek = async kHex => aes(new Uint8Array(await crypto.subtle.digest('SHA-256', new Uint8Array([...unhex(kHex), ...new TextEncoder().encode('taestep-kek')]))));
  async function seal(key, bytes) { const iv = crypto.getRandomValues(new Uint8Array(12)); return { iv: hex(iv), ct: b64(new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, bytes))) }; }
  const unseal = async (key, o) => new Uint8Array(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: unhex(o.iv) }, key, unb64(o.ct)));
  async function useDk(raw) { dkRaw = raw; dkKey = raw ? await aes(raw) : null; }
  async function openDk(kHex) { await useDk(null); if (cfg && cfg.dk && can()) { try { await useDk(await unseal(await kek(kHex), cfg.dk)); } catch (e) { } } }
  const keyText = raw => 'TS1-' + b64(raw).replace(/=+$/, '').replace(/(.{6})/g, '$1-').replace(/-$/, '');
  const keyRaw = t => { try { const u = unb64(String(t).trim().replace(/^TS1-/i, '').replace(/[-\s]/g, '')); return u.length === 32 ? u : null; } catch (e) { return null; } };
  async function encryptJson(obj) { if (!dkKey) throw err('암호화 열쇠가 없습니다 — 관리자로 다시 들어가 주세요', { code: 'nokey' }); return seal(dkKey, new TextEncoder().encode(JSON.stringify(obj))); }
  /* 파일 조각 암호화(전송함): [iv 12바이트 | 암호문] 한 덩어리로 */
  async function encryptBytes(u8) { if (!dkKey) throw err('암호화 열쇠가 없습니다 — 관리자로 다시 들어가 주세요', { code: 'nokey' }); const iv = crypto.getRandomValues(new Uint8Array(12)); const ct = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, dkKey, u8)); const out = new Uint8Array(12 + ct.length); out.set(iv); out.set(ct, 12); return out; }
  async function decryptBytes(u8) { if (!dkKey) throw err('암호화 열쇠가 없습니다 — 관리자로 다시 들어가 주세요', { code: 'nokey' }); u8 = new Uint8Array(u8); return new Uint8Array(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: u8.subarray(0, 12) }, dkKey, u8.subarray(12))); }
  async function decryptJson(o) { if (!dkKey) return null; try { return JSON.parse(new TextDecoder().decode(await unseal(dkKey, o))); } catch (e) { return null; } }
  /* admin.json: 배포된 것을 읽되, 이 기기에서 방금 저장한 것이 더 새것이면(배포를 기다리는 동안) 그것을 쓴다. 인터넷이 없으면 받아 둔 것 */
  async function loadCfg() {
    const mine = ls.get(CK); let got;
    try { const r = await ((window.TSPre && TSPre(FILE)) || fetch(FILE + '?t=' + Date.now(), { cache: 'no-store' })); if (r.ok) got = await r.json(); else if (r.status === 404) got = null; } catch (e) { got = undefined; }
    /* 읽지 못했으면(인터넷 끊김 · 막힘) 받아 둔 것으로. 받아 둔 것도 없으면 '모름' → 보기 전용으로 둔다(열어 주지 않는다) */
    if (got === undefined) { if (mine && mine.hash) return mine; if (!(mine && mine.unset)) unknown = true; return null; }
    if (mine && mine.hash && (!got || (mine.modified || '') > (got.modified || '')) && mine._saved && Date.now() - mine._saved < 20 * 60000) return mine;
    ls.set(CK, got && got.hash ? got : { unset: true }); return got && got.hash ? got : null;
  }
  /* 게스트는 보기만: 인쇄(Ctrl+P) · 저장(Ctrl+S) · 오른쪽 단추 메뉴(그림 · 영상 저장) · 끌어서 빼내기를 막는다.
     화면에서 막는 것이다 — 저장소가 공개라 주소를 직접 아는 사람까지 막지는 못한다 */
  const isG = () => state === 'guest' && !!document.body && /\b(home|play)\b/.test(document.body.className); // 슬라이드 교안의 목록 · 발표 화면에서만
  addEventListener('keydown', e => { if (isG() && (e.ctrlKey || e.metaKey) && /^[psPS]$/.test(e.key)) { e.preventDefault(); e.stopPropagation(); } }, true);
  addEventListener('contextmenu', e => { if (isG() && !(e.target.closest && e.target.closest('input, textarea'))) e.preventDefault(); }, true);
  addEventListener('dragstart', e => { if (isG()) e.preventDefault(); }, true);
  addEventListener('beforeprint', () => { if (isG()) document.documentElement.classList.add('is-guest'); });
  const apply = () => { const h = document.documentElement; h.classList.toggle('is-guest', state === 'guest'); h.classList.toggle('is-admin', state !== 'guest'); };
  const ready = (async () => {
    cfg = await loadCfg();
    if (!cfg) state = unknown ? 'guest' : 'unset';
    else { const s = ls.get(SK); state = 'guest'; if (s && s.k && s.h === cfg.hash && s.at && Date.now() - s.at < DAYS * 864e5 && can()) { try { if (await sha(unhex(s.k)) === cfg.hash) { state = 'admin'; await openDk(s.k); } } catch (e) { } } if (state !== 'admin' && s) ls.set(SK, null); }
    apply(); return state;
  })();
  function waitLeft() { const t = ls.get(TK); return t && t.until > Date.now() ? Math.ceil((t.until - Date.now()) / 1000) : 0; }
  async function login(pw) {
    await ready; if (!cfg) throw err(unknown ? '관리자 설정을 읽지 못했습니다 — 인터넷 연결을 확인하고 다시 열어 주세요' : '관리자 비밀번호가 아직 정해지지 않았습니다');
    if (!can()) throw err('이 주소(http)에서는 비밀번호를 확인할 수 없습니다 — https 주소에서 열어 주세요');
    const w = waitLeft(); if (w) throw err(`여러 번 틀려 잠시 막았습니다 — ${w}초 뒤에 다시 해 주세요`, { wait: w });
    const key = await derive(pw, cfg.salt, cfg.iter || ITER);
    if (await sha(key) === cfg.hash) { ls.set(SK, { k: hex(key), h: cfg.hash, at: Date.now() }); ls.set(TK, null); state = 'admin'; await openDk(hex(key)); apply(); return true; }
    const t = ls.get(TK) || { n: 0 }; t.n = (t.n || 0) + 1; if (t.n >= MAX) { ls.set(TK, { n: 0, until: Date.now() + WAIT }); throw err(`${MAX}번 틀렸습니다 — 1분 뒤에 다시 해 주세요`, { wait: WAIT / 1000 }); }
    ls.set(TK, t); throw err(`비밀번호가 맞지 않습니다 (${t.n} / ${MAX})`, { wrong: true });
  }
  /* 저장소에 admin.json 을 쓴다. GitHub 토큰이 없거나 권한이 없으면 실패한다 — 그것이 '정할 자격'의 확인이다 */
  async function write(next) { next.modified = new Date().toISOString(); await TSStore.filePut(FILE, JSON.stringify(next, null, 1) + '\n', 'TAESTEP 관리자 설정'); cfg = next; ls.set(CK, Object.assign({ _saved: Date.now() }, next)); }
  /* opt.recovery = 복구 키(비밀번호를 잊고 다시 정할 때 잠긴 교안을 계속 열려면), opt.drop = 복구 키 없이 진행(잠긴 교안은 열 수 없게 됨) */
  async function setPassword(pw, opt) {
    await ready; opt = opt || {}; pw = String(pw || ''); if (pw.length < MINLEN) throw err(`비밀번호는 ${MINLEN}자 이상으로 정해 주세요`);
    if (!can()) throw err('이 주소(http)에서는 비밀번호를 정할 수 없습니다 — https 주소에서 열어 주세요');
    let raw = state === 'admin' ? dkRaw : null;
    if (!raw && cfg && cfg.dk) { if (opt.recovery) { raw = keyRaw(opt.recovery); if (!raw || await sha(raw) !== cfg.dkCheck) throw err('복구 키가 맞지 않습니다', { code: 'badkey' }); } else if (!opt.drop) throw err('복구 키가 필요합니다', { code: 'needkey' }); }
    if (!raw) raw = crypto.getRandomValues(new Uint8Array(32));
    const salt = hex(crypto.getRandomValues(new Uint8Array(16))); const key = await derive(pw, salt, ITER); const hash = await sha(key);
    await write({ v: 2, about: 'TAESTEP 관리자 모드 — 비밀번호 원문은 없고, 소금 + PBKDF2-SHA256 으로 바꾼 값의 해시만 있습니다. dk 는 잠근 폴더의 교안을 암호화하는 열쇠를 비밀번호로 감싼 것입니다', salt, iter: ITER, hash, dk: await seal(await kek(hex(key)), raw), dkCheck: await sha(raw), locked: (cfg && cfg.locked) || [] });
    await useDk(raw); ls.set(SK, { k: hex(key), h: hash, at: Date.now() }); ls.set(TK, null); state = 'admin'; apply(); return true;
  }
  /* 폴더 잠금 목록을 바꾼다. 암호화 열쇠가 아직 없으면(옛 설정) 이때 만든다 */
  async function setLocked(list) { await ready; if (state !== 'admin' || !cfg) throw err('관리자만 폴더를 잠글 수 있습니다'); const next = Object.assign({}, cfg, { locked: [...new Set(list.map(String).filter(Boolean))] });
    if (!dkRaw) { if (cfg.dk) throw err('암호화 열쇠를 열지 못했습니다 — 잠그고 다시 들어가 주세요', { code: 'nokey' }); const s0 = ls.get(SK); const raw = crypto.getRandomValues(new Uint8Array(32)); next.v = 2; next.dk = await seal(await kek(s0.k), raw); next.dkCheck = await sha(raw); await write(next); await useDk(raw); return; }
    await write(next); }
  const lock = () => { ls.set(SK, null); dkRaw = dkKey = null; if (cfg) state = 'guest'; apply(); };
  const locked = () => (cfg && Array.isArray(cfg.locked) ? cfg.locked : []);
  const E = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  /* ---------- 창 (어느 화면에서나 쓰게 스스로 그린다) ---------- */
  function sheet(html) { let m = document.getElementById('accModal'); if (m) m.remove(); m = document.createElement('div'); m.id = 'accModal'; m.className = 'modal'; m.innerHTML = `<div class="sheet acc">${html}</div>`; m.addEventListener('keydown', e => { e.stopPropagation(); if (e.key === 'Escape' && !e.isComposing) { const n = m.querySelector('#aNo'); if (n) { e.preventDefault(); n.click(); } } }); // Esc = [취소]. 복구 키 창에는 [취소]가 없어 닫히지 않는다
    /* 발표 화면의 단축키가 비밀번호 글자를 가로채지 않게 */ document.body.appendChild(m); /* app.css 가 없는 화면(문서 · 전송 · 센터)에서도 창으로 뜨게 — 꾸밈이 없을 때만 넣는다 */ if (getComputedStyle(m).position !== 'fixed' && !document.getElementById('accModalCss')) { const st = document.createElement('style'); st.id = 'accModalCss'; st.textContent = "#accModal{position:fixed;inset:0;z-index:1000;display:flex;align-items:center;justify-content:center;padding:20px;background:rgba(15,14,15,.72)}#accModal .sheet{box-sizing:border-box;width:min(480px,100%);max-height:calc(100vh - 40px);max-height:calc(100dvh - 40px);overflow:auto;padding:22px;border-radius:8px;background:#282728;border:1px solid rgba(221,221,219,.2);color:#F8F8F6;text-align:left;font-size:15px;line-height:1.6}#accModal h3{margin:0 0 14px;font-size:19px;line-height:1.35;color:#fff}#accModal p{margin:6px 0;color:#C7C7C7;word-break:keep-all}#accModal .small,#accModal small{font-size:13.5px}#accModal .muted,#accModal small{color:#B0B0B0}#accModal .f{display:block;margin:0 0 12px}#accModal .f>span{display:block;margin-bottom:6px;font-size:15px;font-weight:700;letter-spacing:0;color:#9A9A9A}#accModal input,#accModal textarea{box-sizing:border-box;width:100%;min-height:44px;padding:8px 12px;border-radius:8px;border:1px solid rgba(221,221,219,.3);background:#1D1C1D;color:#fff;font:inherit;font-size:16px}#accModal input:focus-visible,#accModal textarea:focus-visible,#accModal .btn:focus-visible{outline:2px solid #E2E2E0;outline-offset:1px}#accModal .row{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:16px}#accModal .row.end{justify-content:flex-end}#accModal .btn{display:inline-flex;align-items:center;justify-content:center;flex:none;width:auto;min-height:42px;padding:0 16px;border-radius:8px;border:1px solid rgba(221,221,219,.34);background:transparent;color:#F3F3F1;font:inherit;font-weight:700;font-size:14.5px;cursor:pointer;white-space:nowrap}#accModal .btn.pri{background:#F8F8F6;border-color:transparent;color:#121314}#accModal .btn:disabled{opacity:.55;cursor:default}#accModal .acc-msg{margin:6px 0 0;font-size:14px;color:#B0B0B0}#accModal .acc-msg.bad{color:#FF9B8A}@media (max-width:440px){#accModal .sheet{padding:18px}#accModal .btn{padding:0 11px;font-size:14px}}#accModal .acc-key{margin:12px 0;padding:14px 16px;border-radius:8px;background:#1D1C1D;font-family:Consolas,'Cascadia Code',monospace;font-size:15px;line-height:1.7;word-break:break-all;user-select:all}#accModal .f>span small{margin-left:8px;font-size:14px}#accModal .small{font-size:14px}@media (pointer:coarse){#accModal .btn,#accModal input{min-height:44px}}"; document.head.appendChild(st); } return m.firstChild; }
  const shut = () => { const m = document.getElementById('accModal'); if (m) m.remove(); };
  const tokenRow = () => { const c = TSStore.repo(); return c.token ? `<p class="muted small">저장소 <b>${E(c.owner)}/${E(c.repo)}</b> 에 연결된 이 기기의 GitHub 토큰으로 저장합니다.</p>` : `<label class="f"><span>GitHub 토큰 <small>이 기기에만 보관</small></span><input id="aTk" type="text" class="tk-mask" placeholder="github_pat_…" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" data-lpignore="true" data-1p-ignore></label><details class="pf"><summary>토큰이 없으면 — 만드는 곳</summary><div class="pf-in"><p class="muted small">비밀번호를 정하려면 저장소에 저장할 수 있어야 합니다(저장소 주인 확인). 만드는 곳: github.com/settings/personal-access-tokens/new → 저장소 선택 → Contents: Read and write.</p></div></details>`; };
  /* 비밀번호 정하기 · 바꾸기 · 잊었을 때 다시 정하기 (같은 창) */
  function askSet(kind, done) {
    const title = { first: '관리자 비밀번호 정하기', change: '관리자 비밀번호 바꾸기', reset: '비밀번호를 잊었을 때 — 다시 정하기' }[kind];
    const sh = sheet(`<h3>${title}</h3>${kind === 'reset' ? `<p class="muted small">저장소 주인의 GitHub 토큰이 있으면 새 비밀번호로 바꿀 수 있습니다. 옛 비밀번호는 필요 없습니다.</p>${cfg && cfg.dk ? '<label class="f"><span>복구 키 <small>잠근 폴더의 교안을 계속 열려면</small></span><input id="aRk" placeholder="TS1-…" autocomplete="off"></label><p class="muted small">복구 키 없이 진행하면 암호화해 둔 교안(잠근 폴더)은 <b>다시 열 수 없습니다</b>.</p>' : ''}` : ''}
      <label class="f"><span>새 비밀번호 <small>${MINLEN}자 이상</small></span><input id="aP1" type="password" autocomplete="new-password"></label>
      <label class="f"><span>한 번 더</span><input id="aP2" type="password" autocomplete="new-password"></label>${tokenRow()}
      <details class="pf"><summary>저장하면 어떻게 되나</summary><div class="pf-in"><p class="muted small">비밀번호 원문은 저장하지 않습니다. 바꾼 값만 저장소의 taestep/admin.json 에 올라가고, 다른 기기에는 1~2분 뒤(배포 뒤)부터 적용됩니다.</p></div></details>
      <p class="acc-msg" id="aMsg" hidden></p><div class="row end"><button class="btn ghost" id="aNo">취소</button><button class="btn pri" id="aOk">저장</button></div>`);
    const msg = (t, bad) => { const o = sh.querySelector('#aMsg'); o.textContent = t; o.hidden = !t; o.classList.toggle('bad', !!bad); };
    sh.querySelector('#aNo').onclick = shut;
    sh.querySelector('#aOk').onclick = async () => { const a = sh.querySelector('#aP1').value, b = sh.querySelector('#aP2').value; if (a !== b) return msg('두 칸의 비밀번호가 다릅니다', true); const tk = sh.querySelector('#aTk'); if (tk && tk.value.trim()) TSStore.setToken(tk.value.trim());
      const bt = sh.querySelector('#aOk'); bt.disabled = true; msg('저장하는 중…');
      const rk = sh.querySelector('#aRk'); const o = rk && rk.value.trim() ? { recovery: rk.value.trim() } : {};
      const run = async () => { try { await setPassword(a, o); shut(); if (kind === 'change') { if (done) done(); } else showKey(done); } catch (e) {
        if (e.code === 'needkey') { if (confirm('복구 키 없이 진행하면 잠근 폴더의 암호화된 교안은 다시 열 수 없습니다.\n그래도 새 비밀번호로 바꿀까요?')) { o.drop = true; return run(); } bt.disabled = false; return msg('복구 키를 넣어 주세요', true); }
        bt.disabled = false; msg(e.code === 'notoken' ? 'GitHub 토큰을 넣어 주세요' : (e.message || String(e)), true); } };
      run(); };
    sh.querySelector('#aP1').focus();
  }
  /* 복구 키: 비밀번호를 잊었을 때 잠긴 교안을 다시 여는 유일한 열쇠 — 화면에만 보여 주고 어디에도 따로 보내지 않는다 */
  function showKey(done) {
    if (!dkRaw) { if (done) done(); return; }
    const sh = sheet(`<h3>복구 키를 적어 두세요</h3><p class="muted small">비밀번호를 잊어 다시 정할 때, 이 키가 있어야 잠근 폴더의 암호화된 교안을 계속 열 수 있습니다. <b>이 키를 잃고 비밀번호도 잊으면 그 교안은 되살릴 수 없습니다.</b> 종이에 적거나 본인만 보는 곳에 보관하세요.</p>
      <p class="acc-key" id="aKey">${E(keyText(dkRaw))}</p><div class="row end"><button class="btn ghost" id="aCopy">복사</button><button class="btn pri" id="aOk">적어 두었습니다</button></div>`);
    sh.querySelector('#aCopy').onclick = () => { try { navigator.clipboard.writeText(keyText(dkRaw)); sh.querySelector('#aCopy').textContent = '복사됨'; } catch (e) { } };
    sh.querySelector('#aOk').onclick = () => { shut(); if (done) done(); };
  }
  function askLogin(done) {
    if (!cfg && !unknown) return askSet('first', done);
    const sh = sheet(`<h3>관리자로 들어가기</h3><label class="f"><span>관리자 비밀번호</span><input id="aPw" type="password" autocomplete="new-password" name="ts-admin-pass" autocapitalize="off" autocorrect="off" spellcheck="false" data-lpignore="true" data-1p-ignore></label>
      <p class="acc-msg" id="aMsg" hidden></p><div class="row end"><button class="btn ghost" id="aForgot" style="margin-right:auto">비밀번호를 잊었어요</button><button class="btn ghost" id="aNo">취소</button><button class="btn pri" id="aOk">들어가기</button></div>`);
    const msg = (t, bad) => { const o = sh.querySelector('#aMsg'); o.textContent = t; o.hidden = !t; o.classList.toggle('bad', !!bad); };
    const go = async () => { const bt = sh.querySelector('#aOk'); bt.disabled = true; msg('확인하는 중…'); try { await login(sh.querySelector('#aPw').value); shut(); if (done) done(); } catch (e) { bt.disabled = false; msg(e.message || String(e), true); sh.querySelector('#aPw').select(); } };
    sh.querySelector('#aNo').onclick = shut; sh.querySelector('#aOk').onclick = go; sh.querySelector('#aPw').onkeydown = e => { if (e.key === 'Enter') go(); };
    sh.querySelector('#aForgot').onclick = () => askSet('reset', done);
    /* 브라우저가 저장해 둔 비밀번호(예: GitHub 토큰)를 이 칸에 미리 채우는 일이 있다 — 사람이 친 것이 아니면 비운다 */
    { const pw = sh.querySelector('#aPw'); let typed = false; pw.value = ''; pw.addEventListener('input', e => { if (e.inputType) typed = true; }); pw.addEventListener('keydown', () => { typed = true; }); [0, 120, 400, 900, 1600].forEach(t => setTimeout(() => { if (!typed && pw.value && pw.isConnected) pw.value = ''; }, t)); } const w = waitLeft(); if (w) msg(`여러 번 틀려 잠시 막았습니다 — ${w}초 뒤에 다시 해 주세요`, true); sh.querySelector('#aPw').focus();
  }
  /* 편집 화면처럼 관리자만 쓰는 화면: 게스트면 화면을 막고 비밀번호를 묻는다. 관리자면 true */
  /* 메뉴 줄이 없는 화면(편집 · 발표)에 게스트용 머리줄 + 메뉴 줄을 놓는다. o: { cur, title, live } — live = 발표 중(아래 막대와 함께 나오고 숨는다. 꾸밈은 app.css 「발표 화면 게스트 메뉴 줄」) */
  function guestBar(o) {
    const h = document.createElement('header'); h.className = 'top acc-top' + (o.live ? ' play-top' : '');
    h.innerHTML = `<style>${o.live ? '' : '@view-transition{navigation:none}body.studio{display:block;overflow:auto;height:auto;min-height:100%}body.play header.acc-top~.empty-page{height:calc(100% - 64px);box-sizing:border-box}'}header.top.acc-top::before{display:none}header.top.acc-top{overflow:visible;position:sticky;top:0;z-index:20;display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px;height:auto;min-height:0;padding:6px max(18px,env(safe-area-inset-right,0px)) 6px max(18px,env(safe-area-inset-left,0px));background:#171617;border-bottom:1px solid rgba(221,221,219,.16);-webkit-backdrop-filter:none;backdrop-filter:none}.acc-top h1{margin:0;font-size:18px;font-weight:800;color:#F8F8F6;white-space:nowrap}.acc-top .hm-mode{margin-left:auto}@media (max-width:599px){header.top.acc-top{padding-top:12px;padding-bottom:12px}}</style><a class="back" href="./"></a><h1>${E(o.title || '')}</h1>${o.live ? '' : '<div class="hm-mode" hidden></div>'}`;
    document.body.prepend(h);
    if (!o.live) {
      const t = document.createElement('div'); t.id = 'toast'; t.className = 'toast'; t.hidden = true; document.body.append(t); let tm = 0;
      modeSwitch(h.querySelector('.hm-mode'), { cls: o.cls, say: x => { t.textContent = x; t.hidden = false; clearTimeout(tm); tm = setTimeout(() => { t.hidden = true; }, 3000); } });
    }
    const m = document.createElement('script'); m.src = 'ts/menu.js'; m.dataset.cur = o.cur; document.head.append(m);
    return h;
  }
  /* o.cur · o.title: 메뉴 줄이 없는 화면(편집)에서 게스트 안내에만 메뉴 줄을 놓는다 — 관리자가 쓰는 화면에는 menu.js 를 싣지 않는다 */
  async function gate(what, o) {
    await ready; if (state !== 'guest') return true;
    if (window.TSMenuPut) TSMenuPut(); /* 메뉴 줄은 원래 화면을 다 읽은 뒤에 놓인다 — 회선이 느리면 안내가 먼저 떠서 머리줄까지 지워지므로, 지우기 전에 먼저 놓는다 */
    /* 메뉴 줄이 있는 화면(전송함)은 머리줄과 알림 칸을 남긴다 — 게스트도 다른 메뉴로 바로 갈 수 있게. 화면 내용은 전처럼 지운다 */
    const nav = document.querySelector('header.top .tsm'), keep = nav ? [nav.closest('header.top'), document.getElementById('toast')].filter(Boolean) : [];
    document.body.innerHTML = `<style>.acc-gate{min-height:100vh;min-height:100dvh;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;justify-content:flex-start!important;padding:calc(81px + clamp(40px,16vh,180px)) 16px 24px!important;text-align:center;background:#121314;color:#F8F8F6}.acc-box{box-sizing:border-box;width:min(100%,520px);padding:32px 28px;border-radius:8px;background:#1C1C1D;border:1px solid rgba(221,221,219,.16)}@media (max-width:599px){.acc-gate{padding-top:113px!important}.acc-box{padding:26px 18px}}.acc-gate h1{font-size:20px;line-height:1.35;margin:0 0 6px;color:#fff;word-break:keep-all}.acc-gate p{margin:4px 0;color:#B0B0B0;line-height:1.6;word-break:keep-all}.acc-gate .row{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin-top:14px}.acc-gate .btn{display:inline-flex;align-items:center;justify-content:center;flex:none;width:auto;min-height:40px;padding:0 16px;border-radius:8px;border:1px solid rgba(221,221,219,.34);background:transparent;color:#F3F3F1;font:inherit;font-weight:700;font-size:15px;text-decoration:none;cursor:pointer}.acc-gate .btn.pri,.acc-gate .btn.pri:hover{background:#DEDEDC!important;border-color:transparent!important;color:#121314!important;opacity:1!important}.acc-gate .btn:focus-visible{outline:2px solid #E2E2E0;outline-offset:2px}.acc-gate.in-page{min-height:0;padding-top:clamp(40px,16vh,180px)!important}</style><div class="empty-page acc-gate${nav ? ' in-page' : ''}"><div class="acc-box"><h1>관리자만 ${E(what || '쓸')} 수 있습니다</h1><p>지금은 보기 전용(게스트)입니다. 교안 보기와 발표는 그대로 할 수 있습니다.</p><p class="row"><button class="btn pri" id="gIn">관리자로 들어가기</button><a class="btn ghost" href="./#slides">목록으로</a></p></div></div>`;
    if (keep[0]) document.body.prepend(keep[0]); if (keep[1]) document.body.append(keep[1]);
    if (!nav && o && o.cur) { guestBar(o); document.querySelector('.acc-gate').classList.add('in-page'); }
    document.getElementById('gIn').onclick = () => askLogin(() => location.reload());
    return false;
  }
  /* 모드 스위치 [게스트 | 관리자] — 지금 모드가 칠해져 보이고, 반대쪽을 누르면 바뀐다(관리자 쪽은 비밀번호 확인). 첫 화면 · 편집 · 발표가 함께 쓴다
     o: { cls, say(글), menu() = 관리자일 때 관리자 쪽을 누름, toGuest() = 게스트로 바꾸는 일을 화면이 맡음, changed() = 바뀐 뒤(없으면 새로 고침) } */
  const IC_EYE = '<svg class="hi" viewBox="0 0 24 24"><path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12Z"/><circle cx="12" cy="12" r="2.8"/></svg>', IC_PEN = '<svg class="hi" viewBox="0 0 24 24"><path d="M4 20h4L19 9l-4-4L4 16v4Z"/><path d="m13.5 6.5 4 4"/></svg>';
  function modeSwitch(box, o) {
    o = o || {}; const after = () => o.changed ? (paint(), o.changed()) : location.reload();
    const paint = () => {
      if (!box) return; if (!cfg || state === 'unset') { box.hidden = true; return; }
      const adm = state === 'admin'; box.hidden = false; box.className = 'hm-mode ' + (adm ? 'is-adm' : 'is-gst') + (o.cls ? ' ' + o.cls : ''); box.setAttribute('role', 'group'); box.setAttribute('aria-label', '지금 모드');
      box.innerHTML = `<button data-md="guest" class="${adm ? '' : 'on'}" aria-pressed="${!adm}" title="${adm ? '누르면 바로 게스트(보기 전용)로 바뀝니다' : '지금 게스트(보기 전용)입니다'}">${IC_EYE}<span>게스트</span></button><button data-md="admin" class="${adm ? 'on' : ''}" aria-pressed="${adm}" title="${adm ? '지금 관리자입니다' : '누르면 비밀번호를 넣고 관리자로 바뀝니다'}">${IC_PEN}<span>관리자</span></button>`;
      box.querySelector('[data-md="guest"]').onclick = () => { if (!adm) return o.say && o.say('지금 게스트(보기 전용)입니다'); if (o.toGuest) return o.toGuest(); lock(); after(); };
      box.querySelector('[data-md="admin"]').onclick = () => { if (adm) return o.menu ? o.menu() : o.say && o.say('지금 관리자 모드입니다'); askLogin(after); };
    };
    ready.then(paint); return paint;
  }
  return { ready, get state() { return state; }, get isAdmin() { return state !== 'guest'; }, get isGuest() { return state === 'guest'; }, get isSet() { return !!cfg; }, login, lock, setPassword, setLocked, locked, encryptJson, decryptJson, encryptBytes, decryptBytes, showKey, get hasKey() { return !!dkKey; }, isLocked: f => !!f && locked().includes(f), askLogin, askSet, gate, guestBar, waitLeft, modeSwitch, IC_EYE, IC_PEN,
    /* 게스트 폴더: 게스트(보기 전용)는 이 폴더의 교안만 목록 · 발표에서 본다. 관리자는 모두 본다 */
    GUEST: '게스트 공유', guestCan: f => f === '게스트 공유' && !locked().includes(f) };
})();
