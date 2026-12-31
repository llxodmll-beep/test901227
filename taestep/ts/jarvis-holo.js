/* TAESTEP 메인 인물 옆의 입체 홀로그램(2027-01-01 사용자 요청 「4D 입체 느낌 · 모션그래픽으로 퀄리티 업그레이드」)
   WebGL 로 그때그때 그린다(그림 파일 없음). 선만 긋던 것을 면 · 빛 · 앞뒤 가림이 있는 입체 모형으로 바꿨다.
     1 기동복 = 소방 드론   : 몸체 · 팔 · 도는 날개 · 짐벌 카메라(마우스를 따라 봄) · 아래를 훑는 빛
     2 방화복 = 탐지 건물   : 층이 벌어지며 불이 난 층이 드러나고, 진입 길이 계단을 타고 올라가며, 작은 드론이 둘레를 돈다
     3 근무복 = 4차원 구체  : 유리 구 안에서 4차원 정육면체(테서랙트)가 실제로 4차원 회전한다
   바뀔 때는 빛 알갱이가 손(조종기 · 무전기 · 손바닥)에서 날아와 모양을 이루고, 물러날 때는 흩어진다.
   색은 먹색 · 주황 · 흰빛만. 뜻 없는 숫자 · 글자는 없다. WebGL 이 없으면 false — jarvis.js 의 옛 선 그림을 쓴다 */
