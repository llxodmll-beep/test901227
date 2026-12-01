/* TAESTEP 첫 화면 — 내 교안 목록 · 새 교안 */
'use strict';
(async () => {
  const $ = id => document.getElementById(id); const E = TS.E;
  const modal = html => { const m = $('modal'); m.innerHTML = `<div class="sheet">${html}</div>`; m.hidden = false; m.onclick = e => { if (e.target === m) close(); }; return m.firstChild; };
  const close = () => { $('modal').hidden = true; $('modal').innerHTML = ''; };
  let toastT = 0; const toast = (t, bad, ms) => { const o = $('toast'); o.textContent = t; o.className = 'toast' + (bad ? ' bad' : ''); o.hidden = false; clearTimeout(toastT); toastT = setTimeout(() => { o.hidden = true; }, ms || 3600); };
  const when = iso => { if (!iso) return ''; const d = new Date(iso); return isNaN(d) ? '' : `${d.getFullYear()}.${TS.pad(d.getMonth() + 1)}.${TS.pad(d.getDate())}`; };

  const A = typeof TSAccess !== 'undefined' ? TSAccess : null; if (A) await A.ready; const guest = () => !!(A && A.isGuest);
  /* 관리자 단추 · 안내 줄 */
  /* 모드 스위치 [게스트 | 관리자] 는 access.js 의 modeSwitch (첫 화면 · 편집 · 발표가 함께 쓴다) */
  const IC_EYE = A ? A.IC_EYE : '', IC_PEN = A ? A.IC_PEN : '';
  function access() {
    if (!A) return; const b = $('btAdmin'), n = $('accNote'), sw = $('modeSw');
    if (A.state === 'unset') {
      sw.hidden = true; b.hidden = false; b.innerHTML = '<svg class="hi" viewBox="0 0 24 24"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg><span>관리자 비밀번호 정하기</span>';
      n.hidden = false; n.className = 'acc-note'; n.innerHTML = '<span><b>관리자 비밀번호가 아직 없습니다.</b> 지금은 누구나 편집 화면에 들어올 수 있습니다(저장은 GitHub 토큰이 있어야 됩니다).</span><button class="btn pri" id="anSet">비밀번호 정하기</button>'; n.querySelector('#anSet').onclick = () => A.askSet('first', () => location.reload()); return;
    }
    const adm = A.state === 'admin'; b.hidden = true;
    A.modeSwitch(sw, { say: t => toast(t, false, 2500), menu: adminMenu });
    n.hidden = false; n.className = 'acc-note mode ' + (adm ? 'adm' : 'gst');
    n.innerHTML = adm ? `<b class="md-tag">${IC_PEN}관리자 모드</b><span>편집 · 저장할 수 있습니다. 위의 <b>[게스트]</b> 를 누르면 바로 보기 전용으로 바뀝니다.</span>` : `<b class="md-tag">${IC_EYE}게스트 모드</b><span>공유된 교안의 보기와 발표만 할 수 있습니다. 편집하려면 위의 <b>[관리자]</b> 를 누르세요.</span>`;
  }
  function adminMenu() {
    const sh = modal(`<h3>관리자 설정</h3><p class="muted">이 기기는 관리자로 들어와 있습니다(들어온 날부터 30일 유지).</p><div class="xlist"><button id="amLock"><b>게스트로 바꾸기</b><small>이 기기를 바로 보기 전용으로 되돌립니다</small></button><button id="amPw"><b>비밀번호 바꾸기</b><small>새 비밀번호를 저장소에 저장합니다(GitHub 토큰 필요)</small></button><button id="amFold"><b>폴더 잠금</b><small>잠근 폴더의 교안은 게스트 목록에서 숨기고, 내용을 암호화해서 저장합니다</small></button><button id="amKey"><b>복구 키 보기</b><small>비밀번호를 잊었을 때 암호화된 교안을 다시 여는 열쇠</small></button></div><div class="row end"><button class="btn ghost" id="mClose">닫기</button></div>`);
    sh.querySelector('#mClose').onclick = close; sh.querySelector('#amLock').onclick = () => { A.lock(); location.reload(); }; sh.querySelector('#amPw').onclick = () => { close(); A.askSet('change', () => toast('관리자 비밀번호를 바꿨습니다 — 다른 기기에는 1~2분 뒤부터 적용됩니다', false, 7000)); }; sh.querySelector('#amFold').onclick = () => { close(); folderLock(); }; sh.querySelector('#amKey').onclick = () => { close(); if (A.hasKey) A.showKey(); else toast('아직 암호화 열쇠가 없습니다 — 폴더를 처음 잠글 때 만들어집니다', false, 6000); };
  }
  if (A) $('btAdmin').onclick = () => A.askSet('first', () => location.reload());
  async function folderLock() {
    const names = [...new Set((await TSStore.list()).map(x => x.folder || '').filter(n => n && n !== A.GUEST))].sort((a, b) => a.localeCompare(b, 'ko')); const cur = new Set(A.locked());
    const sh = modal(`<h3>폴더 잠금</h3><p class="muted small">잠근 폴더의 교안은 게스트의 목록에 나오지 않고, <b>내용(글 · 노트 · 구성)을 암호화해서 저장</b>합니다. 파일을 받아도 비밀번호 없이는 읽을 수 없습니다.</p><p class="muted small">숨겨지지 않는 것: 교안 제목(파일 이름) · 장 수, 교안에 넣은 그림 · 영상 파일, <b>잠그기 전에 이미 올라갔던 내용(저장 이력)</b>, DPV 쪽에 남아 있는 같은 교안. 처음부터 숨겨야 하는 교안은 잠근 폴더에서 새로 만드세요.</p>
      ${names.length ? `<div class="lockrows">${names.map(n => `<label><input type="checkbox" value="${E(n)}"${cur.has(n) ? ' checked' : ''}> 🔒 ${E(n)}</label>`).join('')}</div>` : '<p class="muted">폴더가 없습니다. 편집 화면의 [교안 설정 → 폴더] 에서 폴더 이름을 먼저 정해 주세요.</p>'}
      <p class="acc-msg" id="lkMsg" hidden></p><div class="row end"><button class="btn ghost" id="mClose">닫기</button>${names.length ? '<button class="btn pri" id="mOk">저장</button>' : ''}</div>`);
    sh.querySelector('#mClose').onclick = close; const ok = sh.querySelector('#mOk'); if (!ok) return;
    ok.onclick = async () => { const m = sh.querySelector('#lkMsg'); ok.disabled = true; m.hidden = false; m.className = 'acc-msg'; m.textContent = '저장하는 중…';
      try { const next = [...sh.querySelectorAll('input:checked')].map(i => i.value); const diff = names.filter(n => cur.has(n) !== next.includes(n)); await A.setLocked(next);
        /* 잠금이 바뀐 폴더의 교안을 지금 상태에 맞게 다시 올린다(잠금 = 암호화, 풀기 = 원래대로) */
        const ids = (await TSStore.list()).filter(x => diff.includes(x.folder)).map(x => x.id); let bad = 0; for (let i = 0; i < ids.length; i++) { m.textContent = `교안을 ${next.length ? '암호화 · ' : ''}다시 저장하는 중… ${i + 1} / ${ids.length}`; try { if (await TSStore.recrypt(ids[i]) === 'nokey') bad++; } catch (e2) { bad++; } }
        close(); toast(bad ? `폴더 잠금은 저장했지만 교안 ${bad}개는 다시 저장하지 못했습니다 — 인터넷 · GitHub 연결을 확인하고 다시 해 주세요. 암호화 열쇠를 잃은 교안이면 복구 키로 비밀번호를 다시 정해야 열립니다` : `폴더 잠금을 저장했습니다${ids.length ? ` (교안 ${ids.length}개 다시 저장)` : ''} — 다른 기기에는 1~2분 뒤부터 적용됩니다`, !!bad, 9000); if (!cur.size && next.length) A.showKey(); draw(); } catch (e) { ok.disabled = false; m.className = 'acc-msg bad'; m.textContent = e.code === 'notoken' ? 'GitHub 연결이 필요합니다 — 오른쪽 위 [GitHub 연결]' : (e.message || String(e)); } };
  }
  /* ---------- 목록: 왼쪽 메뉴(전체 · 최근 · 작업본 · 폴더) + 검색 · 정렬 · 카드/표 ---------- */
  const I = { eye: '<svg class="hi" viewBox="0 0 24 24"><path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12Z"/><circle cx="12" cy="12" r="2.8"/></svg>', fold: '<svg class="hi" viewBox="0 0 24 24"><path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2Z"/></svg>', lock: '<svg class="hi lk" viewBox="0 0 24 24"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>', all: '<svg class="hi" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/></svg>', clock: '<svg class="hi" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>', pen: '<svg class="hi" viewBox="0 0 24 24"><path d="M12 20h9M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z"/></svg>', play: '<svg class="hi" viewBox="0 0 24 24" style="fill:currentColor;stroke:none"><path d="M8 5.5v13l11-6.5Z"/></svg>', more: '<svg class="hi" viewBox="0 0 24 24"><circle cx="5" cy="12" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/></svg>' };
  const lsj = (k, d) => { try { const v = JSON.parse(localStorage.getItem(k) || 'null'); return v == null ? d : v; } catch (e) { return d; } }; const lss = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { } };
  const st = Object.assign({ view: 'card', sort: 'new' }, lsj('taestep:home', {})); let nav = 'all', query = '';
  const NONE = '\u0000'; const pickGet = () => { try { return localStorage.getItem('taestep:folder') || ''; } catch (e) { return ''; } }; const pickSet = v => { try { localStorage.setItem('taestep:folder', v); } catch (e) { } };
  async function draw() {
    access();
    let all = await TSStore.list(); const box = $('decks'); const GF = A ? A.GUEST : ''; if (guest()) all = all.filter(x => x.where === 'repo' && A.guestCan(x.folder)); // 게스트는 「게스트 공유」 폴더만
    const names = [...new Set(all.map(x => x.folder || '').filter(Boolean))].sort((a, b) => a.localeCompare(b, 'ko')); if (GF && !guest()) { const i = names.indexOf(GF); if (i >= 0) names.splice(i, 1); names.unshift(GF); } let pick = pickGet(); if (pick && pick !== NONE && !names.includes(pick)) pick = '';
    const none = all.filter(x => !x.folder).length, drafts = all.filter(x => x.where !== 'repo'), off = lsj('taestep:offline', {}), rec = lsj('taestep:recent', []).map(id => all.find(x => x.id === id)).filter(Boolean);
    if (nav !== 'all') pick = '';
    /* 왼쪽 메뉴 — 전체 · 폴더는 .chip (고른 폴더는 이 기기에 기억) */
    const chip = (k, t, c, ic) => `<button class="chip hm-row${nav === 'all' && pick === k ? ' on' : ''}" data-f="${E(k)}">${ic}<span>${E(t)}</span>${A && k && k !== NONE && A.isLocked(k) ? I.lock : ''}<small>${c}</small></button>`;
    $('folders').innerHTML = `<h6>교안</h6>${chip('', '전체 교안', all.length, I.all)}<button class="hm-row${nav === 'recent' ? ' on' : ''}" data-nav="recent">${I.clock}<span>최근 연 교안</span><small>${rec.length}</small></button>${guest() ? '' : `<button class="hm-row${nav === 'draft' ? ' on' : ''}" data-nav="draft">${I.pen}<span>저장 안 한 작업본</span><small>${drafts.length}</small></button>`}${names.length ? `<h6>폴더</h6>${names.map(n => chip(n, n, all.filter(x => x.folder === n).length, n === GF ? I.eye : I.fold)).join('')}${none ? chip(NONE, '폴더 없음', none, I.fold) : ''}` : ''}`;
    $('btFolders').hidden = !names.length;
    let items = nav === 'recent' ? rec : nav === 'draft' ? drafts : !pick ? all : pick === NONE ? all.filter(x => !x.folder) : all.filter(x => x.folder === pick);
    const qq = query.trim().toLowerCase(); if (qq) items = items.filter(x => (x.title + ' ' + (x.folder || '') + ' ' + (x.audience || '')).toLowerCase().includes(qq));
    if (nav !== 'recent') items = items.slice().sort(st.sort === 'name' ? (a, b) => a.title.localeCompare(b.title, 'ko') : st.sort === 'big' ? (a, b) => b.slides - a.slides : (a, b) => (b.modified || '').localeCompare(a.modified || ''));
    $('viewTitle').textContent = nav === 'recent' ? '최근 연 교안' : nav === 'draft' ? '저장 안 한 작업본' : !pick ? '전체 교안' : pick === NONE ? '폴더 없음' : pick;
    $('count').textContent = all.length ? (items.length === all.length ? `${all.length}개` : `${items.length}개 / 전체 ${all.length}개`) : '';
    $('sort').value = st.sort; $('vCard').classList.toggle('on', st.view !== 'table'); $('vTable').classList.toggle('on', st.view === 'table'); box.className = st.view === 'table' ? 'deck-table' : 'deck-grid';
    const tagOf = x => (x.where !== 'repo' ? `<span class="tag">${x.where === 'device' ? '저장 안 됨 · 이 기기에만 있음' : '저장 안 한 변경 있음'}</span>` : '') + (!guest() && GF && x.folder === GF ? '<span class="tag gst">게스트 공개</span>' : '');
    const acts = x => `<a class="btn pri" href="play.html?deck=${encodeURIComponent(x.id)}">${I.play}발표</a>${guest() ? '' : `<a class="btn ${x.where !== 'repo' ? 'ok' : 'ghost'}" href="studio.html?deck=${encodeURIComponent(x.id)}">${x.where !== 'repo' ? '이어서 편집' : '편집'}</a>`}${guest() ? '' : `<span class="hm-more"><button class="btn ghost more" data-more title="더 보기" aria-label="더 보기">${I.more}</button><span class="hm-pop" hidden>${guest() ? '' : '<button data-act="export">내보내기 · Claude 에게 맡기기</button><button data-act="copy">복제</button>'}${GF && x.where !== 'device' ? (x.folder === GF ? '<button data-act="unguest">게스트 폴더에서 빼기</button>' : '<button data-act="guest">게스트 폴더로 옮기기 (게스트에게 공개)</button>') : ''}<button data-act="offline">${off[x.id] ? '오프라인용으로 다시 담기' : '이 기기에 담기 (인터넷 없이 발표)'}</button>${!guest() && x.where === 'device' ? '<button data-act="del" class="danger">지우기</button>' : ''}</span></span>`}`;
    const meta = x => [x.audience, x.minutes ? x.minutes + '분' : '', x.slides + '장', when(x.modified)].filter(Boolean).map(E).join(' · ');
    /* 최근 연 교안 한 줄 (전체를 볼 때만) */
    const rb = $('recent'); const showRec = nav === 'all' && !pick && !qq && rec.length > 0 && st.view !== 'table'; rb.hidden = !showRec;
    rb.innerHTML = showRec ? `<p class="hm-sub">최근 연 교안</p><div class="hm-recent">${rec.slice(0, 4).map(x => `<a class="hm-rc" href="play.html?deck=${encodeURIComponent(x.id)}" data-rid="${E(x.id)}"><span class="pic"></span><span><b>${E(x.title)}</b><small>${x.slides}장 · ${when(x.modified)}</small></span></a>`).join('')}</div><p class="hm-sub">전체</p>` : '';
    if (!items.length) { box.innerHTML = `<p class="muted hm-empty">${qq ? '찾는 교안이 없습니다.' : nav === 'draft' ? '저장 안 한 작업본이 없습니다.' : nav === 'recent' ? '아직 연 교안이 없습니다.' : guest() ? '아직 공유된 교안이 없습니다.' : pick === GF ? '게스트에게 공개한 교안이 없습니다. 교안 카드의 [⋯ → 게스트 폴더로 옮기기] 로 넣으세요.' : '아직 교안이 없습니다. [새 교안] 으로 시작하세요.'}</p>`; return; }
    box.innerHTML = (st.view === 'table' ? '<div class="hm-th"><span>교안</span><span>폴더</span><span>장 수</span><span>수정일</span><span>상태</span><span></span></div>' : '') + items.map(x => st.view === 'table'
      ? `<article class="deck" data-id="${E(x.id)}"><div class="t"><a class="pic" href="play.html?deck=${encodeURIComponent(x.id)}" title="발표"></a><h3>${E(x.title)}</h3></div><span class="m">${x.folder ? E(x.folder) : '—'}</span><span class="m">${x.slides}</span><span class="m">${when(x.modified)}</span><span>${tagOf(x) || `<span class="hm-tag">${off[x.id] ? '저장됨 · 오프라인' : '저장됨'}</span>`}</span><div class="row">${acts(x)}</div></article>`
      : `<article class="deck" data-id="${E(x.id)}"><a class="pic" href="play.html?deck=${encodeURIComponent(x.id)}" title="발표"></a>
      <div class="info"><h3>${E(x.title)}</h3><p>${x.folder ? `<span class="hm-tag">${I.fold}${E(x.folder)}</span>` : ''}<span>${meta(x)}</span>${off[x.id] ? '<span class="hm-tag">오프라인</span>' : ''}${tagOf(x)}</p><div class="row">${acts(x)}</div></div></article>`).join('');
    const token = draw.token = {}; const pics = [...rb.querySelectorAll('.hm-rc'), ...box.querySelectorAll('.deck')];
    for (const a of pics) { if (draw.token !== token) return; const d = await TSStore.load(a.dataset.id || a.dataset.rid); const host = a.querySelector('.pic'); if (d && d.slides && d.slides[0] && host && host.isConnected) TS.thumb(d, d.slides[0], 0, d.slides.length, host); }
  }
  $('folders').addEventListener('click', e => { const b = e.target.closest('[data-f],[data-nav]'); if (!b) return; if (b.dataset.nav) nav = b.dataset.nav; else { nav = 'all'; pickSet(b.dataset.f); } draw(); });
  let qT = 0; $('q').addEventListener('input', e => { query = e.target.value; clearTimeout(qT); qT = setTimeout(draw, 140); });
  addEventListener('keydown', e => { if (e.key === '/' && !/^(INPUT|TEXTAREA|SELECT)$/.test((document.activeElement || {}).tagName || '') && $('modal').hidden) { e.preventDefault(); $('q').focus(); } });
  $('sort').onchange = e => { st.sort = e.target.value; lss('taestep:home', st); draw(); }; $('vCard').onclick = () => { st.view = 'card'; lss('taestep:home', st); draw(); }; $('vTable').onclick = () => { st.view = 'table'; lss('taestep:home', st); draw(); };
  if (A) $('btFolders').onclick = () => folderLock();
  /* 이 기기에 담기: 교안과 그 안의 그림을 한 번씩 받아 둔다(서비스 워커가 보관) → 인터넷 없이 발표. 영상은 담지 않는다 */
  async function offline(id) {
    if (guest()) return toast('게스트(보기 전용)는 기기에 담을 수 없습니다', true);
    if (!('serviceWorker' in navigator) || !navigator.serviceWorker.controller) return toast('이 주소에서는 담아 둘 수 없습니다 — https 주소에서, 한 번 새로 고친 뒤에 해 주세요', true, 7000);
    const d = await TSStore.load(id); if (!d || d.locked) return toast('이 교안은 열 수 없어 담지 못했습니다', true); const urls = new Set(['decks/' + encodeURIComponent(id) + '.json', 'decks/index.json']); let video = 0;
    const add = u => { if (!u || /^(data:|blob:|https?:)/i.test(u)) return; if (TS.isVideo(u) || /bigvideo\//.test(u)) { video++; return; } urls.add(u); };
    if (d.bg) add(d.bg.src); d.slides.forEach(s => { if (s.bg) add(s.bg.src); if (s.image) add(s.image.src); (s.els || []).forEach(e => { if (e.type === 'image') add(e.src); if (e.type === 'embed') { add(e.poster); if (e.url) video++; } }); });
    (d.fonts || []).forEach(f => { if (f === 'Noto Serif KR') urls.add('ts/fonts-serif.css'); if (f === 'KaTeX') urls.add('ts/vendor/katex/katex.min.css'); });
    const list = [...urls]; let ok = 0, bad = 0, k = 0; const work = async () => { while (k < list.length) { const u = list[k++]; try { const r = await fetch(u, { cache: 'reload' }); if (r.ok) { await r.blob(); ok++; } else bad++; } catch (e) { bad++; } toast(`이 기기에 담는 중… ${ok + bad} / ${list.length}`, false, 60000); } };
    await Promise.all([work(), work(), work(), work()]); const off = lsj('taestep:offline', {}); if (!bad) { off[id] = new Date().toISOString(); lss('taestep:offline', off); }
    toast(bad ? `${bad}개를 받지 못했습니다 — 인터넷을 확인하고 다시 담아 주세요` : `담았습니다 (파일 ${ok}개) — 이 기기에서는 인터넷 없이도 발표할 수 있습니다${video ? ` · 영상 ${video}개는 인터넷이 있어야 나옵니다` : ''}`, !!bad, 9000); draw();
  }
  document.addEventListener('click', e => { const m = e.target.closest('[data-more]'); document.querySelectorAll('.hm-pop').forEach(p => { if (!m || p !== m.nextElementSibling) p.hidden = true; }); if (m) { const p = m.nextElementSibling; p.hidden = !p.hidden; } });
  $('decks').addEventListener('click', async e => {
    const b = e.target.closest('button[data-act]'); if (!b) return; const id = b.closest('.deck').dataset.id; if (guest()) return; if (b.dataset.act === 'offline') return offline(id);
    if (b.dataset.act === 'export') { const d = await TSStore.load(id); if (!d) return;
      const sh = modal(`<h3>내보내기 — ${E(d.title || id)}</h3><div class="xlist">${TSExport.ITEMS.map(([k, t, s]) => `<button data-x="${k}"><b>${t}</b><small>${s}</small></button>`).join('')}</div><div class="xlist" style="margin-top:8px"><button id="xImport"><b>Claude 수정본 가져오기</b><small>Claude 가 돌려준 파일로 이 교안의 내용을 바꿉니다. 편집 화면에서 확인한 뒤 저장합니다(지금 모습은 보관함에 30일).</small></button></div><p class="muted small">이 기기에 저장 안 한 작업본이 있으면 그 내용으로 내보냅니다.</p><div class="row end"><button class="btn ghost" id="mClose">닫기</button></div>`);
      sh.querySelector('#mClose').onclick = close;
      sh.querySelector('#xImport').onclick = () => { const inp = document.createElement('input'); inp.type = 'file'; inp.accept = '.json,application/json'; inp.onchange = async () => { const f = inp.files[0]; if (!f) return;
        try { const r = await TSExport.readFile(f); if (r.handoff && r.handoff.id && r.handoff.id !== id && !confirm(`이 파일은 다른 교안(「${r.handoff.id}」)을 맡겼던 수정본입니다.\n그래도 이 교안의 내용을 바꿀까요?`)) return;
          await TSStore.keepPut(d, 'Claude 수정본을 가져오기 전 모습'); const n = r.deck; n.id = id; if (d.folder && !n.folder) n.folder = d.folder; n._base = d._base !== undefined ? d._base : d.modified; n.modified = new Date().toISOString(); await TSStore.draftPut(n); location.href = 'studio.html?deck=' + encodeURIComponent(id); } catch (err) { toast(err.message || '가져오지 못했습니다', true, 7000); } }; inp.click(); };
      sh.querySelector('.xlist').onclick = async ev => { const x = ev.target.closest('[data-x]'); if (!x) return; close(); const k = x.dataset.x; try { toast(TSExport.ITEMS.find(i => i[0] === k)[1] + ' 만드는 중…', false, 120000); await TSExport.run(k, d, t => toast(t, false, 120000)); toast(TSExport.DONE[k], false, 6000); } catch (err) { toast('내보내지 못했습니다: ' + (err.message || err), true, 9000); } };
      return; }
    if (b.dataset.act === 'guest' || b.dataset.act === 'unguest') return guestMove(id, b.dataset.act === 'guest');
    if (b.dataset.act === 'copy') { const d = await TSStore.load(id); if (!d) return; const c = JSON.parse(JSON.stringify(d)); c.title = d.title + ' 사본'; c.id = await freeId(c.title); c.modified = new Date().toISOString(); delete c._synced; delete c._base; await TSStore.draftPut(c); location.href = 'studio.html?deck=' + encodeURIComponent(c.id); }
    else if (b.dataset.act === 'del') { if (!confirm('이 기기에만 있는 교안입니다. 지우면 되살릴 수 없습니다. 지울까요?')) return; await TSStore.draftDel(id); draw(); }
  });
  /* 게스트 폴더로 옮기기 · 빼기 — 저장소의 교안의 폴더를 바꿔 다시 올린다(원래 폴더는 guestFrom 에 적어 두었다가 뺄 때 되돌린다) */
  async function guestMove(id, into) {
    const GF = A.GUEST; const it = (await TSStore.list()).find(x => x.id === id); if (!it) return;
    if (it.where !== 'repo') return toast('저장 안 한 변경이 있는 교안입니다 — 편집 화면에서 먼저 저장한 뒤 옮겨 주세요', true, 7000);
    if (!TSStore.repo().token) return toast('GitHub 연결이 필요합니다 — 오른쪽 위 [GitHub 연결]', true, 6000);
    if (into) { const lockedNow = A.isLocked(it.folder);
      if (!confirm(`「${it.title}」을(를) 게스트 폴더로 옮길까요?\n\n· 비밀번호 없이 들어온 사람(게스트)도 이 교안을 보고 발표할 수 있게 됩니다.${it.folder ? `\n· 지금 폴더 「${it.folder}」에서는 빠집니다(뺄 때 되돌아갑니다).` : ''}${lockedNow ? '\n· 잠근 폴더의 교안이라, 옮기면 암호화가 풀린 내용으로 저장됩니다.' : ''}`)) return; }
    try { toast(into ? '게스트 폴더로 옮기는 중…' : '게스트 폴더에서 빼는 중…', false, 60000);
      const cur = await TSStore.remote(id); if (!cur || !cur.deck) throw new Error('저장소에서 교안을 읽지 못했습니다'); if (cur.deck.locked) throw new Error('암호화된 교안이라 열 수 없습니다 — 관리자로 다시 들어가 주세요');
      const d = cur.deck; if (into) { if (d.folder !== GF) d.guestFrom = d.folder || ''; d.folder = GF; } else { d.folder = d.guestFrom || ''; delete d.guestFrom; }
      d._base = d.modified; await TSStore.save(d, null, { force: true });
      toast(into ? '게스트 폴더로 옮겼습니다' : `게스트 폴더에서 뺐습니다${d.folder ? ` (폴더 「${d.folder}」로)` : ''}`, false, 4000); guestWait(id, d.folder || ''); draw();
    } catch (e) { toast('옮기지 못했습니다: ' + (e.message || e), true, 9000); }
  }
  /* 게스트 화면 반영 기다리기: 옮긴 내용은 배포가 끝나야 게스트에게 보인다(보통 2~5분, 연달아 옮기면 그만큼 뒤로 밀린다).
     배포된 목록 파일을 10초마다 읽어, 옮긴 대로 바뀌었으면 알려 준다 — 그동안 화면 아래에 기다리는 중임을 보여 준다 */
  const waitG = {}; let waitT = 0, waitAt = 0;
  function guestWait(id, want) {
    waitG[id] = want; waitAt = Date.now(); let o = $('gstWait'); if (!o) { o = document.createElement('div'); o.id = 'gstWait'; o.className = 'gst-wait'; document.body.appendChild(o); }
    const paint = done => { const n = Object.keys(waitG).length, sec = Math.floor((Date.now() - waitAt) / 1000); o.hidden = false; o.className = 'gst-wait' + (done ? ' ok' : ''); o.innerHTML = done ? '<b>게스트 화면에 반영됐습니다</b>' : `<i></i><span><b>게스트 화면에 반영하는 중…</b> 교안 ${n}개 · ${Math.floor(sec / 60)}분 ${sec % 60}초 지남<small>보통 2~5분 걸립니다. 그동안 다시 옮기거나 빼면 더 늦어집니다.</small></span>`; };
    const check = async () => { let ix = null; try { const r = await fetch('decks/index.json?t=' + Date.now(), { cache: 'no-store' }); if (r.ok) ix = await r.json(); } catch (e) { }
      if (ix) for (const k of Object.keys(waitG)) { const it = (ix.items || []).find(x => x.id === k); if (it && (it.folder || '') === waitG[k]) delete waitG[k]; }
      if (!Object.keys(waitG).length) { clearInterval(waitT); waitT = 0; paint(true); setTimeout(() => { o.hidden = true; }, 6000); return; }
      if (Date.now() - waitAt > 15 * 60000) { clearInterval(waitT); waitT = 0; o.className = 'gst-wait bad'; o.innerHTML = '<span><b>15분이 지나도 반영되지 않았습니다</b><small>인터넷 연결을 확인하고 새로 고침해 주세요.</small></span>'; return; } paint(false); };
    paint(false); if (!waitT) { waitT = setInterval(check, 10000); setInterval(() => { if (waitT) paint(false); }, 1000); }
  }
  async function freeId(title) { const have = new Set((await TSStore.list()).map(x => x.id)); let id = TSStore.fileId(title), n = 2; while (have.has(id)) id = TSStore.fileId(title) + ' ' + n++; return id; }

  /* 새 교안: 강의 한 편의 기본 뼈대(표지 → 순서 → 장 구분 → 내용 → 정리)를 깔아 준다 */
  function skeleton(title, o) {
    const s = (layout, f) => Object.assign(TS.blank(layout), f);
    return {
      app: 'taestep', v: 1, title, theme: o.theme, transition: 'fade', org: o.org, audience: o.audience, minutes: o.minutes, created: new Date().toISOString(), modified: new Date().toISOString(),
      slides: [
        s('cover', { kicker: 'TRAINING BRIEFING', title, subtitle: '이 교육이 끝나면 무엇이 달라지는지 한 줄로', meta: [o.audience && '대상: ' + o.audience, o.minutes && '시간: ' + o.minutes + '분', o.presenter && '교수요원: ' + o.presenter].filter(Boolean).join('\n') }),
        s('statement', { kicker: 'OPENING', title: '교육생이 스스로 답을 떠올리게 하는 *첫 질문*', subtitle: '30초 동안 생각할 시간을 줍니다' }),
        s('agenda', { kicker: 'TODAY', title: '오늘의 순서', items: [{ k: '01', t: '첫째 주제', d: '' }, { k: '02', t: '둘째 주제', d: '' }, { k: '03', t: '셋째 주제', d: '' }] }),
        s('section', { k: '01', title: '첫째 주제', subtitle: '이 장에서 답할 질문' }),
        s('bullets', { kicker: 'CH.01', title: '핵심 내용 세 가지' }),
        s('stat', { kicker: 'CH.01', title: '숫자로 보는 현황', source: '출처 · (확인 필요)' }),
        s('section', { k: '02', title: '둘째 주제', subtitle: '이 장에서 답할 질문' }),
        s('steps', { kicker: 'CH.02', title: '절차는 이 순서로 진행합니다' }),
        s('compare', { kicker: 'CH.02', title: '무엇이 다른가', items: [{ k: 'BEFORE', t: '기존', d: '첫째\n둘째' }, { k: 'AFTER', t: '개선', d: '첫째\n둘째' }] }),
        s('closing', { kicker: 'KEY TAKEAWAYS', title: '내일 현장에서 *할 일*', subtitle: '오늘 내용을 행동으로 정리', items: [{ t: '첫째 행동' }, { t: '둘째 행동' }, { t: '셋째 행동' }], meta: '감사합니다 · 질의응답' }),
      ],
    };
  }
  $('btNew').onclick = () => {
    const sh = modal(`<h3>새 교안</h3><label class="f"><span>제목</span><input id="nTitle" placeholder="예: 소방 드론 활용 전략" autofocus></label>
      <div class="grid2"><label class="f"><span>대상</span><input id="nAud" placeholder="예: 현장지휘관(소방령)"></label><label class="f"><span>강의 시간(분)</span><input id="nMin" type="number" min="0" placeholder="60"></label>
      <label class="f"><span>교수요원</span><input id="nWho" value="김태의"></label><label class="f"><span>기관 이름</span><input id="nOrg" value="인천소방학교 지휘역량강화센터"></label></div>
      <label class="f"><span>테마</span><select id="nTheme">${Object.entries(TS.THEMES).map(([k, v]) => `<option value="${k}">${v}</option>`).join('')}</select></label>
      <p class="muted small">강의 한 편의 기본 뼈대 10장이 깔립니다. 내용 구성부터 그림·출처 확인까지 맡기려면 Claude 에게 “TAESTEP 으로 ○○ 교안 만들어 줘”라고 요청하세요.</p>
      <div class="row end"><button class="btn ghost" id="mClose">취소</button><button class="btn pri" id="mOk">만들기</button></div>`);
    sh.querySelector('#mClose').onclick = close;
    sh.querySelector('#mOk').onclick = async () => {
      const title = sh.querySelector('#nTitle').value.trim(); if (!title) { sh.querySelector('#nTitle').focus(); return; }
      const d = skeleton(title, { theme: sh.querySelector('#nTheme').value, audience: sh.querySelector('#nAud').value.trim(), minutes: +sh.querySelector('#nMin').value || 0, presenter: sh.querySelector('#nWho').value.trim(), org: sh.querySelector('#nOrg').value.trim() });
      d.id = await freeId(title); await TSStore.draftPut(d); location.href = 'studio.html?deck=' + encodeURIComponent(d.id);
    };
  };
  $('btGh').onclick = () => {
    const c = TSStore.repo();
    const sh = modal(`<h3>GitHub 연결</h3><p class="muted">편집한 교안은 GitHub 저장소 <b>${E(c.owner)}/${E(c.repo)}</b> 에 저장됩니다. ${c.token ? '이 기기는 <b>연결되어 있습니다</b>.' : '이 기기는 아직 연결되지 않았습니다.'}</p>
      <label class="f"><span>토큰 ${c.token ? '<small>바꿀 때만 입력</small>' : ''}</span><input id="tk" type="password" placeholder="github_pat_…" autocomplete="off"></label>
      <p class="muted small">만드는 곳: github.com/settings/personal-access-tokens/new → 저장소 ${E(c.repo)} 선택 → Contents: Read and write. 토큰은 이 기기에만 보관됩니다.</p>
      <div class="row end">${c.token ? '<button class="btn ghost danger" id="mOut">연결 해제</button>' : ''}<button class="btn ghost" id="mClose">닫기</button><button class="btn pri" id="mOk">연결</button></div>`);
    sh.querySelector('#mClose').onclick = close;
    sh.querySelector('#mOk').onclick = () => { const v = sh.querySelector('#tk').value.trim(); if (v) TSStore.setToken(v); close(); mark(); };
    const o = sh.querySelector('#mOut'); if (o) o.onclick = () => { TSStore.setToken(''); close(); mark(); };
  };
  const mark = () => { const on = !!TSStore.repo().token; $('btGh').innerHTML = on ? '<span>저장소 </span>연결됨' : 'GitHub<span> 연결</span>'; $('btGh').classList.toggle('ok', on); };
  mark(); draw();

  /* 앱으로 설치 */
  if ('serviceWorker' in navigator && location.protocol === 'https:') navigator.serviceWorker.register('sw.js').catch(() => { });
  /* 앱으로 설치: 브라우저가 설치 창을 주면 그것을, 아니면 기기별 방법을 안내한다. 이미 앱으로 열었으면 단추를 감춘다 */
  let prompt = null; const standalone = (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true;
  $('btInstall').hidden = standalone; $('lnInstall').hidden = standalone;
  addEventListener('beforeinstallprompt', e => { e.preventDefault(); prompt = e; });
  addEventListener('appinstalled', () => { prompt = null; $('btInstall').hidden = true; toast('앱으로 설치했습니다 — 홈 화면 · 시작 메뉴의 TAESTEP 아이콘으로 엽니다', false, 7000); });
  const install = async ev => { if (ev) ev.preventDefault(); if (prompt) { prompt.prompt(); await prompt.userChoice.catch(() => { }); prompt = null; return; }
    const ua = navigator.userAgent, ios = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1), android = /Android/.test(ua); const li = a => `<ol class="hm-steps">${a.map(x => `<li>${x}</li>`).join('')}</ol>`;
    const sh = modal(`<h3>앱으로 설치하기</h3><p class="muted small">설치하면 홈 화면 · 바탕 화면의 아이콘으로 바로 열리고, 주소창 없이 앱처럼 보입니다. 따로 내려받는 파일은 없습니다.</p>
      ${ios ? `<h4>아이폰 · 아이패드</h4>${li(['<b>사파리(Safari)</b>로 이 주소를 엽니다 (카카오톡 · 네이버 앱 안의 화면에서는 설치되지 않습니다)', '아래쪽(또는 위쪽)의 <b>공유</b> 단추 ⬆︎ 를 누릅니다', '<b>홈 화면에 추가</b> → <b>추가</b>'])}` : android ? `<h4>안드로이드</h4>${li(['<b>크롬</b> 또는 <b>삼성 인터넷</b>으로 이 주소를 엽니다', '오른쪽 위 <b>⋮</b>(삼성 인터넷은 아래 <b>≡</b>) 를 누릅니다', '<b>앱 설치</b> 또는 <b>홈 화면에 추가</b>'])}` : `<h4>컴퓨터 (크롬 · 엣지)</h4>${li(['주소창 오른쪽 끝의 <b>설치</b> 아이콘(모니터에 ↓ 모양)을 누릅니다', '보이지 않으면 오른쪽 위 <b>⋮</b> → <b>캐스트, 저장, 공유</b> → <b>페이지를 앱으로 설치</b> (엣지: <b>앱</b> → <b>이 사이트를 앱으로 설치</b>)', '설치 뒤에는 시작 메뉴 · 작업 표시줄에 고정해 두면 편합니다'])}<h4>휴대폰</h4><p class="muted small">아이폰은 사파리의 공유 → 홈 화면에 추가, 안드로이드는 크롬의 ⋮ → 앱 설치 입니다. 휴대폰에서 이 화면을 열면 그 기기에 맞는 방법이 나옵니다.</p>`}
      <h4>알아 둘 것</h4><ul class="hm-notes"><li>설치한 앱은 기기마다 따로입니다. <b>관리자 비밀번호와 GitHub 연결은 그 기기에서 한 번씩 다시</b> 넣어야 합니다(아이폰은 사파리와 설치한 앱도 서로 따로입니다).</li><li>인터넷이 없는 곳에서 발표하려면, 미리 교안의 <b>⋯ → 이 기기에 담기</b> 를 눌러 두세요. 영상은 인터넷이 있어야 나옵니다.</li><li>앱은 열 때마다 최신으로 바뀝니다. 따로 업데이트하지 않아도 됩니다.</li></ul>
      <div class="row end"><button class="btn pri" id="mClose">확인</button></div>`); sh.querySelector('#mClose').onclick = close; };
  $('btInstall').onclick = install; $('lnInstall').onclick = install;
  /* 인터넷이 끊겼을 때의 안내 */
  const net = () => { const o = $('offNote'); o.hidden = navigator.onLine !== false; o.textContent = '인터넷에 연결되어 있지 않습니다 — 이 기기에 담아 둔 교안만 발표할 수 있고, 저장은 연결된 뒤에 됩니다.'; }; addEventListener('online', net); addEventListener('offline', net); net();
})();
