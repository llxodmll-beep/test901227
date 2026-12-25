/* TAESTEP 메인 화면 — 가운데 인물 + 양옆 메뉴 가지(2026-12-24 사용자 결정)
   · 인물 세 장(기동복 = 훈련 · 교육 / 방화복 = 현장지휘 / 근무복 = 업무)은 그림에서 오려 낸 것(ts/art/hub-f1~3.webp).
   · 메뉴에 마우스를 올리거나 초점을 주면 그 묶음의 인물로 바뀌고 그 가지만 켜진다. 가만히 두면 8초마다 다음 인물로 넘어간다.
   · 가지(선)는 넓은 화면에서만 그린다. 휴대전화(639px 이하)는 인물 양옆의 상징 단추 9개와 가지, 그 사이 크기(태블릿 세로 · 휴대전화 가로)는 묶음별 목록. 빛 입자 · 마우스 따라 움직임은 없다(차분하게). */
'use strict';
(() => {
  const g = document.getElementById('gate'); if (!g || !g.classList.contains('hub')) return;
  const fig = document.getElementById('hubFig'), svg = document.getElementById('hubLinks'), nodes = [...g.querySelectorAll('.hub-node')], tabs = [...g.querySelectorAll('.hub-tabs button')];
  /* 배경 장면: 인물을 오려 낸 원래 그림을 인물 뒤에 같은 자리 · 같은 크기로 깐다(오린 인물이 그림 속 인물 위에 딱 겹친다).
     [그림 속 인물의 왼쪽 x, 위 y, 인물 너비, 그림 파일] — 그림은 1536×1024. 그림을 바꾸면 이 숫자도 다시 잰다.
     hub-bg1~3.jpg = 원래 그림(gate-hero1f · gate-hero2 · gate-hero3c)에서 파랑 · 청록의 채도만 낮춘 판(2026-12-24 사용자 요청). */
  const bgs = document.getElementById('hubBg'), BG = { 1: [1124, 196, 354, 'ts/art/hub-bg1.jpg'], 2: [1020, 100, 500, 'ts/art/hub-bg2.jpg'], 3: [1075, 166, 410, 'ts/art/hub-bg3.jpg'] };
  const place = () => { if (!bgs) return; const G = g.getBoundingClientRect();
    fig.querySelectorAll('img').forEach(im => { const f = +im.dataset.f, b = bgs.querySelector(`i[data-f="${f}"]`), r = im.getBoundingClientRect(), m = BG[f]; if (!b || !m || r.width < 20) return;
      const w0 = r.width / POP, h0 = r.height / POP, x0 = r.left + r.width / 2 - w0 / 2, y0 = r.bottom - h0, k = w0 / m[2]; /* 인물은 아래 가운데를 축으로 POP 배 키워 둔다 */
      b.style.width = (1536 * k).toFixed(1) + 'px'; b.style.height = (1024 * k).toFixed(1) + 'px'; b.style.left = (x0 - G.left + g.scrollLeft - m[0] * k).toFixed(1) + 'px'; b.style.top = (y0 - G.top + g.scrollTop - m[1] * k).toFixed(1) + 'px'; }); };
  const POP = 1.045, GAP = 8000; let cur = 1, hot = null, due = Date.now() + GAP, raf = 0, want = 0, dwell = 0;
  /* 장면은 인물 그림과 배경 그림을 둘 다 받은 뒤에만 보여 준다(덜 받은 장면으로 바뀌어 인물이 사라지던 문제). 받는 중이면 기다렸다가 바뀐다 */
  const ok = { 1: { p: false, b: false }, 2: { p: false, b: false }, 3: { p: false, b: false } }, ready = f => ok[f].p && ok[f].b;
  const fetchBg = f => { const m = BG[f], b = bgs && bgs.querySelector(`i[data-f="${f}"]`); if (!m || !b || b.dataset.q) { if (!b) ok[f].b = true; return; } b.dataset.q = 1; let n = 0;
    const go = () => { const im = new Image(); im.onload = () => { b.style.backgroundImage = `url('${im.src}')`; ok[f].b = true; settle(); }; im.onerror = () => { if (++n < 3) setTimeout(go, 3000); else { ok[f].b = true; settle(); } }; im.src = m[3] + (n ? '?r=' + n : ''); }; go(); };
  const settle = () => { if (want && ready(want)) { const f = want; want = 0; show(f); } else draw(); };
  const shown = () => !g.hidden && document.visibilityState !== 'hidden';
  const wide = () => getComputedStyle(svg).display !== 'none';
  const load = f => { const im = fig.querySelector(`img[data-f="${f}"]`); if (!im) return; if (!im.getAttribute('src') && im.dataset.src) im.src = im.dataset.src; if (im.complete && im.naturalWidth) ok[f].p = true; fetchBg(f); };
  const show = f => {
    load(f); if (!ready(f)) { want = f; return; }
    want = 0; cur = f; fig.querySelectorAll('img').forEach(i => i.classList.toggle('on', +i.dataset.f === f)); if (bgs) bgs.querySelectorAll('i').forEach(i => i.classList.toggle('on', +i.dataset.f === f));
    tabs.forEach(b => { const on = +b.dataset.f === f; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    g.querySelectorAll('.hub-node, .hub-grp').forEach(n => n.classList.toggle('grp-on', +n.dataset.f === f));
    draw();
  };
  const draw = () => { cancelAnimationFrame(raf); raf = requestAnimationFrame(() => {
    if (shown()) place();
    if (!shown() || !wide()) { svg.innerHTML = ''; return; }
    const G = g.getBoundingClientRect(), h = fig.getBoundingClientRect(), cy = h.top + h.height * .5 - G.top; let o = '';
    svg.setAttribute('viewBox', `0 0 ${G.width} ${G.height}`);
    const mini = matchMedia('(max-width: 639px)').matches;
    nodes.forEach(n => { const r = (mini ? n.querySelector('.hub-ic') : n).getBoundingClientRect(); if (!r.width) return; const left = r.left + r.width / 2 < h.left + h.width / 2;
      const x1 = (left ? r.right : r.left) - G.left, y1 = r.top + r.height / 2 - G.top, x2 = h.left - G.left + h.width * (left ? .3 : .7), y2 = cy + (y1 - cy) * .25, mx = (x1 + x2) / 2;
      const c = n === hot ? ' class="hot"' : +n.dataset.f === cur ? ' class="on"' : '';
      o += `<path${c} d="M${x1.toFixed(1)},${y1.toFixed(1)} C${mx.toFixed(1)},${y1.toFixed(1)} ${mx.toFixed(1)},${y2.toFixed(1)} ${x2.toFixed(1)},${y2.toFixed(1)}"/><circle${c} cx="${x1.toFixed(1)}" cy="${y1.toFixed(1)}" r="3"/>`;
      if (c) o += `<path class="run" pathLength="100" d="M${x2.toFixed(1)},${y2.toFixed(1)} C${mx.toFixed(1)},${y2.toFixed(1)} ${mx.toFixed(1)},${y1.toFixed(1)} ${x1.toFixed(1)},${y1.toFixed(1)}"/>`; });
    svg.innerHTML = o; }); };
  /* 메뉴 위를 빠르게 훑을 때 장면이 연달아 바뀌지 않게, 0.16초 머문 뒤에 바꾼다(가지의 색은 바로 바뀐다) */
  const enter = n => { hot = n; due = 0; draw(); clearTimeout(dwell); dwell = setTimeout(() => { if (hot === n && +n.dataset.f !== cur) show(+n.dataset.f); }, 160); }, leave = n => { if (hot === n) { hot = null; clearTimeout(dwell); want = 0; due = Date.now() + GAP; draw(); } };
  nodes.forEach(n => { n.addEventListener('pointerenter', e => { if (e.pointerType !== 'touch') enter(n); }); n.addEventListener('pointerleave', () => leave(n)); n.addEventListener('focus', () => enter(n)); n.addEventListener('blur', () => leave(n)); });
  tabs.forEach(b => { b.onclick = () => { hot = null; due = Date.now() + GAP * 1.5; show(+b.dataset.f); }; });
  /* 시간은 시계로 잰다 — 화면을 쉬었다 돌아와도 이어서 바뀐다. 가려져 있는 동안은 세지 않는다 */
  setInterval(() => { if (!shown() || hot) { if (!hot) due = Date.now() + GAP; return; } if (!due) { due = Date.now() + GAP; return; } if (Date.now() >= due) { due = Date.now() + GAP; let f = cur; for (let i = 0; i < 3; i++) { f = f % 3 + 1; if (ready(f)) break; } if (f !== cur && ready(f)) show(f); } }, 500);
  addEventListener('resize', draw); addEventListener('hashchange', () => setTimeout(draw, 30)); addEventListener('pageshow', draw);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(draw);
  new MutationObserver(draw).observe(document.documentElement, { attributes: true, attributeFilter: ['class'] }); /* 관리자 ↔ 게스트로 바뀌면 칸 크기가 달라진다 */
  fig.querySelectorAll('img').forEach(im => { const f = +im.dataset.f; im.addEventListener('load', () => { ok[f].p = true; settle(); }); im.addEventListener('error', () => { if (!im.dataset.r) { im.dataset.r = 1; setTimeout(() => { im.src = (im.dataset.src || im.getAttribute('src')) + '?r=1'; }, 3000); } }); });
  load(1); cur = 1; ok[1].p = true; /* 첫 인물은 문서에 바로 들어 있다 — 배경을 기다리지 않고 먼저 보인다 */
  fig.querySelectorAll('img').forEach(i => i.classList.toggle('on', +i.dataset.f === 1)); if (bgs) bgs.querySelectorAll('i').forEach(i => i.classList.toggle('on', +i.dataset.f === 1));
  g.querySelectorAll('.hub-node, .hub-grp').forEach(n => n.classList.toggle('grp-on', +n.dataset.f === 1)); draw();
  setTimeout(() => { load(2); load(3); }, 300);
  /* 계기판(2026-12-25 사용자 요청 「자비스 느낌」): 실제 시각만 적는다(뜻 없는 숫자는 넣지 않는다). 링 · 가지의 신호는 app.css 의 .hub-hud · .run */
  const ck = document.getElementById('hubClock'), tick = () => { if (!ck || !shown()) return; const d = new Date(), z = n => String(n).padStart(2, '0'); ck.innerHTML = `<b>${z(d.getHours())}:${z(d.getMinutes())}<i>:${z(d.getSeconds())}</i></b> ${d.getMonth() + 1}월 ${d.getDate()}일 ${'일월화수목금토'[d.getDay()]}요일`; };
  tick(); setInterval(tick, 1000);
  g.classList.add('boot'); setTimeout(() => { g.classList.remove('boot'); draw(); }, 1500);
})();
