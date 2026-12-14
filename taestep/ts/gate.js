/* TAESTEP 메인 화면의 움직임 — 빛 입자 · 불티, 마우스를 따라 살짝 움직이는 배경(깊이감)
   · 그림 파일은 그대로 두고 그 위에 얹는다. 메인 화면이 보일 때만 돈다.
   · 기기에서 "움직임 줄이기"를 켰으면 배경이 따라 움직이는 것만 끄고, 입자는 느리게 둔다. */
'use strict';
(() => {
  const g = document.getElementById('gate'); if (!g) return; const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- 배경 장면(훈련 → 현장지휘 → 업무)이 5초마다 같은 간격으로 천천히 겹쳐 바뀐다 ----------
     · 둘째 · 셋째 그림은 첫 화면이 뜬 뒤에 받는다(못 받으면 몇 초 뒤 다시). 받은 장면만 돈다 — 셋째 그림(ts/art/gate-hero3.jpg)이 아직 없으면 두 장면만 돈다.
     · 시간은 시계로 잰다 — 휴대전화가 화면을 잠깐 쉬게 해 타이머가 밀려도, 돌아오면 이어서 바뀐다.
     · 받아 둔 옛 index.html 이 같은 일을 하고 있으면(스크립트 안에 GAP=9000) 겹치지 않게 맡긴다. */
  (() => {
    const old = [...document.scripts].some(x => !x.src && /GAP=9000/.test(x.textContent)); if (old && !calm) return;
    const bs = [...g.querySelectorAll('.gate-scene button')], A = { 2: g.querySelector('.gate-art.a2'), 3: g.querySelector('.gate-art.a3') }; if (!A[2]) return;
    const GAP = 5000, SRC = { 2: 'ts/art/gate-hero2.jpg', 3: 'ts/art/gate-hero3c.jpg' }, ok = { 1: true }, tries = {}; let sc = 1, due = 0;
    const shown = () => !g.hidden && document.visibilityState !== 'hidden';
    const bar = () => { g.classList.remove('run'); void g.offsetWidth; g.classList.add('run'); };
    const set = n => { sc = n; g.classList.toggle('scene-2', n === 2); g.classList.toggle('scene-3', n === 3); bs.forEach(b => b.classList.toggle('on', +b.dataset.sc === n)); due = Date.now() + GAP; bar(); };
    const next = () => { for (let i = 1; i <= 3; i++) { const n = (sc - 1 + i) % 3 + 1; if (ok[n]) return n; } return 1; };
    const load = n => { if (ok[n] || !A[n]) return; const im = new Image(); im.onload = () => { A[n].style.backgroundImage = `url('${SRC[n]}')`; ok[n] = true; g.classList.add('has-2'); const b = bs.find(x => +x.dataset.sc === n); if (b) b.hidden = false; if (!due) { due = Date.now() + GAP; bar(); } }; im.onerror = () => { tries[n] = (tries[n] || 0) + 1; if (tries[n] < (n === 3 ? 2 : 6)) setTimeout(() => load(n), 4000); }; im.src = SRC[n] + (tries[n] ? '?r=' + tries[n] : ''); };
    bs.forEach(b => { b.onclick = () => { if (ok[+b.dataset.sc]) set(+b.dataset.sc); }; });
    setInterval(() => { if (!ok[2] && !ok[3]) return; if (!shown()) { due = 0; return; } if (!due) { due = Date.now() + GAP; bar(); return; } if (Date.now() >= due) set(next()); }, 400);
    setTimeout(() => { load(2); load(3); }, 900);
  })();

  const bg = g.querySelector('.gate-bg'), art = g.querySelector('.gate-art'), veil = g.querySelector('.gate-veil'); if (!bg || !art || !veil) return;
  const cv = document.createElement('canvas'); cv.className = 'gate-fx'; bg.insertBefore(cv, veil); const cx = cv.getContext('2d'); if (!cx) return;
  let W = 0, H = 0, R = { x: 0, y: 0, w: 1, h: 1 }, dpr = 1, raf = 0, last = 0; const P = [];
  const size = () => { const b = bg.getBoundingClientRect(), a = art.getBoundingClientRect(); dpr = Math.min(1.25, devicePixelRatio || 1); /* 빛 입자는 흐릿한 점이라 낮은 해상도로 그려도 같다 */ W = b.width; H = b.height; cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); R = { x: a.left - b.left, y: a.top - b.top, w: a.width, h: a.height }; };
  const rnd = (a, b) => a + Math.random() * (b - a), mode = () => g.classList.contains('scene-2') ? 2 : g.classList.contains('scene-3') ? 3 : 1, small = () => innerWidth < 760;
  /* 장면 1 = 떠다니는 빛 입자(청록 · 호박색), 장면 2 = 불타는 건물 쪽에서 날리는 불티, 장면 3 = 벽 화면 앞에 천천히 뜨는 빛 먼지(청록 · 연보라) */
  function spawn(seed) {
    const m = mode(), f = m === 2, o = { m, f, age: 0 };
    if (f) { o.x = R.x + R.w * rnd(.62, 1.02); o.y = R.y + R.h * rnd(.18, 1.02); o.vx = rnd(-26, -6); o.vy = rnd(-46, -16); o.r = rnd(.8, 2.3); o.life = rnd(2.6, 5.5); o.c = Math.random() < .25 ? '255,214,150' : '255,138,52'; o.wob = rnd(.6, 2.2); }
    else if (m === 3) { o.x = R.x + R.w * rnd(.5, 1); o.y = R.y + R.h * rnd(.08, .72); o.vx = rnd(-3, 3); o.vy = rnd(-6, -1); o.r = rnd(.5, 1.5); o.life = rnd(5, 9); o.c = Math.random() < .6 ? '120,230,245' : '190,205,255'; o.wob = rnd(.2, .8); }
    else { o.x = R.x + R.w * rnd(.5, 1); o.y = R.y + R.h * rnd(.06, .74); o.vx = rnd(-5, 5); o.vy = rnd(-9, -2); o.r = rnd(.6, 1.7); o.life = rnd(4, 8); o.c = Math.random() < .68 ? '110,214,255' : '255,180,96'; o.wob = rnd(.3, 1.2); }
    if (seed) o.age = rnd(0, o.life); return o;
  }
  function frame(t) {
    raf = requestAnimationFrame(frame); if (t - last < 30) return; /* 초당 30번만 그린다 — 천천히 떠다니는 입자라 차이가 안 보이고 CPU 는 절반 */ const dt = Math.min(.07, (t - last) / 1000 || 0); last = t; const want = small() ? 24 : 34, sp = calm ? .5 : 1;
    while (P.length < want) P.push(spawn(!P.length)); cx.setTransform(dpr, 0, 0, dpr, 0, 0); cx.clearRect(0, 0, W, H); cx.globalCompositeOperation = 'lighter';
    for (let i = P.length - 1; i >= 0; i--) {
      const p = P[i]; p.age += dt; if (p.m !== mode()) p.life = Math.min(p.life, p.age + .6); // 장면이 바뀌면 앞 장면의 입자는 곧 사라진다
      if (p.age > p.life) { P[i] = spawn(); continue; }
      p.x += (p.vx + Math.sin((t / 1000 + i) * p.wob) * 9) * dt * sp; p.y += p.vy * dt * sp;
      const k = p.age / p.life, a = Math.sin(Math.PI * Math.min(1, k)) * (p.f ? .95 : .7) * (p.f ? .75 + .25 * Math.sin(t / 90 + i) : 1);
      cx.fillStyle = `rgba(${p.c},${(a * .22).toFixed(3)})`; cx.beginPath(); cx.arc(p.x, p.y, p.r * 4, 0, 6.3); cx.fill();
      cx.fillStyle = `rgba(${p.c},${a.toFixed(3)})`; cx.beginPath(); cx.arc(p.x, p.y, p.r, 0, 6.3); cx.fill();
    }
  }
  const run = () => { const on = !g.hidden && !document.hidden; if (on && !raf) { size(); last = performance.now(); raf = requestAnimationFrame(frame); } else if (!on && raf) { cancelAnimationFrame(raf); raf = 0; } };
  addEventListener('resize', () => { if (raf) size(); }); addEventListener('hashchange', run); addEventListener('pageshow', run); document.addEventListener('visibilitychange', run); run();
  /* 깊이감: 마우스 반대쪽으로 배경이 조금 움직인다. 터치 기기(휴대전화)는 마우스가 없으니 저절로 느리게 흔들리고, 손가락을 대면 그쪽을 따른다 */
  if (calm) return; let touchAt = 0; const put = (x, y) => { bg.style.setProperty('--px', x.toFixed(3)); bg.style.setProperty('--py', y.toFixed(3)); };
  if (matchMedia('(hover: hover) and (pointer: fine)').matches) g.addEventListener('pointermove', e => put(e.clientX / innerWidth - .5, e.clientY / innerHeight - .5));
  else {
    g.addEventListener('touchmove', e => { const t = e.touches[0]; if (!t) return; touchAt = performance.now(); put(t.clientX / innerWidth - .5, t.clientY / innerHeight - .5); }, { passive: true });
    setInterval(() => { if (g.hidden || document.hidden || performance.now() - touchAt < 2500) return; const s = performance.now() / 1000; put(Math.sin(s / 3.1) * .3, Math.cos(s / 4.3) * .3); }, 700);
  }
})();
