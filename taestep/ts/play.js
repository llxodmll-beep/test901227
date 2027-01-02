/* TAESTEP 발표 화면
   play.html?deck=<이름>            발표
   play.html?deck=<이름>&view=presenter   발표자 화면 (노트 · 다음 장 · 시계) — 발표 창과 서로 따라감
   play.html?deck=<이름>&print=1    PDF 로 인쇄 */
'use strict';
(async () => {
  const $ = id => document.getElementById(id);
  const q = new URLSearchParams(location.search); const id = q.get('deck') || '';
  const ALONE = !!window.TS_DECK, EMBED = !!q.get('embed') && window.parent !== window; // 단독 HTML · 편집 화면 안에서 띄운 발표
  const deck = window.TS_DECK || (id ? await TSStore.load(id) : null);
  /* 볼 수 없는 교안의 안내 화면: 게스트에게 메뉴 줄 */
  const menuBar = async () => { if (ALONE || EMBED || typeof TSAccess === 'undefined') return; await TSAccess.ready; if (TSAccess.isGuest) TSAccess.guestBar({ cur: 'deck', title: '발표' }); };
  const drone = id === '현장지휘관의 두 번째 눈 드론 활용 전략';
  if (drone && !deck?.locked && (!Array.isArray(deck?.slides) || !deck.slides.length)) {
    const empty = Array.isArray(deck?.slides);
    document.body.innerHTML = `<div class="empty-page"><h1>${empty ? '발표할 슬라이드가 없습니다' : '교안을 불러오지 못했습니다'}</h1><p>${empty ? '목록에서 다른 교안을 선택하세요.' : '연결 상태를 확인하고 다시 시도하세요.'}</p><button class="btn pri">다시 시도</button> <a href="./#slides">목록으로</a></div>`;
    document.querySelector('button').onclick = () => location.reload(); menuBar();
    return;
  }
  if (deck && deck.locked) { document.body.innerHTML = '<div class="empty-page"><h1>잠긴 폴더의 교안입니다</h1><p>내용이 암호화되어 있어 관리자만 열 수 있습니다.</p><p class="row" style="justify-content:center;gap:10px"><button class="btn pri" id="gIn">관리자로 들어가기</button><a class="btn ghost" href="./#slides">목록으로</a></p></div>'; document.getElementById('gIn').onclick = () => TSAccess.askLogin(() => location.reload()); menuBar(); return; }
  if (!deck || !Array.isArray(deck.slides) || !deck.slides.length) { await TSStore.lost(id, 'play.html'); menuBar(); return; }
  /* 보기 전용(게스트): 발표만. 잠근 폴더의 교안과 인쇄(PDF · 유인물)는 관리자만 */
  if (!ALONE && typeof TSAccess !== 'undefined') { await TSAccess.ready; if (TSAccess.isGuest && (!TSAccess.guestCan(deck.folder) || q.get('print'))) { const why = TSAccess.isLocked(deck.folder) ? '잠긴 폴더의 교안입니다' : !TSAccess.guestCan(deck.folder) ? '게스트에게 공유되지 않은 교안입니다' : '인쇄 · PDF 내보내기는 관리자만 할 수 있습니다';
    document.body.innerHTML = `<div class="empty-page"><h1>${why}</h1><p>지금은 보기 전용(게스트)입니다.</p><p class="row" style="justify-content:center;gap:10px"><button class="btn pri" id="gIn">관리자로 들어가기</button><a class="btn ghost" href="./#slides">목록으로</a></p></div>`; document.getElementById('gIn').onclick = () => TSAccess.askLogin(() => location.reload()); menuBar(); return; } }
  document.title = deck.title + ' — TAESTEP';
  /* 첫 화면의 '최근 연 교안' */
  if (!ALONE && !EMBED && id) { try { const r = JSON.parse(localStorage.getItem('taestep:recent') || '[]').filter(x => x !== id); r.unshift(id); localStorage.setItem('taestep:recent', JSON.stringify(r.slice(0, 12))); } catch (e) { } }
  const S = deck.slides, N = S.length;
  /* 갈림길의 결과 장(of = 갈라져 나온 장의 id · 2026-12-27): 쪽 번호는 갈라진 장의 번호를 그대로 쓰고 전체 쪽수에 넣지 않는다 — 고른 자리에서 상황이 이어지는 것으로 보이게 */
  const OF = i => S[i].of ? S.findIndex(x => x.id === S[i].of) : -1, AX = S.map((s, i) => i).filter(i => S[i].apx), NO = i => S[i].apx ? '부록 ' + (AX.indexOf(i) + 1) : (OF(i) >= 0 ? OF(i) : i) + 1, NT = S.filter((s, i) => OF(i) < 0 && !s.apx).length; // apx = 맨 뒤에 숨겨 둔 부록(2026-12-28): 쪽수에 넣지 않고 「부록 1」로 부른다
  const ch = 'BroadcastChannel' in window && !ALONE ? new BroadcastChannel('taestep:' + id) : null;
  const back = () => { if (ALONE) return; if (EMBED) return parent.postMessage({ type: 'taestep-play-close', slide: cur + 1 }, location.origin); const u = q.get('from') === 'studio' ? `studio.html?deck=${encodeURIComponent(id)}${location.hash}` : './#slides'; if (window.TSLeave) TSLeave(u); else location.href = u; };
  let cur = -1, step = 0, ended = false;

  /* ---------- PDF 인쇄 ---------- */
  if (q.get('print')) {
    const notes = q.get('print') === 'notes'; document.body.className = notes ? 'ts-handout' : 'ts-print'; document.body.innerHTML = '';
    const st = document.createElement('style'); st.textContent = notes ? '@page { size: A4 portrait; margin: 0; }' : '@page { size: 1920px 1080px; margin: 0; }'; document.head.appendChild(st);
    const P = S.map((s, i) => ({ s, i })).filter(o => !o.s.hidden); // 숨긴 장은 인쇄하지 않는다
    if (notes) P.forEach(({ s, i }) => { const pg = document.createElement('section'); pg.className = 'ho-page'; pg.innerHTML = `<header><b>${TS.E(deck.title || '')}</b><span>${i + 1} / ${N}${s.time ? ' · ' + TS.E(s.time) : ''}</span></header><div class="ho-pic"></div><h4>발표 노트</h4><div class="ho-notes">${TS.E(s.notes || '(노트 없음)')}</div>`; document.body.appendChild(pg); const h = pg.querySelector('.ho-pic'); const el = TS.slideEl(deck, s, i, N); h.appendChild(el); TS.fit(el); el.style.zoom = h.clientWidth / 1920; });
    else P.forEach(({ s, i }) => { const el = TS.slideEl(deck, s, i, N); document.body.appendChild(el); TS.fit(el); });
    const imgs = [...new Set(S.flatMap(s => [s.bg && s.bg.src, s.image && s.image.src]).filter(x => x && !TS.isVideo(x)))];
    await Promise.all(imgs.map(src => new Promise(r => { const im = new Image(); im.onload = im.onerror = r; im.src = src; })));
    if (document.fonts && document.fonts.ready) await document.fonts.ready;
    setTimeout(() => window.print(), 400); return;
  }

  /* ---------- 발표자 화면 ---------- */
  /* ---------- 안쪽 접기(2026-12-28 사용자 요청) ----------
     노트에서 출처 · 그림 · 디자인처럼 말하지 않는 메모는 한 묶음으로 접어, 말할 내용이 먼저 보이게 한다. 확인 필요 · 주의 · 멘트는 접지 않는다.
     묶음은 다음 [제목]이나 빈 줄에서 끝난다(뒤에 이어지는 말할 내용을 함께 숨기지 않으려고). 기억은 이 기기의 taestep:fold:notes */
  const CHV = '<svg class="fv" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>'; let nf = {}; try { nf = JSON.parse(localStorage.getItem('taestep:fold:notes')) || {}; } catch (e) { }
  const nfSet = (k, v) => { nf[k] = v ? 1 : 0; try { localStorage.setItem('taestep:fold:notes', JSON.stringify(nf)); } catch (e) { } };
  const SRC = /^\s*\[\s*(?:(?:사진|사례|그림|영상)?\s*출처|근거|그림|사진|바탕|디자인|배경|원본|표지|보완|미니어처 판|검색 요약|확인 범위|V\d)/;
  const noteCut = t => { const out = []; let on = false, g = null; String(t || '').split('\n').forEach(l => { if (/^\s*\[/.test(l)) on = SRC.test(l); else if (!l.trim() || /^\s*[▶▷]/.test(l)) on = false; if (!g || g.src !== on && (on || l.trim())) out.push(g = { src: on, L: [] }); g.L.push(l); });
    return out.some(x => !x.src && x.L.some(l => l.trim())) ? out : [{ src: false, L: String(t || '').split('\n') }]; }; // 온통 메모뿐이면 접지 않는다
  const noteFold = (L, moved) => { const d = document.createElement('details'), m = document.createElement('summary'), n = L.filter(l => l.trim()).length; d.className = 'nt-src'; d.open = !!nf.src; m.innerHTML = CHV + `<span>출처 · 제작 메모</span><small>${n}줄</small>`;
    m.onclick = e => { nfSet('src', !d.open); if (e.detail) m.blur(); }; d.addEventListener('toggle', () => moved && moved()); d.append(m); return d; };
  const keyFold = e => (e.key === ' ' || e.key === 'Enter') && e.target.closest && e.target.closest('.nt-src > summary, .pv-fd, #endScr button'); // 접는 제목에 초점이 있으면 글쇠를 장 넘기기로 쓰지 않는다
  if (q.get('view') === 'presenter') {
    document.body.className = 'presenter';
    document.body.innerHTML = `<div class="pv"><div class="pv-top"><b>${TS.E(deck.title)}</b><span id="pvPage"></span><span class="sp"></span><span id="pvTimer" title="누르면 0으로">00:00</span><span id="pvClock"></span></div>
      <div class="pv-main"><div class="pv-cur"><div id="pvCur"></div></div><div class="pv-side"><div class="pv-label"><button type="button" class="pv-fd" data-k="next">${CHV}<span>다음 장</span></button></div><div id="pvNext"></div><div class="pv-label">발표 노트</div><div id="pvNotes"></div></div></div>
      <div class="pv-bar"><button id="pvPrev">◀ 이전</button><button id="pvNextBtn" class="pri">다음 ▶</button></div></div>`;
    let t0 = 0;
    /* 노트 자동 이동: 줄 맨 앞의 '클릭 1' · '(클릭 1)' · '▶ [클릭 2~4]' · '클릭①' 을 지금 클릭 수와 맞춰 그 대목을 밝히고 위로 올린다.
       '클릭 3번'은 횟수라 뺀다. 표시가 없는 노트는 맨 위에서 그대로 둔다. 같은 대목 안에서는 손으로 내린 자리를 건드리지 않는다. */
    const num = v => /\d/.test(v) ? +v : v.charCodeAt(0) - 0x245F; // ① = 1
    const CUE = /^\s*(?:[▶▷•·-]\s*)?[\[(【]?\s*클릭\s*(\d+|[①-⑳])(?:\s*[~∼–-]\s*(\d+|[①-⑳]))?(?![\d~]|\s*번)/, HEAD = /^\s*(?:$|[▶▷\[])/;
    let nCur = -1, nHit = null, cues = [];
    const toHit = behavior => { const box = $('pvNotes'); box.scrollTo({ top: nHit ? nHit.el.offsetTop - box.offsetTop - 10 : 0, behavior }); };
    const notesTo = (cur, step) => {
      const box = $('pvNotes');
      if (cur !== nCur) {
        nCur = cur; nHit = null; cues = []; box.textContent = ''; box.scrollTop = 0; let blk = null;
        noteCut(S[cur].notes || '(노트 없음)').forEach(g => { const to = g.src ? noteFold(g.L) : box; if (g.src) box.appendChild(to); blk = null; g.L.forEach(l => {
          const m = CUE.exec(l); if (m || HEAD.test(l) || !blk) { blk = document.createElement('div'); blk.className = 'pv-n'; to.appendChild(blk); if (m) cues.push({ at: num(m[1]), el: blk }); } else blk.append('\n');
          blk.append(l || '\u00a0');
        }); });
      }
      const hit = step ? cues.filter(c => c.at <= step).reduce((a, c) => !a || c.at > a.at ? c : a, null) : null; if (hit === nHit) return;
      if (nHit) nHit.el.classList.remove('on'); nHit = hit;
      if (hit) hit.el.classList.add('on');
      toHit('smooth');
    };
    const reHit = () => { if (nHit) toHit('auto'); }; addEventListener('resize', reHit); if (document.fonts) { document.fonts.ready.then(reHit); document.fonts.addEventListener('loadingdone', reHit); } // 글꼴이 늦게 들어오거나 창 크기가 바뀌면 줄이 달라진다
    /* 미리보기: 지금 장은 누른 만큼만, 다음 장은 끝까지 누른 모습(사라질 요소는 뺌) — 나왔다 사라지는 요소끼리 겹쳐 보이지 않게 */
    const only = (el, step) => el.querySelectorAll('[data-step], [data-exit]').forEach(x => { if (+x.dataset.step > step || +x.dataset.exit <= step) x.style.visibility = 'hidden'; });
    let last = [0, 0]; const draw = (cur, step) => { last = [cur, step];
      only(TS.thumb(deck, S[cur], cur, N, $('pvCur')), step || 0);
      if (cur + 1 < N) only(TS.thumb(deck, S[cur + 1], cur + 1, N, $('pvNext')), Infinity); else $('pvNext').innerHTML = '<div class="pv-end">마지막 장입니다</div>';
      notesTo(cur, step); $('pvPage').textContent = `${NO(cur)} / ${NT}` + (step ? ` · ${step}번째 클릭` : '');
    };
    const nextFold = () => { const on = nf.next !== 0; $('pvNext').hidden = !on; document.querySelector('.pv-side').classList.toggle('no-next', !on); document.querySelector('.pv-fd').setAttribute('aria-expanded', on); };
    document.querySelector('.pv-fd').onclick = e => { nfSet('next', nf.next === 0); nextFold(); draw(...last); reHit(); if (e.detail) e.currentTarget.blur(); }; nextFold();
    draw(0, 0);
    if (ch) { ch.onmessage = e => { const m = e.data || {}; if (m.type === 'state') { if (!t0 && (m.cur || m.step)) t0 = Date.now(); draw(m.cur, m.step); } }; ch.postMessage({ type: 'hello' }); }
    const cmd = c => { if (!t0) t0 = Date.now(); if (ch) ch.postMessage({ type: 'cmd', cmd: c }); };
    $('pvPrev').onclick = () => cmd('prev'); $('pvNextBtn').onclick = () => cmd('next'); $('pvTimer').onclick = () => { t0 = Date.now(); };
    addEventListener('keydown', e => { if (keyFold(e)) return; if (['ArrowRight', 'PageDown', ' ', 'Enter'].includes(e.key)) { e.preventDefault(); cmd('next'); } else if (['ArrowLeft', 'PageUp', 'Backspace'].includes(e.key)) { e.preventDefault(); cmd('prev'); } });
    setInterval(() => { const d = new Date(); $('pvClock').textContent = d.toTimeString().slice(0, 5); const s = t0 ? Math.floor((Date.now() - t0) / 1000) : 0; $('pvTimer').textContent = TS.pad(Math.floor(s / 60)) + ':' + TS.pad(s % 60); }, 500);
    return;
  }

  /* ---------- 발표 ---------- */
  const noteShow = t => { const b = $('notesText'); b.textContent = ''; b.parentNode.scrollTop = 0; noteCut(t || '(노트 없음)').forEach(g => { const x = g.L.join('\n'); if (!g.src) { const d = document.createElement('div'); d.textContent = x; b.append(d); } else { const f = noteFold(g.L, () => push()), d = document.createElement('div'); d.textContent = x; f.append(d); b.append(f); } }); };
  const stage = $('stage'), wrap = $('wrap'); if (deck.fxLite) stage.classList.add('fx-lite'); if (deck.lite) stage.classList.add('lite'); /* 가볍게 보기(교안 설정 lite · 2026-12-31): 카드 뒤 흐림을 빼고, 큰 빛 번짐 · 글자 숨쉬기를 멈춘 채 둔다 — 느린 컴퓨터에서 끊기던 것 */ // 가벼운 효과(교안 설정 fxLite): 불빛 · 경광등을 화면과 섞지 않고 위에 얹어 그린다
  stage.addEventListener('error', ({target: media}) => {
    if (media.matches('video.ts-vid:not([loop])[poster]')) {
      const img = new Image();
      img.className = 'ts-img'; img.alt = ''; img.style.cssText = media.style.cssText;
      img.src = media.poster; media.replaceWith(img);
      return;
    }
    if (!drone) return;
    if (!media.matches('img.ts-img, video') || !media.src) return;
    const slide = media.closest('[data-index]');
    if (!slide || slide.querySelector('.media-retry')) return;
    const retry = document.createElement('button');
    retry.className = 'media-retry';
    retry.style.cssText = 'position:absolute;bottom:24px;left:50%;transform:translateX(-50%);z-index:9999;background:#101720;color:white;border:1px solid #899CAA;padding:14px 24px;font-size:28px;pointer-events:auto;cursor:pointer';
    retry.textContent = (media.matches('video') ? '영상' : '이미지') + ' 로드 실패 · 다시 시도';
    retry.onclick = e => {
      e.stopPropagation();
      retry.remove();
      if (media.matches('video')) media.load();
      else media.src = media.src;
    };
    slide.appendChild(retry);
  }, true);
  if (q.get('motion') === '0') stage.classList.add('no-motion');
  const motion = !stage.classList.contains('no-motion') && !matchMedia('(prefers-reduced-motion: reduce)').matches;
  /* 첫 장이 그림까지 준비된 뒤에 보인다(회색 빈 화면이 번쩍이지 않게). 그동안 다른 장의 그림은 뒤로 미뤄 첫 장이 회선을 먼저 쓴다 */
  const at0 = Math.min(N, Math.max(1, parseInt(location.hash.slice(1), 10) || 1)) - 1; stage.classList.add('opening');
  /* 장은 필요할 때 만든다(2026-12-27): 60여 장을 모두 그린 뒤에 열려 느린 기기에서 3~4초 걸렸다. 첫 장만 만들어 바로 열고, 나머지는 fill() 이 가까운 장부터 틈틈이 채운다.
     els[i] 를 읽으면 그 자리에서 만들어지므로 쓰는 쪽은 전과 같다. 만들어진 것만 볼 때는 made 를 쓴다 */
  const made = new Array(N).fill(null), els = new Array(N);
  const make = i => { const el = TS.slideEl(deck, S[i], i, N, { motion }); if (i === at0) el.classList.add('near'); else el.querySelectorAll('img').forEach(m => { m.fetchPriority = 'low'; });
    made[i] = el; let nx = null; for (let j = i + 1; j < N && !nx; j++) nx = made[j]; stage.insertBefore(el, nx); STILL.lay(el); TS.fit(el); if (document.fonts && document.fonts.status === 'loading') document.fonts.ready.then(() => TS.fit(el)); /* 글꼴이 늦게 오면 넘침을 다시 잰다 */ return el; };
  S.forEach((s, i) => Object.defineProperty(els, i, { get: () => made[i] || make(i), enumerable: true }));
  const fill = () => { let t = 0; const idle = window.requestIdleCallback ? f => requestIdleCallback(f, { timeout: 700 }) : f => setTimeout(f, 60);
    const near = () => { for (let d = 1; d < N; d++) { if (cur + d < N && !made[cur + d]) return cur + d; if (d < 3 && cur - d >= 0 && !made[cur - d]) return cur - d; } return made.findIndex(x => !x); };
    const go = () => { const i = near(); if (i < 0) return; make(i); clearTimeout(t); t = setTimeout(() => idle(go), 30); }; idle(go); };
  /* ---------- 영상 미리 받기(2026-12-14) ----------
     장을 넘긴 순간부터 영상을 받으면 인터넷이 느릴 때 멈칫거린다. 그래서 지금 장을 보여 주는 동안 **남는 회선으로** 다음 장(· 그다음 장 · 앞 장)의 영상을
     통째로 받아 두고(같은 사이트의 24MB 이하 파일), 받아 둔 것(blob)으로 튼다 — 넘기자마자 바로 돌고, 도는 중에 멈추지 않고, 되풀이할 때도 다시 받지 않는다.
     · 지금 장의 영상이 먼저다: 지금 장 영상이 넉넉히 받아졌을 때만(readyState 4) 미리 받기를 시작하고, 한 번에 하나만 받는다.
       장을 넘겼는데 그 장 영상이 아직 준비되지 않았으면 미리 받던 것을 멈추고 회선을 그 장에 내준다. (처음에 이렇게 하지 않았더니 느린 회선에서 오히려 더 멈췄다)
     · 받지 못했거나 큰 영상은 전처럼 그대로 튼다. 데이터 절약 모드 · 2G 에서는 미리 받지 않는다.
     · 받아 둔 양이 한도(PC 120MB · 휴대전화 48MB)를 넘으면 지금 장에서 먼 것부터 버린다(그 영상은 원래 주소로 되돌린다).
     · 영상의 머리 정보는 전처럼 교안을 열 때 모두 받아 둔다(preload metadata). 이것을 미루면(none) 느린 회선에서 장을 넘길 때 시작이 10초 넘게 늦어졌다 — 미루지 않는다. */
  /* 배경 영상 밑의 정지 그림: 그림은 늘 깔아 두고, 영상이 실제로 돌기 시작한 뒤에 그 위로 옅게 나타난다 — 영상이 시작되거나 받아 둔 것으로 갈아 끼우는 순간 배경이 비던 것을 막는다. 영상이 안 나오면 그림이 그대로 남는다 */
  const STILL = (() => {
    const lay = el => el.querySelectorAll('.ts-bg video[poster], video.ts-vid[poster]').forEach(v => { if ((v.closest('[data-step]') && !v.loop) || /\.webm(\?|$)/i.test(v.getAttribute('src') || '')) return; // webm 은 바탕이 비치는 영상일 수 있어 밑에 깔지 않는다 · // 클릭으로 처음부터 도는 영상은 그대로
      const el2 = v.classList.contains('ts-vid'), i = document.createElement('img'); i.src = v.poster; i.alt = ''; i.draggable = false; i.decoding = 'sync'; i.className = (el2 ? 'ts-img ' : '') + 'ts-still';
      if (el2) { i.style.cssText = v.style.cssText; i.style.background = 'none'; } else i.style.objectPosition = v.style.objectPosition; v.before(i); v._still = i; v.classList.add('ts-over'); });
    const wait = v => { const i = v._still; if (!i) return; const k = v._sk = (v._sk || 0) + 1; v.classList.remove('on'); const done = () => { if (v._sk === k) v.classList.add('on'); };
      /* 첫 장면이 나왔다고 해도 화면에는 조금 늦게 얹힐 수 있다 — 실제로 0.5초 넘게 돌고 있는 것을 본 뒤에 보인다 */
      let n = 0, t = 0; const seen = () => { if (v._sk !== k) return; const now = performance.now(); t = t || now; if (++n >= 6 && now - t > 600) return done(); again(); };
      const again = () => { if (v.requestVideoFrameCallback) v.requestVideoFrameCallback(seen); else v.addEventListener('timeupdate', seen, { once: true }); }; if (!v.requestVideoFrameCallback) n = 3; again(); };
    return { wait, lay };
  })();
  const VW = (() => {
    const con = navigator.connection || {}, off = !!con.saveData || /(^|-)2g$/.test(con.effectiveType || ''), small = matchMedia('(pointer: coarse)').matches || (navigator.deviceMemory || 8) <= 4;
    const MAX = 24e6, KEEP = small ? 48e6 : 120e6, C = new Map(); let ctl = null, busy = '', timer = 0;
    const key = u => { try { const x = new URL(u, location.href); if (x.origin !== location.origin || /\/bigvideo\//.test(x.pathname)) return ''; x.hash = ''; return x.href; } catch (e) { return ''; } };
    const src0 = v => v.dataset.src0 || v.getAttribute('src') || '';
    const vidsOf = i => els[i] ? [...els[i].querySelectorAll('.ts-bg video, video.ts-vid')] : [];
    const urlsOf = i => { const out = vidsOf(i).filter(v => v.loop || v.dataset.loopat || v.closest('[data-orbit]')).map(src0); ((S[i] || {}).els || []).forEach(e => { if (e && e.type === 'embed' && e.url && TS.isVideo(e.url)) out.push(e.url); }); return out.map(key).filter(Boolean); };
    const trim = () => { let sum = 0; C.forEach(c => { sum += c.size || 0; }); if (sum <= KEEP) return; const used = new Set(); for (let i = Math.max(0, cur - 2); i <= Math.min(els.length - 1, cur + 2); i++) urlsOf(i).forEach(k => used.add(k));
      [...C.entries()].filter(([k, c]) => c.st === 'ok' && !used.has(k)).sort((a, b) => a[1].at - b[1].at).forEach(([k, c]) => { if (sum <= KEEP) return; stage.querySelectorAll('video').forEach(v => { if (v.dataset.src0 && key(v.dataset.src0) === k) { v.pause(); v.preload = 'metadata'; v.src = v.dataset.src0; delete v.dataset.src0; } }); try { URL.revokeObjectURL(c.blob); } catch (e) { } sum -= c.size; C.delete(k); }); };
    /* 받아 둔 것이 있으면 그 장의 영상을 그것으로 바꾼다. 이미 잘 돌고 있는 영상은 건드리지 않는다(처음으로 튀지 않게) */
    const apply = i => vidsOf(i).forEach(v => { const o = src0(v), c = C.get(key(o)); if (!c || c.st !== 'ok' || v.dataset.src0) return; c.at = Date.now(); const act = i === cur; if (act && !v.paused && v.readyState >= 3 && v.currentTime > .2) return; v.dataset.src0 = o; v.preload = 'auto'; STILL.wait(v); v.src = c.blob; if (act && v.dataset.so !== '0') { const pl = v.play(); if (pl && pl.catch) pl.catch(() => { }); } });
    /* 지금 장의 영상이 넉넉한가 — 받아 둔 것으로 돌고 있거나, 브라우저가 "끝까지 끊김 없이 틀 수 있다"고 본 상태 */
    const comfy = () => vidsOf(cur).every(v => v.dataset.src0 || !src0(v) || v.readyState === 4) && ![...stage.querySelectorAll('.ts-slide.is-active .ts-embed video')].some(v => !v.paused && v.readyState < 4 && !/^blob:/.test(v.currentSrc));
    const next = () => { for (const i of [cur + 1, cur + 2, cur - 1, cur]) { if (i < 0 || i >= els.length) continue; for (const k of urlsOf(i)) if (!C.has(k)) return k; } return ''; };
    const pump = () => { clearTimeout(timer); if (off || ctl) return; const k = next(); if (!k) return; if (document.hidden || !comfy()) { timer = setTimeout(pump, 800); return; }
      const c = { st: 'load', at: Date.now(), size: 0 }; C.set(k, c); ctl = new AbortController(); busy = k;
      fetch(k, { signal: ctl.signal, cache: 'no-store' /* 브라우저 저장소를 거치지 않는다 — 같은 주소를 영상 요소가 함께 받을 때 서로 기다리느라 멈추는 일이 없게 */ }).then(r => { if (!r.ok || (+r.headers.get('content-length') || 0) > MAX) { c.st = 'no'; ctl.abort(); throw 0; } return r.blob(); }).then(b => { if (!b.size || b.size > MAX) { c.st = 'no'; throw 0; } c.blob = URL.createObjectURL(b); c.size = b.size; c.st = 'ok'; trim(); for (let i = Math.max(0, cur - 2); i <= Math.min(els.length - 1, cur + 2); i++) apply(i); })
        .catch(() => { if (c.st === 'load') C.delete(k); /* 멈춘 것은 나중에 다시 받는다. 못 받는 것(no)은 다시 받지 않는다 */ }).then(() => { ctl = null; busy = ''; timer = setTimeout(pump, 150); }); };
    /* 장을 넘겼을 때: 받아 둔 것으로 바꾸고, 이 장 영상이 아직이면 미리 받던 것을 멈춘다 */
    const enter = n => { apply(n); if (ctl && vidsOf(n).some(v => !v.dataset.src0 && src0(v))) ctl.abort(); clearTimeout(timer); timer = setTimeout(pump, 900); };
    const blobOf = u => { const c = C.get(key(u)); return c && c.st === 'ok' ? c.blob : ''; };
    return { enter, blobOf, stat: () => [...C.values()].map(c => c.st + ':' + c.size) };
  })();
  const fitAll = () => made.forEach(el => { if (el) TS.fit(el); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitAll);
  /* ---------- 휴대폰 세로 「읽기 보기」(2026-12-26) ----------
     세로로 들면 장이 폭 390px 로 줄어 24 크기 글씨가 5px 이 된다. 그래서 위에는 그림, 아래에는 지금 나와 있는 글을 휴대폰 글씨로 다시 보여 준다.
     글은 장의 요소에서 그때그때 뽑으므로 교안을 고치면 함께 바뀐다. 모든 교안에 켜져 있고(2026-12-26 사용자 결정) 교안에 portrait: 'off' 를 넣으면 끈다. portrait: 'read' 는 숫자만 있는 칸을 배점(7 → 7점)으로 읽는다는 표시. 장의 pv = 세로에서 보여 줄 그림 폭(오른쪽 글 판을 뺀다), 요소의 rd: 0 = 읽기 글에서 뺀다, rk = 읽는 차례(음수는 앞, 양수는 뒤). */
  const RD = (() => {
    if (deck.portrait === 'off' || EMBED) return { on: () => false, paint() { }, k: () => 0 };
    const mq = matchMedia('(orientation: portrait) and (max-width: 760px)'); let box = null, list = null, sig = '';
    const seen = e => !e.hide && e.rd !== 0 && (+e.step || 0) <= step && !(+e.exit && e.exitAnim !== 'under' && step >= +e.exit) && !(+e.rdx && step >= +e.rdx);
    const SCORE = deck.portrait === 'read', frag = h => { const t = document.createElement('template'); t.innerHTML = String(h || ''); t.content.querySelectorAll('svg, style, script').forEach(x => x.remove()); return t.content; };
    const plain = h => frag(String(h || '').replace(/<br\b[^>]*>/gi, ' ').replace(/<\/(div|p|li|tr|td|th)>/gi, ' $&')).textContent.replace(/\s+/g, ' ').trim();
    /* 표: 한 줄 = 한 묶음. 첫 칸을 굵게, 나머지는 머리글과 함께 */
    const esc = t => TS.E(String(t == null ? '' : t)), star = t => esc(t).replace(/\*([^*\n]+)\*/g, '<b>$1</b>').replace(/\n/g, '<br>');
    const rowsOf = (rows, head, base, cell) => { const H = head ? rows[0] : null, B = head ? rows.slice(1) : rows, h = (base.b - base.y) / Math.max(1, B.length); return B.map((c, i) => ({ e: { ...base.e, type: 'text', html: '<b>' + cell(c[0]) + '</b>' + c.slice(1).map((v, k) => plain(cell(v)) ? '<br>' + (H && c.length > 2 && plain(cell(H[k + 1])) ? cell(H[k + 1]) + ': ' : '') + cell(v) : '').join('') }, x: base.x, r: base.r, y: base.y + i * h, b: base.y + (i + 1) * h - 1, fs: 28, row: 1 })); };
    const KID = new WeakMap(); /* 요소 하나 → 읽을 글(들). 한 번만 뽑아 둔다 */
    const read = e => { if (KID.has(e)) return KID.get(e); const o = { e, x: +e.x || 0, y: +e.y || 0, r: (+e.x || 0) + (+e.w || 0), b: (+e.y || 0) + (+e.h || 0), fs: +e.fs || 30 }; let out = [];
      /* rdh: 휴대폰 읽기 글에서만 쓰는 줄바꿈. 편집에서 본문을 고쳐 글이 달라졌으면 쓰지 않는다 */
      if (e.rdh && [e.rdh, e.html].map(h => plain(h).replace(/[\s·]/g, '')).every((t, i, z) => t === z[0])) o.e = { ...e, html: e.rdh };
      if (e.type === 'text' || e.type === 'shape') out = [o];
      else if (e.type === 'table' && Array.isArray(e.rows) && e.rows.length) out = rowsOf(e.rows, e.head !== false && e.rows.length > 1, o, star);
      else if (e.type === 'chart' && Array.isArray(e.data)) out = rowsOf(e.data.map(v => Array.isArray(v) ? [v[0], (v[1] == null ? '' : v[1]) + (e.unit || '')] : [v]), false, o, star);
      else if (e.type === 'dpv') { const f = frag(e.html), tb = f.querySelector('table'); if (tb) { const rows = [...tb.rows].map(t => [...t.cells].map(c => c.innerHTML)); if (rows.length) out = rowsOf(rows, rows.length > 1, o, h => esc(plain(h))); } else { const k = (+e.w || 1) / (+e.bw || +e.w || 1), z = [...String(e.html).matchAll(/font-size:\s*([\d.]+)px/g)].map(m => +m[1]); const cs = [...String(e.html).matchAll(/[^-]color:\s*(rgb\([^)]*\)|#[0-9a-f]{6})/gi)].map(m => m[1]); out = [{ ...o, e: { ...e, html: e.html, color: cs.length ? cs[cs.length - 1] : '' }, fs: (z.length ? Math.max(...z) : 28) * k }]; } }
      out.forEach(q2 => { q2.t = plain(q2.e.html); }); out = out.filter(q2 => /[\p{L}\p{N}]/u.test(q2.t) && !/⟦[nN]⟧/.test(q2.t) && !/^그림:/.test(q2.t) && !(q2.y > 960 && /^\d+\s*\/\s*\d+$/.test(q2.t))); KID.set(e, out); return out; };
    /* 장 유형(표지 · 카드 · 표 …)의 칸: 화면 순서대로 */
    const LAY = new Map(), layout = n => { if (LAY.has(n)) return LAY.get(n); const s = S[n], out = []; if (s.layout && s.layout !== 'free') { const put = (h, fs) => { if (plain(h)) out.push({ e: { type: 'text', html: h, fs }, t: plain(h), x: 96, r: 1824, y: out.length * 2 - 900, b: out.length * 2 - 899, fs }); };
      put(star(s.kicker), 26); put(star(s.title), 54); put(star(s.subtitle), 34); (Array.isArray(s.items) ? s.items : []).forEach(it => { if (typeof it === 'string') return put(star(it), 28); put((it.k ? '<span style="color:#FFA45C">' + star(it.k) + '</span>　' : '') + '<b>' + star(it.t) + '</b>', 34); put(star(it.d), 28); });
      if (s.body && s.layout === 'table') { const rows = String(s.body).split('\n').filter(Boolean).map(l => l.split('|')); rowsOf(rows, rows.length > 1, { e: {}, x: 96, r: 1824, y: 0, b: 1 }, star).forEach(o => put(o.e.html, 28)); } else put(star(s.body), 28); put(star(s.meta), 28); put(star(s.source), 24); } LAY.set(n, out); return out; };
    /* 여러 장의 같은 자리에 되풀이되는 글(메뉴 줄 · 기관 이름 · 바닥글)은 읽기 글에서 뺀다 */
    let REP = null; const rep = o => { if (!REP) { REP = new Map(); S.forEach(s => new Set((s.els || []).flatMap(read).map(q2 => q2.t + '@' + Math.round(q2.x / 8) + ',' + Math.round(q2.y / 8))).forEach(k => REP.set(k, (REP.get(k) || 0) + 1))); } return N >= 8 && REP.get(o.t + '@' + Math.round(o.x / 8) + ',' + Math.round(o.y / 8)) >= Math.max(4, N * .3); };
    const texts = () => [...layout(cur), ...(S[cur].els || []).filter(seen).flatMap(read).filter(o => !rep(o))].map(o => ({ ...o })).filter((o, i, a) => !a.slice(0, i).some(p => p.t === o.t && Math.abs(p.x - o.x) < 14 && Math.abs(p.y - o.y) < 14));
    /* 한 줄에 놓인 짧은 것은 옆 글에 붙인다 — 「핵심 · 1 · A · 5개」는 앞에, 「7점 · 지표 1개」는 뒤에 */
    const mid = o => (o.y + o.b) / 2, side = (o, a, d) => a.filter(p => p !== o && !p.gone && !/^\d+\s*[개점분]?$/.test(p.t) && Math.abs(mid(p) - mid(o)) < (/^\d$/.test(o.t) ? 60 : 26) && (d < 0 ? p.x < o.x : p.x > o.x && p.x - o.r < 60)).sort((p, q2) => d * (p.x - q2.x))[0];
    /* 숫자와 단위가 따로 놓인 것(7 + 층 이상)은 한 낱말로 */
    const UNIT = /^(층|분|명|대|건|회|번|일|년|개|시간|항목|문항|가지|점|초|배|장|쪽|천원|만|억|L|ℓ|bar|dB|MPa|㎡|kg|km|mm|cm|m|%|p)(\s|$|·|\()|^지표$/;
    const units = a => { a.forEach(o => { if (!/^[\d.,]+$/.test(o.t)) return; const u = a.filter(p => p !== o && !p.gone && UNIT.test(p.t) && p.t.length <= 9 && p.x > o.x && p.x - o.r < 60 && Math.abs(p.b - o.b) < 60 || (p !== o && !p.gone && UNIT.test(p.t) && p.t.length <= 9 && p.x > o.x && p.x - o.r < 40 && Math.abs(mid(p) - mid(o)) < 70) || (o.fs >= 60 && p !== o && !p.gone && UNIT.test(p.t) && p.t.length <= 9 && Math.abs(p.x - o.x) < 12 && p.y > o.y && p.y - o.b < 40)).sort((p, q2) => p.x - q2.x)[0]; if (!u) return; o.t += u.t; o.e = { ...o.e, html: esc(o.t) }; o.r = Math.max(o.r, u.r); u.gone = 1; }); return a.filter(o => !o.gone); };
    const join = a => { a = units(a); a.forEach(o => { const m = /핵심$|^[0-9A-F①-⑤]$|^\d+\s*[개점]$|^(호출|응답|송신|복창)$/.test(o.t) && side(o, a, 1);
      if (o.e.type === 'text' && (SCORE ? /^(\d+\s*점?|지표 \d+개)$/ : /^\d+\s*점$/).test(o.t) && !(m && m.x < o.r)) { const n = side(o, a, -1); if (n) { (n.suf = n.suf || []).push(o); o.gone = 1; return; } }
      if (m && !m.pre && !(/^\d+$/.test(o.t) && /^\d/.test(m.t) && !SCORE)) { m.pre = o; o.gone = 1; } }); return a.filter(o => !o.gone); };
    /* 읽는 순서: 단으로 갈라지면 왼쪽 단부터. 단을 가로지르는 넓은 글이 있으면 그 글 위 · 그 글 · 아래로 먼저 나눈다 */
    const cut = (a, lo, hi, gap) => { const v = [...a].sort((p, q2) => p[lo] - q2[lo]), g = [[v[0]]]; let m = v[0][hi]; v.slice(1).forEach(o => { if (o[lo] > m - gap) g.push([o]); else g[g.length - 1].push(o); m = Math.max(m, o[hi]); }); return g; };
    /* 번호가 세로로 선 목록은 번호마다 한 줄로, 줄이 맞는 표는 가로줄마다 한 묶음으로 읽는다 */
    const ORD = /^(0?\d|1\d|[①-⑳Ⅰ-Ⅻ])$/;
    const grid = c => { if (c.length < 2 || !c.every(g => g.length > 2 && g.every(o => !o.pre && !o.suf) && g.slice(1).every(o => o.fs === g[1].fs))) return null; const key = [...c].sort((p, q2) => q2.length - p.length)[0].map(mid).sort((p, q2) => p - q2); if (key.some((k, i) => i && k - key[i - 1] < 30)) return null; const at = o => key.findIndex(k => Math.abs(k - mid(o)) < 22); if (c.some(g => { const z = g.map(at); return z.includes(-1) || new Set(z).size < z.length; })) return null;
      const w = c.map(g => Math.max(...g.map(o => o.r - o.x))), num = c.slice(1).some(g => g.filter(o => /^[\d.,]+\s*\S{0,2}$/.test(o.t)).length >= g.length / 2); if (!num && Math.max(...w) / Math.min(...w) < 1.25) return null;
      const T0 = []; c.forEach(g => { const h = g.find(o => at(o) === 0); if (!T0.length || (h && T0[0][0].some(o => at(o) === 0 && o.t === h.t)) || (T0[0][0] !== g && g.filter(o => !/^[\d.,%]+$/.test(o.t) && T0[0][0].some(p => at(p) === at(o) && p.t === o.t)).length > 1)) T0.push([]); T0[T0.length - 1].push(g); });
      if (T0.some(t => t.length < 2)) return null;
      return T0.flatMap(t => key.map((k, i) => t.map(g => g.find(o => at(o) === i)).filter(Boolean)).filter(row => row.length).map(row => ({ ...row[0], e: { ...row[0].e, type: 'text', html: '<b>' + esc(row[0].t) + '</b>' + (row.length > 1 ? '　' + row.slice(1).map(o => esc(o.t)).join(' · ') : '') }, t: row.map(o => o.t).join(' '), fs: Math.min(32, Math.max(...row.map(o => o.fs))), row: 1, r: Math.max(...row.map(o => o.r)) }))); };
    const flow = a => { if (a.length < 2) return a; const c = cut(a, 'x', 'r', 2);
      if (c.length > 1) { const n = c[0]; if (n.length > 2 && n.every(o => ORD.test(o.t))) { const y = n.map(mid).sort((p, q2) => p - q2), cutY = y.slice(1).map((v, i) => (v + y[i]) / 2); if (y.every((v, i) => !i || v - y[i - 1] > 40)) return y.flatMap((v, i) => { const g = a.filter(o => (!i || mid(o) >= cutY[i - 1]) && (i === y.length - 1 || mid(o) < cutY[i])), h = g.find(o => n.includes(o)), rest = flow(g.filter(o => o !== h)); const t = rest[0] && (!rest[0].pre ? rest[0] : rest.find(o => !o.pre && Math.abs(mid(o) - mid(h)) < 40)); /* 9 · 10 처럼 자릿수가 섞이면 9 는 이미 제목에 붙어 있다 → 10 은 같은 높이의 제목에 */ if (t) { t.pre = h; return rest; } return [h, ...rest]; }); }
        const g = grid(c); if (g) return g; return c.flatMap(flow); }
      const W = Math.max(...a.map(o => o.r)) - Math.min(...a.map(o => o.x)), big = a.filter(o => o.r - o.x > W * .72).sort((p, q2) => mid(p) - mid(q2)), sm = a.filter(o => !big.includes(o));
      if (big.length && sm.length > 1 && cut(sm, 'x', 'r', 2).length > 1) { const out = []; let rest = sm; big.forEach(o => { const up = rest.filter(p => mid(p) < mid(o) - 26 || (mid(p) < mid(o) + 26 && p.x < o.x)); rest = rest.filter(p => !up.includes(p)); out.push(...flow(up), o); }); return [...out, ...flow(rest)]; }
      const w = cut(a, 'y', 'b', 8); if (w.length > 1) return w.flatMap(flow); return a.sort((p, q2) => Math.abs(mid(p) - mid(q2)) < 40 ? p.x - q2.x : mid(p) - mid(q2)); };
    const rk = a => a.sort((p, q2) => (+p.e.rk || 0) - (+q2.e.rk || 0));
    const pv = () => +S[cur].pv && !(+S[cur].pvx && step >= +S[cur].pvx) ? +S[cur].pv : 0;
    const light = c => { const q2 = /^rgba?\((\d+),\s*(\d+),\s*(\d+)/.exec(c || ''), m = /^#([0-9a-f]{6})$/i.exec(c || ''); if (!m && !q2) return ''; const n = q2 ? (q2[1] << 16) + (q2[2] << 8) + +q2[3] : parseInt(m[1], 16); return .3 * (n >> 16) + .59 * (n >> 8 & 255) + .11 * (n & 255) > 135 ? c : ''; };
    const line = o => { const d = document.createElement('div'); const now = step > 0 && +o.e.step === step; d.className = 'rd-l' + (o.fs >= 44 ? ' h' : o.fs >= 33 ? ' b' : '') + (/^(출처|노트)/.test(o.t) ? ' s' : '') + (o.tag ? ' t' : '') + (now ? ' now' : '') + (o.go ? ' go' : ''); const c = light(o.e.color); if (c) d.style.color = c;
      const src = frag(String(o.e.html || '').replace(/<br\b[^>]*>/gi, !o.row && (o.fs >= 44 ? o.t.length <= 14 : o.t.length <= 26 && !/[\d·=]/.test(o.t)) ? ' ' : '\n'));
      (function walk(from, to) { from.childNodes.forEach(n => { if (n.nodeType === 3) to.append(n.textContent); else if (n.nodeType === 1) { const m = document.createElement('span'), cc = light(n.style.color); if (cc) m.style.color = cc; if (/^(B|STRONG)$/.test(n.tagName)) m.style.fontWeight = 800; if (/^(DIV|P|LI|TR)$/.test(n.tagName) && n.previousSibling && /\S$/.test(d.textContent)) to.append('\n'); to.append(m); walk(n, m); } }); })(src, d);
      if (o.pre) { const m = document.createElement('em'); m.className = 'rd-p1'; m.textContent = o.pre.t; d.prepend(m); } (o.suf || []).forEach(q2 => { const m = document.createElement('em'); m.className = 'rd-s1'; m.textContent = q2.t.replace(/^(\d+)$/, '$1점'); d.append(m); });
      if (o.go) { const id = o.e.id, hit = () => { const x = [...els[cur].querySelectorAll('.ts-el[data-link]')].find(y => y.dataset.el === id); if (x) x.click(); }; d.setAttribute('role', 'button'); d.tabIndex = 0; d.onclick = hit; d.onkeydown = ev => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); ev.stopPropagation(); hit(); } }; } return d; };
    /* 설명과 떨어져 혼자 남은 숫자 · 한 글자(2027-01-01): 그림에서 바로 옆 · 위 · 아래에 있는 글에 붙이고, 붙일 글이 없이 이어지는 눈금 · 번호는 한 줄로 모은다. 전에는 「3」 「4」 「A」 가 한 줄씩 늘어서 글이 깨진 것처럼 보였다 */
    const LONE = /^([\d.,:%+\-–~]{1,8}|[A-Z가나다라마바사]|[①-⑳★○×✓])$/u;
    const lone = a => { const L = a.filter(o => LONE.test(o.t) && !o.pre && !o.suf && !o.tag && !o.e.link && !o.row), B = a.filter(o => !L.includes(o) && !o.tag); if (!L.length) return a;
      const gap = (o, p) => { const dx = Math.max(0, p.x - o.r, o.x - p.r), dy = Math.max(0, p.y - o.b, o.y - p.b); if (dx < 2 && mid(p) < mid(o)) return 1e9; /* 위에 있는 글은 다른 칸의 글이기 쉽다 */ return dx < 2 ? (dy < (/^(0\d|[1-9]|[①-⑳A-H])$/.test(o.t) ? 320 : 90) ? dy : 1e9) : Math.abs(mid(o) - mid(p)) < 30 && dx < 90 ? dx + (p.x < o.x ? 12 : 0) : 1e9; };
      const to = new Map(); L.forEach(o => { const p = B.map(q2 => [gap(o, q2), q2]).sort((m, n) => m[0] - n[0])[0]; if (p && p[0] < 1e9) to.set(o, p[1]); });
      const use = new Map(); to.forEach(p => use.set(p, (use.get(p) || 0) + 1)); to.forEach((p, o) => { if (use.get(p) === 1 && !p.pre) { p.pre = o; o.gone = 1; } });
      /* 줄지어 선 눈금은 끝의 것만 옆 글에 붙지 않게: 같은 줄의 반 넘게 짝이 있을 때만 붙인다 */
      L.forEach(o => { if (!o.gone) return; const g = L.filter(q2 => q2.fs === o.fs && (Math.abs(q2.x - o.x) < 6 || Math.abs(q2.r - o.r) < 6 || Math.abs(mid(q2) - mid(o)) < 6)); if (g.length > 2 && g.filter(q2 => q2.gone || q2.back).length < g.length * .6) { o.back = 1; } }); L.forEach(o => { if (o.back) { o.gone = 0; to.get(o).pre = null; } });
      const out = []; a.filter(o => !o.gone).forEach(o => { const z = out[out.length - 1]; if (L.includes(o) && z && z.runs) { z.runs.push(o.t); z.t = z.runs.join(' · '); z.e = { ...z.e, html: esc(z.t) }; } else out.push(L.includes(o) ? { ...o, runs: [o.t], fs: 28 } : o); }); return out; };
    function paint() {
      const on = mq.matches && !ended; document.body.classList.toggle('rd-on', on); if (!on || cur < 0) return;
      if (!box) { box = document.createElement('section'); box.className = 'play-read'; box.innerHTML = '<div class="rd-list" aria-live="polite"></div><div class="rd-nav"><button type="button" class="rd-p" aria-label="이전">이전</button><span></span><button type="button" class="rd-n" aria-label="다음">다음</button></div>'; document.body.append(box); list = box.firstChild;
        box.querySelector('.rd-p').onclick = () => prev(); box.querySelector('.rd-n').onclick = () => next();
        let x0 = 0, y0 = 0; list.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true }); list.addEventListener('touchend', e => { const dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0; if (Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(dy) * 1.5) { if (dx < 0) next(); else prev(); } }, { passive: true }); }
      const last = TS.live(els[cur]).total;
      box.querySelector('.rd-nav span').innerHTML = `<b>${NO(cur)}</b> / ${NT}` + (last ? `<i>클릭 ${step} / ${last}</i>` : '');
      const key = cur + ':' + step; if (key === sig) return; const same = sig.split(':')[0] === '' + cur; sig = key;
      const P = pv(), every = texts(), tags = every.filter(o => o.e.rd === 't'), all = every.filter(o => o.e.rd !== 't'); tags.forEach(o => { o.tag = 1; }); let a = all;
      if (P) { const R = join(all.filter(o => o.x >= P)), L = join(all.filter(o => o.x < P)), H = L.filter(o => o.y < 120 && o.e.type === 'text' && !+o.e.step); a = [...H, ...rk(flow(R)), ...rk(flow(L.filter(o => !H.includes(o))))]; }
      else { const top = all.filter(o => o.y < 190 && (o.x < 700 || o.y < 130) && !+o.e.step), rest = join(all.filter(o => !top.includes(o))); a = [...top.sort((p, q2) => (p.x > 700) - (q2.x > 700) || p.y - q2.y), ...rk(flow(rest))]; }
      a.push(...tags.filter(o => !a.some(p => p.t === o.t))); if (!a.length) a = [{ e: { html: TS.E(deck.title) }, t: deck.title, fs: 44 }, { e: { html: TS.E(deck.subtitle || '') }, t: ' ', fs: 28 }];
      a = a.filter((o, i) => !i || o.t !== a[i - 1].t || /\d/.test(o.t));
      /* 칸마다 번호가 머리에 붙은 장: 번호 차례로 읽고 번호를 제목 앞에 붙인다. 번호가 이어지지 않거나(표의 값) 번호 뒤 글이 제목이 아니면 그대로 둔다 */
      if (!SCORE) { const at = a.map((o, i) => /^0?\d{1,2}$/.test(o.t) && !o.pre ? i : -1).filter(i => i >= 0), v = at.map(i => +a[i].t), lo = Math.min(...v), two = lo > 1 ? at.length > 2 && at.every(i => a[i].t.length === 2) : (S[cur].els || []).flatMap(read).some(o => /^0?2$/.test(o.t));
        if (at.length && lo && two && new Set(v).size === v.length && Math.max(...v) - lo === v.length - 1) { const L = at.length > 1 ? Math.max(...at.slice(1).map((n, i) => n - at[i])) : 2, ch = at.map((n, i) => a.slice(n, i < at.length - 1 ? at[i + 1] : Math.min(a.length, n + L)));
          if ((ch.forEach(c => { /* 번호와 제목 사이에 작은 꼬리표(「기본 특징」)가 낀 칸은 제목을 앞으로 */ if (ch.length > 3 && c[2] && c[1].fs < c[2].fs && /\p{L}/u.test(c[2].t) && !c[2].pre) c.splice(1, 2, c[2], c[1]); }), ch.every(c => c[1] && !c[1].pre && /\p{L}/u.test(c[1].t) && c.slice(1).every(o => o.fs <= c[1].fs)))) { const tail = a.slice(at[at.length - 1] + ch[ch.length - 1].length); a = [...a.slice(0, at[0]), ...ch.map((c, i) => [v[i], c]).sort((p, q2) => p[0] - q2[0]).flatMap(([, c]) => { c[1].pre = c[0]; if (c[1].fs < 33) c[1].fs = 33; return c.slice(1); }), ...tail]; } } }
      a = lone(a);
      const G = {}; a.forEach(o => { const l = o.e.link; if (l && o.e.id && (!G[l] || o.fs > G[l].fs)) G[l] = o; }); Object.values(G).forEach(o => { o.go = 1; }); // 그림 속 이동 단추는 휴대폰에서 너무 작다 → 아래 글에서도 누르는 단추로(같은 곳으로 가는 것은 제목 하나만)
      list.replaceChildren(...a.map(line)); (S[cur].els || []).filter(e => e.type === 'widget' && seen(e)).forEach(e => { const w = TS.wgRead && TS.wgRead(e); if (w) list.append(w); }); if (!list.querySelector('.rd-l:not(.now)')) list.querySelectorAll('.now').forEach(x => x.classList.remove('now')); if (!same) list.scrollTop = 0;
      const n1 = list.querySelector('.now'); if (n1) requestAnimationFrame(() => list.scrollTo({ top: Math.max(0, n1.offsetTop - list.offsetTop - 14), behavior: motion ? 'smooth' : 'auto' }));
      scale();
    }
    mq.addEventListener('change', () => { sig = ''; paint(); scale(); });
    return { on: () => mq.matches && !ended, paint, k: () => cur >= 0 && pv() || 1920 };
  })();
  let topH = 0, botH = 0, sideW = 0; /* sideW: 오른쪽에 세운 노트 · 음량 창의 너비 */ /* 메뉴 줄(게스트 · 위) · 도구 막대(아래)가 나와 있는 동안 차지하는 높이 — 장을 그 사이에 맞춰 가리지 않는다. 원래 자리에서 겹치지 않으면(태블릿 세로) 그대로 */
  const scale = () => { document.body.style.setProperty('--pt', topH + 'px'); if (RD.on()) { const k = innerWidth / RD.k(), h = 1080 * k; stage.style.transform = `translate(0px, 0px) scale(${k})`; document.body.style.setProperty('--rd-top', h + 'px'); return; } let k = Math.min(innerWidth / 1920, innerHeight / 1080), y = (innerHeight - 1080 * k) / 2; const W = innerWidth - sideW; if (sideW || y < topH || y < botH) { const H = innerHeight - topH - botH; k = Math.min(k, W / 1920, H / 1080); y = topH + (H - 1080 * k) / 2; } stage.style.transform = `translate(${(W - 1920 * k) / 2}px, ${y}px) scale(${k})`; };
  scale(); addEventListener('resize', scale);

  /* 장마다 머문 시간(끝 화면에서 쓴다). 창을 가려 두면 멈춘다 */
  const TM = new Array(N).fill(0), VS = new Array(N).fill(0); let t0 = Date.now(), endEl = null, qa0 = 0, qaSum = 0, qaT = 0, runAt = new Date().toISOString();
  const tick = () => { const now = Date.now(); if (cur >= 0 && t0 && !ended) TM[cur] += Math.min(now - t0, 36e5); t0 = document.hidden ? 0 : now; };
  document.addEventListener('visibilitychange', tick);
  const tell = () => { RD.paint(); if (ch) ch.postMessage({ type: 'state', cur, step }); };
  const vidEnd = v => { const go = () => { try { v.pause(); if (isFinite(v.duration)) v.currentTime = Math.max(0, v.duration - .04); } catch (e) { } }; if (v.readyState >= 1) go(); else v.addEventListener('loadedmetadata', go, { once: true }); };
  /* 한 단계 되돌릴 때의 영상: 그 클릭에 나온 영상은 멈추고(보이지 않는데 소리만 남지 않게), 그 클릭에 멈췄던 영상은 이어 튼다 */
  function stepBack(el, was) {
    el.querySelectorAll(`.ts-el[data-step="${was}"] video`).forEach(v => { if (!v.loop) v.pause(); });
    el.querySelectorAll('.ts-embed').forEach(box => { const e = elOf(+el.dataset.index, box.closest('.ts-el').dataset.el), v = box.querySelector('video'); if (!e || !v) return;
      if (+e.playStep === was) { v.pause(); try { v.currentTime = 0; } catch (x) { } } else if (+e.pauseStep === was && (e.autoplay || (+e.playStep > 0 && +e.playStep < was)) && !v.ended && !stage.classList.contains('no-motion')) sndGuard(box, v); });
  }
  /* 장 넘김: 앞으로 갈 때는 들어오는 장의 효과, 뒤로 갈 때는 방금 있던 장의 효과를 거꾸로 */
  function show(n, fromBack) {
    if (ended) endClose();
    n = Math.max(0, Math.min(N - 1, n)); if (n === cur) return; tick(); VS[n]++;
    const old = els[cur], el = els[n]; const still = stage.classList.contains('no-motion');
    const tr = !old || still ? 'none' : TS.trOf(deck, fromBack ? S[cur] : S[n]);
    const late = !!(fromBack ? S[cur] : S[n]).trLate; // 모핑: 새로 나오는 것은 조금 늦게
    const te = tr === 'none' ? '' : TS.trEaseOf(deck, fromBack ? S[cur] : S[n]); // 장 넘김의 가속 곡선
    if (old) { if (te) old.dataset.leaveEase = te; else delete old.dataset.leaveEase; } if (te) el.dataset.trEase = te; else delete el.dataset.trEase;
    if (old) { old.classList.remove('is-active', 'morphing'); old.dataset.leave = tr; old.classList.toggle('back', !!fromBack); old.classList.add('is-leaving'); clearTimeout(old._lt); old._lt = setTimeout(() => old.classList.remove('is-leaving'), 920); old.querySelectorAll('.ts-bg video, video.ts-vid').forEach(v => v.pause()); }
    el.classList.remove('is-leaving'); clearTimeout(el._lt); el.dataset.tr = tr; el.classList.toggle('back', !!fromBack);
    const c = TS.live(el); c.reset(!!fromBack); cur = n; step = c.step; sndGo(n, fromBack);
    TS.morphClear(el); const mo = tr === 'morph' && old ? TS.morph(old, el) : null; // 같은 요소의 자리를 재 둔다 (장을 바꾸기 전에)
    el.classList.toggle('morphing', !!mo); void el.offsetWidth; el.classList.add('is-active'); if (mo) mo.run(0, late);
    VW.enter(n);
    el.querySelectorAll('.ts-bg video, video.ts-vid').forEach(v => { const st = v.closest('.ts-el[data-step]');
      if (st && !v.loop) { if (fromBack && st.classList.contains('on')) return vidEnd(v); if (!st.classList.contains('on')) { v.pause(); try { v.currentTime = 0; } catch (e) { } return; } } /* 클릭으로 나오는 한 번짜리 영상: 아직 안 나온 것은 틀지 않고, 뒤로 들어온 장에서는 끝 장면으로 */
      STILL.wait(v); try { v.currentTime = 0; const pl = v.play(); if (pl && pl.catch) pl.catch(() => { }); } catch (e) { } });
    onceWarm(el); if (!fromBack) oncePlay(el, '.ts-el.in');
    embeds(old, false); embeds(el, true); solo(el, step); if (fromBack) { stepPause(el, step); TS.countUp(el); } /* 뒤로 들어온 장은 다 나온 모습 그대로 — 숫자가 0 으로 돌아갔다 다시 세지 않게 바로 */
    armAuto(n, el);
    if (!fromBack) TS.countPrime(el);
    if (!fromBack) setTimeout(() => { if (cur === n) TS.countUp({ querySelectorAll: q2 => [...el.querySelectorAll(q2)].filter(x => !x.closest('[data-step]')) }); }, 450);
    $('pgNow').textContent = NO(n); noteShow(S[n].notes);
    try { history.replaceState(null, '', '#' + (n + 1)); } catch (e) { }
    if (EMBED) parent.postMessage({ type: 'taestep-play-slide', slide: n + 1 }, location.origin);
    tell();
  }
  /* 영상 · 웹: 장이 열리면 자동 재생으로 정한 것을 틀고, 나머지는 누르면 튼다. 장을 떠나면 멈추고 걷어 낸다 */
  const elOf = (slideIdx, id) => ((S[slideIdx] || {}).els || []).find(x => x.id === id);
  /* 주소로 바로 열면 브라우저가 소리 있는 자동 재생을 막아 화면이 까맣게 멈춘다 → 소리 없이 먼저 틀고, 누르면 처음부터 소리와 함께 */
  function sndGuard(box, v) { const p = v.play(); if (!p || !p.catch) return; p.catch(er => { if (!er || er.name !== 'NotAllowedError' || !v.isConnected) return; v.dataset.vi = '1'; v.dataset.dm = '1'; v.muted = true; v.play().catch(() => { });   /* dm: 소리 막대가 다시 켜지 않게 */
    const b = document.createElement('button'); b.type = 'button'; b.className = 'ts-embed-snd'; b.textContent = '▶ 소리와 함께 처음부터'; b.addEventListener('click', ev => { ev.stopPropagation(); b.remove(); v.dataset.dm = ''; v.muted = false; try { v.currentTime = 0; } catch (e) { } v.play().catch(() => { }); }); box.querySelectorAll('.ts-embed-snd').forEach(x => x.remove()); box.appendChild(b); }); }
  function mount(box, autoplay) { const host = box.closest('.ts-el'); if (!host || box.querySelector('video, iframe')) return; const e = elOf(+host.closest('.ts-slide').dataset.index, host.dataset.el); if (!e) return; const pl = TS.embedPlayer(e, autoplay); if (!pl) return; if (e.vfit === 'cover' && pl.tagName === 'VIDEO') pl.style.objectFit = 'cover'; /* 위아래 검은 띠 없이 칸을 채운다 */ if (pl.tagName === 'VIDEO' && !ALONE && typeof TSAccess !== 'undefined' && TSAccess.isGuest) { pl.setAttribute('controlslist', 'nodownload noremoteplayback'); pl.disablePictureInPicture = true; } /* 게스트: 영상 내려받기 단추를 감춘다 */ if (pl.tagName === 'VIDEO') { const u = pl.getAttribute('src') || '', b = VW.blobOf(u); if (b) { const h = u.indexOf('#'); pl.src = b + (h >= 0 ? u.slice(h) : ''); } } box.appendChild(pl); if (autoplay && pl.tagName === 'VIDEO' && !pl.muted) sndGuard(box, pl); const ph = box.querySelector('.ts-embed-ph'); if (ph) ph.hidden = true; }
  /* 누르면 도는 영상(playStep = 몇 번째 클릭): 장이 열리면 표지 그림(poster)을 띄운 채 영상을 미리 받아만 두고, 그 클릭에 처음부터 소리와 함께 튼다. 사람이 누른 뒤라 브라우저가 소리를 막지 않는다 */
  function clickArm(box) { mount(box, false); const v = box.querySelector('video'); if (v) { v.preload = 'auto'; v.pause(); } }
  function clickPlay(el, n) { el.querySelectorAll('.ts-embed').forEach(box => { const e = elOf(+el.dataset.index, box.closest('.ts-el').dataset.el); if (!e || +e.playStep !== n) return; clickArm(box); const v = box.querySelector('video'); if (!v) return; box.querySelectorAll('.ts-embed-snd').forEach(x => x.remove()); try { v.currentTime = 0; } catch (x) { } sndGuard(box, v); }); }
  /* pauseStep = 그 클릭부터 영상을 멈춘다(위에 사진이 덮이는데 소리만 남지 않게) */
  /* solo = 클릭으로 나오는 반복 영상 가운데 가장 최근 클릭의 것만 돌리고 나머지는 멈춘다(2027-01-02 사용자 요청 — 작은 영상 여럿이 한꺼번에 돌면 화면이 바쁘다) */
  function solo(el, n) { if (!el) return; const vs = [...el.querySelectorAll('.ts-el[data-step] video.ts-vid[loop]')].map(v => { const h = v.closest('.ts-el'), e = elOf(+el.dataset.index, h.dataset.el); return e && e.solo ? [v, +e.step || 0] : null; }).filter(Boolean); if (!vs.length) return; const top = Math.max(-1, ...vs.map(x => x[1]).filter(s => s <= n));
    vs.forEach(([v, s]) => { v.dataset.so = s === top ? '1' : '0'; if (s === top && !el.closest('.no-motion')) { const pl = v.play(); if (pl && pl.catch) pl.catch(() => { }); } else v.pause(); }); }
  function stepPause(el, n) { el.querySelectorAll('.ts-embed').forEach(box => { const e = elOf(+el.dataset.index, box.closest('.ts-el').dataset.el); if (e && +e.pauseStep > 0 && n >= +e.pauseStep) box.querySelectorAll('video').forEach(v => v.pause()); }); }
  function embeds(el, on) { if (!el) return; el.querySelectorAll('.ts-embed').forEach(box => { if (on) { const host = box.closest('.ts-el'); const e = elOf(+el.dataset.index, host.dataset.el); if (e && +e.playStep > 0) clickArm(box); else if (e && e.autoplay && !stage.classList.contains('no-motion')) mount(box, true); } else { box.querySelectorAll('video, iframe, .ts-embed-snd').forEach(x => { try { if (x.pause) x.pause(); } catch (err) { } x.remove(); }); const ph = box.querySelector('.ts-embed-ph'); if (ph) ph.hidden = false; } }); }
  /* 링크: slide:<장 id> · next · prev · first · last · url:<주소> */
  function follow(l) { if (l.startsWith('slide:')) { const [id, at] = l.slice(6).split('@'), i = S.findIndex(s => s.id === id); if (i >= 0) show(i, at === 'end'); /* @end = 그 장의 마지막 클릭까지 나온 모습으로 */ return; } if (l === 'next') return next(); if (l === 'prev') return prev(); if (l === 'first') return show(0); if (l === 'last') return show(N - 1); const u = l.replace(/^url:/, ''); if (/^https?:\/\//i.test(u)) window.open(u, '_blank', 'noopener'); }
  addEventListener('blur', () => setTimeout(() => { const a = document.activeElement; if (a && a.tagName === 'IFRAME') { a.blur(); window.focus(); } }, 0)); // 영상을 누른 뒤에도 키보드 · 리모컨이 발표를 넘기게
  /* 숨긴 장은 넘길 때 건너뛴다 (번호를 눌러 직접 갈 수는 있음) */
  /* 교안의 loop = 마지막 장 다음은 첫 장(끝없이 반복) */
  const seek = (from, d) => { let n = from + d, k = 0; while (k++ <= N) { if (deck.loop) n = (n + N) % N; if (n < 0 || n >= N) return -1; if (!S[n].hidden) return n; n += d; } return -1; };
  /* 자동 넘김: 장의 auto = 초(그 시간이 지나면 다음 장) · "video"(자동 재생 영상이 끝나면 다음 장). 손으로 넘기면 새 장 기준으로 다시 잰다 */
  let autoT = 0;
  /* 음량(이 기기에 기억): v = 0~1, off = 음소거 */
  const vol = (() => { let o = {}; try { o = JSON.parse(localStorage.getItem('taestep:vol') || '{}') || {}; } catch (e) { } return { v: typeof o.v === 'number' ? Math.max(0, Math.min(1, o.v)) : 1, off: !!o.off }; })();
  /* 배경 음악: 교안의 music = { src, vol } — 장이 넘어가도 끊기지 않고 반복. 소리 있는 자동 재생이 막히면 첫 클릭 · 키에 시작, M 키로 끄고 켬. 음악이 있으면 자동 넘김 영상은 소리 없이 */
  const music = deck.music && deck.music.src && !EMBED ? new Audio(deck.music.src) : null; let musicOff = vol.off || vol.v <= 0, musicCtl = null;
  if (music) {
    const VOL = Math.min(1, +deck.music.vol || 0.8); let fadeT = 0; music.loop = true; music.volume = 0;
    const fade = (to, sec, done) => { clearInterval(fadeT); const from = music.volume, t0 = performance.now(); fadeT = setInterval(() => { const k = Math.min(1, (performance.now() - t0) / (sec * 1000)); music.volume = Math.max(0, Math.min(1, from + (to - from) * k)); if (k >= 1) { clearInterval(fadeT); if (done) done(); } }, 50); };
    const go = () => { if (music.paused && !musicOff) music.play().then(() => fade(VOL * vol.v, 3)).catch(() => { }); };
    go(); ['pointerdown', 'keydown', 'touchstart'].forEach(ev => addEventListener(ev, go, true));
    musicCtl = { apply(v, off) { musicOff = off || v <= 0; if (musicOff) fade(0, .5, () => music.pause()); else if (music.paused) music.play().then(() => fade(VOL * v, .6)).catch(() => { }); else fade(VOL * v, .3); }, target: () => VOL * vol.v };
  }
  /* 장의 효과음: 장의 snd = { src, vol } — 앞으로 넘겨 그 장이 나올 때 한 번만 난다(출동 사이렌 등). 음량 · 음소거를 따르고, 장을 떠나거나 다음 클릭을 누르면 짧게 줄여 끈다. 브라우저가 막으면(주소로 바로 열어 아직 아무것도 누르지 않은 때) 소리 없이 지나간다(2026-12-30) */
  let sfx = null; const SND = new Map(), sndOf = i => S[i] && S[i].snd && S[i].snd.src && !EMBED ? S[i].snd : null;
  const sndGet = o => { let a = SND.get(o.src); if (!a) { a = new Audio(o.src); a.preload = 'auto'; SND.set(o.src, a); } return a; };
  const sndVol = () => { if (sfx) { try { sfx.a.volume = Math.max(0, Math.min(1, sfx.k * sfx.v * vol.v)); } catch (e) { } sfx.a.muted = vol.off || vol.v <= 0; } };
  function sndStop() { const o = sfx; if (!o || o.out) return; o.out = setInterval(() => { o.k -= .12; if (o.k <= 0) { clearInterval(o.out); o.a.pause(); if (sfx === o) sfx = null; } else if (sfx === o) sndVol(); }, 30); }
  /* snd.then = { 클릭 수: { src, vol } } — 그 클릭에서 이어서 날 소리(2026-12-31) */
  function sndPlay(o) { if (sfx) { clearInterval(sfx.out); sfx.a.pause(); } const a = sndGet(o); sfx = { a, k: 1, v: Math.min(1, +o.vol || .8), out: 0 }; sndVol(); try { a.currentTime = 0; } catch (e) { } const p = a.play(); if (p && p.catch) p.catch(() => { }); }
  const sndThen = () => { const o = sndOf(cur), q = o && o.then && o.then[step]; if (q && q.src) sndPlay(q); };
  function sndGo(n, back) { sndStop(); const o = sndOf(n); if (o && !back) sndPlay(o); if (o && o.then) Object.values(o.then).forEach(q => q && q.src && sndGet(q)); const m = sndOf(n + 1); if (m) sndGet(m); }
  /* 저절로 나오는 클릭: 장의 autoSteps = [초, 초, …] — 앞 단계가 나온 뒤 그 시간이 지나면 다음 클릭이 저절로 나온다. 먼저 누르면 그 자리에서 다시 잰다. 마지막 단계에서 멈추고 다음 장으로는 넘어가지 않는다(2026-12-27) */
  let stepT = 0;
  function armStep(n) { clearTimeout(stepT); const a = S[n] && S[n].autoSteps; if (!a || EMBED || stage.classList.contains('no-motion')) return; const sec = +a[step]; if (sec > 0) stepT = setTimeout(() => { if (cur === n && !ended && TS.live(els[n]).step === step) next(); }, sec * 1000); }
  function armAuto(n, el) {
    armStep(n); clearTimeout(autoT); const a = S[n].auto; if (!a || stage.classList.contains('no-motion')) return;
    const go = () => { if (cur !== n) return; const m = seek(n, 1); if (m >= 0 && m !== n) show(m); };
    if (a === 'video') {
      const v = el.querySelector('.ts-embed video'); if (!v) { autoT = setTimeout(go, 15000); return; }
      v.loop = false; v.controls = false; v.onended = go;
      if (music) v.muted = true;
      const p = v.play && v.play(); if (p && p.catch) p.catch(() => { v.muted = true; v.play().catch(() => { autoT = setTimeout(go, 15000); }); }); // 소리 있는 자동 재생을 막는 브라우저는 소리 없이
      return;
    }
    const sec = +a; if (sec > 0) autoT = setTimeout(go, sec * 1000);
  }
  function next() { if (ended) return; const c = TS.live(els[cur]); if (c.next()) { sndStop(); step = c.step; sndThen(); tell(); armStep(cur); els[cur].querySelectorAll(`[data-step="${step}"] video.ts-vid:not([loop])`).forEach(v => { try { v.currentTime = 0; const pl = v.play(); if (pl && pl.catch) pl.catch(() => { }); } catch (e) { } }); /* 한 번만 도는 영상은 클릭으로 나타날 때 처음부터 */ oncePlay(els[cur], `[data-step="${step}"]`); clickPlay(els[cur], step); stepPause(els[cur], step); solo(els[cur], step); } else if (S[cur].then) follow(S[cur].then); /* 갈림길의 결과 장(숨긴 장): 다 보면 정해 둔 장으로 돌아간다 */ else { const n = seek(cur, 1); if (n >= 0) show(n); else endOpen(); } }
  /* 한 번만 도는 움직이는 그림(webp · 반복 횟수 1 이상): 브라우저는 다시 와도 마지막 장면에 멈춰 둔다 → 나타날 때마다 새 주소로 바꿔 처음부터 돌린다 (2026-12-26) */
  const ONCE = new Map();
  function onceLoad(src) { /* → 한 번만 도는 그림이면 Blob, 아니면 null */
    if (ONCE.has(src)) return ONCE.get(src); const p = fetch(src).then(x => x.ok ? x.blob() : null).then(async b => { if (!b) return null; const a = new DataView(await b.slice(0, 64).arrayBuffer()); if (a.byteLength < 44 || a.getUint32(0) !== 0x52494646 || a.getUint32(12) !== 0x56503858) return null;
      for (let i = 30; i + 14 <= a.byteLength; i += 8 + a.getUint32(i + 4, true) + (a.getUint32(i + 4, true) & 1)) if (a.getUint32(i) === 0x414E494D) return a.getUint16(i + 12, true) ? new Blob([b], { type: 'image/webp' }) : null; return null; }).catch(() => { ONCE.delete(src); return null; });
    ONCE.set(src, p); return p; }
  const onceImgs = (root, sel) => [...root.querySelectorAll(sel)].flatMap(x => [...x.querySelectorAll(':scope > img.ts-img, :scope > * > img.ts-img')]).map(im => { im._o = im._o || im.getAttribute('src'); return im; }).filter(im => /\.webp(\?|$)/i.test(im._o));
  function onceWarm(el) { onceImgs(el, '.ts-el').forEach(im => onceLoad(im._o)); }
  function oncePlay(el, sel) { if (stage.classList.contains('no-motion')) return; const L = onceImgs(el, sel); if (!L.length) return; const at = cur;
    Promise.all(L.map(im => onceLoad(im._o))).then(B => { if (cur !== at) return; L.forEach((im, i) => { if (!B[i]) return; const u = URL.createObjectURL(B[i]), old = im._u; im._u = u; im.src = u; if (old) setTimeout(() => URL.revokeObjectURL(old), 1500); }); }); }
  function prev() { if (ended) return endClose(); const c = TS.live(els[cur]); const was = c.step; if (c.prev()) { stepBack(els[cur], was); oncePlay(els[cur], `[data-exit="${was}"]`); step = c.step; solo(els[cur], step); tell(); clearTimeout(stepT); } else if (OF(cur) >= 0) { show(OF(cur), true); prev(); /* 고르는 자리로 */ } else { const n = seek(cur, -1); if (n >= 0) show(n, true); } }
  $('pgAll').textContent = NT;
  { const nv = [...els[at0].querySelectorAll('.ts-bg video:not([poster])')].map(v => v.readyState >= 2 ? 0 : new Promise(r => { v.preload = 'auto'; v.addEventListener('loadeddata', r, { once: true }); v.addEventListener('error', r, { once: true }); })); /* 대표 그림이 없는 배경 영상은 첫 화면이 나올 때까지 */
    await Promise.all([TS.settled(els[at0], 3500), Promise.race([Promise.all(nv), new Promise(r => setTimeout(r, 3500))])]); }
  stage.classList.remove('opening'); show(at0); setTimeout(fill, 700); /* 첫 장의 등장 움직임이 먼저 */
  { const op = $('opening'); if (op) { op.classList.add('ready'); const off = () => { op.classList.add('out'); setTimeout(() => op.remove(), 320); }; /* 첫 장이 다 그려진 다음에 덮개를 걷는다 */
    if (document.hidden) op.remove(); else requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(off, 60))); } }

  /* 도구 · 목록 · 노트 */
  /* 전체 화면에서도 ESC 한 번에 나가기(2026-12-31): 브라우저가 첫 ESC 를 「전체 화면 끄기」에 써 버려 두 번 눌러야 했다. 크롬 · 엣지는 글쇠를 넘겨받아 바로 나가고, 안 되는 브라우저는 한 번 더 누르라고 알린다 */
  let escOn = false, escAt = 0; const escLock = () => { if (navigator.keyboard && navigator.keyboard.lock) navigator.keyboard.lock(['Escape']).then(() => { escOn = true; }, () => { }); };
  document.addEventListener('fullscreenchange', () => { if (document.fullscreenElement) return; const was = escOn; escOn = false; try { navigator.keyboard.unlock(); } catch (e) { } if (!was && !ALONE && !EMBED && performance.now() - escAt > 800 && !window.TSGone) toast('ESC 를 한 번 더 누르면 교안 목록으로 나갑니다.', 2500); });
  const full = () => { escAt = performance.now(); const d = document, el = d.documentElement; try { if (d.fullscreenElement || d.webkitFullscreenElement) (d.exitFullscreen || d.webkitExitFullscreen).call(d); else if (el.requestFullscreen) el.requestFullscreen().then(escLock).catch(() => { }); else if (el.webkitRequestFullscreen) el.webkitRequestFullscreen(); else toast('이 브라우저는 전체 화면이 안 됩니다. 아이폰은 공유 → 「홈 화면에 추가」로 열면 주소창 없이 볼 수 있습니다.', 7000); } catch (e) { } };
  /* 구역이 둘 이상이면 구역 제목을 눌러 접는다. 40장이 넘는 교안은 지금 구역만 펼친 채 연다(이 화면을 연 동안만 기억) */
  let ovSec = [], ovOpen = []; const ovAt = i => ovSec.reduce((a, x, k) => x <= i ? k : a, -1);
  const ovFold = () => { const o = $('overview'); if (!ovSec.length) return; o.querySelectorAll('.ov-item').forEach((b, i) => { const k = ovAt(i); b.hidden = k >= 0 && !ovOpen[k]; }); o.querySelectorAll('.ov-sec.fd').forEach(h => h.setAttribute('aria-expanded', !!ovOpen[+h.dataset.s])); $('ovAll').textContent = ovOpen.some(x => !x) ? '모두 펼치기' : '모두 접기'; };
  const overview = on => {
    const o = $('overview'); const want = on == null ? o.hidden : on; o.hidden = !want; if (!want) return;
    if (!o.dataset.ready) { o.dataset.ready = '1'; const G = o.querySelector('.ov-grid'), at = []; S.forEach((s, i) => { if (s.section && !(at.length && S[at[at.length - 1]].section === s.section)) at.push(i); }); // 같은 이름이 이어지면 한 구역
      ovSec = at.length > 1 && N / at.length >= 2 ? at : [];
      S.forEach((s, i) => { if (at.includes(i)) { const k = ovSec.indexOf(i), h = document.createElement(k < 0 ? 'div' : 'button'); h.className = 'ov-sec'; h.textContent = s.section; if (k >= 0) { const end = (ovSec[k + 1] || N) - 1; h.type = 'button'; h.classList.add('fd'); h.dataset.s = k; h.innerHTML = CHV + `<span>${TS.E(s.section)}</span><small>${i + 1}${end > i ? '~' + (end + 1) : ''}번 · ${end - i + 1}장</small>`; h.onclick = () => { ovOpen[k] = !ovOpen[k]; ovFold(); }; } G.appendChild(h); }
        const b = document.createElement('button'); b.className = 'ov-item'; b.dataset.i = i; b.setAttribute('aria-label', NO(i) + (S[i].apx ? '으로' : '장으로')); b.innerHTML = `<div class="ov-pic"></div><span>${OF(i) >= 0 ? NO(i) + '쪽에서 고르면 나오는 결과' : s.apx ? NO(i) + ' · 전체 장에서만 연다' : i + 1 + (s.hidden ? ' · 숨김' : '')}</span>`; if (s.hidden) b.classList.add('hid'); b.onclick = () => { overview(false); show(i); }; G.appendChild(b); });
      ovOpen = ovSec.map(() => N <= 40); if (ovSec.length) { const all = document.createElement('button'); all.type = 'button'; all.id = 'ovAll'; all.onclick = () => { const on = ovOpen.some(x => !x); ovOpen.fill(on); ovFold(); }; $('ovClose').before(all); } }
    { const k = ovAt(cur); if (k >= 0) ovOpen[k] = true; ovFold(); } // 지금 장이 든 구역은 늘 펼친 채 연다
    o.querySelectorAll('.ov-item').forEach((b, i) => b.classList.toggle('cur', i === cur));
    const c = o.querySelector('.ov-item.cur'); if (c) { c.scrollIntoView({ block: 'center' }); c.focus({ preventScroll: true }); } ovLazy(o);
  };
  /* 보이는 곳 둘레의 장만 그린다 — 44장을 한꺼번에 그리면 느린 PC 에서 1.5초 멈추고 그림 26MB 를 받았다 */
  let ovIO = null;
  function ovLazy(o) {
    if (ovIO) ovIO.disconnect();
    const one = b => { if (b.dataset.on) return; b.dataset.on = '1'; const i = +b.dataset.i; TS.thumb(deck, S[i], i, N, b.firstChild); };
    const L = [...o.querySelectorAll('.ov-item:not([data-on])')];
    if (!window.IntersectionObserver) return L.forEach(one);
    ovIO = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { ovIO.unobserve(e.target); one(e.target); } }), { root: o, rootMargin: '300px' });
    L.forEach(b => ovIO.observe(b));
  }
  /* 전체 장에서 화살표로 장 고르기(위 · 아래는 같은 칸의 바로 윗줄 · 아랫줄), Enter 로 그 장으로 */
  function ovKey(k) {
    const L = [...document.querySelectorAll('#overview .ov-item')].filter(b => !b.hidden), at = L.indexOf(document.activeElement); let to = -1; const n = at < 0 ? Math.max(0, L.findIndex(b => +b.dataset.i === cur)) : at; if (!L.length) return /^(Arrow|Home|End)/.test(k);
    if (k === 'ArrowRight') to = n + 1; else if (k === 'ArrowLeft') to = n - 1; else if (k === 'Home') to = 0; else if (k === 'End') to = L.length - 1;
    else if (k === 'ArrowDown' || k === 'ArrowUp') {
      const d = k === 'ArrowDown' ? 1 : -1, a = L[n].getBoundingClientRect(); let row = null, best = 1e9;
      for (let j = n + d; L[j]; j += d) { const r = L[j].getBoundingClientRect(); if (Math.abs(r.top - a.top) < 4) continue; if (row === null) row = r.top; if (Math.abs(r.top - row) > 4) break; const g = Math.abs(r.left - a.left); if (g < best) { best = g; to = j; } }
    } else return false;
    if (L[to]) { L[to].focus({ preventScroll: true }); L[to].scrollIntoView({ block: 'nearest' }); }
    return true;
  }
  const notes = () => { $('notes').hidden = !$('notes').hidden; push(); };
  const presenter = () => window.open(`play.html?deck=${encodeURIComponent(id)}&view=presenter`, 'taestep-presenter', 'width=1100,height=720');
  /* 모드 스위치: 발표 화면에서는 그 자리에서 바뀐다(잠긴 폴더의 교안이면 게스트로 바꿀 때 다시 연다) */
  let toastT = 0; const toast = (t, ms) => { let o = document.getElementById('toast'); if (!o) { o = document.createElement('div'); o.id = 'toast'; o.className = 'toast'; document.body.appendChild(o); } o.textContent = t; o.hidden = false; clearTimeout(toastT); toastT = setTimeout(() => { o.hidden = true; }, ms || 2600); };
  /* 발표하다가 보고 있던 장을 바로 편집(2026-12-27 사용자 요청). 관리자에게만 — 갈림길 결과 장은 그 장 그대로 연다 */
  const canEdit = () => !ALONE && !EMBED && !!$('btEdit') && typeof TSAccess !== 'undefined' && !TSAccess.isGuest, edit = () => { if (canEdit()) location.href = `studio.html?deck=${encodeURIComponent(id)}#${cur + 1}`; };
  const editOn = () => { if ($('btEdit')) $('btEdit').hidden = !canEdit(); }; if ($('btEdit')) $('btEdit').onclick = edit;
  if (!ALONE && !EMBED && typeof TSAccess !== 'undefined') { const paint = TSAccess.modeSwitch($('modeSw'), { cls: 'dark', say: t => toast(t), changed: () => { if (TSAccess.isGuest && !TSAccess.guestCan(deck.folder)) return location.reload(); guestTop(); editOn(); toast(TSAccess.isGuest ? '게스트(보기 전용)로 바꿨습니다' : '관리자로 바꿨습니다'); } }); TSAccess.ready.then(() => { paint(); editOn(); $('modeSep').hidden = $('modeSw').hidden; }); }
  $('btPrev').onclick = prev; $('btNext').onclick = next; $('btGrid').onclick = () => overview(); $('btNotes').onclick = notes; $('btPres').onclick = presenter; $('btFull').onclick = full; $('btExit').onclick = back;
  $('ovClose').onclick = () => overview(false);
  if (ch) ch.onmessage = e => { const m = e.data || {}; if (m.type === 'hello') tell(); else if (m.type === 'cmd') { if (m.cmd === 'next') next(); else if (m.cmd === 'prev') prev(); } };

  let typed = ''; window.TSPlayOn = 1;
  addEventListener('keydown', e => {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    const k = e.key; if (keyFold(e)) return;
    if (!$('overview').hidden) { if (k === 'Escape' || k === 'g' || k === 'G') overview(false); else if (ovKey(k)) e.preventDefault(); return; }
    if (/^\d$/.test(k)) { typed += k; return; }
    if (k === 'Enter' && typed) { show(parseInt(typed, 10) - 1); typed = ''; return; }
    typed = '';
    if (['ArrowRight', 'ArrowDown', 'PageDown', ' ', 'Enter'].includes(k)) { e.preventDefault(); next(); }
    else if (['ArrowLeft', 'ArrowUp', 'PageUp', 'Backspace'].includes(k)) { e.preventDefault(); prev(); }
    else if (ended && (k === 'h' || k === 'H')) endAct('hide');
    else if (k === 'Home') show(0); else if (k === 'End') show(N - 1);
    else if (k === 'f' || k === 'F') full(); else if (k === 'g' || k === 'G') overview(); else if (k === 'n' || k === 'N') notes(); else if ((k === 'e' || k === 'E') && !e.ctrlKey && !e.metaKey && !e.altKey) edit();
    else if (k === 'p' || k === 'P') presenter(); else if (k === 'b' || k === 'B' || k === '.') document.body.classList.toggle('blackout');
    else if (k === 'Escape' && ended) endClose();
    else if (k === 'Escape') { if (!$('notes').hidden) notes(); else if (!document.fullscreenElement || EMBED || escOn) back(); }
  });
  /* ---------- 메뉴 막대: 기본은 숨김 ----------
     장을 넘기는 동작으로는 뜨지 않는다. 꺼내는 길: 아래 손잡이 누르기 · 아래 가장자리에서 밀어 올리기 · 길게 누르기(터치), 마우스를 맨 아래로(PC).
     3초쯤 쓰지 않으면 사라지고, 떠 있을 때 슬라이드를 누르면 (장은 넘기지 않고) 닫힌다. */
  const B = document.body, bar = $('bar'), LS = k => { try { return localStorage.getItem(k); } catch (e) { return null; } }, LSS = (k, v) => { try { localStorage.setItem(k, v); } catch (e) { } };
  const mk = (tag, cls, html) => { const d = document.createElement(tag); if (cls) d.className = cls; if (html) d.innerHTML = html; return d; };
  const grip = mk('button', 'play-grip'); grip.type = 'button'; grip.title = '메뉴 (도움말 F1)'; grip.setAttribute('aria-label', '메뉴 열기'); grip.innerHTML = '<i></i>'; B.appendChild(grip);
  const corner = mk('div', 'play-pg'); B.appendChild(corner);
  let barT = 0, hold = false, topBar = null; const barOn = () => B.classList.contains('bar-on');
  const push = () => { const on = barOn() && !ended, h = on && topBar && TSAccess.isGuest ? topBar.offsetHeight : 0, nt = $('notes'), nOn = !nt.hidden && !ended, vOn = on && !pop.hidden, tall = innerHeight > innerWidth;
    /* 노트 · 음량 창의 자리: 가로 화면은 장 오른쪽에 세우고, 세로 화면은 도구 막대 위에 쌓는다. 장(휴대전화 세로는 읽는 글)은 남은 자리에 맞춘다 */
    let low = on ? innerHeight - bar.offsetTop + 8 : 0, b = low, s = 0;
    if (vOn) { const w = Math.min(tall ? 320 : 280, innerWidth - 16), r = btVol.getBoundingClientRect(); pop.style.width = w + 'px'; pop.style.bottom = low + 'px';
      pop.style.left = (tall ? Math.max(8, Math.min(innerWidth - w - 8, r.left + r.width / 2 - w / 2)) : innerWidth - w - 10) + 'px'; low += pop.offsetHeight + 8; if (tall) b = low; else s = w + 20; }
    if (nOn) { const w = tall ? Math.min(460, innerWidth - 16) : Math.round(Math.max(240, Math.min(420, innerWidth * .26))); low = Math.max(low, 44); Object.assign(nt.style, { width: w + 'px', right: (tall ? (innerWidth - w) / 2 : 10) + 'px', bottom: low + 'px', top: tall ? 'auto' : h + 10 + 'px', maxHeight: tall ? Math.round(innerHeight * (RD.on() ? .28 : .36)) + 'px' : 'none' });
      if (tall) b = low + nt.offsetHeight + 8; else s = Math.max(s, w + 20); }
    B.style.setProperty('--pb', RD.on() && (vOn || nOn) ? b + 'px' : '0px'); if (RD.on()) b = s = 0;
    if (h !== topH || b !== botH || s !== sideW) { topH = h; botH = b; sideW = s; scale(); } };
  addEventListener('resize', push); if (window.ResizeObserver) { const ro = new ResizeObserver(push); ro.observe(bar); ro.observe($('notes')); }
  const hideBar = () => { clearTimeout(barT); B.classList.remove('bar-on'); pop.hidden = true; push(); };
  const showBar = () => { B.classList.add('bar-on'); push(); clearTimeout(barT); barT = setTimeout(() => { if (hold || !pop.hidden && pop.matches(':hover')) return showBar(); hideBar(); }, 3200); };
  bar.addEventListener('pointerenter', () => { hold = true; }); bar.addEventListener('pointerleave', () => { hold = false; if (barOn()) showBar(); });
  bar.addEventListener('click', () => { if (barOn()) showBar(); }, true);
  /* 게스트 메뉴 줄: 아래 막대가 나올 때 위에 함께 나온다(장을 볼 때는 숨김). 관리자로 바뀌면 숨는다 */
  const guestTop = () => { if (topBar || ALONE || EMBED || typeof TSAccess === 'undefined' || !TSAccess.isGuest) return; topBar = TSAccess.guestBar({ cur: 'deck', title: deck.title, live: true });
    if (window.ResizeObserver) new ResizeObserver(push).observe(topBar);
    topBar.addEventListener('pointerenter', () => { hold = true; }); topBar.addEventListener('pointerleave', () => { hold = false; if (barOn()) showBar(); }); };
  guestTop();
  grip.addEventListener('click', e => { e.stopPropagation(); barOn() ? hideBar() : showBar(); });
  grip.addEventListener('touchend', e => { e.preventDefault(); showBar(); }); // 손잡이는 눌러도 · 그 위에서 밀어 올려도 열린다
  addEventListener('mousemove', e => { if (e.clientY > innerHeight - 64 && !RD.on() && !helpEl) showBar(); }); // PC: 마우스를 맨 아래로
  /* 쪽 번호(구석) — 켜고 끄기는 막대의 [쪽 번호] */
  const btPg = mk('button', '', '쪽<span> 번호</span>'); btPg.id = 'btPg'; btPg.title = '구석의 쪽 번호 보이기 · 감추기'; const pgSet = on => { B.classList.toggle('pg-off', !on); btPg.classList.toggle('on', on); LSS('taestep:pg', on ? '1' : '0'); };
  btPg.onclick = () => pgSet(B.classList.contains('pg-off')); pgSet(LS('taestep:pg') !== '0');
  new MutationObserver(() => { corner.textContent = $('pgNow').textContent + ' / ' + $('pgAll').textContent; }).observe($('pgNow'), { childList: true, characterData: true, subtree: true }); corner.textContent = $('pgNow').textContent + ' / ' + $('pgAll').textContent;
  /* ---------- 도움말: 처음 한 번만 뜨는 안내를 언제든 다시 본다(막대의 [도움말] · F1 · ?) ----------
     지금 기기에서 쓰는 방법과 지금 막대에 보이는 단추만 적는다. 떠 있는 동안 글쇠로 장이 넘어가지 않는다. */
  const btHelp = mk('button', '', '<b>?</b><span> 도움말</span>'); btHelp.id = 'btHelp'; btHelp.title = '도움말 (F1)'; btHelp.setAttribute('aria-label', '도움말');
  let helpEl = null, helpBack = null; const helpClose = () => { if (!helpEl) return; helpEl.remove(); helpEl = null; if (helpBack && helpBack.isConnected) helpBack.focus({ preventScroll: true }); };
  const help = () => {
    if (helpEl) return helpClose(); if (document.querySelector('#accModal')) return; const touch = matchMedia('(hover: none)').matches, has = i => $(i) && !$(i).hidden && getComputedStyle($(i)).display !== 'none', K = t => t.split(' ').map(x => `<kbd>${x}</kbd>`).join(' ');
    const shut = [...bar.querySelectorAll('[data-shut]')]; shut.forEach(x => x.removeAttribute('data-shut')); // 접어 둔 단추도 도움말에는 적는다
    const G = touch ? [
      ['메뉴 꺼내기', [['아래 가운데 막대', '누르거나 밀어 올리기'], ['화면 아무 곳', '길게 누르기']]],
      ['장 넘기기', RD.on() ? [['다음 · 이전', '아래 큰 단추'], ['다음 · 이전', '왼쪽 · 오른쪽으로 밀기']] : [['다음', '화면 오른쪽 누르기 · 왼쪽으로 밀기'], ['이전', '화면 왼쪽 누르기 · 오른쪽으로 밀기']]],
      ['메뉴 단추', [['btGrid', '전체 장', '장을 골라 바로 가기'], ['btNotes', '노트', '발표 노트 보기'], ['btPres', '발표자 화면', '노트와 다음 장을 새 창에'], ['btVol', '소리', '음량 조절 · 끄기'], ['btPg', innerWidth > 760 ? '쪽 번호' : '쪽', '구석의 쪽 번호 켜고 끄기'], ['btFull', '전체 화면', '주소 줄 없이 크게 보기'], ['btEdit', '편집', '이 장을 편집 화면에서 열기'], ['btExit', '나가기', '교안 목록으로']].filter(x => has(x[0])).map(x => x.slice(1))]
    ] : [
      ['메뉴 꺼내기', [['마우스', '화면 맨 아래로 내리기'], ['아래 가운데 막대', '누르기']]],
      ['장 넘기기', [['다음', K('→ 스페이스') + ' 또는 화면 오른쪽 누르기'], ['이전', K('←') + ' 또는 화면 왼쪽 누르기'], ['원하는 장으로', '장 번호를 치고 ' + K('Enter')], ['처음 · 끝 장', K('Home End')]]],
      ['보기', [['btGrid', '전체 장', K('G')], ['btNotes', '발표 노트', K('N')], ['btPres', '발표자 화면', K('P')], ['btFull', '전체 화면', K('F')], ['wrap', '화면 잠깐 끄기', K('B') + ' 다시 누르면 켜짐'], ['btVol', '소리', K('+ −') + ' 끄기 ' + K('M')], ['btEdit', '이 장 편집', K('E')], ['btExit', '나가기', K('Esc')]].filter(x => has(x[0])).map(x => x.slice(1))]
    ];
    shut.forEach(x => x.setAttribute('data-shut', '')); hideBar(); tip.classList.remove('on', 'long'); helpBack = document.activeElement;
    helpEl = mk('div', 'modal play-help', `<div class="sheet" role="dialog" aria-modal="true" aria-labelledby="phT"><div class="ph-top"><h3 id="phT">발표 화면 도움말</h3><button type="button" class="btn pri">닫기</button></div><div class="ph-body">${G.map((g, n) => `<details class="pf"${n < 2 || innerHeight >= 900 ? ' open' : ''}><summary>${g[0]}<small>${g[1].length}가지</small></summary><div class="pf-in"><dl>${g[1].map(x => `<div><dt>${x[0]}</dt><dd>${x[1]}</dd></div>`).join('')}</dl></div></details>`).join('')}</div></div>`);
    B.appendChild(helpEl); const x = helpEl.querySelector('button'); x.onclick = helpClose; helpEl.addEventListener('click', e => { if (e.target === helpEl) helpClose(); }); x.focus({ preventScroll: true }); };
  btHelp.onclick = e => { e.stopPropagation(); help(); };
  addEventListener('keydown', e => { if (e.ctrlKey || e.metaKey || e.altKey) return; const k = e.key, q = k === 'F1' || k === '?';
    if (!helpEl) { if (!q || e.target.closest && e.target.closest('input, textarea, #accModal')) return; e.preventDefault(); e.stopImmediatePropagation(); return help(); }
    e.stopImmediatePropagation(); if (q || k === 'Escape') { e.preventDefault(); helpClose(); } else if (k === 'Tab') { e.preventDefault(); const f = [...helpEl.querySelectorAll('button, summary')], i = f.indexOf(document.activeElement); f[(i + (e.shiftKey ? f.length - 1 : 1)) % f.length].focus(); } }, true);
  /* ---------- 소리: 누르면 음량 막대가 펼쳐진다(음소거는 따로) ---------- */
  const IOS = /iP(hone|ad|od)/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  const SPK = n => `<svg class="hi" viewBox="0 0 24 24"><path d="M4 9.5v5h3.5L12 18V6L7.5 9.5H4Z"/>${n === 0 ? '<path d="m16 9.5 5 5M21 9.5l-5 5"/>' : n === 1 ? '<path d="M15.5 9.5a3.5 3.5 0 0 1 0 5"/>' : '<path d="M15.5 9.5a3.5 3.5 0 0 1 0 5M18 7a7 7 0 0 1 0 10"/>'}</svg>`;
  const btVol = mk('button', 'play-vol'); btVol.id = 'btVol'; btVol.title = '소리 (＋ · － 음량, M 음소거)';
  const pop = mk('div', 'play-volpop', `<div class="pv-row"><button type="button" id="vMute" title="음소거 (M)"></button><input type="range" id="vRange" min="0" max="100" step="1" aria-label="음량"><b id="vNum" class="pv-num"></b></div><p id="vWhat"></p>`); pop.hidden = true; B.appendChild(pop);
  const anchor = $('btFull') || $('btExit'); if (anchor) { bar.insertBefore(btVol, anchor); bar.insertBefore(btPg, anchor); anchor.after(btHelp); } else { bar.appendChild(btHelp); bar.appendChild(btVol); bar.appendChild(btPg); }
  /* 도구 막대 접었다 펼치기(2026-12-28): 보기(전체 장 · 노트 · 발표자 화면) · 설정(소리 · 쪽 번호). 이전 · 다음 · 전체 화면 · 도움말 · 편집 · 나가기는 늘 보인다.
     접어도 열어 둔 노트와 꺼 둔 소리는 남는다(app.css). 기억은 이 기기에 */
  const FK = 'taestep:fold:play'; let foldMem = {}; try { foldMem = JSON.parse(LS(FK)) || {}; } catch (e) { }
  let tight = 0; const foldSet = () => { [['see', ['btGrid', 'btNotes', 'btPres'], tight !== innerWidth], ['set', ['btVol', 'btPg'], false]].forEach(([k, ids, d]) => { const b = bar.querySelector(`[data-fk=${k}]`); if (!b) return; const l = ids.map($).filter(Boolean); l.forEach(x => x.removeAttribute('data-shut'));
      const solo = l.filter(x => getComputedStyle(x).display !== 'none').length < 2; b.hidden = solo; if (solo) return; // 단추가 하나뿐이면(휴대전화) 접지 않고 그대로 보인다
      const op = k in foldMem ? !!foldMem[k] : d; b.setAttribute('aria-expanded', op); l.forEach(x => x.toggleAttribute('data-shut', !op)); });
    if (!Object.keys(foldMem).length && tight !== innerWidth && bar.offsetHeight > 76) { tight = innerWidth; foldSet(); } }; // 한 줄에 다 안 들어가는 폭이면 「보기」를 접고 시작한다
  if (!ALONE && !EMBED) {
    [['see', '보기', $('btGrid')], ['set', '설정', btVol]].forEach(([k, n, at]) => { if (!at) return; const b = mk('button', 'pf', '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>' + n); b.type = 'button'; b.dataset.fk = k; b.title = n + ' 묶음 접기 · 펼치기'; bar.insertBefore(b, at);
      b.onclick = e => { foldMem[k] = b.getAttribute('aria-expanded') === 'true' ? 0 : 1; LSS(FK, JSON.stringify(foldMem)); if (k === 'set') pop.hidden = true; foldSet(); push(); if (e.detail) b.blur(); }; }); // 마우스로 눌렀으면 초점을 돌려줘 스페이스가 장 넘기기로 남는다
    foldSet(); addEventListener('resize', foldSet); if (window.ResizeObserver) new ResizeObserver(() => { if (tight !== innerWidth && bar.offsetHeight > 76) foldSet(); }).observe(bar);
  }
  const level = () => vol.off || vol.v <= 0 ? 0 : vol.v < .5 ? 1 : 2;
  const vids = () => [...stage.querySelectorAll('.ts-slide.is-active video')], frames = () => stage.querySelectorAll('.ts-slide.is-active .ts-embed iframe').length;
  function applyVol() { // 배경 음악 + 지금 장의 영상. 일부러 소리를 끈 영상(교안 설정 · 음악과 겹치는 자동 영상)은 그대로 둔다
    if (musicCtl) musicCtl.apply(vol.v, vol.off); sndVol();
    vids().forEach(v => { if (!v.dataset.vi) { v.dataset.vi = '1'; v.dataset.dm = v.muted ? '1' : ''; } try { v.volume = vol.v; } catch (e) { } v.muted = v.dataset.dm === '1' || vol.off || vol.v <= 0; });
  }
  function paintVol() {
    const n = level(); btVol.classList.toggle('mute', !n); btVol.innerHTML = SPK(n) + '<span>소리</span>'; pop.querySelector('#vMute').innerHTML = SPK(n) + `<span>${vol.off ? '음소거 풀기' : '음소거'}</span>`; pop.querySelector('#vMute').classList.toggle('on', vol.off);
    const r = pop.querySelector('#vRange'); r.value = Math.round(vol.v * 100); r.style.setProperty('--p', Math.round(vol.v * 100) + '%'); pop.querySelector('#vNum').textContent = vol.off ? '꺼짐' : Math.round(vol.v * 100) + '%';
    const live = vids().filter(v => v.dataset.dm !== '1').length, what = [music ? '배경 음악' : '', live ? '이 장의 영상' : '', sndOf(cur) ? '이 장의 효과음' : ''].filter(Boolean);
    pop.querySelector('#vWhat').innerHTML = (what.length ? '조절 대상: <b>' + what.join(' · ') + '</b>' : '지금 장에는 소리 나는 것이 없습니다. 정해 둔 음량은 다음 영상 · 음악에 쓰입니다.') + (frames() ? '<br>유튜브 등 바깥 영상은 영상 안의 소리 단추로 조절합니다.' : '') + (IOS ? '<br>아이폰 · 아이패드는 브라우저가 음량 변경을 막습니다. 크기는 기기 옆 버튼으로, 음소거는 여기서 됩니다.' : '');
  }
  const setVol = (v, off, quiet) => { vol.v = Math.max(0, Math.min(1, v)); vol.off = !!off; LSS('taestep:vol', JSON.stringify(vol)); applyVol(); paintVol(); if (!quiet && pop.hidden) tipSay(vol.off ? '소리 꺼짐' : '소리 ' + Math.round(vol.v * 100) + '%'); };
  const tip = mk('div', 'play-tip'); B.appendChild(tip); let tipT = 0; const tipSay = t => { tip.textContent = t; tip.classList.add('on'); clearTimeout(tipT); tipT = setTimeout(() => tip.classList.remove('on'), 1400); };
  btVol.onclick = e => { e.stopPropagation(); pop.hidden = !pop.hidden; if (!pop.hidden) { tip.classList.remove('on'); paintVol(); } push(); };
  if (window.ResizeObserver) new ResizeObserver(push).observe(pop);
  pop.addEventListener('pointerdown', e => { e.stopPropagation(); hold = true; }); pop.addEventListener('click', e => e.stopPropagation()); addEventListener('pointerup', () => { if (hold && !bar.matches(':hover')) { hold = false; if (barOn()) showBar(); } });
  pop.querySelector('#vRange').addEventListener('input', e => { setVol(+e.target.value / 100, false, true); showBar(); });
  pop.querySelector('#vMute').onclick = () => { setVol(vol.v <= 0 ? .5 : vol.v, !vol.off); showBar(); };
  addEventListener('keydown', e => { if (e.ctrlKey || e.metaKey || e.altKey || e.target.closest && e.target.closest('input, textarea, #accModal')) return; const k = e.key;
    if (k === '-' || k === '_' || k === '+' || k === '=') setVol(vol.v + (k === '-' || k === '_' ? -.1 : .1), false);
    else if (k === 'm' || k === 'M') setVol(vol.v <= 0 ? .5 : vol.v, !vol.off); });
  new MutationObserver(() => { applyVol(); if (!pop.hidden) paintVol(); }).observe(stage, { subtree: true, childList: true, attributes: true, attributeFilter: ['class'] }); // 장이 바뀌거나 영상이 올라올 때
  applyVol(); paintVol();
  /* ---------- 발표 시간 재기 · 끝 화면 ----------
     장마다 머문 시간을 잰다(창을 가려 두면 멈춘다). 마지막 장에서 한 번 더 넘기면 끝 화면이 뜬다:
     발표 시간 · 목표와의 차이 · 장별 막대 · 오래 머문 장 · 구간별 시간 · 지난 발표와 견주기 · 질의응답 시계. 기록은 이 브라우저에만 남는다. */
  const mmss = ms => { const s = Math.max(0, Math.round(ms / 1000)); return (s >= 3600 ? Math.floor(s / 3600) + ':' + String(Math.floor(s % 3600 / 60)).padStart(2, '0') : String(Math.floor(s / 60)).padStart(2, '0')) + ':' + String(s % 60).padStart(2, '0'); };
  const planOf = s => { const t = String(s.time || ''); const m = /(\d+(?:\.\d+)?)\s*분/.exec(t), c = /(\d+)\s*초/.exec(t); return ((m ? +m[1] * 60 : 0) + (c ? +c[1] : 0)) * 1000; };
  const nameOf = i => { const s = S[i]; let t = String(s.title || '').replace(/[*_]/g, '').replace(/\s+/g, ' ').trim(); if (!t) { const w = document.createTreeWalker(els[i], NodeFilter.SHOW_TEXT), a = []; let k = 0; while (w.nextNode() && k < 60) { const x = w.currentNode.nodeValue.trim(); if (x && !w.currentNode.parentNode.closest('style, script')) { a.push(x); k += x.length; } } t = a.join(' ').replace(/\s+/g, ' '); } return t.length > 30 ? t.slice(0, 30) + '…' : t; };
  const RUNKEY = 'taestep:runs:' + (id || deck.title || '');
  function endOpen() {
    if (ended) return; tick(); ended = true; RD.paint(); clearTimeout(autoT); clearTimeout(stepT);
    const el0 = els[cur]; if (el0) el0.querySelectorAll('video').forEach(v => v.pause());
    const total = TM.reduce((a, b) => a + b, 0), live = S.map((s, i) => i).filter(i => !S[i].hidden), seen = live.filter(i => VS[i] > 0).length, goal = (+deck.minutes || 0) * 60000;
    const top = live.filter(i => TM[i] >= 1000).sort((a, b) => TM[b] - TM[a]).slice(0, 3), max = Math.max(1000, ...TM);
    /* 구간: 장에 적어 둔 구간 이름(section)으로 묶는다 */
    const secs = []; let sc = null; S.forEach((s, i) => { if (s.section && !(sc && sc.name === s.section) || !sc) { sc = { name: s.section || '도입', t: 0, plan: 0, from: i }; secs.push(sc); } sc.t += TM[i]; sc.plan += planOf(s); sc.to = i; });
    const hasSec = S.some(s => s.section) && secs.length > 1, secMax = Math.max(1, ...secs.map(x => Math.max(x.t, x.plan)));
    const plan = S.reduce((a, s) => a + planOf(s), 0);
    /* 지난 발표와 견주기 (이 브라우저에 남은 기록) */
    let runs = []; try { runs = JSON.parse(localStorage.getItem(RUNKEY) || '[]'); } catch (e) { } runs = runs.filter(r => r && r.at !== runAt); const last = runs[0];
    if (!EMBED && total >= 5000) { try { localStorage.setItem(RUNKEY, JSON.stringify([{ at: runAt, total, seen, n: live.length }, ...runs].slice(0, 8))); } catch (e) { } }
    const diff = goal ? total - goal : 0, near = goal && Math.abs(diff) <= Math.max(30000, goal * .03);
    const tile = (k, v, s, c) => `<div class="pe-tile${c ? ' ' + c : ''}"><small>${k}</small><b>${v}</b><span>${s || ''}</span></div>`;
    const day = a => { const d = new Date(a); return isNaN(d) ? '' : `${d.getMonth() + 1}. ${d.getDate()}.`; };
    if (!endEl) { endEl = document.createElement('div'); endEl.id = 'endScr'; endEl.className = 'pe'; document.body.appendChild(endEl); }
    const hide = LS('taestep:endstats') === '0';
    const wide = matchMedia('(min-width: 1100px) and (min-aspect-ratio: 13/10)').matches, fd = (k, name, sum, def) => { const on = wide || (k in nf ? !!nf[k] : def); /* 넓은 화면은 한 화면에 다 들어오므로 접지 않는다 */ return { c: on ? '' : ' shut', b: `<button type="button" class="pe-fd" data-pf="${k}"${wide ? ' tabindex="-1"' : ''} aria-expanded="${on}">${CHV}<b>${name}</b></button><span class="pe-sum">${sum}</span>` }; }, F1 = fd('eBars', '장별로 머문 시간', '', true), F2 = fd('eTop', '오래 머문 장', top.length ? `${top[0] + 1}장 ${mmss(TM[top[0]])}` : '없음', false), F3 = fd('eSec', hasSec ? '구간별 시간' : '지난 발표와 견주기', hasSec ? secs.length + '구간' : last ? (total >= last.total ? '+' : '−') + mmss(Math.abs(total - last.total)) : '첫 발표', false);
    endEl.innerHTML = `<div class="pe-in${hide ? ' quiet' : ''}">
      <p class="pe-k">발표를 마쳤습니다</p><h1>감사합니다</h1><p class="pe-t">${TS.E(deck.title || '')}</p>
      <button type="button" class="pe-qa" id="peQa"><i></i><span>질문 · 의견을 받겠습니다</span><b id="peQaT"></b></button>
      <div class="pe-stats">
        <div class="pe-tiles">
          ${tile('발표 시간', mmss(total), goal ? '목표 ' + deck.minutes + '분' : '창을 가린 시간은 빼고 잽니다', 'big')}
          ${goal ? tile('목표와의 차이', near ? '딱 맞음' : (diff > 0 ? '+' : '−') + mmss(Math.abs(diff)), near ? '목표 시간 안팎' : diff > 0 ? '목표보다 길었습니다' : '목표보다 짧았습니다', near ? 'ok' : diff > 0 ? 'over' : 'under') : plan ? tile('계획(장에 적은 시간)', mmss(plan), total > plan ? '계획보다 +' + mmss(total - plan) : '계획보다 −' + mmss(plan - total), total > plan * 1.03 ? 'over' : 'ok') : ''}
          ${tile('넘긴 장', `${seen}<em> / ${live.length}장</em>`, seen < live.length ? `${live.length - seen}장은 건너뛰었습니다` : '모든 장을 다뤘습니다', seen < live.length ? 'under' : 'ok')}
          ${tile('장당 평균', mmss(total / Math.max(1, seen)), top.length ? `가장 긴 장 ${top[0] + 1}장 · ${mmss(TM[top[0]])}` : '')}
        </div>
        <div class="pe-cols">
        <div class="pe-chart${F1.c}"><div class="pe-h">${F1.b}<span id="peTip">막대에 마우스를 올리거나 누르면 그 장이 나옵니다</span></div>
          <div class="pe-bars">${S.map((s, i) => `<button type="button" class="pe-bar${top.includes(i) ? ' top' : ''}${VS[i] ? '' : ' no'}${s.hidden ? ' hid' : ''}${s.section && i ? ' sec' : ''}" data-i="${i}" style="--h:${Math.max(VS[i] ? 3 : 0, Math.round(TM[i] / max * 100))}%;--d:${Math.min(900, i * Math.max(4, Math.round(700 / N)))}ms" aria-label="${i + 1}장 ${mmss(TM[i])}"><i></i></button>`).join('')}</div>
          <div class="pe-ax"><span>1장</span><span>${Math.ceil(N / 2)}장</span><span>${N}장</span></div></div>
          <div class="pe-box${F2.c}"><div class="pe-h">${F2.b}</div>${top.length ? top.map((i, r) => `<button type="button" class="pe-row" data-i="${i}"><em>${r + 1}</em><span><b>${i + 1}장</b> ${TS.E(nameOf(i))}</span><u>${mmss(TM[i])}</u></button>`).join('') : '<p class="pe-none">아직 잰 시간이 없습니다</p>'}</div>
          <div class="pe-box${F3.c}"><div class="pe-h">${F3.b}${hasSec && secs.some(x => x.plan) ? '<span class="pe-un">실제 / 계획</span>' : ''}</div>
          ${hasSec ? secs.map((x, j) => `<button type="button" class="pe-row sec${j > 5 ? ' mo' : ''}" data-i="${x.from}"><span><b>${TS.E(x.name.length > 16 ? x.name.slice(0, 16) + '…' : x.name)}</b><i style="--w:${Math.round(x.t / secMax * 100)}%"></i></span><u>${mmss(x.t)}${x.plan ? `<small> / ${mmss(x.plan)}</small>` : ''}</u></button>`).join('') + (secs.length > 6 ? `<button type="button" class="pe-more" data-more="${secs.length - 6}" aria-expanded="false">구간 ${secs.length - 6}개 더 보기</button>` : '')
            : last ? `<p class="pe-cmp"><b>${total >= last.total ? '+' : '−'}${mmss(Math.abs(total - last.total))}</b><span>지난 발표(${day(last.at)}) ${mmss(last.total)} · 넘긴 장 ${last.seen}/${last.n}</span></p>` : '<p class="pe-none">이 기기에서 한 첫 발표입니다. 다음부터 지난 발표와 견줘 드립니다.</p>'}</div>
        </div>
        ${hasSec && last ? `<p class="pe-last">지난 발표(${day(last.at)}) ${mmss(last.total)} → 이번 <b>${total >= last.total ? '+' : '−'}${mmss(Math.abs(total - last.total))}</b></p>` : ''}
      </div>
      <div class="pe-btns"><button type="button" data-e="last">◀ 마지막 장으로</button><button type="button" data-e="first">처음부터 다시</button><button type="button" data-e="grid">전체 장</button><button type="button" data-e="copy">기록 복사</button><button type="button" data-e="hide">${hide ? '기록 보이기' : '기록 숨기기'}</button>${ALONE ? '' : '<button type="button" class="pri" data-e="exit">발표 끝내기</button>'}</div>
      <p class="pe-foot">기록은 이 브라우저에만 남습니다 · ← 를 누르면 마지막 장으로 돌아갑니다 · H 기록 숨기기</p></div>`;
    endEl._sum = () => [`[발표 기록] ${deck.title || ''}`, `일시: ${new Date(runAt).toLocaleString('ko-KR')}`, `발표 시간: ${mmss(total)}${goal ? ` (목표 ${deck.minutes}분, ${near ? '목표 안팎' : (diff > 0 ? '+' : '−') + mmss(Math.abs(diff))})` : ''}`, `넘긴 장: ${seen} / ${live.length}장 · 장당 평균 ${mmss(total / Math.max(1, seen))}`, top.length ? '오래 머문 장: ' + top.map(i => `${i + 1}장 ${mmss(TM[i])}`).join(' · ') : '', hasSec ? '구간별: ' + secs.map(x => `${x.name} ${mmss(x.t)}`).join(' · ') : '', qaSum || qa0 ? `질의응답: ${mmss(qaSum + (qa0 ? Date.now() - qa0 : 0))}` : '', '', '장별 시간', ...live.map(i => `${i + 1}장\t${mmss(TM[i])}\t${nameOf(i)}`)].filter((x, k) => x || k === 7).join('\n');
    endEl.hidden = false; requestAnimationFrame(() => endEl.classList.add('on')); B.classList.add('ended'); qaPaint(); tell();
  }
  function endClose() { if (!ended) return; ended = false; if (endEl) { endEl.classList.remove('on'); endEl.hidden = true; } B.classList.remove('ended'); push(); t0 = Date.now(); if (qa0) { qaSum += Date.now() - qa0; qa0 = 0; clearInterval(qaT); } }
  function qaPaint() { const b = endEl && endEl.querySelector('#peQa'); if (!b) return; b.classList.toggle('run', !!qa0); const ms = qaSum + (qa0 ? Date.now() - qa0 : 0); b.querySelector('#peQaT').textContent = ms || qa0 ? mmss(ms) : ''; b.title = qa0 ? '누르면 질의응답 시계를 멈춥니다' : '누르면 질의응답 시간을 잽니다'; }
  function endAct(a) {
    if (a === 'last') endClose();
    else if (a === 'first') { endClose(); TM.fill(0); VS.fill(0); qaSum = 0; runAt = new Date().toISOString(); cur === 0 ? (VS[0] = 1, TS.live(els[0]).reset(false)) : show(0); t0 = Date.now(); }
    else if (a === 'grid') overview(true);
    else if (a === 'exit') back();
    else if (a === 'hide') { const on = endEl.firstElementChild.classList.toggle('quiet'); LSS('taestep:endstats', on ? '0' : '1'); endEl.querySelector('[data-e="hide"]').textContent = on ? '기록 보이기' : '기록 숨기기'; }
    else if (a === 'copy') { const t = endEl._sum(); const done = ok => toast(ok ? '발표 기록을 복사했습니다 — 메모 · 메신저에 붙여 넣으세요' : '복사가 막혔습니다'); if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(() => done(true), () => done(false)); else { const x = document.createElement('textarea'); x.value = t; document.body.appendChild(x); x.select(); let ok = false; try { ok = document.execCommand('copy'); } catch (e) { } x.remove(); done(ok); } }
  }
  document.addEventListener('click', e => { if (!ended || !endEl || !endEl.contains(e.target)) return; const b = e.target.closest('button'); if (!b) return;
    if (b.id === 'peQa') { if (qa0) { qaSum += Date.now() - qa0; qa0 = 0; clearInterval(qaT); } else { qa0 = Date.now(); qaT = setInterval(qaPaint, 500); } qaPaint(); return; }
    if (b.dataset.pf) { const on = !b.closest('.pe-chart, .pe-box').classList.toggle('shut'); b.setAttribute('aria-expanded', on); nfSet(b.dataset.pf, on); return; }
    if (b.dataset.more) { const on = b.parentNode.classList.toggle('all'); b.setAttribute('aria-expanded', on); b.textContent = on ? '여섯 구간만 보기' : `구간 ${b.dataset.more}개 더 보기`; return; }
    if (b.dataset.e) return endAct(b.dataset.e);
    if (b.dataset.i != null) { const i = +b.dataset.i; endClose(); show(i); } });
  const peTip = e => { if (!ended || !endEl) return; const b = e.target.closest && e.target.closest('.pe-bar'); const t = endEl.querySelector('#peTip'); if (b && t) { const i = +b.dataset.i; t.innerHTML = `<b>${i + 1}장 · ${mmss(TM[i])}</b> ${TS.E(nameOf(i))}${VS[i] ? '' : ' (건너뜀)'}`; } };
  document.addEventListener('pointerover', peTip); document.addEventListener('focusin', peTip);
  /* ---------- 넘기기: 오른쪽을 누르면 다음 · 왼쪽은 이전, 좌우로 밀어도 넘어간다 ---------- */
  let tx = 0, ty = 0, tt = 0, multi = 0, eat = 0, lp = 0;
  wrap.addEventListener('click', e => {
    if (Date.now() < eat || Date.now() - multi < 500) return; // 길게 누른 직후 · 두 손가락 확대 직후의 클릭은 버린다
    if (barOn() || !pop.hidden) { hideBar(); return; } // 막대가 떠 있으면 닫기만
    const act = stage.querySelector('.ts-slide.is-active'); const t = e.target.closest && e.target.closest('.ts-el');
    if (t && act && act.contains(t)) { if (e.target.closest('video:not(.ts-vid), iframe, a, button, input')) return; /* 그림처럼 깔린 영상(ts-vid)은 눌러도 넘어간다 */ const box = t.querySelector('.ts-embed'); if (box) { mount(box, true); return; } if (t.dataset.link && getComputedStyle(t).opacity !== '0') { follow(t.dataset.link); return; } }
    if (e.clientX < innerWidth * .3) prev(); else next(); });
  /* ---------- 끌어서 돌려 보기(2026-12-26 사용자 요청) ----------
     장 안의 한 바퀴 영상(요소의 orbit = 같은 각도마다의 영상 시각)을 좌우로 끌면 건물이 따라 돈다. 끄는 동안 영상은 멈추고, 놓으면 그 방향에 머문다. 그냥 누르면 전처럼 다음으로 넘어간다. */
  /* loopAt(2026-12-28): 한 번 도는 영상이 끝나면 처음이 아니라 이 시각(초)부터 되풀이한다 — 도착한 뒤에도 불 · 연기가 멈추지 않는다 */
  document.addEventListener('ended', e => { const v = e.target, t = +(v.dataset && v.dataset.loopat); if (t && v.closest('.is-active')) { v.currentTime = t; v.play().catch(() => 0); } }, true);
  const OB = (() => {
    let o = null, tip = null; const LEFT = new WeakSet();
    const box = () => { const a = stage.querySelector('.ts-slide.is-active'); if (!a || ended) return null; const list = [...a.querySelectorAll('.ts-el[data-orbit]')].filter(x => !x.classList.contains('out') && +getComputedStyle(x).opacity > .5); return list.pop() || null; };
    const tab = x => x.dataset.orbit.split(',').map(Number);
    const g2t = (T, g) => { const n = T.length - 1, u = ((g % 360 + 360) % 360) / 360 * n, i = Math.min(n - 1, Math.floor(u)); return T[i] + (T[i + 1] - T[i]) * (u - i); };
    const t2g = (T, t) => { const n = T.length - 1; for (let i = 0; i < n; i++) if (t <= T[i + 1]) return (i + (t - T[i]) / Math.max(.001, T[i + 1] - T[i])) / n * 360; return 360; };
    /* 앞 장면을 다 찾은 뒤에만 다음 장면을 찾는다(빨리 끌어도 밀리지 않는다) */
    const seek = () => { if (!o || o.want == null) return; if (o.v.seeking) return; const t = o.want; o.want = null; if (Math.abs(o.v.currentTime - t) > .012) o.v.currentTime = t; };
    const say = (x, on) => { if (!tip) { tip = document.createElement('div'); tip.className = 'ob-tip'; tip.innerHTML = '<svg viewBox="0 0 48 24" aria-hidden="true"><path d="M10 5 3 12l7 7M38 5l7 7-7 7M4 12h40" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg><span>좌우로 끌어 돌려 보기</span>'; B.appendChild(tip); } tip.classList.toggle('on', !!on && !LEFT.has(x)); };
    setInterval(() => { const x = box(); if (x && !o) { const v = x.querySelector('video'); say(x, v && v.readyState > 1 && v.currentTime > 1.2); } else if (tip) tip.classList.remove('on'); }, 400);
    /* 각도 묶음(orbitPack · 2026-12-27 사용자 요청 「드레그 했을때 화면 깨지고 · 내가 댕기는 방향대로」): 영상을 찾아 옮기는 대신 각도마다 뽑아 둔 그림을 캔버스에 바로 그린다. 성긴 각도부터 담겨 있어 받는 도중에도 돌아간다(tools/firstin-deck/town/orbit_pack.py) */
    const small = Math.min(screen.width, screen.height) < 600, KEEP = small ? 10 : 26, PK = new Map(), wrapA = d => ((d + 540) % 360) - 180;
    const pack = url => { let k = PK.get(url); if (k) return k; k = { f: [], w: 0, h: 0, at: 0 }; PK.set(url, k);
      (async () => { try { const r = await fetch(url); if (!r.ok || !r.body) return; const rd = r.body.getReader(); let buf = new Uint8Array(1 << 20), n = 0, H = null, off = 0, i = 0; const total = +r.headers.get('content-length') || 0; if (total) buf = new Uint8Array(total + 8);
        for (;;) { const { done, value } = await rd.read(); if (done) break; if (n + value.length > buf.length) { const g = new Uint8Array(Math.max(buf.length * 2, n + value.length)); g.set(buf.subarray(0, n)); buf = g; } buf.set(value, n); n += value.length;
          if (!H && n >= 4) { const L = new DataView(buf.buffer).getUint32(0, true); if (n >= 4 + L) { H = JSON.parse(new TextDecoder().decode(buf.subarray(4, 4 + L))); k.w = H.w; k.h = H.h; off = 4 + L; } }
          if (H) { while (i < H.f.length && n >= off + H.f[i][1]) { k.f.push({ a: H.f[i][0], b: new Blob([buf.slice(off, off + H.f[i][1])], { type: 'image/webp' }), im: null, t: 0, ing: false }); off += H.f[i][1]; i++; } if (small && i >= H.f.length / 2) { rd.cancel(); break; } } } } catch (e) { if (!k.f.length) PK.delete(url); } })(); return k; };
    const near = (k, g, ok) => { let m = null, d = 999; for (const f of k.f) { if (ok && !f.im) continue; const q = Math.abs(wrapA(f.a - g)); if (q < d) { d = q; m = f; } } return m; };
    const load = (k, f, C) => { if (!f || f.im || f.ing) return; f.ing = true; createImageBitmap(f.b).then(im => { f.im = im; f.ing = false; f.t = ++k.at; const L = k.f.filter(x => x.im); if (L.length > KEEP) { L.sort((a, b) => a.t - b.t).slice(0, L.length - KEEP).forEach(x => { if (C.now !== x) { x.im.close(); x.im = null; } }); } }, () => { f.ing = false; }); };
    /* 촘촘한 판(orbitFine · 2026-12-27 사용자 요청 「손으로 방향을 돌릴 때 더 매끄럽게」): 0.5도마다의 장면을 12장씩 끊은 H.264 로 받아, 손이 가는 쪽 묶음을 미리 풀어 둔다(tools/firstin-deck/town/orbit_video.py). 브라우저가 못 풀면 위의 그림 묶음을 쓴다 */
    const FN = new Map();
    const fine = url => { let k = FN.get(url); if (k) return k; k = { f: [], w: 0, h: 0, fine: true, ok: false, bad: false, busy: false, soft: true }; FN.set(url, k); if (typeof VideoDecoder !== 'function') { k.bad = true; return k; }
      (async () => { try { const r = await fetch(url); if (!r.ok || !r.body) throw 0; const rd = r.body.getReader(); let buf = new Uint8Array(+r.headers.get('content-length') + 8 || 24 << 20), n = 0, H = null, off = 0, i = 0;
        for (;;) { const { done, value } = await rd.read(); if (done) break; if (n + value.length > buf.length) { const g = new Uint8Array(Math.max(buf.length * 2, n + value.length)); g.set(buf.subarray(0, n)); buf = g; } buf.set(value, n); n += value.length;
          if (!H && n >= 4) { const L = new DataView(buf.buffer).getUint32(0, true); if (n >= 4 + L) { H = JSON.parse(new TextDecoder().decode(buf.subarray(4, 4 + L))); off = 4 + L;
            const cf = { codec: H.codec, codedWidth: H.w, codedHeight: H.h, optimizeForLatency: true }; let c = { ...cf, hardwareAcceleration: 'prefer-software' }, u = await VideoDecoder.isConfigSupported(c).catch(() => null); if (!u || !u.supported) { k.soft = false; c = cf; u = await VideoDecoder.isConfigSupported(c).catch(() => null); if (!u || !u.supported) throw 0; }
            k.cf = c; k.w = H.w; k.h = H.h; k.gop = H.gop; k.f = H.f.map((x, q) => ({ a: x[0], i: q, b: null, im: null })); k.cap = k.soft ? (small ? 48 : 96) : (small ? 24 : 40); } }
          if (H) { while (i < H.o.length) { const L = H.f[H.o[i]][1]; if (n < off + L) break; k.f[H.o[i]].b = buf.slice(off, off + L); off += L; i++; } if (!k.ok && i * H.gop >= H.f.length) k.ok = true; } }
        if (!H || i < H.o.length) throw 0; } catch (e) { fail(k); } })(); return k; };
    const fail = k => { k.bad = true; k.ok = false; try { k.dec && k.dec.state !== 'closed' && k.dec.close(); } catch (e) { } for (const f of k.f) if (f.im) { f.im.close(); f.im = null; } };
    const at = (k, g) => { const a = (g % 360 + 360) % 360, F = k.f; let l = 0, r = F.length; while (r - l > 1) { const m = l + r >> 1; if (F[m].a <= a) l = m; else r = m; } return l; };      /* 이 각도 바로 앞의 장면 번호 */
    const trim = (k, g) => { const L = k.f.filter(x => x.im); if (L.length > k.cap) L.sort((p, q) => Math.abs(wrapA(q.a - g)) - Math.abs(wrapA(p.a - g))).slice(0, L.length - k.cap).forEach(x => { x.im.close(); x.im = null; }); };
    const run = (k, ids, c) => { if (!k.dec || k.dec.state === 'closed') { k.dec = new VideoDecoder({ output: fr => { const f = k.f[fr.timestamp]; if (!f || f.im || k.bad) { fr.close(); return; } if (k.soft) f.im = fr; else createImageBitmap(fr).then(im => { fr.close(); if (f.im || k.bad) im.close(); else f.im = im; }, () => fr.close()); }, error: () => fail(k) }); k.dec.configure(k.cf); }
      k.busy = true; try { for (const i of ids) k.dec.decode(new EncodedVideoChunk({ type: i % k.gop ? 'delta' : 'key', timestamp: i, data: k.f[i].b })); } catch (e) { fail(k); return; }
      k.dec.flush().then(() => { k.busy = false; trim(k, c.g); if (spin && spin.k === k) { if (!raf) raf = requestAnimationFrame(frame); } else plan(k, c, c.dir || 1); }, () => { k.busy = false; if (!k.bad) fail(k); }); };
    /* 다음에 풀 묶음 고르기: 지금 자리 → 가는 쪽 → 그다음 → 뒤쪽. 아주 빨리 돌릴 때는 열쇠 장면만 풀어 따라간다 */
    const plan = (k, c, dir) => { if (k.bad || k.busy || !k.ok) return; const N = Math.ceil(k.f.length / k.gop), g0 = Math.floor(at(k, c.g) / k.gop), step = Math.abs(c.sp || 0), ids = g => { const a = []; for (let i = g * k.gop; i < Math.min(k.f.length, (g + 1) * k.gop); i++) { if (!k.f[i].b) break; a.push(i); } return a; }, need = a => a.some(i => !k.f[i].im);
      if (step > 3) for (let q = 0; q <= 6; q++) { const i = ((g0 + dir * q) % N + N) % N * k.gop; if (!k.f[i].im) return run(k, [i], c); }
      for (const q of small || !k.soft ? [0, dir, -dir] : [0, dir, 2 * dir, -dir]) { const a = ids(((g0 + q) % N + N) % N); if (a.length && need(a)) return run(k, a, c); } };
    const CV = new WeakMap(); let raf = 0, spin = null, last = 0;
    /* 그림판은 영상과 같은 자리에 겹쳐 놓는다. 영상이 다시 돌면 걷는다 */
    const board = (x, v) => { let c = CV.get(x); if (c) return c; const el = document.createElement('canvas'); el.className = 'ob-cv'; v.parentNode.appendChild(el); if (getComputedStyle(v.parentNode).position === 'static') v.parentNode.style.position = 'relative'; c = { el, g: 0, want: 0, v: 0, sp: 0, dir: 1, now: null, live: false }; CV.set(x, c); v.addEventListener('play', () => { c.live = false; el.classList.remove('on'); if (c.end) c.end.classList.remove('on'); }); return c; };
    const put = (c, k, f, u, f2) => { c.sa = f.a + (f2 ? wrapA(f2.a - f.a) * u : 0); /* 지금 보이는 장면의 각도: 불 · 연기는 손이 아니라 이 각도에 맞춘다(빨리 끌어도 창에서 밀리지 않게) */ if (c.el.width !== k.w) { c.el.width = k.w; c.el.height = k.h; } const X = c.el.getContext('2d'); X.globalAlpha = 1; X.drawImage(f.im, 0, 0, k.w, k.h); if (f2 && u > .03) { X.globalAlpha = u; X.drawImage(f2.im, 0, 0, k.w, k.h); X.globalAlpha = 1; } if (c.live) c.el.classList.add('on'); };
    /* 살아 있는 연기 · 불(orbitSmoke · 2026-12-28 사용자 요청 「드래그 멈춰도 다시 화염 · 연기 움직이게」): 연기 없는 묶음 위에 지금 각도의 연기를 늘 그린다(ts/orbit-smoke.js). 연기 시각은 영상의 것을 이어받는다 */
    /* 장면마다 그리는 파일이 다르면 요소의 orbitFx 로 준다(2026-12-31 — 지휘대장 21쪽 공장: ts/orbit-fx21.js, window.OrbitFx). 없으면 전처럼 빌라용 ts/orbit-smoke.js */
    const OS0 = 'ts/orbit-smoke.js?v=2', OSJ = {}, OSM = {}, osmoke = (u = OS0) => OSJ[u] = OSJ[u] || new Promise(ok => { const s = document.createElement('script'); s.src = u; s.onload = () => { OSM[u] = u === OS0 ? window.OrbitSmoke : window.OrbitFx; ok(OSM[u].load()); }; s.onerror = () => { OSJ[u] = null; ok(); }; document.head.appendChild(s); });
    const puff = (x, v, c, k) => { if (!(k.fine || x.dataset.osfx) || !x.dataset.osmoke || c.fxOn) return; if (!c.fx) { c.fx = document.createElement('canvas'); c.fx.className = 'ob-cv ob-fx'; c.fx.width = small ? 640 : 960; c.fx.height = small ? 360 : 540; c.el.after(c.fx); } c.fxOn = true; const T0 = v.currentTime + 9, t0 = performance.now(), X = c.fx.getContext('2d'); let pt = 0;
      const loop = now => { if (!c.live || !x.isConnected) { c.fxOn = false; c.fx.classList.remove('on'); return; } requestAnimationFrame(loop); if (now - pt < 30 && c.g === c.want || document.hidden || !x.closest('.is-active')) return; pt = now; const M = OSM[x.dataset.osfx || OS0]; if (!M || !M.ready() || !c.el.classList.contains('on')) return; M.draw(X, c.sa == null ? c.g : c.sa, T0 + (CALM.matches ? 0 : (performance.now() - t0) / 1000)); c.fx.classList.add('on'); }; requestAnimationFrame(loop); };
    const CALM = matchMedia('(prefers-reduced-motion: reduce)');
    /* 영상이 끝까지 돌면 그 자리에서 이어 받아 연기 · 불이 멈추지 않게 한다. 끝 화면의 확대 창(그림)은 끌기 시작하면 걷는다 */
    document.addEventListener('ended', e => { const v = e.target, x = v.closest && v.closest('.ts-el[data-osmoke]'); if (!x || o || !x.closest('.is-active')) return; const kf = FN.get(x.dataset.ofine), kp = x.dataset.osfx && PK.get(x.dataset.opack), k = kf && kf.ok && !kf.bad ? kf : kp && kp.f.length >= 12 ? kp : null; if (!k) return; const c = board(x, v); if (c.live) return; c.g = c.want = 360; c.v = 0; c.now = null; c.live = true; if (x.dataset.osmoke !== '1') { if (!c.end) { c.end = new Image(); c.end.className = 'ob-cv ob-end'; c.end.alt = ''; c.end.src = x.dataset.osmoke; v.parentNode.appendChild(c.end); } c.end.classList.add('on'); } puff(x, v, c, k); spin = { c, k }; if (!raf) raf = requestAnimationFrame(frame); }, true);
    const frame = now => { raf = 0; const s = spin; if (!s) return; const { c, k } = s; const held = o && o.c === c, dt = Math.min(50, Math.max(4, now - (last || now - 16.7))); last = now;
      if (!held) { c.want += c.v * dt / 16.7; c.v *= Math.exp(-dt / 260); if (Math.abs(c.v) < .02) { c.v = 0; if (k.fine && !s.snap) { s.snap = true; const i = at(k, c.want), b = k.f[(i + 1) % k.f.length], p = k.f[i], d0 = wrapA(p.a - c.want), d1 = wrapA(b.a - c.want); c.want += Math.abs(d0) < Math.abs(d1) ? d0 : d1; } } } else s.snap = false;
      const d = c.want - c.g, st = d * (1 - Math.exp(-dt / (held ? 28 : 45))); c.g += st; c.sp = st * 16.7 / dt; if (Math.abs(c.want - c.g) < .02) c.g = c.want; if (d) c.dir = Math.sign(d);
      if (k.fine) { plan(k, c, c.dir); const i = at(k, c.g), a = k.f[i], b = k.f[(i + 1) % k.f.length]; let f = null, u = 0, f2 = null;
        if (a.im && b.im) { u = Math.max(0, Math.min(1, wrapA(c.g - a.a) / (wrapA(b.a - a.a) || 1))); if (Math.abs(c.sp) < 1.4) { f = a; f2 = b; } else f = u < .5 ? a : b; } else f = near(k, c.g, true);
        if (f) { const id = f.i + '|' + (f2 ? u.toFixed(2) : ''); if (id !== c.now) { put(c, k, f, u, f2); c.now = id; } }
        if (held || c.v || c.g !== c.want || !(a.im && b.im)) raf = k.bad ? 0 : requestAnimationFrame(frame); else { spin = null; last = 0; } return; }
      const dir = c.dir, t = near(k, c.want), n = near(k, c.g); load(k, t, c); load(k, n, c); for (let i = 1; i <= 3; i++) load(k, near(k, c.g + dir * 2.5 * i), c);
      const f = near(k, c.g, true); if (f) { f.t = ++k.at; if (f !== c.now) { put(c, k, f); c.now = f; } }
      if (held || c.v || c.g !== c.want || c.now !== near(k, c.g)) raf = requestAnimationFrame(frame); else { spin = null; last = 0; } };
    setInterval(() => { for (let i = cur + 2; i <= cur + 3; i++) if (S[i] && !document.hidden && (S[i].els || []).some(e => e.kind === 'floor3d')) TS.wgWarm(els[i]); /* 입체 평면도는 세 장 앞에서부터 */ for (const i of [cur, cur + 1]) { const s = S[i]; if (!s || document.hidden) continue; for (const e of s.els || []) { if (e.kind === 'floor3d') { TS.wgWarm(els[i]); continue; } /* 입체 평면도는 앞 장에서 미리 받아 둔다 */ const q = e.orbitFine && fine(e.orbitFine); if (e.orbitSmoke) osmoke(e.orbitFx || undefined); if (e.orbitPack && !(q && !q.bad) && typeof createImageBitmap === 'function') pack(e.orbitPack); } } }, 900);
    const start = (x0, y0, e) => { if (e.target.closest && e.target.closest('button, a, input, #bar, .ob-no')) return; const x = box(); if (!x || o) return; const v = x.querySelector('video'); if (!v || !v.duration) return; const T = tab(x), q = x.dataset.ofine && FN.get(x.dataset.ofine), k = q && q.ok && !q.bad ? q : x.dataset.opack && PK.get(x.dataset.opack), c0 = CV.get(x); if (c0) c0.v = 0;
      o = { x, v, T, x0, y0, g: c0 && c0.live ? c0.want : t2g(T, v.currentTime), on: false, want: null, k: k && k.f.length >= 12 ? k : null, px: x0, pt: 0 }; if (o.k && o.k.fine) plan(o.k, { g: o.g, sp: 0 }, 1); /* 누르는 순간 그 자리 장면을 미리 푼다 */ };
    const move = (px, py, e) => { if (!o) return; const dx = px - o.x0, dy = py - o.y0; if (!o.on) { if (Math.abs(dx) < 9 || Math.abs(dx) < Math.abs(dy) * 1.2) return; o.on = true; o.x0 = px; clearTimeout(lp); o.v.pause(); B.classList.add('ob-drag'); LEFT.add(o.x); say(o.x, false); if (o.k) { const c = o.c = board(o.x, o.v); if (!c.live) { c.g = o.g; c.now = null; c.live = true; } if (c.end) c.end.classList.remove('on'); puff(o.x, o.v, c, o.k); c.want = o.g; c.v = 0; } else o.v.addEventListener('seeked', seek); return; }
      if (e.cancelable) e.preventDefault(); const w = o.x.getBoundingClientRect().width || innerWidth, g = o.g + dx / w * 340;      /* 각도가 커지면 앞면이 오른쪽으로 간다 → 오른쪽으로 끌면 커지게(손가락이 끄는 쪽으로 건물이 따라온다) */
      if (o.c) { const now = performance.now(), dt = now - (o.pt || now - 16); if (dt > 0) o.c.v = o.c.v * .6 + (px - o.px) / w * 340 / Math.max(8, dt) * 16.7 * .4; o.px = px; o.pt = now; o.c.want = g; spin = { c: o.c, k: o.k }; if (!raf) raf = requestAnimationFrame(frame); return; }
      o.want = Math.min(o.v.duration - .04, g2t(o.T, g)); seek(); };
    const end = () => { if (!o) return false; const on = o.on, k = o; o = null; if (on) { if (k.c) { if (performance.now() - k.pt > 90) k.c.v = 0; k.c.v = Math.max(-5, Math.min(5, k.c.v)); spin = { c: k.c, k: k.k }; if (!raf) raf = requestAnimationFrame(frame); } else { if (k.want != null) k.v.currentTime = k.want; k.v.removeEventListener('seeked', seek); } B.classList.remove('ob-drag'); eat = Date.now() + 350; } return on; };
    wrap.addEventListener('mousedown', e => { if (e.button === 0) start(e.clientX, e.clientY, e); }); addEventListener('mousemove', e => { if (o) { if (!e.buttons) end(); else move(e.clientX, e.clientY, e); } }); addEventListener('mouseup', () => end());
    wrap.addEventListener('dragstart', e => { if (o) e.preventDefault(); });
    wrap.addEventListener('touchstart', e => { if (e.touches.length === 1) start(e.touches[0].clientX, e.touches[0].clientY, e); else end(); }, { passive: true }); wrap.addEventListener('touchmove', e => { if (e.touches.length === 1) move(e.touches[0].clientX, e.touches[0].clientY, e); }, { passive: false }); wrap.addEventListener('touchcancel', () => end());
    return { end, busy: () => !!(o && o.on) };
  })();
  wrap.addEventListener('touchstart', e => { if (e.touches.length > 1) { multi = Date.now(); clearTimeout(lp); return; } tx = e.touches[0].clientX; ty = e.touches[0].clientY; tt = Date.now();
    clearTimeout(lp); if (!(e.target.closest && e.target.closest('video, iframe'))) lp = setTimeout(() => { eat = Date.now() + 700; showBar(); try { navigator.vibrate && navigator.vibrate(10); } catch (x) { } }, 620); }, { passive: true });
  wrap.addEventListener('touchmove', e => { if (e.touches.length > 1) { multi = Date.now(); clearTimeout(lp); return; } if (Math.hypot(e.touches[0].clientX - tx, e.touches[0].clientY - ty) > 12) clearTimeout(lp); }, { passive: true });
  wrap.addEventListener('touchend', e => { clearTimeout(lp); if (OB.end()) return; if (Date.now() - multi < 500 || e.touches.length) { multi = Date.now(); return; } const dx = e.changedTouches[0].clientX - tx, dy = e.changedTouches[0].clientY - ty, ms = Date.now() - tt;
    if (ty > innerHeight * .82 && dy < -36 && Math.abs(dy) > Math.abs(dx)) { eat = Date.now() + 300; showBar(); return; } // 아래 가장자리에서 밀어 올리기
    if (ms < 900 && Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(dy) * 1.5) { eat = Date.now() + 400; if (barOn()) hideBar(); if (dx < 0) next(); else prev(); } });
  wrap.addEventListener('touchcancel', () => clearTimeout(lp));
  /* 마우스 커서는 가만히 두면 감춘다(막대와는 별개) */
  let idle = 0; const wake = () => { B.classList.remove('idle'); clearTimeout(idle); idle = setTimeout(() => B.classList.add('idle'), 2600); }; addEventListener('mousemove', wake); wake();
  /* 태블릿 · 휴대전화의 뒤로 가기 = 나가기 */
  if (!ALONE && !EMBED) { try { history.pushState({ tsPlay: 1 }, '', location.href); } catch (e) { } addEventListener('popstate', () => { if (!helpEl) return back(); helpClose(); try { history.pushState({ tsPlay: 1 }, '', location.href); } catch (e) { } }); }
  /* 처음 한 번: 메뉴 꺼내는 법 */
  if (!LS('taestep:playhint')) { setTimeout(() => { tip.textContent = matchMedia('(hover: none)').matches ? RD.on() ? '아래 막대를 밀어 올리면 메뉴' : '아래 손잡이를 누르거나 밀어 올리면 메뉴가 나옵니다' : '마우스를 화면 맨 아래로 가져가면 메뉴가 나옵니다 · 도움말 F1'; tip.classList.add('on', 'long'); grip.classList.add('ping'); setTimeout(() => { tip.classList.remove('on', 'long'); grip.classList.remove('ping'); }, 3000); }, 900); LSS('taestep:playhint', '1'); }
})();
