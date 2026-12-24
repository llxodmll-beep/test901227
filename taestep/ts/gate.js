/* TAESTEP 메인 화면 — 가운데 인물 + 양옆 메뉴 가지(2026-12-24 사용자 결정)
   · 인물 세 장(기동복 = 훈련 · 교육 / 방화복 = 현장지휘 / 근무복 = 업무)은 그림에서 오려 낸 것(ts/art/hub-f1~3.webp).
   · 메뉴에 마우스를 올리거나 초점을 주면 그 묶음의 인물로 바뀌고 그 가지만 켜진다. 가만히 두면 8초마다 다음 인물로 넘어간다.
   · 가지(선)는 넓은 화면에서만 그린다. 좁은 화면은 인물 아래에 묶음별 목록. 빛 입자 · 마우스 따라 움직임은 없다(차분하게). */
'use strict';
(() => {
  const g = document.getElementById('gate'); if (!g || !g.classList.contains('hub')) return;
  const fig = document.getElementById('hubFig'), svg = document.getElementById('hubLinks'), nodes = [...g.querySelectorAll('.hub-node')], tabs = [...g.querySelectorAll('.hub-tabs button')];
  /* 배경 장면: 인물을 오려 낸 원래 그림을 인물 뒤에 같은 자리 · 같은 크기로 깐다(오린 인물이 그림 속 인물 위에 딱 겹친다).
     [그림 속 인물의 왼쪽 x, 위 y, 인물 너비, 그림 파일] — 그림은 1536×1024. 그림을 바꾸면 이 숫자도 다시 잰다. */
  const bgs = document.getElementById('hubBg'), BG = { 1: [1124, 196, 354, 'ts/art/gate-hero1f.jpg'], 2: [1020, 100, 500, 'ts/art/gate-hero2.jpg'], 3: [1075, 166, 410, 'ts/art/gate-hero3c.jpg'] };
  const place = () => { if (!bgs) return; const G = g.getBoundingClientRect();
    fig.querySelectorAll('img').forEach(im => { const f = +im.dataset.f, b = bgs.querySelector(`i[data-f="${f}"]`), r = im.getBoundingClientRect(), m = BG[f]; if (!b || !m || r.width < 20) return;
      const k = r.width / m[2]; if (!b.style.backgroundImage && (f === cur || im.complete)) b.style.backgroundImage = `url('${m[3]}')`;
      b.style.width = (1536 * k).toFixed(1) + 'px'; b.style.height = (1024 * k).toFixed(1) + 'px'; b.style.left = (r.left - G.left + g.scrollLeft - m[0] * k).toFixed(1) + 'px'; b.style.top = (r.top - G.top + g.scrollTop - m[1] * k).toFixed(1) + 'px'; }); };
  const GAP = 8000; let cur = 1, hot = null, due = Date.now() + GAP, raf = 0;
  const shown = () => !g.hidden && document.visibilityState !== 'hidden';
  const wide = () => getComputedStyle(svg).display !== 'none';
  const load = f => { const im = fig.querySelector(`img[data-f="${f}"]`); if (im && !im.getAttribute('src') && im.dataset.src) im.src = im.dataset.src; return im; };
  const show = f => {
    cur = f; load(f); fig.querySelectorAll('img').forEach(i => i.classList.toggle('on', +i.dataset.f === f)); if (bgs) bgs.querySelectorAll('i').forEach(i => i.classList.toggle('on', +i.dataset.f === f));
    tabs.forEach(b => { const on = +b.dataset.f === f; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    g.querySelectorAll('.hub-node, .hub-grp').forEach(n => n.classList.toggle('grp-on', +n.dataset.f === f));
    draw();
  };
  const draw = () => { cancelAnimationFrame(raf); raf = requestAnimationFrame(() => {
    if (shown()) place();
    if (!shown() || !wide()) { svg.innerHTML = ''; return; }
    const G = g.getBoundingClientRect(), h = fig.getBoundingClientRect(), cy = h.top + h.height * .5 - G.top; let o = '';
    svg.setAttribute('viewBox', `0 0 ${G.width} ${G.height}`);
    nodes.forEach(n => { const r = n.getBoundingClientRect(); if (!r.width) return; const left = r.left + r.width / 2 < h.left + h.width / 2;
      const x1 = (left ? r.right : r.left) - G.left, y1 = r.top + r.height / 2 - G.top, x2 = h.left - G.left + h.width * (left ? .3 : .7), y2 = cy + (y1 - cy) * .25, mx = (x1 + x2) / 2;
      const c = n === hot ? ' class="hot"' : +n.dataset.f === cur ? ' class="on"' : '';
      o += `<path${c} d="M${x1.toFixed(1)},${y1.toFixed(1)} C${mx.toFixed(1)},${y1.toFixed(1)} ${mx.toFixed(1)},${y2.toFixed(1)} ${x2.toFixed(1)},${y2.toFixed(1)}"/><circle${c} cx="${x1.toFixed(1)}" cy="${y1.toFixed(1)}" r="3"/>`; });
    svg.innerHTML = o; }); };
  const enter = n => { hot = n; due = 0; show(+n.dataset.f); }, leave = n => { if (hot === n) { hot = null; due = Date.now() + GAP; draw(); } };
  nodes.forEach(n => { n.addEventListener('pointerenter', e => { if (e.pointerType !== 'touch') enter(n); }); n.addEventListener('pointerleave', () => leave(n)); n.addEventListener('focus', () => enter(n)); n.addEventListener('blur', () => leave(n)); });
  tabs.forEach(b => { b.onclick = () => { hot = null; due = Date.now() + GAP * 1.5; show(+b.dataset.f); }; });
  /* 시간은 시계로 잰다 — 화면을 쉬었다 돌아와도 이어서 바뀐다. 가려져 있는 동안은 세지 않는다 */
  setInterval(() => { if (!shown() || hot) { if (!hot) due = Date.now() + GAP; return; } if (!due) { due = Date.now() + GAP; return; } if (Date.now() >= due) { due = Date.now() + GAP; show(cur % 3 + 1); } }, 500);
  addEventListener('resize', draw); addEventListener('hashchange', () => setTimeout(draw, 30)); addEventListener('pageshow', draw);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(draw);
  new MutationObserver(draw).observe(document.documentElement, { attributes: true, attributeFilter: ['class'] }); /* 관리자 ↔ 게스트로 바뀌면 칸 크기가 달라진다 */
  fig.querySelectorAll('img').forEach(im => im.addEventListener('load', draw));
  setTimeout(() => { load(2); load(3); }, 900);
  show(1);
})();
