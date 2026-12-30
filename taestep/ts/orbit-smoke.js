/* 끌어 돌려 보기의 살아 있는 연기 · 불(2026-12-28 사용자 요청 「드래그 멈춰도 다시 화염 연기 움직이게」).
   끌어 돌리는 장면 묶음은 연기 없이 뽑아 두고, 연기와 창의 불길은 여기서 지금 각도의 카메라로 그때그때 그린다 — 끄는 중이든 멈췄든 늘 움직인다.
   연기 길 · 덩어리 · 빠르기는 tools/firstin-deck/town/puff.py 와 같다(영상에서 끌기로 바뀔 때 이어지게). 건물에 가리는 곳은 건물 상자의 바깥만 남긴다. */
window.OrbitSmoke = (() => {
  const RATE = 11, LIFE = 7.4, E = Math.exp, R = Math.PI / 180, A = 'media/firstin-smoke-a', im = u => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = u; });
  let D = null, ing = null; const i8 = s => { const b = atob(s), a = new Float32Array(b.length); for (let i = 0; i < b.length; i++) { const v = b.charCodeAt(i); a[i] = (v > 127 ? v - 256 : v) / 127; } return a; };
  const load = () => ing = ing || Promise.all([im(A + '.webp'), fetch(A + '.json').then(r => r.json()), im('media/firstin-smokefire-a.webp'), im('media/firstin-smokefire-sim.webp').catch(() => null)]).then(([s, j, f, w]) => { D = { s, f, w, n: j.n, j: i8(j.j), e: i8(j.e) }; }, () => { ing = null; });
  const cam = g => { const a = (-90 - g) * R, k = .5 - .5 * Math.cos(4 * g * R), r = 30.4 + 2.2 * k, L = [r * Math.cos(a) + .3, r * Math.sin(a), 22.6 + 2.2 * k], z = [-L[0], -.4 - L[1], 5 - L[2]], l = Math.hypot(...z); z[0] /= l; z[1] /= l; z[2] /= l;
    const h = Math.hypot(z[0], z[1]), x = [z[1] / h, -z[0] / h, 0], y = [x[1] * z[2], -x[0] * z[2], x[0] * z[1] - x[1] * z[0]]; return { L, x, y, z }; };
  const path = a => [-2.65 + 2.5 * (1 - E(-a / .4)) + .42 * a, -4.85 - .75 * (1 - E(-a / .45)) - .34 * a, 8.5 + 2.55 * (a - .26 * (1 - E(-a / .26))) - .07 * a * a, .42 + .53 * Math.pow(a, .86)];
  const hull = P => { P.sort((p, q) => p[0] - q[0] || p[1] - q[1]); const c = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]), h = L => { const s = []; for (const p of L) { while (s.length > 1 && c(s[s.length - 2], s[s.length - 1], p) <= 0) s.pop(); s.push(p); } s.pop(); return s; }; return h(P).concat(h(P.slice().reverse())); };
  const BOX = [[-5.6, 5.6, -4.6, 4.6, 0, 12.96], [-2.8, 3.06, -2, 3.46, 12.9, 14.65]], DISC = [[1.1, -4.9, 6.2, 0, -1], [-5.6, 0, 6.2, -1, 0], [0, 4.9, 6.2, 0, 1], [5.6, 0, 6.2, 1, 0]], ez = u => { u = Math.max(0, Math.min(1, u)); return u * u * (3 - 2 * u); };
  /* X = 그림판(투명), g = 각도, t = 연기 시각(초) */
  const draw = (X, g, t) => {
    if (!D) return; const W = X.canvas.width, H = X.canvas.height, F = 28 / 36 * W, c = cam(g), pr = p => { const a = p[0] - c.L[0], b = p[1] - c.L[1], h = p[2] - c.L[2], d = a * c.z[0] + b * c.z[1] + h * c.z[2]; return [W / 2 + (a * c.x[0] + b * c.x[1] + h * c.x[2]) / d * F, H / 2 - (a * c.y[0] + b * c.y[1] + h * c.y[2]) / d * F, d]; };
    X.setTransform(1, 0, 0, 1, 0, 0); X.globalCompositeOperation = 'source-over'; X.globalAlpha = 1; X.clearRect(0, 0, W, H);
    /* 창의 불길: 창 네모에 맞춰 기울인 불 그림 두 겹 */
    const front = -4.5 - c.L[1] > 0;
    if (front) { const y = -4.62, p0 = pr([-3.4, y, 8.4]), p1 = pr([-1.78, y, 8.4]), p2 = pr([-3.4, y, 7.04]), p3 = pr([-1.78, y, 7.04]), fc = ez(((-4.5 - c.L[1]) / 30 - .06) / .15); X.save(); X.beginPath(); for (const [i, p] of [p0, p1, p3, p2].entries()) i ? X.lineTo(p[0], p[1]) : X.moveTo(p[0], p[1]); X.closePath(); X.clip();
      const fl = (k, sx, ox, hh, al) => { const q = Math.floor(((t * 14 + k) % 24 + 24) % 24), u = [(p1[0] + p3[0] - p0[0] - p2[0]) / 2, (p1[1] + p3[1] - p0[1] - p2[1]) / 2], v = [(p2[0] + p3[0] - p0[0] - p1[0]) / 2, (p2[1] + p3[1] - p0[1] - p1[1]) / 2]; X.globalAlpha = al * fc; X.setTransform(u[0] * sx, u[1] * sx, v[0] * hh, v[1] * hh, p0[0] + u[0] * ox + v[0] * (1.03 - hh), p0[1] + u[1] * ox + v[1] * (1.03 - hh)); X.drawImage(D.f, q % 6 * 160 + .5, (q / 6 | 0) * 118 + .5, 159, 117, 0, 0, 1, 1); };
      X.globalCompositeOperation = 'lighter'; X.globalAlpha = (.16 + .07 * Math.sin(t * 9) + .05 * Math.sin(t * 23)) * fc; X.fillStyle = '#ff7a1e'; X.fillRect(0, 0, W, H); X.globalCompositeOperation = 'source-over'; if (!D.w) { fl(0, 1.1, -.06, 1.2, 1); fl(9, .74, .42, 1.05, .9); } X.restore(); X.setTransform(1, 0, 0, 1, 0, 0); }
    const L = [], N = D.n, w8 = (T, i, k) => T[((i % N + N) % N) * 8 + k];
    for (let i = Math.floor((t - LIFE) * RATE) + 1; i <= Math.floor(t * RATE); i++) { const a = t - i / RATE; if (a < 0) continue; const j = k => w8(D.j, i, k), [x0, y0, h0, r0] = path(a), w = .16 + .3 * a;
      const x = x0 + j(0) * (.34 + 1.05 * E(-a / .4)) + w * .62 * Math.sin(.9 * a + j(1) * 3.1), y = y0 + Math.min(0, j(2) * .25) - .12 + w * .3 * Math.sin(.8 * a + j(3) * 3.1), h = h0 + j(4) * .35 * Math.min(1, a / .8), p = pr([x, y, h]); if (p[2] < 2) continue;
      L.push([p[2], p[0], p[1], r0 * (1 + .22 * j(5)) * 1.28 / p[2] * F, Math.min(1, a / .14) * Math.pow(1 - Math.max(0, a / LIFE - .52) / .48, 1.25) * .93 * (j(5) < .6 ? .97 : .8), a, i, j(6), j(7)]); }
    for (let i = Math.floor((t - 1.1) * 13) + 1; i <= Math.floor(t * 13); i++) { const a = t - i / 13; if (a < 0) continue; const j = k => w8(D.e, i, k), q = a / 1.1, p = pr([-2.95 + 1.15 * j(0) + 1.5 * Math.pow(q, 1.4), -4.95 - .35 * q, 8.3 + .12 * j(1) + .55 * q]); if (p[2] < 2) continue;
      L.push([p[2], p[0], p[1], (.42 + .34 * q) * 1.28 / p[2] * F, Math.min(1, a / .15) * (1 - q * q * q) * .66, a * .8, i + 5, j(6), j(7)]); }
    L.sort((p, q) => q[0] - p[0]); const n = 112;
    for (const [, x, y, r, al, a, i, j6, j7] of L) { const s = (i % 14 + 14) % 14, th = -(38 * j6 + 9 * j7 * a) * R, co = Math.cos(th), si = Math.sin(th), wm = .95 * E(-a / .55) + .05 * E(-a / 2); X.setTransform(co, si, -si, co, x, y); X.globalAlpha = al; X.drawImage(D.s, s * n + .5, .5, n - 1, n - 1, -r, -r, 2 * r, 2 * r); if (wm > .04) { X.globalCompositeOperation = 'lighter'; X.globalAlpha = al * wm; X.drawImage(D.s, s * n + .5, n + .5, n - 1, n - 1, -r, -r, 2 * r, 2 * r); X.globalCompositeOperation = 'source-over'; } }
    /* 창의 불과 뿜어 나오는 연기: 계산한 60장(2026-12-30, tools/firstin-deck/town/smokesheet.py). 창 벽면의 네 점에 맞춰 세로 띠로 나눠 기울인다. 한 칸 = 창 너비의 -0.75 ~ 1.65 · 창 높이의 -0.04 ~ 2.4 */
    if (front && D.w) { const y = -4.62, fc = ez(((-4.5 - c.L[1]) / 30 - .06) / .15), q = ((Math.floor((t - 9) * 15) % 60) + 60) % 60, sx = q % 6 * 320, sy = (q / 6 | 0) * 200, n2 = 16, at = u => { const x = -4.27 + 2.55 * (-.75 + 2.4 * u); return [pr([x, y, 6.9 + 1.56 * 2.4]), pr([x, y, 6.9 - 1.56 * .04])]; }; X.globalAlpha = fc; X.globalCompositeOperation = 'source-over';
      for (let i = 0; i < n2; i++) { const [a, b] = at(i / n2), [e] = at((i + 1) / n2), ov = i < n2 - 1 ? 1.03 : 1; X.setTransform((e[0] - a[0]) * ov, (e[1] - a[1]) * ov, b[0] - a[0], b[1] - a[1], a[0], a[1]); X.drawImage(D.w, sx + i * 20, sy + .5, 20 * ov, 199, 0, 0, 1, 1); } X.globalAlpha = 1; }
    /* 가리는 것: 뒤에서 볼 때는 건물, 그리고 늘 위에 있어야 하는 방면 글자 · 제목 줄 · 나침반 */
    X.setTransform(1, 0, 0, 1, 0, 0); X.globalAlpha = 1; X.globalCompositeOperation = 'destination-out'; X.fillStyle = '#000'; const k = W / 1920;
    if (!front) for (const b of BOX) { const P = []; for (const x of [b[0], b[1]]) for (const y of [b[2], b[3]]) for (const h of [b[4], b[5]]) P.push(pr([x, y, h])); X.beginPath(); hull(P).forEach((p, i) => i ? X.lineTo(p[0], p[1]) : X.moveTo(p[0], p[1])); X.closePath(); X.fill(); }
    for (const [x, y, h, nx, ny] of DISC) { const a = c.L[0] - x, b = c.L[1] - y, f = (a * nx + b * ny) / Math.hypot(a, b), al = ez((f - .3) / .35); if (al < .02) continue; const p = pr([x, y, h]); X.globalAlpha = al; X.beginPath(); X.arc(p[0], p[1], 98 * k, 0, 7); X.fill(); }
    X.globalAlpha = 1; X.beginPath(); X.arc(1706 * k, 268 * k, 179 * k, 0, 7); X.fill(); X.fillRect(1640 * k, 40 * k, 132 * k, 46 * k); X.globalCompositeOperation = 'source-over';
  };
  return { load, draw, ready: () => !!D };
})();
