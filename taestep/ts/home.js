/* TAESTEP 첫 화면 — 내 교안 목록 · 새 교안 */
'use strict';
(async () => {
  const $ = id => document.getElementById(id); const E = TS.E;
  let opener = null; // 팝업을 연 단추 — 닫으면 그 자리로 초점이 돌아간다
  const modal = html => { const m = $('modal'); if (m.hidden) opener = document.activeElement; m.innerHTML = `<div class="sheet" role="dialog" aria-modal="true" tabindex="-1"><button type="button" class="m-x" aria-label="닫기" title="닫기 (Esc)"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>${html}</div>`; m.hidden = false; m.onclick = e => { if (e.target === m || e.target.closest('.m-x')) close(); }; const sh = m.firstChild; setTimeout(() => { if (sh.isConnected && !sh.contains(document.activeElement)) (sh.querySelector('[autofocus]') || sh).focus({ preventScroll: true }); }, 0); return sh; };
  const close = () => { $('modal').hidden = true; $('modal').innerHTML = ''; const o = opener; opener = null; if (o && o !== document.body && o.isConnected) o.focus({ preventScroll: true }); };
  /* Esc: 열린 창 → 카드의 [⋯] 메뉴 차례로 닫는다(닫기 단추의 풀이 「닫기 (Esc)」 그대로). 비밀번호 창은 access.js 가 따로 받는다 */
  document.addEventListener('keydown', e => { if (e.key !== 'Escape' || e.isComposing || e.defaultPrevented) return; if (!$('modal').hidden) { e.preventDefault(); return close(); }
    const p = document.querySelector('.hm-pop:not([hidden])'); if (p) { e.preventDefault(); p.hidden = true; const b = p.previousElementSibling; if (b) b.focus({ preventScroll: true }); } });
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
    const sh = modal(`<h3>폴더 잠금</h3><p class="muted small">잠근 폴더의 교안은 게스트의 목록에 나오지 않고, <b>내용(글 · 노트 · 구성)을 암호화해서 저장</b>합니다. 파일을 받아도 비밀번호 없이는 읽을 수 없습니다.</p><details class="pf"><summary>숨겨지지 않는 것<small>제목 · 그림 · 영상 · 예전 저장본</small></summary><div class="pf-in"><p class="muted small">교안 제목(파일 이름) · 장 수, 교안에 넣은 그림 · 영상 파일, <b>잠그기 전에 이미 올라갔던 내용(저장 이력)</b>, DPV 쪽에 남아 있는 같은 교안. 처음부터 숨겨야 하는 교안은 잠근 폴더에서 새로 만드세요.</p></div></details>
      ${names.length ? `<div class="lockrows">${names.map(n => `<label><input type="checkbox" value="${E(n)}"${cur.has(n) ? ' checked' : ''}> ${E(n)}</label>`).join('')}</div>` : '<p class="muted">폴더가 없습니다. 편집 화면의 [교안 설정 → 폴더] 에서 폴더 이름을 먼저 정해 주세요.</p>'}
      <p class="acc-msg" id="lkMsg" hidden></p><div class="row end"><button class="btn ghost" id="mClose">닫기</button>${names.length ? '<button class="btn pri" id="mOk">저장</button>' : ''}</div>`);
    sh.querySelector('#mClose').onclick = close; const ok = sh.querySelector('#mOk'); if (!ok) return;
    ok.onclick = async () => { const m = sh.querySelector('#lkMsg'); ok.disabled = true; m.hidden = false; m.className = 'acc-msg'; m.textContent = '저장하는 중…';
      try { const next = [...sh.querySelectorAll('input:checked')].map(i => i.value); const diff = names.filter(n => cur.has(n) !== next.includes(n)); await A.setLocked(next);
        /* 잠금이 바뀐 폴더의 교안을 지금 상태에 맞게 다시 올린다(잠금 = 암호화, 풀기 = 원래대로) */
        const ids = (await TSStore.list()).filter(x => diff.includes(x.folder)).map(x => x.id); let bad = 0; for (let i = 0; i < ids.length; i++) { m.textContent = `교안을 ${next.length ? '암호화 · ' : ''}다시 저장하는 중… ${i + 1} / ${ids.length}`; try { if (await TSStore.recrypt(ids[i]) === 'nokey') bad++; } catch (e2) { bad++; } }
        close(); toast(bad ? `폴더 잠금은 저장했지만 교안 ${bad}개는 다시 저장하지 못했습니다 — 인터넷 · GitHub 연결을 확인하고 다시 해 주세요. 암호화 열쇠를 잃은 교안이면 복구 키로 비밀번호를 다시 정해야 열립니다` : `폴더 잠금을 저장했습니다${ids.length ? ` (교안 ${ids.length}개 다시 저장)` : ''} — 다른 기기에는 1~2분 뒤부터 적용됩니다`, !!bad, 9000); if (!cur.size && next.length) A.showKey(); draw(); } catch (e) { ok.disabled = false; m.className = 'acc-msg bad'; m.textContent = e.code === 'notoken' ? 'GitHub 연결이 필요합니다 — 오른쪽 위 [GitHub 연결]' : (e.message || String(e)); } };
  }
  /* ---------- 목록: 왼쪽 메뉴(전체 · 최근 · 작업본 · 폴더) + 검색 · 정렬 · 카드/표 ---------- */
  const I = { chev: '<svg class="hi cv" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>', updn: '<svg class="hi" viewBox="0 0 24 24"><path d="M8 20V5M4 9l4-4 4 4M16 4v15M12 15l4 4 4-4"/></svg>', plus: '<svg class="hi" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></svg>', eye: '<svg class="hi" viewBox="0 0 24 24"><path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12Z"/><circle cx="12" cy="12" r="2.8"/></svg>', fold: '<svg class="hi" viewBox="0 0 24 24"><path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2Z"/></svg>', lock: '<svg class="hi lk" viewBox="0 0 24 24"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>', all: '<svg class="hi" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/></svg>', clock: '<svg class="hi" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>', pen: '<svg class="hi" viewBox="0 0 24 24"><path d="M12 20h9M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z"/></svg>', play: '<svg class="hi" viewBox="0 0 24 24" style="fill:currentColor;stroke:none"><path d="M8 5.5v13l11-6.5Z"/></svg>', more: '<svg class="hi" viewBox="0 0 24 24"><circle cx="5" cy="12" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/></svg>' };
  const lsj = (k, d) => { try { const v = JSON.parse(localStorage.getItem(k) || 'null'); return v == null ? d : v; } catch (e) { return d; } }; const lss = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { } };
  const st = Object.assign({ view: 'card', sort: 'new' }, lsj('taestep:home', {})); let nav = 'all', query = '';
  const NONE = '\u0000'; const pickGet = () => { try { return localStorage.getItem('taestep:folder') || ''; } catch (e) { return ''; } }; const pickSet = v => { try { localStorage.setItem('taestep:folder', v); } catch (e) { } };
  /* 발표 · 편집을 보고 돌아오면 보던 자리에서 이어 본다 */
  const scr = () => { const m = document.querySelector('.hm-main'); return m && m.scrollHeight > m.clientHeight + 2 && getComputedStyle(m).overflowY !== 'visible' ? m : document.scrollingElement; };
  /* 보던 첫 카드와 그 자리 — 스크롤이 멈출 때 재 둔다(떠나는 순간에 재면 화면 밖 카드 높이가 바뀌어 몇 px 어긋난다) */
  let spot = null, spotT = 0; const spotGet = () => { const d = [...$('decks').children].find(x => x.dataset.id && x.getBoundingClientRect().bottom > 40); return d ? [d.dataset.id, d.getBoundingClientRect().top] : null; }, spotNow = () => spot && [...$('decks').children].some(x => x.dataset.id === spot[0]) ? spot : spotGet();
  addEventListener('scroll', () => { spot = null; clearTimeout(spotT); spotT = setTimeout(() => { spot = spotGet(); }, 160); }, { capture: true, passive: true });
  addEventListener('pagehide', () => { if (location.hash === '#slides') try { sessionStorage.setItem('taestep:at', JSON.stringify([scr().scrollTop, nav, query, Date.now(), [...document.querySelectorAll('#decks .deck')].filter(d => d.getBoundingClientRect().top < innerHeight).length, ...(spotNow() || [])])); } catch (e) { } });
  let at = null; try { at = JSON.parse(sessionStorage.getItem('taestep:at') || 'null'); sessionStorage.removeItem('taestep:at'); } catch (e) { } if (at && (Date.now() - at[3] > 4 * 3600e3 || location.hash !== '#slides')) at = null; if (at) { nav = at[1]; query = at[2] || ''; if (query) $('q').value = query; }
  /* 새로고침해도 화면이 비지 않게: 떠날 때 지금 보이는 모습(윗줄 · 왼쪽 메뉴 · 보이는 카드)을 이 탭(sessionStorage)에만 담아 둔다. index.html 이 먼저 띄우고, 새 목록이 다 되면 snapOff 가 치운다.
     잠긴 교안에서 풀어 그린 장은 담지 않는다(제목만). 관리자 ↔ 게스트를 바꾸며 새로고침할 때는 담지 않는다 */
  let drawn = null; /* { guest, TH } — 마지막으로 그린 목록 */
  const snapPut = () => { try { sessionStorage.removeItem('taestep:snap'); if (window.TSSnap || !drawn || location.hash !== '#slides' || drawn.guest !== guest() || !$('modal').hidden || document.body.classList.contains('hm-mng')) return;
    const src = [document.querySelector('.hm-top'), document.querySelector('.hm-wrap')], box = $('decks'), kids = [...box.children], vis = kids.filter(d => { const r = d.getBoundingClientRect(); return r.bottom > 0 && r.top < innerHeight; }); if (!vis.length || !box.querySelector('.deck:not(.sk)')) return;
    const tmp = document.createElement('div'); document.head.querySelectorAll('style').forEach(s => tmp.append(s.cloneNode(true))); src.forEach(e => tmp.append(e.cloneNode(true)));
    const b2 = tmp.querySelector('#decks'), k2 = [...b2.children], seen = new Set(vis); b2.style.paddingTop = Math.max(0, vis[0].getBoundingClientRect().top - box.getBoundingClientRect().top - box.clientTop) + 'px';
    kids.forEach((d, i) => { const c = k2[i]; if (!seen.has(d)) return c.remove(); c.style.contentVisibility = 'visible'; const h = c.querySelector('.pic'); if (!h || h.querySelector(':scope > .thm')) return; h.querySelectorAll('.ts-slide, video, canvas, iframe').forEach(x => x.remove()); h.classList.remove('made', 'making', 'ts-thumb');
      const t = drawn.TH[d.dataset.id]; if (t) { h.querySelectorAll('.q').forEach(q => { q.textContent = ''; }); const im = new Image(); im.className = 'thm' + (t.n.length > 1 ? '' : ' solo'); im.alt = ''; im.src = TSStore.thumbUrl(d.dataset.id, t.h || t.m); if (t.s) { h.classList.add('pre'); h.style.backgroundImage = `url(data:image/webp;base64,${t.s})`; } h.prepend(im); } else { h.querySelectorAll('.q').forEach(q => { q.textContent = ''; }); h.classList.add('wait'); h.dataset.t = d.querySelector('h3').textContent; } });
    tmp.querySelectorAll('script, .hm-pop, [hidden]').forEach(e => e.remove()); /* 그림은 보이는 크기로 줄여 글자로 함께 담는다 — 다시 열릴 때 받거나 기다리지 않고 첫 화면에 바로 나온다 */
    const pack = (im, img, type) => { const r = im.getBoundingClientRect(), k = Math.min(devicePixelRatio || 1, im.naturalWidth / Math.max(1, r.width)); if (!im.complete || !im.naturalWidth || r.width < 2 || r.right < 0 || r.left > innerWidth) return; try { const cv = document.createElement('canvas'); cv.width = Math.round(r.width * k); cv.height = Math.round(cv.width * im.naturalHeight / im.naturalWidth); cv.getContext('2d').drawImage(im, 0, 0, cv.width, cv.height); img.src = cv.toDataURL(type, .85); } catch (e) { } img.removeAttribute('loading'); img.removeAttribute('fetchpriority'); img.decoding = 'sync'; };
    vis.forEach(d => { const im = d.querySelector('.pic > .thm'), c = im && [...b2.children].find(x => x.dataset.id === d.dataset.id); if (c) pack(im, c.querySelector('.thm'), 'image/jpeg'); }); { const i1 = document.querySelectorAll('.hm-top img'), i2 = tmp.querySelectorAll('.hm-top img'); if (i1.length === i2.length) i1.forEach((im, i) => { if (!/\.svg/.test(im.src)) pack(im, i2[i], 'image/png'); }); }
    const q = tmp.querySelector('#q'); if (q) q.setAttribute('value', $('q').value); const so = tmp.querySelector('#sort option[value="' + st.sort + '"]'); if (so) so.setAttribute('selected', '');
    /* 밀어 둔 자리: 화면 전체(-1) · 본문 · 메뉴 줄. 남긴 요소의 차례로 적는다 */
    const all = [...tmp.querySelectorAll('*')], sc = [], y = scr(); if (y === document.scrollingElement) sc.push([-1, y.scrollTop, 0]); ['.hm-main', '#folders', '#subBar', '.tsm'].forEach(k => { const e = document.querySelector(k), c = tmp.querySelector(k); if (e && c && (e.scrollTop || e.scrollLeft)) sc.push([all.indexOf(c), e.scrollTop, e.scrollLeft]); });
    sessionStorage.setItem('taestep:snap', JSON.stringify({ at: Date.now(), w: innerWidth, h: innerHeight, bg: getComputedStyle(document.body).backgroundColor, cls: [...document.documentElement.classList].filter(c => c !== 'at-gate'), sc, y: y.scrollTop, id: (sp => sp && sp[0])(spotNow()), top: (sp => sp ? sp[1] : null)(spotNow()), html: tmp.innerHTML })); } catch (e) { try { sessionStorage.removeItem('taestep:snap'); } catch (x) { } } };
  addEventListener('pagehide', snapPut);
  const snapOff = async () => { const s = window.TSSnap; if (!s) return; const until = performance.now() + 2500, wait = p => Promise.race([p, new Promise(r => setTimeout(r, Math.max(0, until - performance.now())))]);
    while (!document.querySelector('.hm-top .tsm') && performance.now() < until) await new Promise(r => setTimeout(r, 30));
    const seen = i => { const r = i.getBoundingClientRect(); return r.width && r.bottom > 0 && r.top < innerHeight; };
    await wait(Promise.all([document.fonts.ready, ...[...document.querySelectorAll('.hm-top img, #decks .thm')].filter(i => !s.el.contains(i) && seen(i)).map(i => i.decode().catch(() => { }))]));
    /* 바꿔 끼운 뒤 잠깐, 손대기 전까지는 보던 카드의 자리를 지킨다(브라우저가 스스로 하는 자리 되돌리기 · 화면 밖 카드 높이의 어림값 때문에 밀리던 것) */ if (keepAt) { const t0 = performance.now(), hold = () => { if (performance.now() - t0 > 1200 || touched > t0) return; keepAt(); requestAnimationFrame(hold); }; hold(); } const f = $('folders'), g = s.el.querySelector('#folders'); if (f && g) { f.scrollLeft = g.scrollLeft; f.scrollTop = g.scrollTop; }
    requestAnimationFrame(() => requestAnimationFrame(() => s.off())); };
  const backTo = () => { if (!at) return; const [y, , , , , id, top] = at; at = null; scr().scrollTop = y; if (y) keepAt = () => { const d = id && [...$('decks').children].find(x => x.dataset.id === id); if (d) for (let i = 0; i < 3; i++) { const g = d.getBoundingClientRect().top - top; if (Math.abs(g) < 1) break; scr().scrollTop += g; } }; if (keepAt) keepAt(); }; /* 화면 밖 카드의 높이는 어림값이라, 보던 첫 카드의 자리에 맞춘다 */ let keepAt = null;
  let touched = -1e4; ['pointerdown', 'wheel', 'touchstart', 'keydown'].forEach(k => addEventListener(k, () => { touched = performance.now(); }, { capture: true, passive: true })); if (at && at[0]) try { history.scrollRestoration = 'manual'; addEventListener('pagehide', () => { history.scrollRestoration = 'auto'; }); } catch (e) { }
  let moved = -1e4; ['scroll', 'pointerdown', 'wheel', 'touchmove', 'keydown'].forEach(k => addEventListener(k, () => { moved = performance.now(); }, { capture: true, passive: true }));
  /* 폴더 순서(2026-12-27 사용자 요청): 사용자가 정한 차례. 목록 파일의 folders { names, at } 에 저장해 다른 기기 · 다음에도 그대로.
     배포까지 몇 분 걸리므로 이 기기의 taestep:forder 가 더 새것이면 그것을 쓴다(d = 아직 못 올림) */
  /* 왼쪽 메뉴 묶음(2026-12-28 사용자 요청 "정리가 안 된 느낌"): 폴더를 쓰임새 세 묶음으로 보여 준다. 교안의 folder 값은 바꾸지 않는다 */
  const GRP = ['강의 교안', '참고 자료', '업무 · 보관'], gOf = n => /레퍼런스|참고|자료|^AI$/i.test(n) ? 1 : /^작업$|업무|프로필|보관/.test(n) || n === NONE ? 2 : 0;
  /* 큰 폴더 안의 작은 묶음: 제목이 「묶음 — 이름」 꼴이면 앞부분으로 나눈다(새 교안도 저절로 들어간다) */
  const SUBS = ['AI 요청문', '소방 그림', '화면 만들기', '디자인', '색 · 글꼴', '그래프', '움직임', '가르치는 법'], ETC = '기타', subOf = x => { const i = x.title.indexOf(' — '); return i > 0 && i <= 10 ? x.title.slice(0, i).trim() : ETC; };
  /* 찾기(2026-12-28 사용자 요청): 띄어 친 낱말이 모두 들어 있으면 찾는다. 차례 · 띄어쓰기 · 기호는 보지 않고, 닿소리만 쳐도 그 첫소리로 찾는다(ㄷㄹ → 드론) */
  const CHO = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ', DBL = { 'ㄳ': 'ㄱㅅ', 'ㄵ': 'ㄴㅈ', 'ㄶ': 'ㄴㅎ', 'ㄺ': 'ㄹㄱ', 'ㄻ': 'ㄹㅁ', 'ㄼ': 'ㄹㅂ', 'ㄽ': 'ㄹㅅ', 'ㄾ': 'ㄹㅌ', 'ㄿ': 'ㄹㅍ', 'ㅀ': 'ㄹㅎ', 'ㅄ': 'ㅂㅅ' }; // 입력기가 ㄱ + ㅅ 을 ㄳ 한 글자로 묶어 주므로 다시 푼다
  const flat = t => String(t || '').normalize('NFC').toLowerCase().replace(/[^\p{L}\p{N}]/gu, '');
  const heads = t => { const w = String(t || '').normalize('NFC').split(/[^\p{L}\p{N}]+/u).filter(Boolean); return w.map((_, i) => flat(w.slice(i).join(''))).join('\n'); }; // 낱말 첫머리마다 끝까지 이은 줄
  const finder = (q, all) => { const W = q.split(/\s+/).map(flat).filter(Boolean); if (!W.length) return null; const F = x => [x.title, x.folder === '레퍼런스' ? x.id : '', x.folder, x.audience];
    const make = loose => { const R = W.map(w => { const j = [...w].map(c => DBL[c] || c).join(''), head = !loose && /^[ㄱ-ㅎ]+$/.test(j); return [head, new RegExp((head ? '^' : '') + j.replace(/[ㄱ-ㅎ]/g, c => { const i = CHO.indexOf(c), n = 0xAC00 + i * 588; return i < 0 ? c : `[${c}${String.fromCharCode(n)}-${String.fromCharCode(n + 587)}]`; }), 'm')]; }); return x => { const t = F(x).map(flat).join('\n'), h = R.some(r => r[0]) ? F(x).map(heads).join('\n') : ''; return R.every(([k, re]) => re.test(k ? h : t)); }; };
    const strict = make(false); return all.some(strict) ? strict : make(true); }; // 첫소리는 낱말 첫머리부터 맞춰 보고, 하나도 없을 때만 낱말 가운데까지 본다
  function subsOf(items) { if (items.length < 10) return null; const m = new Map(); items.forEach(x => m.set(subOf(x), (m.get(subOf(x)) || 0) + 1)); let lone = 0; for (const [k, v] of [...m]) if (k !== ETC && v < 2 && !SUBS.includes(k)) { m.delete(k); lone += v; } if (lone) m.set(ETC, (m.get(ETC) || 0) + lone); const at = k => k === ETC ? 999 : SUBS.includes(k) ? SUBS.indexOf(k) : 100; const l = [...m].sort((a, b) => at(a[0]) - at(b[0]) || a[0].localeCompare(b[0], 'ko')); return l.length >= 3 && (m.get(ETC) || 0) < items.length / 2 ? l : null; }
  const subGet = () => { try { return localStorage.getItem('taestep:sub') || ''; } catch (e) { return ''; } }, subSet = v => { try { localStorage.setItem('taestep:sub', v); } catch (e) { } };
  const gOpen = (m, g) => +g ? !!m[g] : m[0] !== 0; /* 강의 교안(0)은 처음에 펼침, 나머지는 접힘 */ let grpPick = ''; const FO = 'taestep:forder'; let foT = 0, foBusy = false;
  const fo = () => { const l = lsj(FO, null), r = TSStore.folderOrder(); return l && Array.isArray(l.names) && !guest() && (!r || l.at > (r.at || 0)) ? l : r; };
  function fsort(names) { const byG = l => guest() ? l : l.sort((a, b) => gOf(a) - gOf(b)); const o = fo(); if (!o) return byG(names); const at = new Map(o.names.map((n, i) => [n, i])), k = new Map(names.map((n, i) => [n, at.has(n) ? at.get(n) : 1e4 + i])); if (!guest()) { const l = lsj(FO, null); if (l && l.d && l.at === o.at && !foT) foPush(1500); } return byG(names.sort((a, b) => k.get(a) - k.get(b))); }
  function foSave(names) { lss(FO, { names, at: Date.now(), d: 1 }); draw(); foPush(2500); }
  function foPush(ms) { if (guest() || !TSStore.repo().token) return; clearTimeout(foT); foT = setTimeout(async () => { if (foBusy) return foPush(1500); const l = lsj(FO, null); if (!l || !l.d) return; foBusy = true; try { await TSStore.indexPatch(x => x, 'TAESTEP 폴더 순서', { names: l.names, at: l.at }); const n = lsj(FO, null); if (n && n.at === l.at) { delete n.d; lss(FO, n); toast('폴더 순서를 저장했습니다'); } } catch (e) { toast('폴더 순서를 올리지 못했습니다 — 이 기기에는 남아 있고, 다음에 열 때 다시 올립니다', true, 7000); } foBusy = false; }, ms); }
  const foNames = () => [...document.querySelectorAll('#folders [data-f][data-drop]')].map(x => x.dataset.f).filter(n => n && n !== NONE);
  function folderSort() {
    let L = foNames(); const sh = modal(`<h3>폴더 순서 바꾸기</h3><p class="muted small">묶음 안에서 위에 있을수록 먼저 나옵니다. 컴퓨터에서는 왼쪽 폴더를 바로 끌어 옮겨도 됩니다.${TSStore.repo().token ? '' : ' 지금은 GitHub 에 연결되어 있지 않아 이 기기에서만 바뀝니다.'}</p><ol class="fo-list" id="foList"></ol><div class="row end"><button class="btn ghost" id="foAbc">가나다순</button><button class="btn pri" id="mClose">닫기</button></div>`), box = sh.querySelector('#foList');
    const up = '<svg class="hi" viewBox="0 0 24 24"><path d="M6 14l6-6 6 6"/></svg>', dn = '<svg class="hi" viewBox="0 0 24 24"><path d="M6 10l6 6 6-6"/></svg>';
    const paint = () => { box.innerHTML = L.map((n, i) => `${i && gOf(L[i - 1]) === gOf(n) ? '' : `<li class="fo-g">${GRP[gOf(n)]}</li>`}<li><b>${i + 1}</b><span>${E(n)}</span><button type="button" data-mv="-1" data-i="${i}" ${i && gOf(L[i - 1]) === gOf(n) ? '' : 'disabled'} aria-label="${E(n)} 위로">${up}</button><button type="button" data-mv="1" data-i="${i}" ${i < L.length - 1 && gOf(L[i + 1]) === gOf(n) ? '' : 'disabled'} aria-label="${E(n)} 아래로">${dn}</button></li>`).join(''); }; paint();
    box.onclick = e => { const b = e.target.closest('[data-mv]'); if (!b) return; const i = +b.dataset.i, d = +b.dataset.mv, j = i + d; if (j < 0 || j >= L.length) return; [L[i], L[j]] = [L[j], L[i]]; paint(); const f = box.querySelector(`[data-i="${j}"][data-mv="${d}"]`); (f.disabled ? box.querySelector(`[data-i="${j}"][data-mv="${-d}"]`) : f).focus(); foSave(L.slice()); };
    sh.querySelector('#foAbc').onclick = () => { L.sort((a, b) => gOf(a) - gOf(b) || a.localeCompare(b, 'ko')); paint(); foSave(L.slice()); }; sh.querySelector('#mClose').onclick = close;
  }
  /* 컴퓨터: 왼쪽 폴더를 잡아 위아래로 끈다(파이어폭스는 단추에 draggable 이 듣지 않아 포인터로) */
  (() => { let s = null; const box = $('folders'), rows = () => [...box.querySelectorAll('[data-f][data-drop]')].filter(x => x.dataset.f && x.dataset.f !== NONE), clr = () => box.querySelectorAll('.ins-a,.ins-b,.lift').forEach(x => x.classList.remove('ins-a', 'ins-b', 'lift')), end = () => { clr(); document.body.classList.remove('hm-fsort'); s = null; };
    box.addEventListener('pointerdown', e => { const r = e.target.closest('[data-f][data-drop]'); if (!r || guest() || e.button || e.pointerType === 'touch' || !r.dataset.f || r.dataset.f === NONE || e.target.closest('.hm-ren') || getComputedStyle(box).flexDirection === 'row') return; s = { n: r.dataset.f, y: e.clientY, on: false, to: null }; });
    addEventListener('pointermove', e => { if (!s) return; if (!e.buttons) return end(); if (!s.on) { if (Math.abs(e.clientY - s.y) < 6) return; s.on = true; document.body.classList.add('hm-fsort'); } clr(); const R = rows().filter(x => gOf(x.dataset.f) === gOf(s.n)), me = R.find(x => x.dataset.f === s.n); if (!me) return end(); me.classList.add('lift'); const b = box.getBoundingClientRect(); if (e.clientY < b.top + 28) box.scrollTop -= 10; else if (e.clientY > b.bottom - 28) box.scrollTop += 10;
      let i = R.findIndex(x => { const q = x.getBoundingClientRect(); return e.clientY < q.top + q.height / 2; }); if (i < 0) i = R.length; const m = R.indexOf(me); s.to = i === m || i === m + 1 ? null : i; if (s.to !== null) { i < R.length ? R[i].classList.add('ins-b') : R[R.length - 1].classList.add('ins-a'); s.to += rows().indexOf(R[0]); } });
    addEventListener('pointerup', () => { if (!s) return; const { on, to, n } = s, L = rows().map(x => x.dataset.f); end(); if (!on) return; const stop = e => { e.stopPropagation(); e.preventDefault(); }; addEventListener('click', stop, { capture: true, once: true }); setTimeout(() => removeEventListener('click', stop, { capture: true }), 0); if (to === null) return; const m = L.indexOf(n); L.splice(m, 1); L.splice(to > m ? to - 1 : to, 0, n); foSave(L); });
    addEventListener('pointercancel', end); addEventListener('keydown', e => { if (s && s.on && e.key === 'Escape') end(); }); })();
  async function draw() {
    access();
    let [all, TH] = await Promise.all([TSStore.list(), TSStore.thumbs()]); const box = $('decks'); const GF = A ? A.GUEST : '';
    /* 방금 옮기거나 이름을 바꾼 폴더는 저장소에는 들어갔지만 배포본(목록 파일)에는 몇 분 뒤에 나타난다 — 그동안 관리자 목록은 이 기기에 적어 둔 값으로 보여 준다 */
    if (!guest()) all = dropGone(all);
    if (!guest()) { const mv = lsj('taestep:moved', {}); let ch = false; for (const k of Object.keys(mv)) { const it = all.find(x => x.id === k); if (!it || Date.now() - mv[k].at > 20 * 60000 || (it.folder || '') === mv[k].f) { delete mv[k]; ch = true; } else it.folder = mv[k].f; } if (ch) lss('taestep:moved', mv); } if (guest()) all = all.filter(x => x.where === 'repo' && A.guestCan(x.folder)); // 게스트는 「게스트 공유」 폴더만
    const names = [...new Set(all.map(x => x.folder || '').filter(Boolean))].sort((a, b) => a.localeCompare(b, 'ko')); if (GF && !guest()) { const i = names.indexOf(GF); if (i >= 0) names.splice(i, 1); names.unshift(GF); } fsort(names); let pick = pickGet(); if (pick && pick !== NONE && !names.includes(pick)) pick = '';
    const none = all.filter(x => !x.folder).length, drafts = all.filter(x => x.where !== 'repo'), off = lsj('taestep:offline', {}), rec = lsj('taestep:recent', []).map(id => all.find(x => x.id === id)).filter(Boolean);
    if (nav !== 'all') pick = '';
    /* 왼쪽 메뉴 — 전체 · 폴더는 .chip (고른 폴더는 이 기기에 기억) */
    const chip = (k, t, c, ic) => `<button class="chip hm-row${nav === 'all' && pick === k ? ' on' : ''}" data-f="${E(k)}"${k ? ` data-drop title="${E(t)}"` : ''}>${ic}<span>${E(t)}</span>${A && k && k !== NONE && A.isLocked(k) ? I.lock : ''}${!guest() && k && k !== NONE && k !== GF ? `<i class="hm-ren" data-ren="${E(k)}" role="button" tabindex="0" title="폴더 이름 바꾸기" aria-label="폴더 이름 바꾸기">${I.pen}</i>` : ''}<small>${c}</small></button>`;
    const inPick = pick && pick !== NONE ? all.filter(x => x.folder === pick) : [], subs = subsOf(inPick); let sub = subs ? subGet() : ''; if (sub && !subs.some(x => x[0] === sub)) sub = '';
    const inSub = x => { const k = subOf(x); return (subs.some(q => q[0] === k) ? k : ETC) === sub; };
    const subRow = ([k, c]) => `<button class="hm-row hm-sub${sub === k ? ' on' : ''}" data-sub="${E(k)}"${sub === k ? ' aria-current="true"' : ''}><span>${E(k)}</span><small>${c}</small></button>`;
    const fRow = n => { const inF = n === NONE ? none : all.filter(x => x.folder === n).length, open = subs && pick === n; return (n === NONE ? chip(NONE, '폴더 없음', none, I.fold) : chip(n, n, inF, n === GF ? I.eye : I.fold)).replace('class="chip hm-row', `class="chip hm-row${open && sub ? ' has-sub' : ''}`) + (open ? `<div class="hm-subs" role="group" aria-label="${E(n)} 안의 묶음">${subs.map(subRow).join('')}</div>` : ''); };
    /* 묶음 제목을 누르면 접고 펼친다(2026-12-28 사용자 요청) — 처음에는 강의 교안만 펼침. 그 안의 폴더를 고르면 저절로 펼쳐진다. 이 기기에 기억 */
    const grp = lsj('taestep:grp', {}); if (pick !== grpPick) { grpPick = pick; if (pick && !gOpen(grp, gOf(pick))) { grp[gOf(pick)] = 1; lss('taestep:grp', grp); } }
    const fl = none && !guest() ? names.concat(NONE) : names, mng = document.body.classList.contains('hm-mng');
    $('folders').innerHTML = `<h6>교안</h6>${chip('', '전체 교안', all.length, I.all)}<button class="hm-row${nav === 'recent' ? ' on' : ''}" data-nav="recent">${I.clock}<span>최근 연 교안</span><small>${rec.length}</small></button>${guest() || (!drafts.length && nav !== 'draft') ? '' : `<button class="hm-row${nav === 'draft' ? ' on' : ''}" data-nav="draft">${I.pen}<span>저장 안 한 작업본</span><small>${drafts.length}</small></button>`}${guest() ? (names.length ? `<h6>폴더</h6>${names.map(fRow).join('')}` : '') : GRP.map((t, g) => { const l = fl.filter(n => gOf(n) === g); if (!l.length) return ''; const op = gOpen(grp, g), c = l.reduce((k, n) => k + (n === NONE ? none : all.filter(x => x.folder === n).length), 0); return `<button class="hm-row hm-gt${!op && pick && gOf(pick) === g ? ' here' : ''}" data-grp="${g}" aria-expanded="${op}"><span>${t}</span>${I.chev}<small>${c}</small></button><div class="hm-g"${op ? '' : ' data-shut'}>${l.map(fRow).join('')}</div>`; }).join('')}${guest() || !names.length ? '' : `<button class="hm-row hm-mngb" data-mng aria-expanded="${mng}">${I.updn}<span>폴더 관리</span></button><button class="hm-row hm-newf" data-newf data-drop title="교안을 여기에 끌어다 놓으면 새 폴더를 만들어 넣습니다">${I.plus}<span>새 폴더로 끌어 놓기</span></button>${names.length > 1 ? `<button class="hm-row hm-ford" data-ford title="폴더를 위아래로 끌어도 순서가 바뀝니다">${I.updn}<span>순서 바꾸기</span></button>` : ''}`}`;
    let sb = $('subBar'); if (!sb) { sb = document.createElement('div'); sb.id = 'subBar'; sb.setAttribute('role', 'group'); sb.setAttribute('aria-label', '묶음'); document.querySelector('.hm-head').after(sb); } sb.hidden = !subs; sb.innerHTML = subs ? subRow(['', inPick.length]).replace('<span></span>', '<span>모두</span>') + subs.map(subRow).join('') : '';
    $('btFolders').hidden = !names.length;
    let items = nav === 'recent' ? rec : nav === 'draft' ? drafts : !pick ? all : pick === NONE ? all.filter(x => !x.folder) : sub ? inPick.filter(inSub) : inPick;
    const qq = query.trim(), hit = qq ? finder(qq, all) : null; if (hit) items = items.filter(hit); const els = hit && (nav !== 'all' || pick) ? all.filter(hit).length - items.length : 0; // els = 지금 고른 폴더 밖에 있는 것
    if (nav !== 'recent') items = items.slice().sort(st.sort === 'name' ? (a, b) => a.title.localeCompare(b.title, 'ko') : st.sort === 'big' ? (a, b) => b.slides - a.slides : (a, b) => { const m = a.modified || '', n = b.modified || ''; return m < n ? 1 : m > n ? -1 : 0; });
    $('viewTitle').textContent = nav === 'recent' ? '최근 연 교안' : nav === 'draft' ? '저장 안 한 작업본' : !pick ? '전체 교안' : pick === NONE ? '폴더 없음' : sub || pick;
    $('count').innerHTML = all.length ? (sub ? `<span class="in">${E(pick)} · </span>${items.length}개` : `${items.length}개`) : '';
    let qm = $('qMore'); if (!qm) { qm = document.createElement('div'); qm.id = 'qMore'; $('subBar').after(qm); qm.onclick = e => { if (!e.target.closest('button')) return; nav = 'all'; pickSet(''); subSet(''); scr().scrollTop = 0; draw(); $('viewTitle').focus({ preventScroll: true }); }; $('viewTitle').tabIndex = -1; }
    qm.hidden = !els || !items.length; qm.innerHTML = qm.hidden ? '' : `<span>다른 곳에 ${els}개 더 있습니다</span><button class="btn">전체에서 보기</button>`;
    $('sort').value = st.sort; $('vCard').classList.toggle('on', st.view !== 'table'); $('vTable').classList.toggle('on', st.view === 'table'); box.className = st.view === 'table' ? 'deck-table' : 'deck-grid';
    const tagOf = x => (x.where !== 'repo' ? `<span class="tag">${x.where === 'device' ? '저장 안 됨 · 이 기기에만 있음' : '저장 안 한 변경 있음'}</span>` : '') + (!guest() && GF && x.folder === GF ? '<span class="tag gst">게스트 공개</span>' : '');
    const acts = x => `<a class="btn pri" href="play.html?deck=${encodeURIComponent(x.id)}">${I.play}발표</a>${guest() ? '' : `<a class="btn ${x.where !== 'repo' ? 'ok' : 'ghost'}" href="studio.html?deck=${encodeURIComponent(x.id)}">${x.where !== 'repo' ? '이어서 편집' : '편집'}</a>`}${guest() ? '' : `<span class="hm-more"><button class="btn ghost more" data-more title="더 보기" aria-label="더 보기">${I.more}</button><span class="hm-pop" hidden>${guest() ? '' : '<button data-act="export">내보내기 · Claude 에게 맡기기</button><button data-act="copy">복제</button>'}${x.where !== 'device' ? '<button data-act="move">폴더 옮기기…</button>' : ''}${GF && x.where !== 'device' ? (x.folder === GF ? '<button data-act="unguest">게스트 폴더에서 빼기</button>' : '<button data-act="guest">게스트 폴더로 옮기기 (게스트에게 공개)</button>') : ''}<button data-act="offline">${off[x.id] ? '오프라인용으로 다시 담기' : '이 기기에 담기 (인터넷 없이 발표)'}</button>${!guest() ? '<button data-act="del" class="danger">지우기</button>' : ''}</span></span>`}`;
    const meta = x => [x.audience, x.minutes ? x.minutes + '분' : '', x.slides + '장', when(x.modified)].filter(Boolean).map(E).join(' · ');
    /* 최근 연 교안 한 줄 (전체를 볼 때만) */
    { const gr = $('gateResume'), x = rec[0]; if (gr) { gr.hidden = !x; if (x) { gr.href = 'play.html?deck=' + encodeURIComponent(x.id) + '&back=./'; gr.innerHTML = `<span>이어서 보기</span><b>${E(x.title)}</b><i>▶ 발표</i>`; } } }
    const rb = $('recent'); const showRec = false; /* 2026-12-11: 화면을 단순하게 — 최근 연 교안은 왼쪽 메뉴에서 본다 */ rb.hidden = !showRec;
    rb.innerHTML = showRec ? `<p class="hm-sub">최근 연 교안</p><div class="hm-recent">${rec.slice(0, 4).map(x => `<a class="hm-rc" href="play.html?deck=${encodeURIComponent(x.id)}" data-rid="${E(x.id)}"><span class="pic"></span><span><b>${E(x.title)}</b><small>${x.slides}장 · ${when(x.modified)}</small></span></a>`).join('')}</div><p class="hm-sub">전체</p>` : '';
    if (!items.length) {
      const E = (t, d, act, lab) => `<div class="hm-empty"><b>${t}</b><p>${d}</p>${act ? `<button class="btn" data-empty="${act}">${lab}</button>` : ''}</div>`;
      box.innerHTML = (TSStore.listFailed() && !all.length) ? E('교안 목록을 불러오지 못했습니다', '인터넷 연결을 확인한 뒤 다시 시도하세요. 이 기기에 담아 둔 교안은 연결이 없어도 열립니다.', 'retry', '다시 시도')
        : els ? E('여기에는 없습니다', `「${qq.replace(/[<>&"]/g, '')}」 — 지금은 「${$('viewTitle').textContent.replace(/[<>&"]/g, '')}」 안에서만 찾았습니다. 다른 곳에 ${els}개 있습니다.`, 'all', '전체에서 보기')
        : qq ? E('찾는 교안이 없습니다', `「${qq.replace(/[<>&"]/g, '')}」 — 전체 교안의 제목 · 폴더 · 대상에서 찾지 못했습니다. 낱말을 줄이거나 첫소리만 쳐 보세요(ㄷㄹ → 드론).`, 'clear', '검색 지우기')
        : nav === 'draft' ? E('저장 안 한 작업본이 없습니다', '편집한 내용은 모두 저장돼 있습니다.')
        : nav === 'recent' ? E('아직 연 교안이 없습니다', '교안을 발표하거나 편집하면 여기에 모입니다.')
        : guest() ? E('아직 공유된 교안이 없습니다', '관리자가 교안을 공개하면 여기에 나타납니다.')
        : pick === GF ? E('게스트에게 공개한 교안이 없습니다', '교안 카드의 [⋯ → 게스트 폴더로 옮기기] 로 넣으세요.')
        : E('아직 교안이 없습니다', '첫 교안을 만들어 보세요.', 'new', '새 교안 만들기');
      const eb = box.querySelector('[data-empty]'); if (eb) eb.onclick = () => { const k = eb.dataset.empty; if (k === 'retry') draw(); else if (k === 'all') { nav = 'all'; pickSet(''); subSet(''); draw(); $('viewTitle').focus({ preventScroll: true }); } else if (k === 'clear') { const q = $('q'); q.value = ''; q.dispatchEvent(new Event('input', { bubbles: true })); q.focus(); } else if (k === 'new') $('btNew').click(); };
      return; }
    const openPop = document.querySelector('#decks .hm-pop:not([hidden])'), openId = openPop && openPop.closest('.deck') ? openPop.closest('.deck').dataset.id : ''; // 다시 그려도 열어 둔 [⋯] 메뉴는 그대로 둔다
    /* 다시 그릴 때(찾기 · 폴더 바꾸기 · 정렬) 이미 그린 그림은 그대로 옮겨 쓴다 — 사라졌다 다시 나오지 않게 */
    const keep = new Map(); box.querySelectorAll('.deck').forEach(d => { const h = d.querySelector('.pic'); if (d._done && d._key && h) keep.set(d._key, h); }); const keyOf = x => `${st.view}|${x.id}|${x.modified}|${x.where}`;
    const cards = l => l.map(x => st.view === 'table'
      ? `<article class="deck" data-id="${E(x.id)}"${!guest() && x.where !== 'device' ? ' draggable="true"' : ''}><div class="t"><a class="pic" href="play.html?deck=${encodeURIComponent(x.id)}" title="발표"></a><h3>${E(x.title)}</h3></div><span class="m">${x.folder ? E(x.folder) : '—'}</span><span class="m">${x.slides}</span><span class="m">${when(x.modified)}</span><span>${tagOf(x) || `<span class="hm-tag">${off[x.id] ? '저장됨 · 오프라인' : '저장됨'}</span>`}</span><div class="row">${acts(x)}</div></article>`
      : `<article class="deck" data-id="${E(x.id)}"${!guest() && x.where !== 'device' ? ' draggable="true"' : ''}><a class="pic q4" href="play.html?deck=${encodeURIComponent(x.id)}" title="발표" aria-label="${E(x.title)} 발표"><span class="q"></span><span class="q"></span><span class="q"></span><span class="q"></span></a>
      <div class="info"><h3>${E(x.title)}</h3><p><span class="hm-meta">${[x.folder, x.slides + '장', when(x.modified)].filter(Boolean).map(E).join(' · ')}</span>${off[x.id] ? '<span class="hm-tag">오프라인</span>' : ''}${tagOf(x)}</p><div class="row">${acts(x)}</div></div></article>`).join('');
    /* 처음 그릴 때는 화면에 들어오는 만큼만 먼저 넣고, 나머지는 몇 장씩 이어 붙인다(한꺼번에 넣으면 느린 기기에서 화면이 멈칫한다). 다시 그릴 때(찾기 · 폴더 · 정렬)는 이미 있는 그림을 옮겨 쓰므로 한 번에 */
    const cut = draw.once ? items.length : Math.max(st.view === 'table' ? 18 : innerWidth < 700 ? 4 : innerWidth < 1700 ? 9 : 12, at ? (at[4] || items.length) + 4 : 0); draw.once = 1;
    box.innerHTML = (st.view === 'table' ? '<div class="hm-th"><span>교안</span><span>폴더</span><span>장 수</span><span>수정일</span><span>상태</span><span></span></div>' : '') + cards(items.slice(0, cut));
    if (openId) { const again = [...box.querySelectorAll('.deck')].find(d => d.dataset.id === openId); const pp = again && again.querySelector('.hm-pop'); if (pp) pp.hidden = false; }
    const token = draw.token = {}; const pics = [...rb.querySelectorAll('.hm-rc'), ...box.querySelectorAll('.deck')];
    /* 카드마다 4장(표지 + 교안 전체에서 고르게 3장). 미리 만들어 둔 작은 그림 한 장(decks-thumb)을 바로 보이고,
       그 뒤에 고친 교안 · 잠긴 교안 · 이 기기의 작업본만 교안을 받아 그린다(한 번에 하나씩, 그림까지 다 준비된 뒤에 한꺼번에 보인다) */
    const byId = new Map(items.map(x => [x.id, x])); let near = 9; const warm = []; /* 앞쪽 카드는 메인 화면에 있는 동안 미리 받아 둔다 */
    const wire = a => { const x = byId.get(a.dataset.id); a._key = keyOf(x); const old = keep.get(a._key), h = a.querySelector('.pic'); if (old) { h.replaceWith(old); a._done = 1; return; }
      const t = A && A.isLocked(x.folder) ? null : TH[x.id]; if (!t) { h.classList.add('wait'); h.dataset.t = x.title; return; } /* 미리 만든 그림이 없는 교안(잠긴 폴더 · 새 작업본): 그리는 동안 제목을 보인다 */
      if (t.s) { h.classList.add('pre'); h.style.backgroundImage = `url(data:image/webp;base64,${t.s})`; } /* 그림을 받는 동안 같은 색의 흐린 그림을 깐다 — 검은 칸이 보이지 않게 */
      const im = new Image(); im.className = 'thm' + (t.n.length > 1 ? '' : ' solo'); im.alt = ''; const first = near-- > 0; im.loading = first ? 'eager' : 'lazy'; im.fetchPriority = first ? 'auto' : 'low'; im.decoding = 'sync'; if (!first) warm.push(im); im.draggable = false; im.onerror = () => { im.remove(); a._done = 0; a._late = 1; if (draw.io) draw.io.observe(a); }; im.src = TSStore.thumbUrl(x.id, t.h || t.m); h.prepend(im);
      h.querySelectorAll('.q').forEach((q, k) => { if (t.n[k]) q.dataset.n = t.n[k]; }); if (t.n.length === 1) h.classList.add('one'); if (t.m === x.modified && x.where === 'repo') a._done = 1; }; box.querySelectorAll('.deck').forEach(wire);
    /* 그 자리에서 그리는 일은 무겁다 — 목록이 다 뜬 다음, 그리고 화면을 움직이거나 누르지 않을 때만 한다. 기다리는 사이 화면 밖으로 나간 카드는 미루고 다시 보일 때 그린다 */
    const jobs = []; let busy = false; const idle = () => new Promise(r => window.requestIdleCallback ? requestIdleCallback(r, { timeout: 1200 }) : setTimeout(r, 60));
    const quiet = async () => { while (draw.token === token) { const w = 260 - (performance.now() - moved); if (w <= 0) { await idle(); if (performance.now() - moved >= 260) return; } else await new Promise(r => setTimeout(r, w)); } };
    const pump = async () => { if (busy) return; busy = true; while (jobs.length && draw.token === token) { await quiet(); if (draw.token !== token) break; const a = jobs.shift(), b = a.getBoundingClientRect(); if (draw.io && a.isConnected && (b.bottom < -600 || b.top > innerHeight + 600)) { draw.io.observe(a); continue; } try { await paint(a); } catch (e) { } } busy = false; };
    const paint = async a => { if (a._done || draw.token !== token) return; a._done = 1; const d = await TSStore.load(a.dataset.id || a.dataset.rid); const host = a.querySelector('.pic'); if (!d || !d.slides || !d.slides[0] || !host || draw.token !== token || !host.isConnected) { a._done = 0; return; }
      const cv = v => { if (v.getAttribute('poster')) { v.preload = 'none'; v.removeAttribute('src'); v.load(); } }; host.classList.add('making');
      const qs = host.querySelectorAll(':scope > .q'); if (!qs.length) { TS.thumb(d, d.slides[0], 0, d.slides.length, host); host.querySelectorAll('video').forEach(cv); }
      else { const L = TS.pick4(d); host.classList.toggle('one', L.length === 1); for (let k = 0; k < qs.length; k++) { const q = qs[k]; if (!L[k]) { q.classList.add('none'); continue; } q.classList.remove('none'); TS.thumb(d, L[k][0], L[k][1], d.slides.length, q); q.dataset.n = L[k][1] + 1; q.querySelectorAll('video').forEach(cv); /* 목록의 작은 그림은 영상을 받지 않고 표지 그림만 쓴다 */ await quiet(); if (draw.token !== token) { a._done = 0; return; } } }
      await TS.settled(host, 4000); host.classList.remove('making'); host.classList.add('made'); const im = host.querySelector(':scope > .thm'); setTimeout(() => { host.classList.remove('wait'); /* 제목은 그림이 다 나타난 뒤에 치운다 */ if (im) im.remove(); host.classList.remove('pre'); host.style.backgroundImage = ''; }, 260); };
    /* 화면이 뜬 뒤 나머지 카드의 그림을 위에서부터 네 장씩 미리 받는다 — 내릴 때는 이미 와 있다. 데이터 절약을 켠 기기에서는 하지 않는다 */
    const saver = navigator.connection && navigator.connection.saveData; const heat = async () => { while (draw.token === token) { const im = warm.shift(); if (!im) { if (k >= items.length) return; await new Promise(r => setTimeout(r, 120)); continue; } if (im.complete && im.naturalWidth) continue; await new Promise(r => { im.addEventListener('load', r, { once: true }); im.addEventListener('error', r, { once: true }); setTimeout(r, 6000); im.loading = 'eager'; }); } };
    if (!saver) setTimeout(() => { for (let i = 0; i < 4; i++) heat(); }, 500);
    if (draw.io) draw.io.disconnect();
    if (window.IntersectionObserver) { draw.io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { draw.io.unobserve(e.target); jobs.push(e.target); pump(); } }), { rootMargin: '300px' }); pics.forEach(a => { if (!a._done) draw.io.observe(a); }); }
    else { jobs.push(...pics); pump(); }
    spot = null; backTo(); drawn = { guest: guest(), TH }; snapOff();
    /* 지금 화면에 보이는 카드의 그림부터 받는다(발표에서 돌아오면 목록 가운데에서 시작한다) */
    if (!$('decks').closest('[hidden]')) [...box.querySelectorAll('.pic > .thm')].forEach(im => { const r = im.parentNode.getBoundingClientRect(); if (r.width && r.bottom > 0 && r.top < innerHeight) { im.fetchPriority = 'high'; im.loading = 'eager'; } });
    let k = cut; const rest = () => { if (draw.token !== token || k >= items.length) return; const n = box.children.length; box.insertAdjacentHTML('beforeend', cards(items.slice(k, k += st.view === 'table' ? 12 : 6)));
      [...box.children].slice(n).forEach(a => { wire(a); if (a._done) return; if (draw.io) draw.io.observe(a); else { jobs.push(a); pump(); } }); setTimeout(rest, 24); }; if (k < items.length) requestAnimationFrame(() => setTimeout(rest, 60));
  }
  $('folders').addEventListener('click', e => { if (e.target.closest('[data-ford]')) return folderSort(); const rn = e.target.closest('[data-ren]'); if (rn) { e.stopPropagation(); return renameFolder(rn.dataset.ren); } const gt = e.target.closest('[data-grp]'); if (gt) { const m = lsj('taestep:grp', {}), g = gt.dataset.grp; m[g] = gOpen(m, g) ? 0 : 1; lss('taestep:grp', m); return Promise.resolve(draw()).then(() => { const b = $('folders').querySelector(`[data-grp="${g}"]`); if (b) { b.focus({ preventScroll: true }); const last = m[g] && b.nextElementSibling.lastElementChild; if (last && getComputedStyle($('folders')).flexDirection !== 'row') last.scrollIntoView({ block: 'nearest' }); const F = $('folders'); if (m[g] && getComputedStyle(F).flexDirection === 'row') F.scrollLeft += b.getBoundingClientRect().left - F.getBoundingClientRect().left - 44; else b.scrollIntoView({ block: 'nearest', inline: 'nearest' }); } }); } if (e.target.closest('[data-mng]')) { const op = document.body.classList.toggle('hm-mng'); return Promise.resolve(draw()).then(() => { const n = $('folders'), b = n.querySelector('.hm-mngb'); if (b) b.focus({ preventScroll: true }); if (op && innerWidth > 860) n.scrollTop = n.scrollHeight; }); } const sr = e.target.closest('[data-sub]'); if (sr) { subSet(sr.dataset.sub); scr().scrollTop = 0; return draw(); } if (e.target.closest('[data-newf]')) return toast('교안 카드를 이 줄에 끌어다 놓으면 새 폴더를 만들어 넣습니다. 휴대전화에서는 카드의 [⋯ → 폴더 옮기기…] 를 쓰세요', false, 7000); const b = e.target.closest('[data-f],[data-nav]'); if (!b) return; if (b.dataset.nav) nav = b.dataset.nav; else { nav = 'all'; pickSet(b.dataset.f); subSet(''); } draw(); });
  document.addEventListener('click', e => { const b = e.target.closest('#subBar [data-sub]'); if (b) { subSet(b.dataset.sub); draw(); } });
  let qT = 0; $('q').addEventListener('input', e => { query = e.target.value; clearTimeout(qT); qT = setTimeout(draw, 140); });
  /* 찾기 칸: Enter = 맨 위 교안 발표, Esc = 지우기 */
  $('q').addEventListener('keydown', e => { if (e.key === 'Escape' && $('q').value) { e.preventDefault(); $('q').value = ''; query = ''; draw(); } else if (e.key === 'Enter') { const a = document.querySelector('#decks a[href^="play.html"], #decks [data-play]'); if (a) { e.preventDefault(); a.click(); } } });
  /* 목록으로 돌아오면 보던 자리로 (이 탭에서만 기억) */
  { const KEY = 'taestep:home:y'; let y0 = 0; try { y0 = +sessionStorage.getItem(KEY) || 0; } catch (e) { }
    const sc = () => document.querySelector('.hm-main'); const cur = () => Math.max(scrollY, (sc() || {}).scrollTop || 0);
    addEventListener('pagehide', () => { try { sessionStorage.setItem(KEY, String(location.hash === '#slides' ? cur() : 0)); } catch (e) { } });
    if (y0 > 0 && !at && location.hash === '#slides') { /* at 이 있으면 backTo 가 돌려놓는다 */ let n = 0; const go = () => { const m = sc(); if (m && m.scrollHeight > m.clientHeight + 4) m.scrollTop = y0; else scrollTo(0, y0); if (cur() < y0 - 4 && n++ < 25) setTimeout(go, 120); }; setTimeout(go, 200); } }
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
  document.addEventListener('click', e => { const m = e.target.closest('[data-more]'); document.querySelectorAll('.hm-pop').forEach(p => { if (!m || p !== m.nextElementSibling) p.hidden = true; }); if (m) { const p = m.nextElementSibling; p.hidden = !p.hidden;
    /* 메뉴가 화면 밖(머리줄 뒤 · 아래 끝 밖)으로 나가지 않게: 위에 자리가 모자라면 아래로 열고, 그래도 길면 안에서 굴린다 */
    if (!p.hidden) { p.classList.remove('down'); p.style.maxHeight = ''; /* 좁은 화면은 머리줄이 함께 올라가 자리가 음수가 된다 — 화면 위 끝과 붙어 있는 폴더 줄도 함께 본다 */ const top = Math.max(0, ...[...document.querySelectorAll('.hm-top, .hm-side')].map(x => { const q = x.getBoundingClientRect(); return q.width > innerWidth * .7 && q.top < 90 ? q.bottom : 0; })) + 6; const mr = m.getBoundingClientRect(); let r = p.getBoundingClientRect();
      if (r.top < top) { const above = mr.top - top - 8, below = innerHeight - mr.bottom - 14; if (below > above) { p.classList.add('down'); p.style.maxHeight = Math.max(120, below) + 'px'; } else p.style.maxHeight = Math.max(120, above) + 'px'; }
      r = p.getBoundingClientRect(); if (r.left < 8) p.style.right = (r.left - 8) + 'px'; else p.style.right = ''; } } });
  $('decks').addEventListener('click', async e => {
    const b = e.target.closest('button[data-act]'); if (!b) return; const id = b.closest('.deck').dataset.id; if (guest()) return; if (b.dataset.act === 'offline') return offline(id);
    if (b.dataset.act === 'export') { const d = await TSStore.load(id); if (!d) return;
      const sh = modal(`<h3>내보내기 — ${E(d.title || id)}</h3><div class="xlist">${TSExport.ITEMS.map(([k, t, s]) => `<button data-x="${k}"><b>${t}</b><small>${s}</small></button>`).join('')}</div><div class="xlist" style="margin-top:8px"><button id="xImport"><b>Claude 수정본 가져오기</b><small>Claude 가 돌려준 파일로 이 교안의 내용을 바꿉니다. 편집 화면에서 확인한 뒤 저장합니다(지금 모습은 보관함에 30일).</small></button></div><p class="muted small">이 기기에 저장 안 한 작업본이 있으면 그 내용으로 내보냅니다.</p><div class="row end"><button class="btn ghost" id="mClose">닫기</button></div>`);
      sh.querySelector('#mClose').onclick = close;
      sh.querySelector('#xImport').onclick = () => { const inp = document.createElement('input'); inp.type = 'file'; inp.accept = '.json,application/json'; inp.onchange = async () => { const f = inp.files[0]; if (!f) return;
        try { const r = await TSExport.readFile(f); if (r.handoff && r.handoff.id && r.handoff.id !== id && !await TSAsk.ok(`다른 교안의 수정본입니다. 그래도 바꿀까요?\n이 파일은 「${r.handoff.id}」 교안을 맡겼던 수정본입니다.\n바꾸면 지금 이 교안의 내용이 파일 내용으로 바뀝니다. 지금 모습은 보관함에 30일 남습니다.`, { ok: '이 교안에 넣기' })) return;
          await TSStore.keepPut(d, 'Claude 수정본을 가져오기 전 모습'); const n = r.deck; n.id = id; if (d.folder && !n.folder) n.folder = d.folder; n._base = d._base !== undefined ? d._base : d.modified; n.modified = new Date().toISOString(); await TSStore.draftPut(n); location.href = 'studio.html?deck=' + encodeURIComponent(id); } catch (err) { toast(err.message || '가져오지 못했습니다', true, 7000); } }; inp.click(); };
      sh.querySelector('.xlist').onclick = async ev => { const x = ev.target.closest('[data-x]'); if (!x) return; close(); const k = x.dataset.x; try { toast(TSExport.ITEMS.find(i => i[0] === k)[1] + ' 만드는 중…', false, 120000); await TSExport.run(k, d, t => toast(t, false, 120000)); toast(TSExport.DONE[k], false, 6000); } catch (err) { toast('내보내지 못했습니다: ' + (err.message || err), true, 9000); } };
      return; }
    if (b.dataset.act === 'guest') return moveDeck(id, A.GUEST); if (b.dataset.act === 'unguest') return moveDeck(id, null);
    if (b.dataset.act === 'move') return pickFolder(id);
    if (b.dataset.act === 'copy') { const d = await TSStore.load(id); if (!d) return; const c = JSON.parse(JSON.stringify(d)); c.title = d.title + ' 사본'; c.id = await freeId(c.title); c.modified = new Date().toISOString(); delete c._synced; delete c._base; await TSStore.draftPut(c); location.href = 'studio.html?deck=' + encodeURIComponent(c.id); }
    else if (b.dataset.act === 'del') { const it = (await listNow()).find(x => x.id === id);
      if (it && it.where === 'device') { if (!await TSAsk.ok(`「${it.title || id}」 교안을 지울까요?\n이 기기에만 있는 교안이라 지우면 되살릴 수 없습니다.`, { ok: '지우기', danger: true })) return; await TSStore.draftDel(id); return draw(); }
      return delDeck(id, it); }
  });
  /* ---------- 폴더 옮기기 (끌어다 놓기 · 메뉴 · 게스트 폴더) ----------
     to = 폴더 이름('' = 폴더 없음), null = 게스트 폴더에서 빼기(원래 폴더 guestFrom 으로). 저장소의 교안의 folder 를 바꿔 다시 올린다 */
  /* ---------- 교안 지우기 (저장된 교안) ----------
     저장소의 교안 파일과 목록 항목을 지운다. 배포본에는 몇 분 뒤에 반영되므로 그동안은 이 기기의 taestep:gone 으로 목록에서 가린다 */
  async function delDeck(id, it) {
    if (!it) return; if (!needRepo()) return; const t = it.title || id;
    if (!await TSAsk.ok(`「${t}」 교안을 지울까요?\n· 교안 목록과 저장소에서 지워집니다${it.where !== 'repo' ? '(이 기기에 저장 안 한 작업본도 함께).' : '.'}\n· 교안에 쓰인 그림 · 영상 파일은 그대로 남습니다.\n· 저장 이력에는 남아 있어, 필요하면 Claude 에게 되살려 달라고 할 수 있습니다.${it.folder === A.GUEST ? '\n· 게스트 화면에서는 몇 분 뒤에 사라집니다.' : ''}`, { ok: '지우기', danger: true })) return;
    try { toast('지우는 중…', false, 60000); await TSStore.remove(id, t);
      const g = lsj('taestep:gone', {}); g[id] = Date.now(); lss('taestep:gone', g);
      toast(`「${t}」 교안을 지웠습니다`, false, 4500); draw();
    } catch (e) { toast('지우지 못했습니다: ' + (e.code === 'notoken' ? 'GitHub 연결이 필요합니다 — 오른쪽 위 [GitHub 연결]' : (e.message || e)), true, 9000); }
  }
  const dropGone = all => { const g = lsj('taestep:gone', {}); let ch = false; for (const k of Object.keys(g)) if (Date.now() - g[k] > 20 * 60000 || !all.some(x => x.id === k)) { delete g[k]; ch = true; } if (ch) lss('taestep:gone', g); return all.filter(x => !g[x.id] || new Date(x.modified || 0).getTime() > g[x.id]); }; // 지운 뒤 같은 이름으로 다시 만든 교안은 가리지 않는다
  const noteMoved = (id, f) => { const mv = lsj('taestep:moved', {}); mv[id] = { f: f || '', at: Date.now() }; lss('taestep:moved', mv); };
  const needRepo = () => { if (TSStore.repo().token) return true; toast('GitHub 연결이 필요합니다 — 오른쪽 위 [GitHub 연결]', true, 6000); return false; };
  async function moveDeck(id, to) {
    const GF = A.GUEST; const it = (await listNow()).find(x => x.id === id); if (!it) return; const from = it.folder || '';
    if (to !== null && to === from) return toast(to ? `이미 「${to}」 폴더에 있습니다` : '이미 폴더 없음에 있습니다', false, 3000);
    if (it.where !== 'repo') return toast('저장 안 한 변경이 있는 교안입니다 — 편집 화면에서 먼저 저장한 뒤 옮겨 주세요', true, 7000);
    if (!needRepo()) return;
    const wasLocked = A.isLocked(from), toLocked = to !== null && A.isLocked(to);
    if (to === GF) { if (!await TSAsk.ok(`「${it.title}」을(를) 게스트 폴더로 옮길까요?\n· 비밀번호 없이 들어온 사람(게스트)도 이 교안을 보고 발표할 수 있게 됩니다.${from ? `\n· 지금 폴더 「${from}」에서는 빠집니다(뺄 때 되돌아갑니다).` : ''}${wasLocked ? '\n· 잠근 폴더의 교안이라, 옮기면 암호화가 풀린 내용으로 저장됩니다.' : ''}`, { ok: '게스트에게 공개' })) return; }
    else if (wasLocked && !toLocked && to !== null) { if (!await TSAsk.ok(`잠근 폴더에서 꺼낼까요?\n「${it.title}」은(는) 잠근 폴더 「${from}」의 교안입니다.\n${to ? `「${to}」` : '폴더 없음'}(으)로 옮기면 암호화가 풀린 내용으로 저장됩니다.`, { ok: '잠금 풀고 옮기기' })) return; }
    try { toast('옮기는 중…', false, 60000);
      const cur = await TSStore.remote(id); if (!cur || !cur.deck) throw new Error('저장소에서 교안을 읽지 못했습니다'); if (cur.deck.locked) throw new Error('암호화된 교안이라 열 수 없습니다 — 관리자로 다시 들어가 주세요');
      const d = cur.deck; let dest = to;
      if (to === null) { dest = d.guestFrom || ''; delete d.guestFrom; } else if (to === GF) { if (d.folder !== GF) d.guestFrom = d.folder || ''; } else delete d.guestFrom;
      d.folder = dest; d._base = d.modified; await TSStore.save(d, null, { force: true }); noteMoved(id, dest);
      const dr = await TSStore.draftGet(id); if (dr) { dr.folder = dest; if (d.guestFrom !== undefined) dr.guestFrom = d.guestFrom; else delete dr.guestFrom; dr._base = d.modified; await TSStore.draftPut(dr); }
      toast(dest ? `「${dest}」 폴더로 옮겼습니다${toLocked ? ' (잠근 폴더라 암호화해서 저장)' : ''}` : '폴더 없음으로 옮겼습니다', false, 4500);
      if (dest === GF || from === GF) guestWait(id, dest); draw();
    } catch (e) { toast('옮기지 못했습니다: ' + (e.message || e), true, 9000); }
  }
  /* 목록(배포본 + 이 기기 작업본)에 방금 옮긴 것을 덧씌운 것 — draw 와 같은 눈으로 본다 */
  async function listNow() { const all = dropGone(await TSStore.list()); const mv = lsj('taestep:moved', {}); all.forEach(x => { if (mv[x.id] && Date.now() - mv[x.id].at < 20 * 60000) x.folder = mv[x.id].f; }); return all; }
  const cleanName = v => String(v || '').replace(/[\\/:*?"<>|\u0000-\u001f]/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 30);
  /* 새 폴더 이름 묻기 → 그 이름으로 옮기기 */
  function askNewFolder(id) {
    const sh = modal(`<h3>새 폴더</h3><label class="f"><span>폴더 이름</span><input id="nfName" maxlength="30" placeholder="예: 2027 신임과정" autocomplete="off"></label><p class="muted small">폴더는 교안이 하나라도 들어 있어야 보입니다. 마지막 교안을 빼면 폴더도 사라집니다.</p><div class="row end"><button class="btn ghost" id="mClose">취소</button><button class="btn pri" id="nfOk">만들어 넣기</button></div>`);
    const inp = sh.querySelector('#nfName'); const go = () => { const n = cleanName(inp.value); if (!n) return inp.focus(); close(); moveDeck(id, n); }; sh.querySelector('#mClose').onclick = close; sh.querySelector('#nfOk').onclick = go; inp.onkeydown = e => { if (e.key === 'Enter') go(); }; inp.focus();
  }
  /* 폴더 고르기 창 (휴대전화처럼 끌어다 놓기가 어려운 곳) */
  async function pickFolder(id) {
    const all = await listNow(); const it = all.find(x => x.id === id); if (!it) return; const GF = A.GUEST; const names = [...new Set(all.map(x => x.folder || '').filter(n => n && n !== GF))].sort((a, b) => a.localeCompare(b, 'ko'));
    const row = (k, t, sub) => `<button data-to="${E(k)}"${(it.folder || '') === k ? ' disabled' : ''}><b>${E(t)}${A.isLocked(k) ? ' · 잠김' : ''}</b><small>${(it.folder || '') === k ? '지금 있는 곳' : sub}</small></button>`;
    const sh = modal(`<h3>폴더 옮기기 — ${E(it.title)}</h3><div class="xlist">${names.map(n => row(n, n, `교안 ${all.filter(x => x.folder === n).length}개`)).join('')}${row('', '폴더 없음', '어느 폴더에도 넣지 않기')}${row(GF, GF, '게스트에게 공개')}<button data-to-new><b>＋ 새 폴더…</b><small>이름을 정해 새 폴더에 넣기</small></button></div><div class="row end"><button class="btn ghost" id="mClose">닫기</button></div>`);
    sh.querySelector('#mClose').onclick = close; sh.querySelector('.xlist').onclick = e => { const b = e.target.closest('button'); if (!b || b.disabled) return; close(); if (b.hasAttribute('data-to-new')) return askNewFolder(id); moveDeck(id, b.dataset.to); };
  }
  /* 끌어다 놓기: 교안 카드 → 왼쪽 폴더 줄 */
  let dragId = '';
  $('decks').addEventListener('dragstart', e => { const c = e.target.closest && e.target.closest('.deck[draggable]'); if (!c || guest()) return; dragId = c.dataset.id; try { e.dataTransfer.setData('text/plain', dragId); e.dataTransfer.effectAllowed = 'move'; } catch (x) { } c.classList.add('dragging'); document.body.classList.add('hm-dragging'); });
  $('decks').addEventListener('dragend', () => { dragId = ''; document.body.classList.remove('hm-dragging'); document.querySelectorAll('.deck.dragging, .hm-row.drop').forEach(x => x.classList.remove('dragging', 'drop')); });
  const dropOf = e => dragId ? e.target.closest && e.target.closest('#folders [data-drop]') : null;
  $('folders').addEventListener('dragover', e => { const t = dropOf(e); if (!t) return; e.preventDefault(); try { e.dataTransfer.dropEffect = 'move'; } catch (x) { } document.querySelectorAll('.hm-row.drop').forEach(x => x !== t && x.classList.remove('drop')); t.classList.add('drop'); });
  $('folders').addEventListener('dragleave', e => { const t = e.target.closest && e.target.closest('[data-drop]'); if (t && !t.contains(e.relatedTarget)) t.classList.remove('drop'); });
  $('folders').addEventListener('drop', e => { const t = dropOf(e); if (!t) return; e.preventDefault(); const id = dragId; dragId = ''; document.body.classList.remove('hm-dragging'); t.classList.remove('drop'); if (t.hasAttribute('data-newf')) return askNewFolder(id); const k = t.dataset.f; moveDeck(id, k === NONE ? '' : k); });
  /* ---------- 폴더 이름 바꾸기 ---------- 그 폴더의 교안을 새 이름으로 하나씩 다시 올리고, 목록 파일은 끝에 한 번만 고친다. 잠근 폴더면 잠금 목록도 새 이름으로 */
  async function renameFolder(old) {
    const all = await listNow(); const GF = A.GUEST; const names = new Set(all.map(x => x.folder || '').filter(Boolean)); const inF = all.filter(x => x.folder === old); const lockedF = A.isLocked(old);
    const sh = modal(`<h3>폴더 이름 바꾸기</h3><label class="f"><span>새 이름 <small>지금: ${E(old)} · 교안 ${inF.length}개</small></span><input id="rnName" maxlength="30" value="${E(old)}" autocomplete="off"></label>${lockedF ? '<p class="muted small">잠근 폴더입니다. 이름을 바꿔도 잠금은 그대로 이어집니다.</p>' : ''}<p class="acc-msg" id="rnMsg" hidden></p><div class="row end"><button class="btn ghost" id="mClose">취소</button><button class="btn pri" id="rnOk">바꾸기</button></div>`);
    const inp = sh.querySelector('#rnName'), ok = sh.querySelector('#rnOk'), msg = (t, bad) => { const o = sh.querySelector('#rnMsg'); o.textContent = t; o.hidden = !t; o.className = 'acc-msg' + (bad ? ' bad' : ''); };
    sh.querySelector('#mClose').onclick = close; inp.focus(); inp.select(); inp.onkeydown = e => { if (e.key === 'Enter') ok.click(); };
    ok.onclick = async () => {
      const nw = cleanName(inp.value); if (!nw) return msg('이름을 넣어 주세요', true); if (nw === old) return close(); if (nw === GF) return msg(`「${GF}」는 게스트 폴더 이름이라 쓸 수 없습니다`, true);
      if (names.has(nw) && !await TSAsk.ok(`두 폴더를 하나로 합칠까요?\n「${nw}」 폴더가 이미 있습니다. 합치면 「${old}」의 교안 ${inF.length}개가 그 폴더로 들어갑니다.`, { ok: '합치기' })) return; if (names.has(nw) && A.isLocked(nw) !== lockedF) return msg('잠근 폴더와 잠그지 않은 폴더는 합칠 수 없습니다 — 먼저 잠금 상태를 같게 맞춰 주세요', true);
      const draftsOnly = inF.filter(x => x.where === 'device'), repoDecks = inF.filter(x => x.where !== 'device'); if (repoDecks.length && !needRepo()) return;
      ok.disabled = true; let done = 0; const bad = [];
      try {
        if (lockedF) { msg('잠금 목록을 고치는 중…'); await A.setLocked([...A.locked(), nw]); } // 새 이름을 먼저 잠근다. 옛 이름은 교안이 모두 옮겨진 뒤에 뺀다(중간에 실패해도 풀린 채 남지 않게)
        for (const x of repoDecks) { msg(`교안을 옮기는 중… ${done + 1} / ${repoDecks.length}`);
          try { const cur = await TSStore.remote(x.id); if (!cur || !cur.deck || cur.deck.locked) throw new Error('읽지 못함'); const d = cur.deck; d.folder = nw; d._base = d.modified; await TSStore.save(d, null, { force: true, noIndex: true }); noteMoved(x.id, nw); const dr = await TSStore.draftGet(x.id); if (dr) { dr.folder = nw; dr._base = d.modified; await TSStore.draftPut(dr); } done++; } catch (e) { bad.push(x.title); } }
        for (const x of draftsOnly) { const dr = await TSStore.draftGet(x.id); if (dr) { dr.folder = nw; await TSStore.draftPut(dr); } }
        const fo0 = bad.length ? null : fo(), foNew = fo0 && fo0.names.includes(old) ? { names: names.has(nw) ? fo0.names.filter(n => n !== old) : fo0.names.map(n => n === old ? nw : n), at: Date.now() } : null; if (foNew) lss(FO, Object.assign(done ? {} : { d: 1 }, foNew)); /* 이름을 바꿔도 그 자리 그대로 */
        if (done) { msg('목록을 고치는 중…'); const moved = new Set(repoDecks.filter(x => !bad.includes(x.title)).map(x => x.id)); await TSStore.indexPatch(items => items.map(i => moved.has(i.id) ? Object.assign({}, i, { folder: nw, modified: new Date().toISOString() }) : i), `TAESTEP 폴더 이름: ${old} → ${nw}`, foNew || undefined); }
        if (lockedF && !bad.length) await A.setLocked(A.locked().filter(n => n !== old));
        if (pickGet() === old) pickSet(nw); close(); toast(bad.length ? `「${nw}」(으)로 바꿨지만 교안 ${bad.length}개는 옮기지 못했습니다: ${bad.slice(0, 3).join(', ')} — 다시 해 주세요` : `폴더 이름을 「${nw}」(으)로 바꿨습니다 (교안 ${done + draftsOnly.length}개)`, !!bad.length, 8000); draw();
      } catch (e) { ok.disabled = false; msg(e.code === 'notoken' ? 'GitHub 연결이 필요합니다 — 오른쪽 위 [GitHub 연결]' : (e.message || String(e)), true); }
    };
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
      <label class="f"><span>테마</span><select id="nTheme">${Object.entries(TS.THEMES).map(([k, v]) => `<option value="${k}">${v}</option>`).join('')}</select></label>
      <details class="pf"><summary>대상 · 시간 · 교수요원 · 기관<small>비워도 됨</small></summary><div class="pf-in"><div class="grid2"><label class="f"><span>대상</span><input id="nAud" placeholder="예: 현장지휘관(소방령)"></label><label class="f"><span>강의 시간(분)</span><input id="nMin" type="number" min="0" placeholder="60"></label>
      <label class="f"><span>교수요원</span><input id="nWho" value="김태의"></label><label class="f"><span>기관 이름</span><input id="nOrg" value="인천소방학교 지휘역량강화센터"></label></div></div></details>
      <p class="muted small">강의 한 편의 기본 뼈대 10장이 깔립니다. 내용 구성부터 그림·출처 확인까지 맡기려면 Claude 에게 “TAESTEP 으로 ○○ 교안 만들어 줘”라고 요청하세요.</p>
      <div class="row end"><button class="btn ghost" id="mClose">취소</button><button class="btn pri" id="mOk">만들기</button></div>`);
    sh.querySelector('#mClose').onclick = close;
    sh.querySelector('#mOk').onclick = async () => {
      const title = sh.querySelector('#nTitle').value.trim(); if (!title) { sh.querySelector('#nTitle').focus(); return; }
      const d = skeleton(title, { theme: sh.querySelector('#nTheme').value, audience: sh.querySelector('#nAud').value.trim(), minutes: +sh.querySelector('#nMin').value || 0, presenter: sh.querySelector('#nWho').value.trim(), org: sh.querySelector('#nOrg').value.trim() });
      d.id = await freeId(title); await TSStore.draftPut(d); location.href = 'studio.html?deck=' + encodeURIComponent(d.id);
    };
  };
  /* 관리자: GitHub 저장소 링크 복사 · 열기 */
  $('btRepo').onclick = () => {
    const c = TSStore.repo(), url = `https://github.com/${c.owner}/${c.repo}`, up = `${url}/upload/${encodeURIComponent(c.branch || 'main')}`;
    const copy = async t => { try { await navigator.clipboard.writeText(t); return true; } catch (e) { const a = document.createElement('textarea'); a.value = t; a.setAttribute('readonly', ''); a.style.cssText = 'position:fixed;top:0;left:0;opacity:0'; document.body.appendChild(a); a.select(); let ok = false; try { ok = document.execCommand('copy'); } catch (e2) { } a.remove(); return ok; } };
    const sh = modal(`<h3>GitHub 저장소</h3><p class="muted">교안이 저장되는 곳입니다.</p><input class="repo-url" readonly value="${E(url)}" aria-label="저장소 주소"><div class="xlist"><button data-r="copy"><b>링크 복사</b><small>저장소 주소를 복사합니다</small></button><button data-r="open"><b>저장소 열기</b><small>새 창에서 GitHub 저장소를 엽니다</small></button><button data-r="up"><b>파일 올리기 화면 열기</b><small>GitHub 의 [Upload files] 화면을 바로 엽니다 — 공개 저장소라 올린 파일은 누구나 볼 수 있습니다</small></button></div><div class="row end"><button class="btn ghost" id="mClose">닫기</button></div>`);
    sh.querySelector('#mClose').onclick = close; const inp = sh.querySelector('.repo-url'); inp.onfocus = () => inp.select();
    sh.querySelector('.xlist').onclick = async e => { const b = e.target.closest('[data-r]'); if (!b) return; const k = b.dataset.r;
      if (k === 'copy') { const ok = await copy(url); if (ok) { close(); toast('저장소 링크를 복사했습니다', false, 3000); } else { inp.focus(); inp.select(); toast('자동으로 복사하지 못했습니다 — 주소를 길게 눌러 복사해 주세요', true, 6000); } return; }
      window.open(k === 'up' ? up : url, '_blank', 'noopener'); close(); };
  };
  $('btGh').onclick = () => {
    const c = TSStore.repo();
    const sh = modal(`<h3>GitHub 연결</h3><p class="muted">편집한 교안은 GitHub 저장소 <b>${E(c.owner)}/${E(c.repo)}</b> 에 저장됩니다. ${c.token ? '이 기기는 <b>연결되어 있습니다</b>.' : '이 기기는 아직 연결되지 않았습니다.'}</p>
      <label class="f"><span>토큰 ${c.token ? '<small>바꿀 때만 입력</small>' : ''}</span><input id="tk" type="text" class="tk-mask" placeholder="github_pat_…" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" data-lpignore="true" data-1p-ignore></label>
      <p class="muted small">토큰은 이 기기에만 보관됩니다.</p><details class="pf"><summary>토큰이 없으면 — 만드는 곳</summary><div class="pf-in"><p class="muted small">github.com/settings/personal-access-tokens/new → 저장소 ${E(c.repo)} 선택 → Contents: Read and write</p></div></details>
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
      ${ios ? `<h4>아이폰 · 아이패드</h4>${li(['<b>사파리(Safari)</b>로 이 주소를 엽니다 (카카오톡 · 네이버 앱 안의 화면에서는 설치되지 않습니다)', '아래쪽(또는 위쪽)의 <b>공유</b> 단추 ⬆︎ 를 누릅니다', '<b>홈 화면에 추가</b> → <b>추가</b>'])}` : android ? `<h4>안드로이드</h4>${li(['<b>크롬</b> 또는 <b>삼성 인터넷</b>으로 이 주소를 엽니다', '오른쪽 위 <b>⋮</b>(삼성 인터넷은 아래 <b>≡</b>) 를 누릅니다', '<b>앱 설치</b> 또는 <b>홈 화면에 추가</b>'])}` : `<h4>컴퓨터 (크롬 · 엣지)</h4>${li(['주소창 오른쪽 끝의 <b>설치</b> 아이콘(모니터에 ↓ 모양)을 누릅니다', '보이지 않으면 오른쪽 위 <b>⋮</b> → <b>캐스트, 저장, 공유</b> → <b>페이지를 앱으로 설치</b> (엣지: <b>앱</b> → <b>이 사이트를 앱으로 설치</b>)', '설치 뒤에는 시작 메뉴 · 작업 표시줄에 고정해 두면 편합니다'])}<details class="pf"><summary>휴대폰에 설치하려면</summary><div class="pf-in"><p class="muted small">아이폰은 사파리의 공유 → 홈 화면에 추가, 안드로이드는 크롬의 ⋮ → 앱 설치 입니다. 휴대폰에서 이 화면을 열면 그 기기에 맞는 방법이 나옵니다.</p></div></details>`}
      <details class="pf"><summary>알아 둘 것<small>비밀번호 · 오프라인 · 새 판</small></summary><div class="pf-in"><ul class="hm-notes"><li>설치한 앱은 기기마다 따로입니다. <b>관리자 비밀번호와 GitHub 연결은 그 기기에서 한 번씩 다시</b> 넣어야 합니다(아이폰은 사파리와 설치한 앱도 서로 따로입니다).</li><li>인터넷이 없는 곳에서 발표하려면, 미리 교안의 <b>⋯ → 이 기기에 담기</b> 를 눌러 두세요. 영상은 인터넷이 있어야 나옵니다.</li><li>앱은 열 때마다 최신으로 바뀝니다. 따로 업데이트하지 않아도 됩니다.</li></ul></div></details>
      <div class="row end"><button class="btn pri" id="mClose">확인</button></div>`); sh.querySelector('#mClose').onclick = close; };
  $('btInstall').onclick = install; $('lnInstall').onclick = install;
  /* 인터넷이 끊겼을 때의 안내 */
  const net = () => { const o = $('offNote'); o.hidden = navigator.onLine !== false; o.textContent = '인터넷에 연결되어 있지 않습니다 — 이 기기에 담아 둔 교안만 발표할 수 있고, 저장은 연결된 뒤에 됩니다.'; }; addEventListener('online', net); addEventListener('offline', net); net();
  /* 다른 화면의 「바로 찾기 → 새 교안」으로 왔을 때 창을 바로 연다 */
  if (/[?&]new=1\b/.test(location.search)) { history.replaceState(null, '', './#slides'); Promise.resolve(TSAccess.ready).then(() => { if (!TSAccess.isGuest) setTimeout(() => $('btNew').click(), 60); }); }
})();
