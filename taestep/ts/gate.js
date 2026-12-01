/* TAESTEP 메인 화면의 움직임 — 빛 입자 · 불티, 마우스를 따라 살짝 움직이는 배경(깊이감)
   · 그림 파일은 그대로 두고 그 위에 얹는다. 메인 화면이 보일 때만 돈다.
   · 기기에서 "움직임 줄이기"를 켰으면 아무것도 하지 않는다. */
'use strict';
(() => {
  const g = document.getElementById('gate'); if (!g || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const bg = g.querySelector('.gate-bg'), art = g.querySelector('.gate-art'), veil = g.querySelector('.gate-veil'); if (!bg || !art || !veil) return;
  const cv = document.createElement('canvas'); cv.className = 'gate-fx'; bg.insertBefore(cv, veil); const cx = cv.getContext('2d'); if (!cx) return;
  let W = 0, H = 0, R = { x: 0, y: 0, w: 1, h: 1 }, dpr = 1, raf = 0, last = 0; const P = [];
  const size = () => { const b = bg.getBoundingClientRect(), a = art.getBoundingClientRect(); dpr = Math.min(2, devicePixelRatio || 1); W = b.width; H = b.height; cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); R = { x: a.left - b.left, y: a.top - b.top, w: a.width, h: a.height }; };
  const rnd = (a, b) => a + Math.random() * (b - a), fire = () => g.classList.contains('scene-2'), small = () => innerWidth < 760;
  /* 장면 1 = 떠다니는 빛 입자(청록 · 호박색), 장면 2 = 불타는 건물 쪽에서 날리는 불티 */
  function spawn(seed) {
    const f = fire(), o = { f, age: 0 };
    if (f) { o.x = R.x + R.w * rnd(.62, 1.02); o.y = R.y + R.h * rnd(.18, 1.02); o.vx = rnd(-26, -6); o.vy = rnd(-46, -16); o.r = rnd(.8, 2.3); o.life = rnd(2.6, 5.5); o.c = Math.random() < .25 ? '255,214,150' : '255,138,52'; o.wob = rnd(.6, 2.2); }
    else { o.x = R.x + R.w * rnd(.5, 1); o.y = R.y + R.h * rnd(.06, .74); o.vx = rnd(-5, 5); o.vy = rnd(-9, -2); o.r = rnd(.6, 1.7); o.life = rnd(4, 8); o.c = Math.random() < .68 ? '110,214,255' : '255,180,96'; o.wob = rnd(.3, 1.2); }
    if (seed) o.age = rnd(0, o.life); return o;
  }
  function frame(t) {
    raf = requestAnimationFrame(frame); const dt = Math.min(.05, (t - last) / 1000 || 0); last = t; const want = small() ? 16 : 34;
    while (P.length < want) P.push(spawn(!P.length)); cx.setTransform(dpr, 0, 0, dpr, 0, 0); cx.clearRect(0, 0, W, H); cx.globalCompositeOperation = 'lighter';
    for (let i = P.length - 1; i >= 0; i--) {
      const p = P[i]; p.age += dt; if (p.f !== fire()) p.life = Math.min(p.life, p.age + .6); // 장면이 바뀌면 앞 장면의 입자는 곧 사라진다
      if (p.age > p.life) { P[i] = spawn(); continue; }
      p.x += (p.vx + Math.sin((t / 1000 + i) * p.wob) * 9) * dt; p.y += p.vy * dt;
      const k = p.age / p.life, a = Math.sin(Math.PI * Math.min(1, k)) * (p.f ? .95 : .7) * (p.f ? .75 + .25 * Math.sin(t / 90 + i) : 1);
      cx.fillStyle = `rgba(${p.c},${(a * .22).toFixed(3)})`; cx.beginPath(); cx.arc(p.x, p.y, p.r * 4, 0, 6.3); cx.fill();
      cx.fillStyle = `rgba(${p.c},${a.toFixed(3)})`; cx.beginPath(); cx.arc(p.x, p.y, p.r, 0, 6.3); cx.fill();
    }
  }
  const run = () => { const on = !g.hidden && !document.hidden; if (on && !raf) { size(); last = performance.now(); raf = requestAnimationFrame(frame); } else if (!on && raf) { cancelAnimationFrame(raf); raf = 0; } };
  addEventListener('resize', () => { if (raf) size(); }); addEventListener('hashchange', run); addEventListener('pageshow', run); document.addEventListener('visibilitychange', run); run();
  /* 깊이감: 마우스 반대쪽으로 배경이 조금 움직인다(터치 기기는 하지 않음) */
  if (matchMedia('(hover: hover) and (pointer: fine)').matches) g.addEventListener('pointermove', e => { const x = e.clientX / innerWidth - .5, y = e.clientY / innerHeight - .5; bg.style.setProperty('--px', x.toFixed(3)); bg.style.setProperty('--py', y.toFixed(3)); });
})();
