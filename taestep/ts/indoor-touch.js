/* INDOOR MAP 손가락으로 다루기 (2026-12-29 사용자 요청 — 폰 · 갤럭시탭에서도)
   두 손가락 = 확대 · 축소, 확대한 뒤 한 손가락 = 도면 밀기, 톡 누르기 = 지점 찍기 · 고르기.
   손가락은 뗄 때 누른 것으로 친다(화면을 밀거나 확대하다가 지점이 찍히지 않게). 지점 옮기기는 먼저 고른 지점만 끌린다.
   확대는 #map 에 transform 으로 걸어 svgPos(좌표)는 그대로 맞는다. 확대해도 지점 표시의 화면 크기는 그대로다(overlay 가 zv.z 로 나눔). */
'use strict';
const zv = { z: 1, x: 0, y: 0 };
const IZoom = (() => {
  const box = () => $('#mapV'), MAX = 6; let key = '', raf = 0, one = null, pin = null, slid = 0; const on = new Map();
  function put() { const b = box(), w = b.clientWidth, h = b.clientHeight; zv.z = Math.min(MAX, Math.max(1, zv.z)); if (zv.z < 1.02) zv.z = 1; zv.x = Math.min(0, Math.max(w - w * zv.z, zv.x)); zv.y = Math.min(0, Math.max(h - h * zv.z, zv.y));
    $('#map').style.transform = zv.z === 1 ? '' : `translate(${zv.x}px,${zv.y}px) scale(${zv.z})`; look(); if (!raf) raf = requestAnimationFrame(() => { raf = 0; if (P && ui.view === '2d') drawOv(); }); }
  function look() { const b = box(); b.style.touchAction = zv.z > 1 || ui.mode === 'crop' ? 'none' : 'pan-y'; b.classList.toggle('big', zv.z > 1); $('#zNow').textContent = Math.round(zv.z * 100) + '%'; $('#zAll').disabled = $('#zOut').disabled = zv.z === 1; $('#zIn').disabled = zv.z >= MAX; }
  function at(nz, cx, cy) { const r = box().getBoundingClientRect(), px = cx - r.left, py = cy - r.top, k = Math.min(MAX, Math.max(1, nz)) / zv.z; zv.x = px - (px - zv.x) * k; zv.y = py - (py - zv.y) * k; zv.z *= k; put(); }
  const mid = nz => { const r = box().getBoundingClientRect(); at(nz, r.left + r.width / 2, r.top + r.height / 2); };
  const reset = () => { zv.z = 1; zv.x = zv.y = 0; put(); };
  /* 층을 바꾸거나 입체 그림으로 바꾸면 전체 보기로 */
  function sync(k) { if (k !== key) { key = k; if (zv.z !== 1) { reset(); return; } } look(); }
  /* 두 손가락이 되면 하던 끌기는 없던 일로 */
  function undo() { if (drag) { if (drag.moved) P.points = JSON.parse(drag.snap); drag = null; } if (ui.mode === 'crop' && tool.crop && tool.crop.drag) tool.crop = null; one = null; }
  const near = e => { let best = null, d = 26; document.querySelectorAll('#ov g.pt').forEach(g => { const c = g.querySelector('circle').getBoundingClientRect(), q = Math.hypot(c.left + c.width / 2 - e.clientX, c.top + c.height / 2 - e.clientY); if (q < d) { d = q; best = g; } }); return best; };
  function start() {
    const b = box();
    b.addEventListener('pointerdown', e => {
      if (e.target.closest('button')) return; const soft = e.pointerType !== 'mouse'; if (soft && e.isPrimary) on.clear(); if (soft) on.set(e.pointerId, { x: e.clientX, y: e.clientY });
      if (on.size === 2) { undo(); const [p, q] = [...on.values()]; pin = { d: Math.hypot(p.x - q.x, p.y - q.y) || 1, z: zv.z, x: (p.x + q.x) / 2, y: (p.y + q.y) / 2 }; slid = Date.now(); e.stopPropagation(); return; }
      if (on.size > 2) { e.stopPropagation(); return; }
      if (ui.mode === 'crop') return; const g = e.target.closest('g.pt');
      if (g && (!soft || g.dataset.id === ui.sel)) return; // 이미 고른 지점은 끌어서 옮긴다
      if (!soft && (zv.z === 1 || ui.mode !== 'off' || e.button)) return;
      e.stopPropagation(); one = { id: e.pointerId, t: e.target, x: e.clientX, y: e.clientY, lx: e.clientX, ly: e.clientY, mv: false };
    }, true);
    b.addEventListener('pointermove', e => {
      if (on.has(e.pointerId)) on.set(e.pointerId, { x: e.clientX, y: e.clientY });
      if (pin) { e.stopPropagation(); if (on.size < 2) return; const [p, q] = [...on.values()], x = (p.x + q.x) / 2, y = (p.y + q.y) / 2; zv.x += x - pin.x; zv.y += y - pin.y; pin.x = x; pin.y = y; at(pin.z * Math.hypot(p.x - q.x, p.y - q.y) / pin.d, x, y); return; }
      if (!one || one.id !== e.pointerId) return; e.stopPropagation();
      if (!one.mv && Math.hypot(e.clientX - one.x, e.clientY - one.y) < 9) return; if (!one.mv) { one.mv = true; try { b.setPointerCapture(e.pointerId); } catch (x) { } }
      if (zv.z > 1) { zv.x += e.clientX - one.lx; zv.y += e.clientY - one.ly; put(); } one.lx = e.clientX; one.ly = e.clientY; slid = Date.now();
    }, true);
    const end = e => { on.delete(e.pointerId); if (pin) { e.stopPropagation(); if (!on.size) pin = null; slid = Date.now(); return; }
      if (!one || one.id !== e.pointerId) { if (e.type === 'pointercancel' && drag) { undo(); drawOv(); } return; } e.stopPropagation(); const o = one; one = null; if (e.type !== 'pointerup' || o.mv || $('#map').classList.contains('iso')) return;
      const n = ui.mode === 'off' && !o.t.closest('g.pt') ? near(e) : null; mapDown({ target: n || o.t, clientX: e.clientX, clientY: e.clientY, pointerId: e.pointerId }); mapUp(); };
    b.addEventListener('pointerup', end, true); b.addEventListener('pointercancel', end, true);
    b.addEventListener('click', e => { if (Date.now() - slid < 350 && !e.target.closest('button')) { e.stopPropagation(); e.preventDefault(); } }, true); // 밀거나 확대한 손을 뗀 것은 누른 것이 아니다
    b.addEventListener('wheel', e => { if (!e.ctrlKey) return; e.preventDefault(); at(zv.z * Math.exp(-e.deltaY / 240), e.clientX, e.clientY); }, { passive: false });
    $('#zIn').onclick = () => mid(zv.z * 1.6); $('#zOut').onclick = () => mid(zv.z / 1.6); $('#zAll').onclick = reset; addEventListener('resize', () => { if (P) put(); }); look(); }
  return { start, sync, reset };
})();
