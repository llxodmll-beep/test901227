/* TAESTEP 메인 화면 — 배경 사진 세 장이 천천히 바뀐다(2026-12-17 부터 빛 입자 · 따라 움직임 없음)
   · 그림 파일은 그대로 두고 그 위에 얹는다. 메인 화면이 보일 때만 돈다.
   · 기기에서 "움직임 줄이기"를 켰으면 배경이 따라 움직이는 것만 끄고, 입자는 느리게 둔다. */
'use strict';
(() => {
  const g = document.getElementById('gate'); if (!g) return; const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- 배경 장면(훈련 → 현장지휘 → 업무)이 10초마다 같은 간격으로 천천히 겹쳐 바뀐다 ----------
     · 둘째 · 셋째 그림은 첫 화면이 뜬 뒤에 받는다(못 받으면 몇 초 뒤 다시). 받은 장면만 돈다 — 셋째 그림(ts/art/gate-hero3.jpg)이 아직 없으면 두 장면만 돈다.
     · 시간은 시계로 잰다 — 휴대전화가 화면을 잠깐 쉬게 해 타이머가 밀려도, 돌아오면 이어서 바뀐다.
     · 받아 둔 옛 index.html 이 같은 일을 하고 있으면(스크립트 안에 GAP=9000) 겹치지 않게 맡긴다. */
  (() => {
    const old = [...document.scripts].some(x => !x.src && /GAP=9000/.test(x.textContent)); if (old && !calm) return;
    const bs = [...g.querySelectorAll('.gate-scene button')], A = { 2: g.querySelector('.gate-art.a2'), 3: g.querySelector('.gate-art.a3') }; if (!A[2]) return;
    const GAP = 10000, SRC = { 2: 'ts/art/gate-hero2.jpg', 3: 'ts/art/gate-hero3c.jpg' }, ok = { 1: true }, tries = {}; let sc = 1, due = 0;
    const shown = () => !g.hidden && document.visibilityState !== 'hidden';
    const bar = () => { g.classList.remove('run'); void g.offsetWidth; g.classList.add('run'); };
    const set = n => { sc = n; g.classList.toggle('scene-2', n === 2); g.classList.toggle('scene-3', n === 3); bs.forEach(b => b.classList.toggle('on', +b.dataset.sc === n)); due = Date.now() + GAP; bar(); };
    const next = () => { for (let i = 1; i <= 3; i++) { const n = (sc - 1 + i) % 3 + 1; if (ok[n]) return n; } return 1; };
    const load = n => { if (ok[n] || !A[n]) return; const im = new Image(); im.onload = () => { A[n].style.backgroundImage = `url('${SRC[n]}')`; ok[n] = true; g.classList.add('has-2'); const b = bs.find(x => +x.dataset.sc === n); if (b) b.hidden = false; if (!due) { due = Date.now() + GAP; bar(); } }; im.onerror = () => { tries[n] = (tries[n] || 0) + 1; if (tries[n] < (n === 3 ? 2 : 6)) setTimeout(() => load(n), 4000); }; im.src = SRC[n] + (tries[n] ? '?r=' + tries[n] : ''); };
    bs.forEach(b => { b.onclick = () => { if (ok[+b.dataset.sc]) set(+b.dataset.sc); }; });
    setInterval(() => { if (!ok[2] && !ok[3]) return; if (!shown()) { due = 0; return; } if (!due) { due = Date.now() + GAP; bar(); return; } if (Date.now() >= due) set(next()); }, 400);
    setTimeout(() => { load(2); load(3); }, 900);
  })();
  /* 2026-12-17 사용자 결정: 메인 배경은 차분하게 — 빛 입자 · 불티 · 마우스를 따라 움직이는 배경을 뺐다(사진만 천천히 바뀐다). */
})();
