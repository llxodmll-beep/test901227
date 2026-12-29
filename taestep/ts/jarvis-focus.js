/* TAESTEP 메인의 마우스 집중 효과(2026-12-30 사용자 결정 「추천안대로」) — ① 손전등 조명 ② 조준 고리 ③ 불꽃의 반응. 부르는 곳은 jarvis.js 의 frame().
   · 조명(.jv-lt)은 배경 그림과 바닥 원판 위에만 깔린다(어둡게 하는 장 + 빛이 닿은 그림을 밝히는 장 .b) — 인물 · 홀로그램 · 글자는 어두워지지 않는다. 옮길 때 transform 만 바꾼다(다시 칠하지 않는다)
   · 고리(.jv-rt)는 빈 곳에서는 작은 원, 원판의 물건 가까이 가면 물건을 감싸는 원, 단추 위에서는 네 모서리 꺾쇠. 마우스 화살표는 그대로 둔다
   · 손가락은 누른 자리에 고리가 한 번 잡혔다 사라진다(조명 없음). 5초 동안 움직이지 않으면 모두 꺼진다. 「움직임 줄이기」에서는 부르지 않는다 */
'use strict';
window.TSFocus = (g, st, its, name) => {
  const lt = document.createElement('div'), rt = document.createElement('div'); lt.className = 'jv-lt'; rt.className = 'jv-rt'; lt.setAttribute('aria-hidden', 'true'); rt.setAttribute('aria-hidden', 'true');
  rt.innerHTML = '<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="48"/><g><path d="M50 2A48 48 0 0 1 91.6 26M50 98A48 48 0 0 1 8.4 74"/></g><path class="k" d="M50 -3V7M50 93V103M-3 50H7M93 50H103"/></svg><i></i><i></i><i></i><i></i><b></b>';
  const lb2 = lt.cloneNode(); lb2.className = 'jv-lt b'; st.append(lt, lb2); g.appendChild(rt); const lb = rt.lastChild;
  let mx = 0, my = 0, at = -1e9, on = false, touch = 0, el = null, last = 0, lx = 0, ly = 0, x = 0, y = 0, w = 46, h = 46, fx = 0, fy = 0, near = 0, box = false, txt = '';
  const jump = () => { lx = x = mx; ly = y = my; w = h = 46; };
  const hit = e => { const t = e.target.closest && e.target.closest('button, a, input, canvas'); return t && g.contains(t) && !t.classList.contains('jv-it') ? t : null; };
  g.addEventListener('pointermove', e => { if (e.pointerType !== 'mouse') return; const r = g.getBoundingClientRect(); mx = e.clientX - r.left; my = e.clientY - r.top; el = e.buttons ? null : hit(e); touch = 0; if (!on) jump(); on = true; at = performance.now(); }, { passive: true });
  g.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') on = false; });
  g.addEventListener('pointerdown', e => { if (e.pointerType === 'mouse') { at = performance.now(); return; } const r = g.getBoundingClientRect(); mx = e.clientX - r.left; my = e.clientY - r.top; el = hit(e); jump(); w = h = 84; touch = performance.now() + 620; on = false; }, { passive: true });
  g.addEventListener('pointermove', e => { if (e.pointerType === 'mouse' || !e.buttons && !e.pressure) return; const r = g.getBoundingClientRect(); mx = e.clientX - r.left; my = e.clientY - r.top; el = null; touch = performance.now() + 1500; }, { passive: true }); for (const k of ['pointerup', 'pointercancel']) g.addEventListener(k, e => { if (e.pointerType !== 'mouse') touch = Math.min(touch, performance.now() + 520); }, { passive: true }); /* 손가락으로 끄는 동안 따라간다 */
  /* t = 시각, S = 물건 크기, W · H = 화면, ai = 불꽃 자리, front = 맨 앞 메뉴. 돌려주는 값: 불꽃이 기울 방향 · 가까움, 물건을 잡았는지 */
  const step = (t, S, W, H, ai, front) => {
    const dt = Math.min(100, t - last); last = t; if (on && t - at > 5000) on = false; const show = on || t < touch, q = 1 - Math.exp(-dt / 75), qs = 1 - Math.exp(-dt / 130);
    g.classList.toggle('lit', on); let i = -1, best = 1e9, tx = mx, ty = my, tw = 46, th = 46, bx = false;
    if (show) {
      const G = g.getBoundingClientRect();
      if (el && !el.isConnected) el = null;
      if (el && !el.matches('input, canvas')) { const a = el.getBoundingClientRect(), p = el.classList.contains('jv-ai') ? -a.width * .04 : 5; tx = a.left - G.left + a.width / 2; ty = a.top - G.top + a.height / 2; tw = a.width + p * 2; th = a.height + p * 2; bx = true; }
      else if (!el) its.forEach((b, k) => { const a = b.getBoundingClientRect(), cx = a.left - G.left + a.width / 2, cy = a.top - G.top + a.height / 2, d = Math.hypot(cx - mx, cy - my) - a.width / 2; if (d < Math.max(14, S * .16) && d - (+b.style.zIndex) * .4 < best) { best = d - (+b.style.zIndex) * .4; i = k; tx = cx; ty = cy; tw = th = Math.max(52, a.width * 1.16); } });
    }
    if (show) { x += (tx - x) * q; y += (ty - y) * q; w += (tw - w) * q; h += (th - h) * q; lx += (mx - lx) * qs; ly += (my - ly) * qs;
      rt.style.transform = `translate(${(x - w / 2).toFixed(1)}px,${(y - h / 2).toFixed(1)}px)`; rt.style.width = w.toFixed(1) + 'px'; rt.style.height = h.toFixed(1) + 'px'; }
    if (on) lt.style.transform = lb2.style.transform = `translate(${lx.toFixed(1)}px,${ly.toFixed(1)}px) scale(${(Math.max(W, H) / 200).toFixed(3)})`;
    rt.classList.toggle('on', show && !(el && el.matches('input'))); if (bx !== box) { box = bx; rt.classList.toggle('bx', bx); } rt.classList.toggle('lk', i >= 0);
    const n = i >= 0 && i !== front ? name(i) : ''; if (n !== txt) { txt = n; if (n) lb.textContent = n; rt.classList.toggle('nm', !!n); }
    /* 빛이 닿은 물건은 또렷하게, 멀면 조금 옅게 */
    if (on) its.forEach(b => { const m = /translate\(([-\d.]+)px,\s*([-\d.]+)px/.exec(b.style.transform); if (!m) return; const d = Math.hypot(+m[1] + S / 2 - lx, +m[2] + S / 2 - ly) / (H * .42), k = Math.max(0, 1 - d * d); b.style.opacity = Math.min(1, +b.style.opacity * (.8 + .2 * k) + .5 * k).toFixed(2); });
    let ax = 0, ay = 0, an = 0; if (on && ai) { const dx = mx - ai[0], dy = my - ai[1], d = Math.hypot(dx, dy) || 1, k = Math.min(1, d / (ai[2] * 1.1)); ax = dx / d * k; ay = -dy / d * k; an = Math.max(0, 1 - Math.max(0, d - ai[2] * .35) / (ai[2] * .9)); }
    const qf = 1 - Math.exp(-dt / 260); fx += (ax - fx) * qf; fy += (ay - fy) * qf; near += (an - near) * qf; return { x: fx, y: fy, near, hold: i >= 0 && on, tc: on ? 0 : touch, pt: show && !el && i < 0 ? [mx, my] : null }; /* pt = 열화상 렌즈를 칠할 자리(물건 · 단추를 잡고 있으면 쉰다) */
  };
  return { step };
};