'use strict';
window.TSHolo = cv => {
  let gl; try { gl = cv.getContext('webgl', { alpha: true, antialias: true, premultipliedAlpha: true, powerPreference: 'low-power' }); } catch (e) { } if (!gl) return false;
  const TAU = Math.PI * 2, { cos, sin, min, max, abs, sqrt, floor } = Math, cl = (x, a = 0, b = 1) => min(b, max(a, x)), sm = x => { x = cl(x); return x * x * (3 - 2 * x); };
  const rnd = (s => () => { s = (s * 16807) % 2147483647; return s / 2147483647; })(20270101);

  /* ── 모형 만들기 ── 면: [자리3 결3 재질] · 선: [끝점 둘 6, 끝 · 옆 2, 굵기 · 흐름 자리 · 흐름 종류 3] */
  const T = [], N = []; let part = null; const parts = [];
  const begin = (o, y) => { part = { o, s: [0, 0], g: [0, 0], l: [0, 0], S: [], G: [], E: [], m: null }; parts.push(part); return part; };
  const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], add = (a, b, k = 1) => [a[0] + b[0] * k, a[1] + b[1] * k, a[2] + b[2] * k], cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], nz = a => { const l = Math.hypot(...a) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };
  const tri = (a, b, c, na, nb, nc, e, glass) => (glass ? part.G : part.S).push(...a, ...na, e, ...b, ...nb, e, ...c, ...nc, e);
  const quad = (a, b, c, d, n, e, glass) => { n = n || nz(cross(sub(b, a), sub(d, a))); tri(a, b, c, n, n, n, e, glass); tri(a, c, d, n, n, n, e, glass); };
  const seg = (a, b, w = 1, u = 0, k = 0, u2 = u) => { const p = (e, s) => part.E.push(...a, ...b, e, s, w, e ? u2 : u, k); p(0, -1); p(0, 1); p(1, 1); p(0, -1); p(1, 1); p(1, -1); };
  const path = (l, w, k = 0, close) => { const q = close ? l.concat([l[0]]) : l, n = q.length - 1; for (let i = 0; i < n; i++) seg(q[i], q[i + 1], w, i / n, k, (i + 1) / n); };
  const box = (c, h, e = 0, w = 0, glass) => { const [x, y, z] = c, [a, b, d] = h, p = (i, j, k) => [x + a * i, y + b * j, z + d * k]; quad(p(-1, -1, 1), p(1, -1, 1), p(1, 1, 1), p(-1, 1, 1), [0, 0, 1], e, glass); quad(p(1, -1, -1), p(-1, -1, -1), p(-1, 1, -1), p(1, 1, -1), [0, 0, -1], e, glass); quad(p(1, -1, 1), p(1, -1, -1), p(1, 1, -1), p(1, 1, 1), [1, 0, 0], e, glass); quad(p(-1, -1, -1), p(-1, -1, 1), p(-1, 1, 1), p(-1, 1, -1), [-1, 0, 0], e, glass); quad(p(-1, 1, 1), p(1, 1, 1), p(1, 1, -1), p(-1, 1, -1), [0, 1, 0], e, glass); quad(p(-1, -1, -1), p(1, -1, -1), p(1, -1, 1), p(-1, -1, 1), [0, -1, 0], e, glass);
    if (w) { for (const j of [-1, 1]) path([p(-1, j, -1), p(1, j, -1), p(1, j, 1), p(-1, j, 1)], w, 0, 1); for (const [i, k] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) seg(p(i, -1, k), p(i, 1, k), w); } };
  const frame = d => { const u = nz(cross(d, abs(d[1]) > .9 ? [1, 0, 0] : [0, 1, 0])); return [u, cross(d, u)]; };
  const tube = (a, b, r0, r1, n = 14, e = 0, w = 0, glass) => { const d = nz(sub(b, a)), [u, v] = frame(d), q = (o, r, i) => { const t = i / n * TAU; return add(add(o, u, cos(t) * r), v, sin(t) * r); }, nn = i => { const t = i / n * TAU; return [0, 1, 2].map(k => u[k] * cos(t) + v[k] * sin(t)); };
    for (let i = 0; i < n; i++) { const A = q(a, r0, i), B = q(a, r0, i + 1), C = q(b, r1, i + 1), D = q(b, r1, i), m = nn(i), o = nn(i + 1); tri(A, B, C, m, o, o, e, glass); tri(A, C, D, m, o, m, e, glass); tri(b, D, C, d, d, d, e, glass); tri(a, B, A, d.map(x => -x), d.map(x => -x), d.map(x => -x), e, glass); }
    if (w) for (const [o, r] of [[a, r0], [b, r1]]) path(Array.from({ length: n }, (_, i) => q(o, r, i)), w, 0, 1); };
  /* 둥근 단면을 이어 몸체를 만든다. sec = [z, 반너비, 아래, 위, 모서리 지수] */
  const loft = (sec, n = 28, e = 0, w = 0, ls = []) => { const pt = (s, i) => { const t = i / n * TAU, c = cos(t), q = sin(t), k = 2 / s[4]; return [Math.sign(c) * Math.pow(abs(c), k) * s[1], (s[2] + s[3]) / 2 + Math.sign(q) * Math.pow(abs(q), k) * (s[3] - s[2]) / 2, s[0]]; }, G = sec.map(s => Array.from({ length: n }, (_, i) => pt(s, i))), nm = (j, i) => { const a = G[j][(i + 1) % n], b = G[j][(i + n - 1) % n], c = G[min(j + 1, G.length - 1)][i], d = G[max(j - 1, 0)][i]; return nz(cross(sub(a, b), sub(c, d))); };
    for (let j = 0; j < G.length - 1; j++) for (let i = 0; i < n; i++) { const k = (i + 1) % n, a = G[j][i], b = G[j][k], c = G[j + 1][k], d = G[j + 1][i], A = nm(j, i), B = nm(j, k), C = nm(j + 1, k), D = nm(j + 1, i); tri(a, b, c, A, B, C, e); tri(a, c, d, A, C, D, e); }
    for (const [j, z] of [[0, -1], [G.length - 1, 1]]) { const m = [0, (sec[j][2] + sec[j][3]) / 2, sec[j][0]]; for (let i = 0; i < n; i++) tri(m, G[j][i], G[j][(i + 1) % n], [0, 0, z], [0, 0, z], [0, 0, z], e); }
    if (w) { for (const j of ls) path(G[j], w, 0, 1); for (const f of [0, .5]) { const i = floor(f * n); path(G.map(r => r[i]), w); } } };
  const ball = (o, r, e = 0, a = 14, b = 20, glass) => { const p = (i, j) => { const u = i / a * Math.PI, v = j / b * TAU; return [sin(u) * cos(v), cos(u), sin(u) * sin(v)]; }; for (let i = 0; i < a; i++) for (let j = 0; j < b; j++) { const A = p(i, j), B = p(i, j + 1), C = p(i + 1, j + 1), D = p(i + 1, j), P = q => add(o, q, r); tri(P(A), P(B), P(C), A, B, C, e, glass); tri(P(A), P(C), P(D), A, C, D, e, glass); } };
  const ringP = (o, r, n = 48, ax = 1, a0 = 0, a1 = TAU) => Array.from({ length: n }, (_, i) => { const t = a0 + (a1 - a0) * i / (a1 - a0 > 6.2 ? n : n - 1), c = cos(t) * r, s = sin(t) * r; return ax === 1 ? [o[0] + c, o[1], o[2] + s] : ax === 2 ? [o[0] + c, o[1] + s, o[2]] : [o[0], o[1] + c, o[2] + s]; });
  const torus = (o, R, r, n = 72, k = 8, e = 0, ax = 1, glass) => { const f = (i, j) => { const t = i / n * TAU, v = j / k * TAU, d = [cos(t), 0, sin(t)], m = [d[0] * cos(v), sin(v), d[2] * cos(v)], q = add([d[0] * R, 0, d[2] * R], m, r), S = x => ax === 1 ? x : ax === 2 ? [x[0], x[2], x[1]] : [x[1], x[0], x[2]]; return [add(o, S(q)), S(m)]; }; for (let i = 0; i < n; i++) for (let j = 0; j < k; j++) { const A = f(i, j), B = f(i + 1, j), C = f(i + 1, j + 1), D = f(i, j + 1); tri(A[0], B[0], C[0], A[1], B[1], C[1], e, glass); tri(A[0], C[0], D[0], A[1], C[1], D[1], e, glass); } };

  /* 1 드론 — x 옆 · y 위 · z 앞. 재질: 0 몸체 1 어두운 부품 2 유리 3 날개 원판 4 켜진 창 5 불난 층 6 렌즈 · 등 7 구 껍질 8 바닥 탐지 */
  const MO = [[-.78, .13, -.6], [.78, .13, -.6], [.78, .13, .6], [-.78, .13, .6]];
  begin(1); loft([[-.5, .1, -.05, .06, 3], [-.44, .17, -.09, .1, 3.4], [-.2, .235, -.115, .14, 3.6], [.12, .24, -.115, .15, 3.6], [.36, .2, -.1, .11, 3.2], [.5, .13, -.07, .05, 2.8], [.55, .07, -.045, .02, 2.4]], 32, 0, 1, [1, 3, 5]);
  loft([[-.34, .12, .1, .165, 5], [-.3, .145, .1, .2, 5], [.1, .145, .1, .21, 5], [.15, .12, .1, .17, 5]], 20, 1, .8, [1, 2]); for (const z of [-.2, -.08, .04]) seg([-.1, .207, z], [.1, .207, z], .7);
  MO.forEach(m => { const s = Math.sign(m[0]), q = Math.sign(m[2]), a = [s * .19, .02, q * .26]; tube(a, [m[0], .06, m[2]], .052, .034, 12, 0, .8); seg(add(a, [0, .05, 0]), [m[0], .1, m[2]], .8, 0, 1, 1); tube([m[0], .0, m[2]], [m[0], .15, m[2]], .075, .066, 18, 1, .9); tube([m[0], .15, m[2]], [m[0], .185, m[2]], .05, .028, 14, 1); ball([m[0], -.02, m[2]], .03, 6, 6, 8); });
  for (const s of [-1, 1]) { tube([s * .15, -.09, .16], [s * .33, -.42, .2], .02, .016, 8, 1); tube([s * .15, -.09, -.2], [s * .33, -.42, -.22], .02, .016, 8, 1); tube([s * .33, -.42, -.38], [s * .33, -.42, .38], .021, .021, 10, 0, .8); }
  const PROP = MO.map((m, i) => { const p = begin(1), dir = i % 2 ? 1 : -1; for (const k of [0, 1]) { const a = k * Math.PI, c = cos(a), s = sin(a), f = (r, w, h) => [c * r - s * w * dir, h, s * r + c * w * dir]; const L = [.03, .12, .24, .4], Wd = [.018, .042, .034, .012]; for (let j = 0; j < 3; j++) { const A = f(L[j], -Wd[j], .012), B = f(L[j + 1], -Wd[j + 1], .008), C = f(L[j + 1], Wd[j + 1], -.004), D = f(L[j], Wd[j], -.01); quad(A, B, C, D, [0, 1, 0], 1); } path([f(.03, -.018, .012), f(.12, -.042, .012), f(.24, -.034, .01), f(.4, -.012, .008), f(.4, .012, -.004), f(.24, .034, -.004)], .8); }
    for (let j = 0; j < 40; j++) { const a = j / 40 * TAU, b = (j + 1) / 40 * TAU, y = [0, 1, 0]; tri([0, 0, 0], [cos(a) * .42, 0, sin(a) * .42], [cos(b) * .42, 0, sin(b) * .42], y, y, y, 3, 1); } p.at = [m[0], .195, m[2]]; p.dir = dir; return p; });
  const RIM = begin(1); MO.forEach(m => path(ringP([m[0], .195, m[2]], .425, 44), .9, 2, 1));
  const GIM = begin(1); tube([-.11, .06, 0], [-.11, -.06, 0], .02, .02, 8, 1); tube([.11, .06, 0], [.11, -.06, 0], .02, .02, 8, 1); tube([-.1, -.03, 0], [.1, -.03, 0], .078, .078, 20, 0, .7); tube([.035, -.03, .05], [.035, -.03, .125], .046, .05, 18, 1, .9); ball([.035, -.03, .108], .036, 6, 8, 12); tube([-.045, -.03, .05], [-.045, -.03, .1], .028, .03, 14, 1, .7); ball([-.045, -.03, .09], .02, 6, 6, 8); GIM.at = [0, -.17, .32];

  /* 2 건물 — 6층. 층마다 따로 움직인다 */
  const FL = 6, FH = .235, BW = .52, BD = .38, Y0 = -.86, FIRE = 3, floors = [];
  const stairs = f => { const x0 = -.3, x1 = .02, z = f % 2 ? .06 : -.06, y = Y0 + f * FH, l = []; for (let i = 0; i <= 6; i++) { const u = i / 6, x = f % 2 ? x1 + (x0 - x1) * u : x0 + (x1 - x0) * u; l.push([x, y + .03 + u * FH, z + (f % 2 ? -.12 : .12) * max(0, u - .86) * 7]); } return l; };
  for (let f = 0; f < FL; f++) { const p = begin(2), y = Y0 + f * FH, fire = f === FIRE; p.f = f; floors.push(p); box([0, y + .012, 0], [BW, .014, BD], 0, 1);
    for (const [i, k] of [[-1, -1], [1, -1], [1, 1], [-1, 1], [-.33, 1], [.33, 1], [-.33, -1], [.33, -1]]) box([i * (BW - .02), y + FH / 2, k * (BD - .02)], [.014, FH / 2 - .012, .014], 1);
    box([-.13, y + FH / 2, -.0], [.012, FH / 2 - .02, .16], 1); seg([-.13, y + .03, .16], [-.13, y + FH - .02, .16], .6); seg([.2, y + .03, -BD], [.2, y + .03, .1], .6);
    const pane = (a, b, n) => { const lit = fire ? 5 : rnd() < .3 ? 4 : 2, q = [a, b, add(b, [0, FH - .06, 0]), add(a, [0, FH - .06, 0])]; quad(q[0], q[1], q[2], q[3], n, lit, 1); path(q, .55, 0, 1); };
    for (let i = 0; i < 6; i++) { const w = (BW * 2 - .08) / 6, x = -BW + .04 + w * i; for (const s of [1, -1]) pane([x + .012, y + .045, s * BD], [x + w - .012, y + .045, s * BD], [0, 0, s]); } for (let i = 0; i < 4; i++) { const w = (BD * 2 - .08) / 4, z = -BD + .04 + w * i; for (const s of [1, -1]) pane([s * BW, y + .045, z + .012], [s * BW, y + .045, z + w - .012], [s, 0, 0]); } }
  const ROOF = begin(2), YR = Y0 + FL * FH; box([0, YR + .014, 0], [BW, .016, BD], 0, 1.1); box([-.3, YR + .09, -.12], [.13, .07, .13], 0, .8); path(ringP([.2, YR + .034, .04], .2, 40), 1, 2, 1); seg([.13, YR + .034, -.05], [.13, YR + .034, .13], 1.2); seg([.27, YR + .034, -.05], [.27, YR + .034, .13], 1.2); seg([.13, YR + .034, .04], [.27, YR + .034, .04], 1.2); tube([-.3, YR + .16, -.12], [-.3, YR + .3, -.12], .008, .004, 6, 1, .5); ball([-.3, YR + .31, -.12], .016, 6, 6, 8); ROOF.f = FL;
  const ROUTE = floors.slice(0, FIRE + 1).map((q, f) => { const p = begin(2); p.f = f; p.top = 1; if (f < FIRE) path(stairs(f), 2.4, 3 + f * .01); else path([[-.3, Y0 + f * FH + .04, .06], [.1, Y0 + f * FH + .04, .2], [.32, Y0 + f * FH + .04, .1]], 2.4, 3 + f * .01); return p; });
  const BASE = begin(2); path(ringP([0, Y0 - .01, 0], .98, 72), 1.3, 2, 1); path(ringP([0, Y0 - .01, 0], .74, 60), .7, 0, 1); for (let i = 0; i < 48; i++) { const a = i / 48 * TAU, r = i % 4 ? 1.01 : 1.05; seg([cos(a) * .98, Y0 - .01, sin(a) * .98], [cos(a) * r, Y0 - .01, sin(a) * r], .8); } for (let i = 0; i < 48; i++) { const a = i / 48 * TAU, b = (i + 1) / 48 * TAU, y = [0, 1, 0]; tri([0, Y0 - .012, 0], [cos(a) * .98, Y0 - .012, sin(a) * .98], [cos(b) * .98, Y0 - .012, sin(b) * .98], y, y, y, 8, 1); }
  const SCAN = begin(2); { const a = BW * 1.13, b = BD * 1.16, l = [[-a, 0, -b], [a, 0, -b], [a, 0, b], [-a, 0, b]]; path(l, 1.7, 2, 1); quad(l[0], l[1], l[2], l[3], [0, 1, 0], 9, 1); }

  /* 3 구체 — 유리 껍질 + 그물 + 고리. 안의 4차원 정육면체는 매 장 새로 계산한다 */
  const SHELL = begin(3); ball([0, 0, 0], .98, 7, 28, 40, 1); { const n = 150, P = Array.from({ length: n }, (_, i) => { const y = 1 - 2 * (i + .5) / n, r = sqrt(1 - y * y), t = i * 2.399963; return [cos(t) * r * .985, y * .985, sin(t) * r * .985]; }); P.forEach((p, i) => { P.map((q, j) => [j, Math.hypot(...sub(p, q))]).sort((a, b) => a[1] - b[1]).slice(1, 6).forEach(([j]) => { if (j > i) seg(p, P[j], .7, rnd(), 1, rnd()); }); }); SHELL.P = P; }
  const RG = [begin(3), begin(3)]; [[1.13, .014], [1.24, .01]].forEach(([r, w], i) => { part = RG[i]; torus([0, 0, 0], r, w, 90, 6, 0); path(ringP([0, 0, 0], r + w, 90), .8, 2, 1); for (let k = 0; k < 60; k++) { const a = k / 60 * TAU, q = k % 5 ? .03 : .06; seg([cos(a) * (r + w), 0, sin(a) * (r + w)], [cos(a) * (r + w + q), 0, sin(a) * (r + w + q)], .6); } for (let k = 0; k < 3; k++) { const a = k / 3 * TAU + i; ball([cos(a) * r, 0, sin(a) * r], .034, 6, 8, 10); } });

  /* ── 한 덩어리로 ── */
  let nt = 0, nl = 0; const TV = [], LV = []; parts.forEach(p => { p.s = [nt, p.S.length / 7]; nt += p.s[1]; p.g = [nt, p.G.length / 7]; nt += p.g[1]; p.l = [nl, p.E.length / 11]; nl += p.l[1]; TV.push(p.S, p.G); LV.push(p.E); });
  const flat = a => { const o = new Float32Array(a.reduce((s, x) => s + x.length, 0)); let i = 0; a.forEach(x => { o.set(x, i); i += x.length; }); return o; };
  /* 날아와 모양을 이루는 알갱이의 자리: 면적에 맞춰 고르게 뽑는다 */
  const NP = innerWidth < 701 ? 900 : 1900, seeds = [1, 2, 3].map(o => { const A = [], C = []; let s = 0; parts.filter(p => p.o === o && p !== SCAN && p !== BASE).forEach(p => [p.S, p.G].forEach(v => { for (let i = 0; i < v.length; i += 21) { const a = v.slice(i, i + 3), b = v.slice(i + 7, i + 10), c = v.slice(i + 14, i + 17), at = p.at || [0, 0, 0]; if (v[i + 6] === 3) continue; s += Math.hypot(...cross(sub(b, a), sub(c, a))) + 2e-5; A.push(add(a, at), add(b, at), add(c, at)); C.push(s); } })); const out = []; for (let i = 0; i < NP; i++) { const r = rnd() * s; let l = 0, h = C.length - 1; while (l < h) { const m = (l + h) >> 1; if (C[m] < r) l = m + 1; else h = m; } let u = rnd(), v = rnd(); if (u + v > 1) { u = 1 - u; v = 1 - v; } const a = A[l * 3], b = A[l * 3 + 1], c = A[l * 3 + 2]; out.push(...add(add(a, sub(b, a), u), sub(c, a), v), rnd(), rnd(), rnd(), rnd()); } return new Float32Array(out); });
  const buf = (d, u) => { const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, d, u || gl.STATIC_DRAW); return b; };
  const sh = (t, s) => { const o = gl.createShader(t); gl.shaderSource(o, 'precision highp float;' + s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(o)); return o; };
  const prog = (at, v, f) => { const p = gl.createProgram(); gl.attachShader(p, sh(gl.VERTEX_SHADER, v)); gl.attachShader(p, sh(gl.FRAGMENT_SHADER, f)); at.forEach((a, i) => gl.bindAttribLocation(p, i, a[0])); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error('link ' + gl.getProgramInfoLog(p)); const L = {}; for (let i = 0, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i < n; i++) { const k = gl.getActiveUniform(p, i).name; L[k] = gl.getUniformLocation(p, k); } return { p, L, at, st: at.reduce((s, a) => s + a[1], 0) * 4 }; };
  const COM = `uniform mat4 PM; uniform mat3 RM; uniform vec4 C; uniform vec2 V; uniform vec3 BK;
    vec4 pj(vec3 q){ float s=5./(5.-q.z); vec2 x=C.xy+vec2(q.x,-q.y)*C.z*s; return vec4(x.x/V.x*2.-1.,1.-x.y/V.y*2.,-q.z*.28,1.); } float key(vec3 w){ return BK.x*w.y+BK.y*length(w.xz)+BK.z; }`;
  const HOT = `vec3 hot(float v){ return mix(vec3(.86,.34,.08),mix(vec3(1.,.6,.24),vec3(1.,.93,.82),smoothstep(.55,1.25,v)),smoothstep(.05,.6,v)); }
    float h3(vec3 p){ p=fract(p*.3183+.1); p*=17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); } float n3(vec3 x){ vec3 i=floor(x),f=fract(x); f=f*f*(3.-2.*f); return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z); }`;
  let FP, LP, DP, XP, SKY; try {
    FP = prog([['a', 3], ['n', 3], ['e', 1]], `attribute vec3 a,n; attribute float e; varying vec3 vn,vw,vq; varying float ve,vk; ${COM} void main(){ vec4 w=PM*vec4(a,1.); vec3 q=RM*w.xyz; vn=RM*(mat3(PM)*n); vw=e==3.||e==8.||e==9.?a:w.xyz; vq=q; ve=e; vk=key(w.xyz); gl_Position=pj(q); }`,
      `varying vec3 vn,vw,vq; varying float ve,vk; uniform float T,B,E,X; ${HOT}
      void main(){ float cut=vk+(n3(vw*9.)-.5)*.16, g=B*1.35-.12-cut; if(g<0.) discard; float ed=B<.999?smoothstep(.055,0.,g):0.; vec3 n=normalize(vn),d=normalize(vec3(-vq.xy,5.-vq.z)); if(dot(n,d)<0.) n=-n; float nd=max(dot(n,d),0.),f=pow(1.-nd,2.4); vec3 l=normalize(vec3(-.55,.8,.55)),k=normalize(vec3(.92,-.2,-.05)); float df=max(dot(n,l),0.),sp=pow(max(dot(n,normalize(l+d)),0.),42.),sk=max(dot(n,k),0.);
        float band=pow(.5+.5*cos(6.2832*(vk*1.1-T*.16)),26.); vec3 c; float a;
        if(ve<1.5){ float dk=ve; vec3 bs=mix(vec3(.135,.125,.12),vec3(.045,.042,.041),dk); c=bs*(.30+df*2.3)+vec3(1.,.45,.13)*sk*sk*sk*.55*(1.-dk*.45)+hot(.42)*f*(.62-dk*.15)+vec3(1.,.93,.84)*sp*.9; c+=vec3(1.,.55,.2)*band*(.26+E*.4); a=.95; }
        else if(ve<2.5){ c=vec3(.05,.035,.025)+hot(.4)*(f*.5+.03)+vec3(1.,.85,.66)*sp*.7; a=.22+f*.4; }
        else if(ve<3.5){ float r=length(vw.xz)/.42,an=atan(vw.z,vw.x); float s=pow(.5+.5*cos(an*2.-T*9.),5.)+.35*pow(.5+.5*cos(an*2.+T*3.1),9.); c=hot(.62)*(.10+.42*s)*smoothstep(1.,.9,r)*smoothstep(.1,.35,r); a=.05*smoothstep(1.,.9,r); }
        else if(ve<4.5){ c=hot(.66)*(.42+f*.4)*(.8+.2*fract(vw.y*4.2)); a=.55; }
        else if(ve<5.5){ float u=n3(vec3(vw.x*7.,vw.y*7.-T*2.2,vw.z*7.+T*.4)),v=n3(vec3(vw.x*15.,vw.y*15.-T*4.,vw.z*15.)); float q=u*.7+v*.4; q=smoothstep(.28,.95,q); c=hot(.10+q*1.05)*(.22+q*1.0); a=.30+q*.5; }
        else if(ve<6.5){ float b=.7+.3*sin(T*3.4+vw.x*3.+vw.z*2.); c=mix(vec3(1.,.62,.26),vec3(1.,.96,.88),nd*nd)*b*1.15; a=.9; }
        else if(ve<7.5){ float s=.5+.5*sin(vw.y*46.-T*1.4); c=hot(.5+f*.6)*(f*1.05+.015+s*f*.18)+vec3(1.,.93,.82)*pow(max(dot(n,normalize(l+d)),0.),160.)*.7*step(0.,vn.z); a=.04+f*.34; }
        else if(ve<8.5){ float r=length(vw.xz)/.98,an=atan(vw.z,vw.x),s=fract((an-T*1.5)/6.2832); c=hot(.35+s*.5)*pow(s,5.)*.62*smoothstep(1.,.96,r)+vec3(.9,.4,.12)*.05; a=.2*(1.-r*.6); }
        else if(ve>9.5){ c=hot(.5)*(.035+f*.20+.05*band); a=.03+f*.1; }
        else { float gx=max(step(.93,fract(vw.x*9.)),step(.93,fract(vw.z*9.))); c=hot(.7)*(.16+gx*.34+E*.2); a=.10; }
        c+=hot(.35+ed*.8)*ed*.95; a=max(a,ed*.8); c*=X; a*=X; gl_FragColor=vec4(min(c,vec3(1.)),clamp(max(a,max(c.r,max(c.g,c.b))*.5),0.,1.)); }`);
    LP = prog([['a', 3], ['b', 3], ['s', 2], ['m', 3]], `attribute vec3 a,b,m; attribute vec2 s; varying vec3 vw,vm; varying float vz,ve,vk; ${COM} uniform float G,BI; void main(){ vec4 wa=PM*vec4(a,1.),wb=PM*vec4(b,1.); vec3 q=mix(wa.xyz,wb.xyz,s.x),e=RM*q; vec4 P=pj(RM*wa.xyz),Q=pj(RM*wb.xyz),o=mix(P,Q,s.x); vec2 d=(Q.xy-P.xy)*V; d=length(d)>.0001?normalize(d):vec2(1.,0.); float w=max(m.x*C.w,.75)*G; o.xy+=vec2(-d.y,d.x)*s.y*w/V; o.z-=BI; vz=smoothstep(-1.1,1.,e.z); ve=s.y; vm=m; vw=q; vk=key(q); gl_Position=o; }`,
      `varying vec3 vw,vm; varying float vz,ve,vk; uniform float T,B,E,X,G,A; ${HOT} float pl(float x,float n){ return pow(.5+.5*cos(6.2832*x),n); } void main(){ float cut=vk+(n3(vw*9.)-.5)*.16,g=B*1.35-.12-cut; if(g<0.) discard; float ed=B<.999?smoothstep(.055,0.,g):0.; float k=vm.z,a=.62;
        if(k>2.9){ float f=(k-3.)*100.; a=.35+1.5*pl((vm.y+f)*.25-T*.32,16.); } else if(k>1.5) a=.5+.75*pl(vm.y*2.-T*.22,9.); else if(k>.5) a=.26+1.4*pl(vm.y-T*.3,22.);
        float ef=G>1.5?pow(1.-abs(ve),2.):smoothstep(1.,.35,abs(ve)); a=(a*mix(.3,1.12,vz)*(1.+E*.7)+ed*1.6)*A; vec3 c=hot(a*.95+.1)*min(a,1.6)*ef*X; gl_FragColor=vec4(c,max(c.r,max(c.g,c.b))*.6); }`);
    DP = prog([['a', 3], ['r', 4]], `attribute vec3 a; attribute vec4 r; varying float va,vh; ${COM} uniform vec3 S; uniform float T,B,E,X,DX,PS,KD; void main(){ vec3 w=a; float al,h; vec3 q; float k=key(a);
        if(KD<.5){ float e=clamp((B*1.35-.12-k+.34-r.x*.16)/.34,0.,1.),u=e*e*(3.-2.*e); vec3 g=RM*a; float sw=(1.-u)*u*4.; q=mix(S,g,u)+vec3(sin(r.y*40.+u*7.),cos(r.z*40.+u*6.),sin(r.w*40.))*sw*(.10+r.y*.16); q+=normalize(g+vec3(.001))*DX*(.25+r.y*.9)+vec3(0.,DX*DX*(.2+r.z*.7),0.); al=e<=0.?0.:e<1.?.25+sw*.9:.6*step(.6,r.x)*pow(.5+.5*sin(T*(.6+r.y*2.2)+r.z*60.),24.); al*=(1.-DX); h=.5+sw*.5; }
        else { float l=fract(r.x+T*(.16+r.y*.2)); w=vec3(a.x+sin(T*1.3+r.z*30.)*.05*l,a.y+l*(.5+r.w*.5),a.z+cos(T*1.1+r.w*30.)*.05*l); q=RM*w; al=smoothstep(0.,.1,l)*pow(1.-l,1.4)*.95*step(.98,B); h=1.-l*.8; }
        vec4 o=pj(q); o.z-=.02; va=al*X*mix(.45,1.1,smoothstep(-1.,1.,q.z)); vh=h; gl_Position=o; gl_PointSize=max(1.,PS*(.55+r.w*.9)*(1.+E*.5)); }`,
      `varying float va,vh; ${HOT} void main(){ float d=length(gl_PointCoord-.5)*2.; float a=smoothstep(1.,.1,d)*va; vec3 c=hot(vh)*a; gl_FragColor=vec4(c,max(c.r,max(c.g,c.b))*.4); }`);
    XP = prog([['a', 2]], `attribute vec2 a; varying vec2 v; uniform vec4 Q; uniform vec2 V; void main(){ v=mix(Q.xy,Q.zw,a); gl_Position=vec4(v.x/V.x*2.-1.,1.-v.y/V.y*2.,.99,1.); }`,
      `varying vec2 v; uniform vec4 C; uniform vec3 H; uniform float T,E,X,K,B; ${HOT} void main(){ vec2 d=(v-C.xy)/C.z; float r=length(d); vec3 c=vec3(0.); float a=0.;
        a=(C.z<60.?.74:.60)*smoothstep(1.75,.35,r); c+=vec3(.94,.46,.16)*(.17+E*.3)*exp(-r*r*1.5)*smoothstep(1.75,1.,r);
        vec2 h=(H.xy-C.xy)/C.z,ax=vec2(0.,K<1.5?.42:K<2.5?.9:.72)-h; float L=length(ax),u=dot(d-h,ax)/(L*L); vec2 nn=vec2(-ax.y,ax.x)/L; float o=dot(d-h,nn),wd=mix(.02,K<1.5?.62:K<2.5?.86:.66,u);
        if(K<1.5||K>2.5){ float q=o/wd,m=smoothstep(1.,.55,abs(q))*smoothstep(0.,.05,u)*smoothstep(1.06,.86,u); float ray=.55+.45*n3(vec3(q*5.,T*.35,1.)); float w=pow(.5+.5*cos(6.2832*(u*2.6-T*(.42+E*.5)+q*q*.10)),10.); c+=hot(.55)*m*(.24*(1.15-u)*ray+.30*w*(1.1-u))*(.4+.6*B)*(1.+E); c+=vec3(1.,.8,.55)*exp(-dot(d-h,d-h)*90.)*.7; }
        else { vec2 e=d-h; float R=length(e),an=dot(e/max(R,.001),normalize(-h)); float w=pow(.5+.5*cos(6.2832*(R*2.3-T*(.55+E*.6))),14.); c+=hot(.7)*w*smoothstep(.55,.9,an)*exp(-R*1.25)*smoothstep(.05,.16,R)*(.62+E*.6); }
        c*=X; a*=X; gl_FragColor=vec4(c,max(a,max(c.r,max(c.g,c.b))*.5)); }`);
  } catch (e) { console.warn('홀로그램', e.message); return false; }
  const tB = buf(flat(TV)), lB = buf(flat(LV)), pB = seeds.map(s => buf(s)), qB = buf(new Float32Array([0, 0, 1, 0, 0, 1, 1, 1]));
  const fireP = new Float32Array(260 * 7); for (let i = 0; i < 260; i++) fireP.set([(rnd() * 2 - 1) * BW, Y0 + FIRE * FH + .06 + rnd() * .1, (rnd() * 2 - 1) * BD, rnd(), rnd(), rnd(), rnd()], i * 7); const fB = buf(fireP);

  /* 4차원 정육면체: 꼭짓점 16 · 모서리 32. xw · yz · zw 면으로 돌린 뒤 4 → 3차원으로 비춘다 */
  const V4 = Array.from({ length: 16 }, (_, i) => [i & 1 ? 1 : -1, i & 2 ? 1 : -1, i & 4 ? 1 : -1, i & 8 ? 1 : -1]), E4 = []; V4.forEach((_, i) => { for (let b = 1; b < 16; b <<= 1) if (!(i & b)) E4.push([i, i | b]); });
  const F4 = []; for (let a = 0; a < 4; a++) for (let b = a + 1; b < 4; b++) { const o = [0, 1, 2, 3].filter(x => x !== a && x !== b); for (let k = 0; k < 4; k++) { const s = (k & 1 ? 1 << o[0] : 0) | (k & 2 ? 1 << o[1] : 0); F4.push([s, s | 1 << a, s | 1 << a | 1 << b, s | 1 << b]); } }
  const lD = new Float32Array(32 * 6 * 11), tD = new Float32Array(24 * 6 * 7), dD = new Float32Array(16 * 7), LD = buf(lD, gl.DYNAMIC_DRAW), TD = buf(tD, gl.DYNAMIC_DRAW), DD = buf(dD, gl.DYNAMIC_DRAW);
  const hyper = (t, en) => { const r2 = (v, i, j, a) => { const c = cos(a), s = sin(a), x = v[i], y = v[j]; v[i] = x * c - y * s; v[j] = x * s + y * c; }, k = .34 + en * .05, P = V4.map(q => { const v = q.slice(); r2(v, 0, 3, t * .00042); r2(v, 1, 2, t * .00027); r2(v, 2, 3, t * .00031); const w = 2.35 / (3.1 - v[3]); return [v[0] * w * k, v[1] * w * k, v[2] * w * k, (v[3] + 2) / 4]; });
    let n = 0; E4.forEach(([i, j], z) => { const a = P[i], b = P[j]; for (const [e, s] of [[0, -1], [0, 1], [1, 1], [0, -1], [1, 1], [1, -1]]) lD.set([a[0], a[1], a[2], b[0], b[1], b[2], e, s, 1.5 + 2.2 * (a[3] + b[3]) / 2, (z % 7) / 7 + e * .5, 2], 11 * n++); }); gl.bindBuffer(gl.ARRAY_BUFFER, LD); gl.bufferSubData(gl.ARRAY_BUFFER, 0, lD);
    n = 0; F4.forEach(f => { const q = f.map(i => P[i]), m = nz(cross(sub(q[1], q[0]), sub(q[3], q[0]))); for (const i of [0, 1, 2, 0, 2, 3]) tD.set([q[i][0], q[i][1], q[i][2], ...m, 10], 7 * n++); }); gl.bindBuffer(gl.ARRAY_BUFFER, TD); gl.bufferSubData(gl.ARRAY_BUFFER, 0, tD);
    P.forEach((p, i) => dD.set([p[0], p[1], p[2], 0, 0, 0, 1], i * 7)); gl.bindBuffer(gl.ARRAY_BUFFER, DD); gl.bufferSubData(gl.ARRAY_BUFFER, 0, dD); };

  /* ── 그리기 ── */
  const I4 = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1], TR = (x, y, z, k = 1, ry = 0, rx = 0, rz = 0) => { const a = cos(ry), b = sin(ry), c = cos(rx), d = sin(rx), e = cos(rz), f = sin(rz); const m = [a * e + b * d * f, c * f, -b * e + a * d * f, -a * f + b * d * e, c * e, b * f + a * d * e, b * c, -d, a * c]; return [m[0] * k, m[1] * k, m[2] * k, 0, m[3] * k, m[4] * k, m[5] * k, 0, m[6] * k, m[7] * k, m[8] * k, 0, x, y, z, 1]; };
  const mul = (a, b) => { const o = new Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) o[c * 4 + r] = a[r] * b[c * 4] + a[4 + r] * b[c * 4 + 1] + a[8 + r] * b[c * 4 + 2] + a[12 + r] * b[c * 4 + 3]; return o; };
  let wi = 1, hi = 1, ox = 0, oy = 0, Dp = 1, q0 = 1, cur = 0, born = 0, out = 0, outF = 0, outAt = null, lt = 0, slow = 0, cnt = 0, lost = false, gy = 0, gp = 0, pz = [0, 0, 0, 0];
  cv.addEventListener('webglcontextlost', e => { e.preventDefault(); lost = true; });
  const use = (P, b) => { gl.useProgram(P.p); if (b) { gl.bindBuffer(gl.ARRAY_BUFFER, b); let o = 0; P.at.forEach((a, i) => { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, a[1], gl.FLOAT, false, P.st, o); o += a[1] * 4; }); for (let i = P.at.length; i < 4; i++) gl.disableVertexAttribArray(i); } return P.L; };
  const BKS = { 1: [0, .62, .02], 2: [.52, 0, .5], 3: [.42, 0, .5] };
  const one = (f, t, at, s) => { /* f 모형 · at [x, y, R] 화면 자리 · s { B 지어진 정도, DX 흩어진 정도, X 밝기 } */
    const T0 = t / 1000 % 3600, en = s.en, [x, y, R] = at, k = s.still ? 0 : 1, small = R < 60; let yaw, tilt, roll = 0, M = new Map();
    if (f === 1) { yaw = -.5 + sin(t * .00045) * .42 * k + s.px * .5; tilt = .42 + sin(t * .0006) * .07 * k - s.py * .22; roll = sin(t * .0009) * .06 * k; PROP.forEach(p => M.set(p, TR(...p.at, 1, -t * .011 * p.dir * k + .5))); gy += ((k ? s.px * .9 + sin(t * .0007) * .35 : .2) - gy) * .06; gp += ((k ? .35 + s.py * .4 + sin(t * .0005) * .12 : .35) - gp) * .06; M.set(GIM, TR(...GIM.at, 1, gy, gp)); }
    else if (f === 2) { yaw = .62 + (small ? sin(t * .0004) * .26 : sin(t * .00026) * .55) * k + s.px * .45; tilt = .36 - s.py * .2; const c = (t * .00011) % 1, op = k ? sm((c - .12) / .14) * sm((.86 - c) / .14) : 1; s.op = op; const up = n => (n > FIRE ? .2 : 0) * op + (n >= FIRE ? .07 : 0) * op - .06 * op; for (const p of [...floors, ...ROUTE, ROOF]) M.set(p, TR(0, up(p.f), 0)); const u = k ? (sin(t * .00095) + 1) / 2 : .55; M.set(SCAN, TR(0, Y0 + .02 + u * (FL * FH + .1), 0)); }
    else { yaw = t * .00016 * k + s.px * .5; tilt = .3 + sin(t * .0003) * .1 * k - s.py * .22; M.set(RG[0], TR(0, 0, 0, 1, t * .0005 * k, .36, .2)); M.set(RG[1], TR(0, 0, 0, 1, -t * .00038 * k, -.5, -.62)); }
    const a = cos(yaw), b = sin(yaw), c = cos(tilt), d = sin(tilt), e = cos(roll), g = sin(roll), r0 = [a, b * d, -b * c, 0, c, d, b, -a * d, a * c], RM = r0.slice(); for (let i = 0; i < 3; i++) { RM[i * 3] = r0[i * 3] * e - r0[i * 3 + 1] * g; RM[i * 3 + 1] = r0[i * 3] * g + r0[i * 3 + 1] * e; }
    const lw = cl(R / 82, .62, 1.7) * (small ? 1.25 : 1), set = L => { gl.uniformMatrix3fv(L.RM, false, RM); gl.uniform4f(L.C, x, y, R, lw); gl.uniform2f(L.V, wi, hi); gl.uniform3f(L.BK, ...BKS[f]); gl.uniform1f(L.T, T0); gl.uniform1f(L.B, s.B); gl.uniform1f(L.E, en); gl.uniform1f(L.X, s.X); }, L0 = parts.filter(p => p.o === f);
    /* 뒤에 깔리는 어둠 · 빛 · 손에서 올라오는 빛 */
    let L = use(XP, qB); gl.disable(gl.DEPTH_TEST); { const z = f === 2 ? 2.6 : 1.8; gl.uniform4f(L.Q, max(0, min(x - R * z, s.src[0] - R * .4)), max(0, y - R * z), min(wi, max(x + R * z, s.src[0] + R * .4)), min(hi, max(y + R * z, s.src[1] + R * .4))); } gl.uniform2f(L.V, wi, hi); gl.uniform4f(L.C, x, y, R, 1); gl.uniform3f(L.H, s.src[0], s.src[1], 0); gl.uniform1f(L.T, T0); gl.uniform1f(L.E, en); gl.uniform1f(L.X, s.X * (1 - s.DX)); gl.uniform1f(L.K, f); gl.uniform1f(L.B, s.B); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    gl.enable(gl.DEPTH_TEST); gl.clear(gl.DEPTH_BUFFER_BIT); if (f === 3) hyper(t * k + 1500, en);
    const list = L0.map(p => [p, M.get(p) || (p.at ? TR(...p.at) : I4)]); if (f === 2 && k) { /* 둘레를 도는 작은 드론 */ const w = t * .00052, m = TR(cos(w) * (small ? .78 : .92), .34 + sin(t * .0008) * .16, sin(w) * (small ? .78 : .92), .17, -w, .12); parts.filter(p => p.o === 1).forEach(p => list.push([p, mul(m, p.dir ? TR(...p.at, 1, -t * .011 * p.dir) : p.at ? TR(...p.at) : I4), 1])); }
    /* 면: 깊이를 먼저 적고 앞면만 칠한다(속이 비쳐 지저분해지지 않게) */
    L = use(FP, tB); set(L); const F = (i, pr) => list.forEach(([p, m, mini]) => { const q = i ? p.g : p.s; if (!q[1]) return; gl.uniformMatrix4fv(L.PM, false, m); gl.drawArrays(gl.TRIANGLES, q[0], q[1]); });
    gl.depthFunc(gl.LEQUAL); gl.depthMask(true); gl.colorMask(false, false, false, false); F(0); gl.colorMask(true, true, true, true); gl.depthMask(false); F(0);
    if (f === 3) { use(FP, TD); gl.uniformMatrix4fv(L.PM, false, I4); gl.drawArrays(gl.TRIANGLES, 0, 144); use(FP, tB); }
    /* 선: 번짐 한 겹 + 또렷한 한 겹, 가려진 선은 아주 옅게 */
    const Ln = (G, A, fn, bi) => { L = use(LP, lB); set(L); gl.uniform1f(L.G, G); gl.uniform1f(L.A, A); gl.uniform1f(L.BI, bi); gl.depthFunc(fn); list.forEach(([p, m]) => { if (!p.l[1] || !!p.top !== (fn === gl.ALWAYS)) return; gl.uniformMatrix4fv(L.PM, false, m); gl.drawArrays(gl.TRIANGLES, p.l[0], p.l[1]); }); if (f === 3 && fn !== gl.ALWAYS) { use(LP, LD); gl.uniformMatrix4fv(L.PM, false, I4); gl.drawArrays(gl.TRIANGLES, 0, 192); } };
    const la = f === 3 || small ? 1 : cl(R / 170, .5, 1); if (f !== 3) Ln(1, .13 * la, gl.GREATER, 0); Ln(4.6, (.13 + en * .1) * la, gl.LEQUAL, .012); Ln(1, la, gl.LEQUAL, .012);
    L = use(FP, tB); set(L); gl.depthFunc(gl.LEQUAL); F(1); if (f === 2) { /* 진입 길은 벽 너머로도 보인다 */ Ln(4, .22, gl.ALWAYS, 0); Ln(1, 1.1, gl.ALWAYS, 0); gl.depthFunc(gl.LEQUAL); }
    /* 알갱이 */
    const dot = (b, n, kd, ps) => { L = use(DP, b); set(L); gl.uniformMatrix4fv(L.PM, false, I4); gl.uniform3f(L.S, (s.src[0] - x) / R, -(s.src[1] - y) / R, .3); gl.uniform1f(L.DX, s.DX); gl.uniform1f(L.KD, kd); gl.uniform1f(L.PS, ps * Dp); gl.drawArrays(gl.POINTS, 0, n); }; gl.disable(gl.DEPTH_TEST);
    if (k) dot(pB[f - 1], small ? NP >> 1 : NP, 0, cl(R / 34, 1.5, 3.4)); if (f === 2) dot(fB, small ? 120 : 260, 1, cl(R / 24, 2, 5)); if (f === 3) { dot(DD, 16, 0, cl(R / 11, 4, 11)); } };
  const DUR = 1700, OUT = 520;
  return {
    size(b, D) { ox = b[0]; oy = b[1]; wi = b[2]; hi = b[3]; Dp = D * q0; const w = max(1, Math.round(wi * Dp)), h = max(1, Math.round(hi * Dp)); if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; } },
    /* o = { fig, at: {1: [x, y, R], …}, src: {1: [x, y], …}, en, px, py, still } — 자리는 화면(px) 기준 */
    draw(t, o) { if (lost) return; const f = o.fig;
      if (f !== cur) { if (cur && !o.still && t - born > 300) { outF = cur; out = t; outAt = o.at[cur]; } cur = f; born = t + (outF && t - out < OUT ? OUT * .55 : 0); pz = [f, ...o.at[f]]; }
      /* 느린 기기: 또렷함을 한 단계씩 낮춘다(장면은 건너뛰지 않는다) */
      const dt = t - lt; lt = t; if (!o.still && dt < 200) { cnt++; slow += dt; if (cnt >= 50) { if (slow / cnt > 27 && q0 > .55) { q0 *= .8; this.size([ox, oy, wi, hi], Dp / (q0 / .8)); } cnt = slow = 0; } }
      gl.viewport(0, 0, cv.width, cv.height); gl.clearColor(0, 0, 0, 0); gl.colorMask(true, true, true, true); gl.depthMask(true); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
      const L = p => [p[0] - ox, p[1] - oy, p[2]], base = { en: o.en, px: o.px || 0, py: o.py || 0, still: o.still };
      if (outF && t - out < OUT) { const u = (t - out) / OUT; gl.depthMask(true); one(outF, t, L(outAt), Object.assign({}, base, { B: 1 - u * 1.05, DX: u * .8, X: 1 - u * u, src: L(o.src[outF]) })); } else outF = 0;
      if (!f || t < born) return; const g = o.at[f], e = o.still ? 1 : .09; for (let i = 0; i < 3; i++) pz[i + 1] += (g[i] - pz[i + 1]) * e;
      gl.depthMask(true); const bob = o.still ? 0 : f === 1 ? sin(t * .0013) * pz[3] * .05 : f === 3 ? sin(t * .0011) * pz[3] * .035 : 0; one(f, t, L([pz[1], pz[2] + bob, pz[3]]), Object.assign({}, base, { B: o.still ? 1 : cl((t - born) / DUR), DX: 0, X: 1, src: L(o.src[f]) })); }
  };
};
