  /* firstin3d (2026-12-24): 선착대장 실기평가표 해설 — 빌라(4층) 화재 3D 모형 장면. 캔버스 2D 에 직접 투영한다(바깥 묶음 없음).
     cfg.shot = 구간(cover · enroute · declare · sizeup · strategy · priority · deploy · assign · request · risk · safety · radio · handover · qa), cfg.cx = 화면 중심 x(1920 기준).
     원본: tools/firstin-deck/scene3d.js — 고친 뒤 tools/firstin-deck/inject.py 로 engine.js 에 다시 넣는다. 장면은 교육용 가상 예시이고 축척은 맞지 않는다 */
  WG.firstin3d = WGS.kind((K, t, step, since, cfg) => {
    /* 해설 모드(cfg.view = 'talk'): 그 구간이 끝난 현장을 그대로 두고, 카메라만 물러나며 돌아 왼쪽에 자리 잡는다. 클릭마다 조금씩 돌고 당긴다(글은 장의 요소가 맡는다) */
    const talk = (cfg || {}).view === 'talk', tt = t, since0 = since; if (talk) { t += 60; step = 9; since = () => 99; }
    const { g } = K, { cl, ez, lerp, rnd } = WGS, c = cfg || {}, shot = c.shot || 'qa';
    const ORDER = ['enroute', 'declare', 'sizeup', 'strategy', 'priority', 'deploy', 'assign', 'request', 'risk', 'safety', 'radio', 'handover', 'qa'];
    const INFO = shot === 'steps3' || shot === 'time30' || shot === 'bar100';
    const idx = shot === 'cover' ? -1 : shot === 'orbit' ? 2 : Math.max(0, ORDER.indexOf(shot));
    const on = k => step >= k, a = k => cl(since(k) * 1.6), mv = (k, sec) => ez(cl(since(k) / (sec || 3)));
    const FOG = [232, 237, 243], INK = '#0F2540', RED = '#D9342B', AMB = '#E8590C', BLU = '#1C6FD0', GRN = '#2B8A3E', TEAL = '#0B9BAA';
    /* ---------- 카메라 ---------- */
    const cam = { tx: 2, ty: 4, tz: 4, yaw: .6, pitch: .5, dist: 62, f: 1500, cx: talk ? 660 : c.cx || 660, cy: talk ? 580 : c.cy || 580 };
    const P_STOP = [-3, 10.6], T_STOP = [10.5, 10.6], FIX = [12.2, 7.4], DOOR = [0, 5.1];
    let pump = { x: P_STOP[0], z: P_STOP[1], h: Math.PI }, tank = { x: T_STOP[0], z: T_STOP[1], h: Math.PI };
    if (shot === 'cover') { const u = ez(cl(t / 8.6)); pump.x = lerp(150, P_STOP[0], u); tank.x = pump.x + 14 + (1 - u) * 6; Object.assign(cam, { tx: lerp(pump.x - 14, 3, ez(cl(t / 8))), ty: lerp(3, 5, u), tz: lerp(10, 4, u), yaw: lerp(1.25, .62, u), pitch: lerp(.2, .42, u), dist: lerp(40, 58, u) }); }
    else if (shot === 'enroute') { const u = cl(t / 17), e = u * u * (3 - 2 * u); pump.x = lerp(200, 34, e); tank.x = pump.x + 15; Object.assign(cam, { tx: pump.x - 9, ty: 3, tz: 9, yaw: 1.05 - .12 * e, pitch: .26, dist: 36 }); }
    else if (shot === 'declare') { const u = ez(cl(t / 3.4)); pump.x = lerp(34, P_STOP[0], u); tank.x = lerp(49, T_STOP[0], ez(cl((t - .5) / 3.6))); Object.assign(cam, { tx: lerp(pump.x - 9, 2, u), ty: lerp(3, 4, u), tz: lerp(9, 5, u), yaw: lerp(.93, .5, u), pitch: lerp(.26, .44, u), dist: lerp(36, 50, u) }); }
    else if (shot === 'sizeup') Object.assign(cam, { yaw: .62 + .3 * Math.sin(t * .16 - .4), pitch: .5, dist: 64, tx: 0, tz: 1, ty: 5 });
    else if (shot === 'strategy') Object.assign(cam, { yaw: .42 + .08 * Math.sin(t * .2), pitch: .4, dist: 46, tx: 1, tz: 5, ty: 4.5 });
    else if (shot === 'priority') Object.assign(cam, { yaw: .2 + .1 * Math.sin(t * .18), pitch: .34, dist: 44, tx: 0, tz: 4, ty: 6 });
    else if (shot === 'deploy') Object.assign(cam, { yaw: .78 + .06 * Math.sin(t * .15), pitch: .7, dist: 96, tx: 20, tz: 10, ty: 0, cy: 560 });
    else if (shot === 'assign') Object.assign(cam, { yaw: 1.0 + .07 * Math.sin(t * .17), pitch: .52, dist: 66, tx: 10, tz: 6, ty: 3 });
    else if (shot === 'request') Object.assign(cam, { yaw: .85 + .06 * Math.sin(t * .15), pitch: .62, dist: 92, tx: 22, tz: 12, ty: 0 });
    else if (shot === 'risk') Object.assign(cam, { yaw: -.35 + .1 * Math.sin(t * .16), pitch: .42, dist: 50, tx: -1, tz: 4, ty: 5 });
    else if (shot === 'safety') Object.assign(cam, { yaw: .3 + .08 * Math.sin(t * .17), pitch: .42, dist: 48, tx: 1, tz: 5, ty: 5 });
    else if (shot === 'radio') Object.assign(cam, { yaw: .62 + .07 * Math.sin(t * .15), pitch: .5, dist: 60, tx: 5, tz: 6, ty: 3 });
    else if (shot === 'handover') Object.assign(cam, { yaw: .95 + .06 * Math.sin(t * .16), pitch: .4, dist: 40, tx: 13, tz: 8, ty: 2.5 });
    else if (shot === 'orbit') Object.assign(cam, { yaw: .58 + .2 * Math.sin(t * .11), pitch: .46, dist: 72, tx: 3, tz: 3, ty: 5 });
    else if (shot === 'steps3') Object.assign(cam, { yaw: .4 + .05 * Math.sin(t * .3), pitch: .34, dist: 31, tx: -1.2, tz: 0, ty: 2 });
    else if (shot === 'time30') Object.assign(cam, { yaw: .14 + .04 * Math.sin(t * .3), pitch: .5, dist: 33, tx: -1.4, tz: 0, ty: .6 });
    else if (shot === 'bar100') Object.assign(cam, { yaw: .46 + .06 * Math.sin(t * .25), pitch: .3, dist: 34, tx: 0, tz: 0, ty: 3.9 });
    else Object.assign(cam, { yaw: .5 + .22 * Math.sin(t * .1), pitch: .52, dist: 76, tx: 6, tz: 5, ty: 4 });
    /* 장면 잇기: 앞 구간이 끝난 시점에서 이 구간의 시점으로 2.4초 동안 미끄러진다(한 편의 영상처럼) */
    { const BASE = { declare: { tx: 2, ty: 4, tz: 5, yaw: .5, pitch: .44, dist: 50 }, sizeup: { tx: 0, ty: 5, tz: 1, yaw: .62, pitch: .5, dist: 64 }, strategy: { tx: 1, ty: 4.5, tz: 5, yaw: .42, pitch: .4, dist: 46 }, priority: { tx: 0, ty: 6, tz: 4, yaw: .2, pitch: .34, dist: 44 }, deploy: { tx: 20, ty: 0, tz: 10, yaw: .78, pitch: .7, dist: 96, cy: 560 }, assign: { tx: 10, ty: 3, tz: 6, yaw: 1.0, pitch: .52, dist: 66 }, request: { tx: 22, ty: 0, tz: 12, yaw: .85, pitch: .62, dist: 92 }, risk: { tx: -1, ty: 5, tz: 4, yaw: -.35, pitch: .42, dist: 50 }, safety: { tx: 1, ty: 5, tz: 5, yaw: .3, pitch: .42, dist: 48 }, radio: { tx: 5, ty: 3, tz: 6, yaw: .62, pitch: .5, dist: 60 }, handover: { tx: 13, ty: 2.5, tz: 8, yaw: .95, pitch: .4, dist: 40 } };
      const pv = idx >= 2 && shot !== 'orbit' && !INFO && t < 2.4 ? BASE[ORDER[idx - 1]] : null;
      if (pv) { const u = ez(cl(t / 2.4)), D = { tx: 2, ty: 4, tz: 4, cy: c.cy || 580 }; ['tx', 'ty', 'tz', 'yaw', 'pitch', 'dist', 'cy'].forEach(k => { cam[k] = lerp(pv[k] == null ? D[k] : pv[k], cam[k], u); }); } }
    const GY = { enroute: .95, declare: .5, sizeup: .62, strategy: .42, priority: .2, deploy: .78, assign: 1, request: .85, risk: -.35, safety: .3, radio: .62, handover: .95, qa: .5 };
    if (talk) { const k1 = ez(cl(tt / 3)), sb = n => ez(cl(since0(n) / 1.9)), s1 = sb(1), s2 = sb(2), s3 = sb(3), s4 = sb(4), D0 = cam.dist;
      cam.yaw += .62 * k1 + .13 * s1 + .13 * s2 + .13 * s3 - .3 * s4 + .035 * Math.sin(tt * .22);
      cam.dist = Math.max(62, Math.min(112, D0 * (1 + .42 * k1))) * (1 - .1 * s1 + .04 * s2 - .08 * s3 + .2 * s4);
      cam.pitch = lerp(cam.pitch, Math.min(.66, cam.pitch + .1), k1); cam.cx = lerp(cam.cx, c.tcx || 372, k1); cam.cy = lerp(cam.cy, c.tcy || 640, k1); }
    const cyw = Math.cos(cam.yaw), syw = Math.sin(cam.yaw), cp = Math.cos(cam.pitch), sp = Math.sin(cam.pitch);
    const CP = [cam.tx + cam.dist * syw * cp, cam.ty + cam.dist * sp, cam.tz + cam.dist * cyw * cp];
    const toCam = p => { const dx = p[0] - cam.tx, dy = p[1] - cam.ty, dz = p[2] - cam.tz, x1 = dx * cyw - dz * syw, z1 = dx * syw + dz * cyw; return [x1, dy * cp - z1 * sp, cam.dist - (dy * sp + z1 * cp)]; };
    const scr = q => [cam.cx + cam.f * q[0] / q[2], cam.cy - cam.f * q[1] / q[2]];
    const pr = p => { const q = toCam(p); return q[2] < .6 ? null : [...scr(q), q[2]]; };
    const NEAR = .8, clip = P => { const out = []; for (let i = 0; i < P.length; i++) { const A = P[i], B = P[(i + 1) % P.length], ia = A[2] >= NEAR, ib = B[2] >= NEAR; if (ia) out.push(A); if (ia !== ib) { const u = (NEAR - A[2]) / (B[2] - A[2]); out.push([A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u, NEAR]); } } return out; };
    const poly = pts => { const q = clip(pts.map(toCam)); if (q.length < 3) return null; return q.map(scr); };
    const trace = s => { g.beginPath(); s.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); };
    const rgb = (col, k, dep) => { let r = col[0] * k, gg = col[1] * k, b = col[2] * k; const fo = cl(((dep || 0) - 70) / 190) * .72; r = lerp(r, FOG[0], fo); gg = lerp(gg, FOG[1], fo); b = lerp(b, FOG[2], fo); return `rgb(${Math.min(255, r) | 0},${Math.min(255, gg) | 0},${Math.min(255, b) | 0})`; };
    const hex = h => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
    /* ---------- 바닥 ---------- */
    const gp = (pts, fill, stroke, lw, dash, al) => { const s = poly(pts.map(p => [p[0], p[2] || .02, p[1]])); if (!s) return; g.save(); g.globalAlpha = al == null ? 1 : al; trace(s); if (fill) { g.fillStyle = fill; g.fill(); } if (stroke) { g.strokeStyle = stroke; g.lineWidth = lw || 3; if (dash) { g.setLineDash(dash); g.lineDashOffset = -t * 14; } g.stroke(); } g.restore(); };
    const rect = (x0, z0, x1, z1) => [[x0, z0], [x1, z0], [x1, z1], [x0, z1]];
    const ring = (x, z, r, n) => { const o = []; for (let i = 0; i < (n || 28); i++) { const an = i / (n || 28) * 6.2832; o.push([x + Math.cos(an) * r, z + Math.sin(an) * r]); } return o; };
    const gline = (pts, col, wd, al, dash, y) => { g.save(); g.lineCap = 'round'; g.lineJoin = 'round'; g.strokeStyle = col; g.globalAlpha = al == null ? 1 : al; if (dash) { g.setLineDash(dash); g.lineDashOffset = -t * 30; } let pen = false; g.beginPath(); let w = wd; pts.forEach(p => { const q = pr([p[0], y == null ? .08 : y, p[1]]); if (!q) { pen = false; return; } w = Math.max(1.5, wd * cam.f / q[2] / 26); if (pen) g.lineTo(q[0], q[1]); else g.moveTo(q[0], q[1]); pen = true; }); g.lineWidth = w; g.stroke(); g.restore(); };
    const part = (pts, u) => { u = cl(u); let L = 0; const seg = []; for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); seg.push(d); L += d; } let s = u * L; const out = [pts[0]]; for (let i = 0; i < seg.length; i++) { if (s >= seg[i]) { out.push(pts[i + 1]); s -= seg[i]; } else { const k = seg[i] ? s / seg[i] : 0; out.push([lerp(pts[i][0], pts[i + 1][0], k), lerp(pts[i][1], pts[i + 1][1], k)]); break; } } return out; };
    const at = (pts, u) => { const o = part(pts, u); return o[o.length - 1]; };
    /* ---------- 상자(면 정렬) ---------- */
    let items = [], grp = null;
    const LIGHT = [.42, .78, .46];
    const hull = P => { P = P.slice().sort((p, q) => p[0] - q[0] || p[1] - q[1]); const cr = (o, p, q) => (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0]), lo = [], up = []; P.forEach(p => { while (lo.length > 1 && cr(lo[lo.length - 2], lo[lo.length - 1], p) <= 0) lo.pop(); lo.push(p); }); P.slice().reverse().forEach(p => { while (up.length > 1 && cr(up[up.length - 2], up[up.length - 1], p) <= 0) up.pop(); up.push(p); }); return lo.slice(0, -1).concat(up.slice(0, -1)); };
    const SH = [-LIGHT[0] / LIGHT[1] * .6, -LIGHT[2] / LIGHT[1] * .6];
    const shadow = (x, z, w, d, h, ry, al) => { const cs = Math.cos(ry || 0), sn = Math.sin(ry || 0), c = [[-w / 2, -d / 2], [w / 2, -d / 2], [w / 2, d / 2], [-w / 2, d / 2]].map(([lx, lz]) => [x + lx * cs + lz * sn, z - lx * sn + lz * cs]), P = hull(c.concat(c.map(q => [q[0] + SH[0] * h, q[1] + SH[1] * h])));
      items.push({ dep: 1e9, draw() { const q = poly(P.map(v => [v[0], .03, v[1]])); if (!q) return; g.save(); g.globalAlpha = al == null ? .16 : al; trace(q); g.fillStyle = '#1B2A44'; g.fill(); g.restore(); } }); };
    const box = (x, y, z, w, h, d, col, ry, dec) => { const cs = Math.cos(ry || 0), sn = Math.sin(ry || 0), cc = typeof col === 'string' ? hex(col) : col;
      const V = (lx, ly, lz) => [x + lx * cs + lz * sn, y + ly, z - lx * sn + lz * cs], N = (nx, nz) => [nx * cs + nz * sn, 0, -nx * sn + nz * cs];
      const w2 = w / 2, d2 = d / 2;
      const F = [['pz', [V(-w2, 0, d2), V(w2, 0, d2), V(w2, h, d2), V(-w2, h, d2)], N(0, 1)], ['nz', [V(w2, 0, -d2), V(-w2, 0, -d2), V(-w2, h, -d2), V(w2, h, -d2)], N(0, -1)], ['px', [V(w2, 0, d2), V(w2, 0, -d2), V(w2, h, -d2), V(w2, h, d2)], N(1, 0)], ['nx', [V(-w2, 0, -d2), V(-w2, 0, d2), V(-w2, h, d2), V(-w2, h, -d2)], N(-1, 0)], ['py', [V(-w2, h, d2), V(w2, h, d2), V(w2, h, -d2), V(-w2, h, -d2)], [0, 1, 0]]];
      F.forEach(([id, pts, n]) => { const cx = (pts[0][0] + pts[2][0]) / 2, cy = (pts[0][1] + pts[2][1]) / 2, cz = (pts[0][2] + pts[2][2]) / 2; if (n[0] * (CP[0] - cx) + n[1] * (CP[1] - cy) + n[2] * (CP[2] - cz) <= 0) return;
        const dep = toCam([cx, cy, cz])[2], k = .66 + .36 * Math.max(0, n[0] * LIGHT[0] + n[1] * LIGHT[1] + n[2] * LIGHT[2]);
        const it = { dep, draw() { const s = poly(pts); if (!s) return; trace(s); let y0 = 1e9, y1 = -1e9; for (const q0 of s) { if (q0[1] < y0) y0 = q0[1]; if (q0[1] > y1) y1 = q0[1]; } if (id !== 'py' && dep < 58 && y1 - y0 > 90) { const gr = g.createLinearGradient(0, y0, 0, y1); gr.addColorStop(0, rgb(cc, k * 1.05, dep)); gr.addColorStop(1, rgb(cc, k * .87, dep)); g.fillStyle = gr; } else g.fillStyle = rgb(cc, k, dep); g.fill(); g.strokeStyle = rgb(cc, k * .9, dep); g.lineWidth = 1; g.lineJoin = 'round'; g.stroke();
          const fn = dec && (dec[id] || (id !== 'py' && dec.side)); if (!fn || s.length !== 4) return; const q = pts.map(pr); if (q.some(v => !v)) return;
          const UV = (u, v) => { const bx = lerp(pts[0][0], pts[1][0], u), bz = lerp(pts[0][2], pts[1][2], u), by = lerp(pts[0][1], pts[3][1], v), ex = id === 'py' ? lerp(bx, lerp(pts[3][0], pts[2][0], u), v) : bx, ez2 = id === 'py' ? lerp(bz, lerp(pts[3][2], pts[2][2], u), v) : bz; return pr([ex, id === 'py' ? pts[0][1] : by, ez2]); };
          const quad = (u0, v0, u1, v1, fc, al) => { const qs = [UV(u0, v0), UV(u1, v0), UV(u1, v1), UV(u0, v1)]; if (qs.some(v => !v)) return; g.globalAlpha = al == null ? 1 : al; trace(qs); g.fillStyle = typeof fc === 'string' ? fc : rgb(fc, k, dep); g.fill(); g.globalAlpha = 1; };
          const txt = (s2, u, v, hgt, fc) => { const o = UV(u, v), ax = UV(u + .1, v), ay = UV(u, v + .1); if (!o || !ax || !ay) return; const wm = Math.hypot(pts[1][0] - pts[0][0], pts[1][2] - pts[0][2]) || 1, hm = (pts[3][1] - pts[0][1]) || 1; g.save(); g.transform((ax[0] - o[0]) * 10 / wm, (ax[1] - o[1]) * 10 / wm, -(ay[0] - o[0]) * 10 / hm, -(ay[1] - o[1]) * 10 / hm, o[0], o[1]); if ((ax[0] - o[0]) * -(ay[1] - o[1]) - (ax[1] - o[1]) * -(ay[0] - o[0]) < 0) g.scale(-1, 1); g.scale(.01, .01); g.font = `800 ${hgt * 100}px Pretendard, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = fc; g.fillText(s2, 0, 0); g.restore(); };
          fn({ quad, txt, id, k, dep }); } };
        (grp || items).push(it); }); };
    const group = (x, y, z, fn) => { const sub = []; grp = sub; fn(); grp = null; if (!sub.length) return; sub.sort((p, q) => q.dep - p.dep); items.push({ dep: toCam([x, y, z])[2], draw() { sub.forEach(s => s.draw()); } }); };
    const sprite = (p, fn) => { const q = pr(p); if (q) (grp || items).push({ dep: q[2], draw() { fn(q, cam.f / q[2]); } }); };
    const fmix = (cc, k, dep) => { const fo = cl((dep - 70) / 190) * .72; return `rgb(${cc.map((v, i) => Math.round(lerp(Math.min(255, v * k), FOG[i], fo))).join(',')})`; };
    /* 둥근 것: 공(나무 · 머리) · 다각형 면 · 바퀴(12각 원통) */
    const ball = (x, y, z, r, cc) => sprite([x, y, z], (q, s) => { const R = r * s; if (R < 7) g.fillStyle = fmix(cc, 1, q[2]); else { const gr = g.createRadialGradient(q[0] - R * .35, q[1] - R * .45, R * .1, q[0], q[1], R); gr.addColorStop(0, fmix(cc, 1.3, q[2])); gr.addColorStop(.7, fmix(cc, 1, q[2])); gr.addColorStop(1, fmix(cc, .8, q[2])); g.fillStyle = gr; } g.beginPath(); g.arc(q[0], q[1], R, 0, 7); g.fill(); });
    const face = (pts, n, cc, extra) => { let cx = 0, cy = 0, cz = 0; pts.forEach(q => { cx += q[0]; cy += q[1]; cz += q[2]; }); cx /= pts.length; cy /= pts.length; cz /= pts.length; if (n[0] * (CP[0] - cx) + n[1] * (CP[1] - cy) + n[2] * (CP[2] - cz) <= 0) return; const dep = toCam([cx, cy, cz])[2], k = .66 + .36 * Math.max(0, n[0] * LIGHT[0] + n[1] * LIGHT[1] + n[2] * LIGHT[2]);
      (grp || items).push({ dep, draw() { const s = poly(pts); if (!s) return; trace(s); g.fillStyle = rgb(cc, k, dep); g.fill(); if (extra) extra((P2, c2) => { const s2 = poly(P2); if (!s2) return; trace(s2); g.fillStyle = rgb(c2, k, dep); g.fill(); }); } }); };
    const wheel = (x, y, z, r, wd, ry) => { const cs = Math.cos(ry), sn = Math.sin(ry), V = (lx, ly, lz) => [x + lx * cs + lz * sn, y + ly, z - lx * sn + lz * cs], N = (nx, ny, nz) => [nx * cs + nz * sn, ny, -nx * sn + nz * cs], n = 12, rg = (lz, rr) => { const o = []; for (let i = 0; i < n; i++) { const an = i / n * 6.2832; o.push(V(Math.cos(an) * rr, r + Math.sin(an) * rr, lz)); } return o; };
      [1, -1].forEach(sg => face(rg(sg * wd / 2, r), N(0, 0, sg), [30, 32, 36], f => { f(rg(sg * wd / 2, r * .6), [190, 194, 202]); f(rg(sg * wd / 2, r * .24), [92, 96, 104]); }));
      const A = rg(wd / 2, r), B2 = rg(-wd / 2, r); for (let i = 0; i < n; i++) { const j = (i + 1) % n, am = (i + .5) / n * 6.2832; face([A[i], B2[i], B2[j], A[j]], N(Math.cos(am), Math.sin(am), 0), [44, 46, 52]); } };
    /* ---------- 건물 ---------- */
    const fireLv = idx < 0 ? .9 : idx <= 3 ? .75 + .08 * idx : idx < 7 ? 1 : idx < 10 ? .7 : idx < 12 ? .42 : .2;
    const WIN = [.1, .29, .62, .81]; /* 정면 창 4칸의 왼쪽 끝(u) — 폭 .13 */
    const villa = () => { shadow(0, 0, 14.4, 10.4, 12.7); group(0, 6, 0, () => {
      for (let f = 0; f < 4; f++) box(0, f * 3, 0, 14, 3, 10, f === 2 ? [206, 196, 186] : [222, 216, 206], 0, { side(d) { d.quad(0, .93, 1, 1, [168, 160, 150]);
        if (d.id === 'pz') { if (f === 0) { d.quad(.43, 0, .57, .8, [70, 78, 92]); d.quad(.445, 0, .555, .74, '#2B3442'); d.quad(.06, .18, .34, .78, [96, 104, 116]); d.quad(.66, .18, .94, .78, [96, 104, 116]); } else WIN.forEach((u, i) => { const burn = f === 2 && i < 2, sm = f === 3 && i < 2; d.quad(u - .012, .2, u + .142, .76, [246, 246, 244]); d.quad(u, .23, u + .13, .73, burn ? '#3A1A0E' : sm ? '#5B5550' : '#7E93A8'); if (burn) { d.quad(u, .23, u + .13, .73, '#FF7A1A', .55 + .3 * Math.sin(t * 9 + i * 2)); d.quad(u - .02, .76, u + .15, .93, '#2A2420', .5); } else if (sm) d.quad(u - .025, 0, u + .155, .2, '#2A2420', .34); else { d.quad(u, .23, u + .062, .73, '#93A8BC'); d.quad(u + .008, .52, u + .05, .7, '#C9D8E6', .55); } }); if (f === 0) d.quad(0, 0, 1, .05, '#1B2A44', .08); }
        else if (d.id === 'px' || d.id === 'nx') { if (f > 0) [.2, .62].forEach((u, i) => { d.quad(u - .014, .2, u + .194, .76, [246, 246, 244]); const burn = f === 2 && d.id === 'nx' && i === 1; d.quad(u, .23, u + .18, .73, burn ? '#3A1A0E' : '#7E93A8'); if (burn) d.quad(u, .23, u + .18, .73, '#FF7A1A', .5 + .3 * Math.sin(t * 8)); }); else d.quad(.3, 0, .46, .7, [96, 104, 116]); }
        else if (f > 0) [.14, .44, .74].forEach(u => { d.quad(u, .26, u + .12, .7, '#7E93A8'); }); } });
      box(0, 2.55, 5.7, 3.4, .2, 1.4, [148, 152, 160]); box(-7.14, 0, 2.6, .14, 9.4, .14, [232, 190, 40]); [[-5.2, 3.3], [4.1, 3.3], [4.1, 9.3], [6.7, 6.3]].forEach(q => box(q[0], q[1], 5.28, .95, .62, .5, [232, 234, 238], 0, { side(d) { if (d.id === 'pz') d.quad(.14, .16, .86, .84, [176, 182, 190]); } }));
      box(0, 12, 0, 14.4, .7, 10.4, [190, 184, 176]); box(3.6, 12.7, -2, 4, 2.2, 3.4, [200, 194, 186]); box(-4.2, 12.7, 1.6, 1.6, 1.3, 1.6, [120, 150, 190]); }); };
    const blocks = () => { const B = [[-23, -1, 14, 6, 12, [214, 220, 228]], [21.5, -2, 9, 6, 11, [226, 220, 210]], [-2, -19, 20, 12, 10, [214, 214, 208]], [22, -20, 12, 9, 12, [222, 226, 232]], [-24, -20, 14, 15, 10, [228, 222, 214]], [-44, -3, 16, 9, 12, [226, 222, 214]], [-46, -20, 14, 12, 10, [216, 220, 226]]];
      if (idx <= 1) for (let i = 0; i < 16; i++) B.push([44 + i * 11.5, -1 - rnd(i) * 2, 9.4, 6 + Math.floor(rnd(i + 9) * 4) * 3, 10, [214 + rnd(i + 3) * 14, 216 + rnd(i + 5) * 10, 214 + rnd(i + 7) * 16]]);
      else { B.push([44, -1, 12, 9, 10, [220, 222, 226]]); B.push([62, -2, 14, 12, 11, [226, 220, 212]]); B.push([80, -1, 12, 6, 10, [214, 220, 228]]); B.push([44, -20, 14, 9, 10, [226, 222, 214]]); }
      for (let x = -62; x < (idx <= 1 ? 230 : 112); x += 13) { if (x > 40 && x < 76) continue; shadow(x, 21.5, 2.6, 2.6, 4.4, 0, .13); group(x, 2, 21.5, () => { box(x, 0, 21.5, .4, 1.6, .4, [120, 96, 70]); [[0, 2.9, 0, 1.6], [-.85, 2.45, .4, 1.1], [.9, 2.6, -.3, 1.15], [.15, 3.95, .1, 1.05]].forEach(b => ball(x + b[0], b[1], 21.5 + b[2], b[3], [104, 158, 98])); }); }
      B.forEach(b => { shadow(b[0], b[1], b[2], b[4], b[3], 0, .13); group(b[0], b[3] / 2, b[1], () => { const nf = Math.round(b[3] / 3); box(b[0], 0, b[1], b[2], b[3], b[4], b[5], 0, { side(d) { for (let f = 0; f < nf; f++) for (let i = 0; i < 3; i++) { d.quad(.11 + i * .3, (f + .27) / nf, .31 + i * .3, (f + .75) / nf, [240, 240, 238], .9); d.quad(.12 + i * .3, (f + .3) / nf, .3 + i * .3, (f + .72) / nf, [150, 166, 184], .9); } d.quad(0, 0, 1, .04, '#1B2A44', .06); } }); box(b[0], b[3], b[1], b[2] + .3, .35, b[4] + .3, [b[5][0] - 22, b[5][1] - 22, b[5][2] - 20]); }); }); };
    /* ---------- 차량 · 사람 ---------- */
    const ORG = [234, 84, 20], YEL = [250, 214, 40], DRK = [38, 42, 50];
    const chev = d => { d.quad(0, .3, 1, .5, YEL); for (let i = 0; i < 6; i++) d.quad(i / 6, .3, i / 6 + .085, .5, [205, 34, 30]); };
    const truck = (v, kind, lit) => { const cs = Math.cos(v.h), sn = Math.sin(v.h), L = (lx, lz) => [v.x + lx * cs + lz * sn, v.z - lx * sn + lz * cs], bob = Math.sin(t * 22 + v.x) * .015;
      shadow(v.x, v.z, (kind === 'cmd' ? 5.2 : kind === 'tank' ? 9.4 : 7.6) + .3, 2.6, kind === 'cmd' ? 1.9 : 2.8, v.h, .24);
      group(v.x, 1.5, v.z, () => { const HUB = { side(d) { if (d.id === 'pz' || d.id === 'nz') { d.quad(.26, .26, .74, .74, [176, 180, 188]); d.quad(.4, .4, .6, .6, [90, 94, 102]); } } }; const B = (lx, y, lz, w, h, d, col, dec) => { const p = L(lx, lz); box(p[0], y + bob, p[1], w, h, d, col, v.h, dec); }; const W2 = (lx, lz, r, wd) => { const p = L(lx, lz); wheel(p[0], bob, p[1], r, wd, v.h); };
        if (kind === 'cmd') { B(0, .35, 0, 5.2, .5, 2.0, DRK); [[1.6, .95], [1.6, -.95], [-1.6, .95], [-1.6, -.95]].forEach(q => W2(q[0], q[1], .42, .3)); B(0, .7, 0, 5.2, .75, 2.0, [196, 30, 34], { side(d) { d.quad(0, .62, 1, .86, [245, 245, 245]); if (d.id === 'pz' || d.id === 'nz') d.txt('119', .5, .36, .42, '#fff'); } }); B(-.3, 1.45, 0, 4.2, .75, 1.9, [226, 228, 232], { side(d) { d.quad(.06, .12, .94, .82, '#25303E'); } }); B(-.2, 2.2, 0, 1.5, .16, 1.3, [220, 40, 40]); B(-1.2, 2.2, 0, .9, .4, 1.1, [40, 44, 52]); return; }
        const len = kind === 'tank' ? 9.4 : 7.6, bl = len - 2.5, bx = -len / 2 + bl / 2, cx2 = len / 2 - 1.15;
        B(0, .45, 0, len, .5, 2.3, DRK); [[cx2 - .2, 1.1], [cx2 - .2, -1.1], [-len / 2 + 1.5, 1.1], [-len / 2 + 1.5, -1.1], ...(kind === 'tank' ? [[-len / 2 + 2.7, 1.1], [-len / 2 + 2.7, -1.1]] : [])].forEach(q => W2(q[0], q[1], .54, .38));
        B(cx2, .95, 0, 2.3, 1.2, 2.4, ORG, { side(d) { d.quad(0, .48, 1, .8, YEL); for (let i = 0; i < 6; i++) d.quad(i / 6, .48, i / 6 + .085, .8, [205, 34, 30]); d.quad(0, 0, 1, .1, [60, 64, 72]); if (d.id === 'px') { d.quad(.06, .14, .24, .36, '#FFF4C2'); d.quad(.76, .14, .94, .36, '#FFF4C2'); d.quad(.3, .12, .7, .4, [44, 48, 56]); d.quad(.43, .55, .57, .73, [246, 246, 246]); } else if (d.id !== 'nx') d.txt('119', .5, .26, .5, '#fff'); } });
        B(cx2 - .1, 2.15, 0, 2.1, .72, 2.32, ORG, { side(d) { if (d.id === 'px') { d.quad(.05, .06, .95, .9, '#1E2A38'); d.quad(.1, .14, .36, .84, '#5A7590', .5); } else if (d.id !== 'nx') { d.quad(.5, .08, .93, .9, '#1E2A38'); d.quad(.07, .08, .44, .9, '#1E2A38'); d.quad(.54, .16, .68, .84, '#5A7590', .5); } } });
        B(cx2 + 1.2, .55, 0, .16, .42, 2.44, [52, 56, 64]); [1.3, -1.3].forEach(z2 => B(cx2 + .95, 2.0, z2, .12, .46, .16, [40, 44, 52]));
        B(cx2 - .1, 2.85, 0, .7, .1, 2.0, [60, 64, 72]);
        B(cx2 - .1, 2.85, 0, .5, .2, 1.7, [224, 36, 36]);
        if (kind === 'tank') { B(bx, .95, 0, bl, 2.1, 2.4, ORG, { side(d) { chev(d); d.quad(0, 0, 1, .07, YEL); if (d.id === 'pz' || d.id === 'nz') { d.quad(.08, .58, .92, .9, [244, 244, 244], .95); d.txt('119', .5, .74, .5, '#D0241E'); } } }); B(bx, 3.05, 0, bl - .6, .12, 1.2, [176, 182, 190]); }
        else { B(bx, .95, 0, bl, 2.0, 2.4, ORG, { side(d) { chev(d); d.quad(0, 0, 1, .07, YEL); if (d.id === 'pz' || d.id === 'nz') { [[.06, .44], [.5, .94]].forEach(([u0, u1]) => { d.quad(u0, .56, u1, .94, [200, 206, 214]); for (let r = 1; r < 5; r++) d.quad(u0, .56 + r * .076, u1, .568 + r * .076, [150, 156, 166]); }); d.quad(.5, .06, .94, .26, [120, 126, 136]); d.quad(.56, .1, .66, .22, [214, 60, 50]); d.quad(.72, .1, .82, .22, [220, 224, 230]); } else if (d.id === 'nx') d.quad(.15, .2, .85, .9, [150, 156, 166]); } }); B(bx, 2.95, .5, bl - .4, .16, .5, [190, 194, 200], { py(d) { for (let r = 0; r < 9; r++) d.quad(.04 + r * .11, .12, .07 + r * .11, .88, [110, 116, 126]); } }); B(bx, 2.95, -.6, bl - .6, .22, .4, [70, 74, 82]); } });
      if (lit !== false) sprite([...L(len2(kind), 0).slice(0, 1), 3.2, L(len2(kind), 0)[1]], (q, s) => { const bl2 = Math.sin(t * 13 + v.x) > 0; K.lit(() => { K.glow(q[0], q[1], 2.6 * s, bl2 ? 'rgba(255,50,40,.95)' : 'rgba(255,120,60,.7)', .8); }); }); };
    const len2 = kind => kind === 'cmd' ? -.2 : (kind === 'tank' ? 9.4 : 7.6) / 2 - 1.25;
    const TAN = [196, 160, 100], HEL = { c: [18, 154, 168], f: [24, 26, 30], r: [214, 40, 36], d: [240, 120, 30], w: [245, 245, 245] }, BAND = { c: [255, 122, 30], f: [190, 240, 60] };
    const man = (x, z, role, o) => { o = o || {}; const sc = 1.3, hd = o.h || 0, walk = o.walk ? Math.sin(t * 9 + x * 3) * .05 : 0, y = (o.y || 0) + Math.abs(walk), al = o.a == null ? 1 : o.a; if (al <= .02) return;
      shadow(x, z, 1.0, .7, 1.2, hd, .2 * al);
      group(x, y + 1, z, () => { const b = (ly, w, h, d, col, dec) => box(x, y + ly * sc, z, w * sc, h * sc, d * sc, col, hd, dec); const hc = Math.cos(hd), hs = Math.sin(hd), bo = (lx, lz, ly, w, h, d, col, dec) => box(x + (lx * hc + lz * hs) * sc, y + ly * sc, z + (-lx * hs + lz * hc) * sc, w * sc, h * sc, d * sc, col, hd, dec); const bd = BAND[role === 'c' ? 'c' : 'f'];
        if (role === 'v') { b(0, .4, .78, .26, [70, 96, 150]); b(.78, .46, .6, .3, [226, 226, 230]); b(1.38, .24, .26, .24, [236, 200, 170]); return; }
        const sw = walk * 3; [-.12, .12].forEach((lx, i) => { bo(lx, i ? sw : -sw, 0, .19, .82, .28, [150, 122, 76], { side(d) { d.quad(0, .12, 1, .24, bd); d.quad(0, 0, 1, .1, [34, 36, 40]); } }); });
        b(.82, .5, .62, .34, TAN, { side(d) { d.quad(0, .1, 1, .24, bd); d.quad(0, .56, 1, .7, bd); } });
        [-.39, .39].forEach((lx, i) => bo(lx, i ? -sw : sw, .84, .15, .5, .2, TAN, { side(d) { d.quad(0, .1, 1, .26, bd); d.quad(0, 0, 1, .08, [40, 42, 46]); } }));
        if (role !== 'c') { bo(0, -.25, .92, .22, .46, .18, [226, 206, 60]); bo(0, -.2, .86, .4, .1, .12, [30, 32, 36]); }
        sprite([x, y + 1.6 * sc, z], (q, s) => { const r = s * sc * .17, hc2 = HEL[role] || HEL.f; g.fillStyle = fmix([236, 200, 170], 1, q[2]); g.beginPath(); g.arc(q[0], q[1] + r * .3, r * .82, 0, 7); g.fill(); const gr = g.createRadialGradient(q[0] - r * .35, q[1] - r * .6, r * .1, q[0], q[1] - r * .1, r * 1.3); gr.addColorStop(0, fmix(hc2.map(v => v + 80), 1, q[2])); gr.addColorStop(1, fmix(hc2, 1, q[2])); g.fillStyle = gr; g.beginPath(); g.arc(q[0], q[1] - r * .1, r * 1.12, Math.PI, 0); g.lineTo(q[0] + r * 1.3, q[1] + r * .08); g.lineTo(q[0] - r * 1.3, q[1] + r * .08); g.closePath(); g.fill(); g.fillStyle = fmix(role === 'c' ? [255, 255, 255] : [230, 230, 60], 1, q[2]); g.fillRect(q[0] - r * 1.08, q[1] - r * .28, r * 2.16, r * .2); }); });
      if (al < 1) items[items.length - 1].al = al; };
    /* ---------- 표시 ---------- */
    const over = [];
    const tag = (p, s, col, al, o) => { if (al <= 0 || talk) return; o = o || {}; over.push(() => { const q = pr(p); if (!q) return; g.save(); g.globalAlpha = al; g.font = `800 ${o.fs || 26}px Pretendard, sans-serif`; const w = g.measureText(s).width + 36, h = (o.fs || 26) + 22, lift = (o.lift == null ? 78 : o.lift) + (1 - al) * 14, x = Math.max(16, Math.min((o.maxX || 1300) - w, q[0] - w / 2 + (o.dx || 0))), y = Math.max(150, Math.min(852 - h, q[1] - lift - h));
      g.strokeStyle = col; g.lineWidth = 3; g.beginPath(); g.moveTo(q[0], q[1]); g.lineTo(x + w / 2, y + h); g.stroke(); g.fillStyle = col; g.beginPath(); g.arc(q[0], q[1], 6, 0, 7); g.fill();
      g.fillStyle = o.fill || col; g.beginPath(); g.roundRect(x, y, w, h, 8); g.fill(); g.fillStyle = o.ink || '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(s, x + w / 2, y + h / 2 + 1); g.restore(); }); };
    const letter = (x, z, s, al) => { if (al <= 0) return; over.push(() => { const q = pr([x, .1, z]); if (!q) return; g.save(); g.globalAlpha = al; const r = 34; g.fillStyle = INK; g.beginPath(); g.arc(q[0], q[1], r, 0, 7); g.fill(); g.strokeStyle = '#fff'; g.lineWidth = 4; g.stroke(); g.font = '800 40px Pretendard, sans-serif'; g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(s, q[0], q[1] + 2); g.restore(); }); };
    const waves = (p, col, al) => { if (al <= 0 || talk) return; over.push(() => { const q = pr(p); if (!q) return; g.save(); g.strokeStyle = col; g.lineWidth = 4; for (let i = 0; i < 3; i++) { const u = (t * .8 + i / 3) % 1; g.globalAlpha = al * (1 - u); g.beginPath(); g.arc(q[0], q[1], 14 + u * 60, 0, 7); g.stroke(); } g.restore(); }); };
    const link = (p0, p1, col, al) => { if (al <= 0 || talk) return; over.push(() => { const A = pr(p0), B = pr(p1); if (!A || !B) return; const mx = (A[0] + B[0]) / 2, my = Math.min(A[1], B[1]) - 90; g.save(); g.globalAlpha = al; g.strokeStyle = col; g.lineWidth = 4; g.setLineDash([4, 12]); g.lineCap = 'round'; g.lineDashOffset = -t * 40; g.beginPath(); g.moveTo(A[0], A[1]); g.quadraticCurveTo(mx, my, B[0], B[1]); g.stroke(); g.restore(); }); };
    const mark = (p, al) => { if (al <= 0) return; over.push(() => { const q = pr(p); if (!q) return; const y = q[1] - 26 + Math.sin(t * 3) * 4; g.save(); g.globalAlpha = al; g.fillStyle = TEAL; g.beginPath(); g.moveTo(q[0], y + 22); g.lineTo(q[0] - 15, y); g.lineTo(q[0] + 15, y); g.closePath(); g.fill(); g.font = '800 26px Pretendard, sans-serif'; const s = '현장지휘관', w = g.measureText(s).width + 30; g.beginPath(); g.roundRect(q[0] - w / 2, y - 46, w, 46, 8); g.fill(); g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(s, q[0], y - 22); g.restore(); }); };
    /* ---------- 이론 장의 입체 도식(steps3 · time30 · bar100) — 바탕을 칠하지 않아 장 배경이 그대로 보인다 ---------- */
    if (INFO) { const up = (k, sec) => ez(cl(since(k) / (sec || .9))), dash = (x0, z0, x1, z1) => gp(rect(x0, z0, x1, z1), null, 'rgba(15,37,64,.22)', 2, [8, 8]);
      const hop = (P, role) => { const k = Math.min(P.length - 1, step), u = k > 0 ? ez(cl((since(k) - .55) / .9)) : 1, A = P[Math.max(0, k - 1)], B = P[k], px = lerp(A[0], B[0], u), py = lerp(A[1], B[1], u) + (k > 0 ? Math.sin(u * Math.PI) * 1.5 : 0), done = k === P.length - 1 && u >= 1; man(px, 0, role || (done ? 'c' : 'f'), { y: py, h: 0, walk: u > 0 && u < 1 }); if (done) mark([px, py + 3.0, 0], cl(since(k) - 1.5)); };
      if (shot === 'steps3') { const ST = [[-9, 1.3, [92, 124, 168], '60점 이상'], [0, 2.7, [11, 155, 170], '60점 이상'], [9, 4.2, [232, 89, 12], '70점 이상']];
        ST.forEach((s, i) => { dash(s[0] - 3.6, -3, s[0] + 3.6, 3); const u = on(i + 1) ? up(i + 1) : 0; if (u <= 0) return; const h = s[1] * u; shadow(s[0], 0, 7.2, 6, h); group(s[0], h / 2, 0, () => box(s[0], 0, 0, 7.2, h, 6, s[2], 0, { pz(d) { d.txt(String(i + 1), .5, .5, Math.min(.78, 1.5 / s[1]), '#fff'); } })); tag([s[0] - 3.2, h, 2.9], s[3], i === 2 ? AMB : INK, cl(since(i + 1) * 1.6 - .9), { lift: 150 }); });
        hop([[-15, 0], [-9, 1.3], [0, 2.7], [9, 4.2]]); }
      if (shot === 'time30') { const TL = [[5, [92, 124, 168], '평가 안내 5분', 1.0], [20, [232, 89, 12], '가상(VR) 현장지휘 20분', 1.8], [5, [85, 98, 122], '질의응답 5분', 1.0]]; let x0 = -13.6;
        TL.forEach((s, i) => { const w = s[0] * .9, xa = x0; x0 += w + .2; dash(xa, -2.2, xa + w, 2.2); const u = on(i + 1) ? up(i + 1, 1.1) : 0; if (u <= 0) return; const ww = Math.max(.05, w * u); shadow(xa + ww / 2, 0, ww, 4.4, s[3]); group(xa + ww / 2, s[3] / 2, 0, () => box(xa + ww / 2, 0, 0, ww, s[3], 4.4, s[1])); tag([xa + w / 2, s[3], -2.2], s[2], i === 1 ? AMB : INK, cl(since(i + 1) * 1.6 - 1.2), { lift: i === 1 ? 150 : 100 }); });
        hop([[-16.6, 0], [-11.35, 1.0], [.1, 1.8], [11.55, 1.0]], 'c'); }
      if (shot === 'bar100') { const TW = [[7], [5, -10, 5], [-10, 7, -10, 5, 7, -10], [7, 7], [10]], GC = [[92, 124, 168], [60, 170, 182], [244, 184, 140], [136, 118, 204], [110, 122, 146]], SUM = [7, 20, 49, 14, 10], foc = step === 2 ? [0, 1] : step === 3 ? [2] : step === 4 ? [3, 4] : null;
        TW.forEach((tw, i) => { const x = (i - 2) * 4.6; dash(x - 1.7, -1.7, x + 1.7, 1.7); const u = on(1) ? ez(cl((since(1) - i * .18) / 1.0)) : 0; if (u <= 0) return; const dim = foc && !foc.includes(i), H = SUM[i] * .17 * u; let y = 0; shadow(x, 0, 3.4, 3.4, H);
          group(x, H / 2, 0, () => tw.forEach((p, j) => { const h = Math.abs(p) * .17 * u, star = p < 0; let col = star ? [232, 89, 12] : GC[i].map(v => Math.min(255, v + (j % 2 ? 16 : 0))); if (dim) col = col.map(v => lerp(v, 228, .74)); box(x, y, 0, 3.4, Math.max(.02, h - .07), 3.4, col, 0, star ? { pz(d) { d.txt('★', .5, .5, .66, '#fff'); } } : null); y += h; }));
          tag([x, H, 0], '①②③④⑤'[i] + ' ' + SUM[i] + '점', i === 2 ? AMB : INK, cl(since(1) * 1.6 - 1.8 - i * .3) * (dim ? .3 : 1), { lift: 46 }); }); }
      items.sort((p, q) => q.dep - p.dep); items.forEach(it => { if (it.al != null) { g.save(); g.globalAlpha = it.al; it.draw(); g.restore(); } else it.draw(); }); over.forEach(f => f()); return; }
    /* ---------- 장면 상태 ---------- */
    const arrived = idx >= 1 || (shot === 'cover' && t > 8.4);
    let cmdP = [-1.2, 8.3];
    if (shot === 'sizeup') cmdP = at([[-1.2, 8.3], [5, 8], FIX], mv(3, 3.5)); else if (idx > 2) cmdP = FIX;
    const HOSE = [[-.6, 9.3], [-.9, 7.6], [-.2, 6.2], DOOR];
    const hoseU = shot === 'strategy' ? mv(1, 4) : idx > 3 ? 1 : 0;
    const supU = shot === 'deploy' ? mv(5, 3) : idx > 5 ? 1 : 0;
    const HYD = [-15.5, 7.2], P2_WAIT = [44, 10.6], P2_SET = [12.6, 1.2];
    const p2In = shot === 'deploy' ? mv(3, 4) : idx > 5 ? 1 : 0, p2Go = shot === 'assign' ? mv(1, 5) : idx > 6 ? 1 : 0;
    let p2 = null; if (p2In > 0) { if (p2Go > 0) { const q = at([P2_WAIT, [17, 10.6], [14.4, 9], [13.2, 4], P2_SET], p2Go), q2 = at([P2_WAIT, [17, 10.6], [14.4, 9], [13.2, 4], P2_SET], Math.min(1, p2Go + .02)); p2 = { x: q[0], z: q[1], h: p2Go >= 1 ? Math.PI / 2 : Math.atan2(-(q2[1] - q[1]), q2[0] - q[0]) }; } else p2 = { x: lerp(110, P2_WAIT[0], p2In), z: P2_WAIT[1], h: Math.PI }; }
    const ambIn = shot === 'request' ? mv(1, 4) : idx > 7 ? 1 : 0, carIn = shot === 'handover' ? mv(1, 4) : idx > 11 ? 1 : 0;
    const evac = shot === 'safety' ? mv(3, 4) : 0;
    /* ---------- 그리기: 바닥 ---------- */
    { const sky = g.createLinearGradient(0, 0, 0, 520); sky.addColorStop(0, '#CBDCEE'); sky.addColorStop(1, `rgb(${FOG[0]},${FOG[1]},${FOG[2]})`); g.fillStyle = sky; g.fillRect(0, 0, 1920, 1080); }
    const far = idx <= 1;
    gp(rect(-70, -60, far ? 240 : 120, 70), '#DCE2E8');
    gp(rect(-70, 7.6, far ? 240 : 120, 17.6), '#B4BBC4'); gp(rect(12, -34, 15.4, 7.6), '#BCC2CA');
    gp(rect(-70, 6.2, far ? 240 : 120, 7.6), '#CFD5DB'); gp(rect(-70, 17.6, far ? 240 : 120, 19), '#CFD5DB');
    for (let x = -66; x < (far ? 236 : 116); x += 7) gp(rect(x, 12.5, x + 3.4, 12.72), '#F4F6F8');
    gp(rect(48, 20.5, 70, 33), '#C9D0D8', '#AEB6C0', 2);
    for (let z = 8.2; z < 17.2; z += 1.3) gp(rect(18, z, 21, z + .65), '#F4F6F8');
    /* 구역 */
    if (shot === 'deploy' && on(2)) { const al = a(2); gp(ring(0, 0, 13.5, 40), 'rgba(217,52,43,.13)', RED, 4, [14, 10], al); gp(rect(-3.4, 5.6, 3.4, 7.4), 'rgba(232,89,12,.3)', AMB, 4, null, al); gp(rect(48, 20.5, 70, 33), 'rgba(28,111,208,.22)', BLU, 4, [14, 10], al); }
    if (shot === 'risk' && on(2)) { const al = a(2); gp(rect(-10.5, -5.5, -7.2, 6), 'rgba(217,52,43,.28)', RED, 4, [10, 8], al); gp(rect(-7, 5.2, -1.2, 7), 'rgba(217,52,43,.28)', RED, 4, [10, 8], al); }
    if (shot === 'sizeup' && on(3)) gp(ring(FIX[0], FIX[1], 1.7, 24), 'rgba(11,155,170,.2)', TEAL, 4, null, a(3));
    if (shot === 'safety' && on(2)) gp(rect(-1.6, 5.3, 1.6, 7.6), 'rgba(43,138,62,.25)', GRN, 4, null, a(2));
    if (evac > 0) gp(ring(5.5, 8.4, 2.6, 24), 'rgba(28,111,208,.2)', BLU, 4, null, evac);
    /* 호스 */
    if (hoseU > 0) { gline(part(HOSE, hoseU), '#F3F0E6', 5.5); gline(part(HOSE, hoseU), '#C9C2AE', 2, .7, [3, 9]); }
    if (supU > 0) { const S1 = [[T_STOP[0] - 4.9, 10.6], [3.6, 9.5], [1.4, 9.6]], S2 = [HYD, [-12, 8.3], [-7.2, 9.4]]; gline(part(S1, supU), '#F3F0E6', 6); gline(part(S1, supU), BLU, 2.4, .9, [6, 10]); gline(part(S2, supU), '#F3F0E6', 6); gline(part(S2, supU), BLU, 2.4, .9, [6, 10]); }
    const H2 = [[12.6, 3.4], [10.6, 3.2], [9.2, 1.4]]; const h2U = shot === 'assign' ? ez(cl((since(1) - 5) / 3)) : idx > 6 ? 1 : 0; if (h2U > 0) { gline(part(H2, h2U), '#F3F0E6', 5.5); }
    /* ---------- 그리기: 입체 ---------- */
    blocks(); villa();
    group(HYD[0], .5, HYD[1], () => { box(HYD[0], 0, HYD[1], .5, 1.0, .5, [214, 40, 36]); box(HYD[0], 1.0, HYD[1], .62, .2, .62, [236, 196, 40]); });
    truck(pump, 'pump'); truck(tank, 'tank');
    if (p2) truck(p2, 'pump');
    if (ambIn > 0) { const v = { x: lerp(120, 54, ambIn), z: 24, h: Math.PI }; group(v.x, 1.2, v.z, () => { box(v.x, .4, v.z, 5.6, 2.2, 2.1, [244, 244, 244], v.h, { side(d) { d.quad(0, .3, 1, .42, [36, 150, 80]); if (d.id === 'pz' || d.id === 'nz') d.txt('119', .5, .68, .5, '#D0241E'); } }); box(v.x - .4, 2.6, v.z, 1.2, .18, 1.4, [220, 40, 40], v.h); }); const w = { x: lerp(128, 62, ambIn), z: 28.5, h: Math.PI }; group(w.x, 1.4, w.z, () => { box(w.x, .5, w.z, 8.6, 2.2, 2.4, [214, 40, 36], w.h, { side(d) { chev(d); } }); box(w.x + .6, 2.8, w.z, 7.4, .4, 1.0, [200, 204, 210], w.h); }); }
    if (carIn > 0) truck({ x: lerp(90, 21.5, carIn), z: 10.6, h: Math.PI }, 'cmd');
    /* 사람 */
    if (arrived || (shot === 'declare' && t > 3.6)) { const ap = shot === 'declare' ? cl((t - 3.6) * 2) : 1; man(cmdP[0], cmdP[1], 'c', { walk: shot === 'sizeup' && since(3) > 0 && since(3) < 3.5, a: ap, h: .3 });
      man(-6.6, 9.1, 'd', { a: ap });                                         /* 펌프 조작 운전원 */
      const idleA = [[2.2, 8.5], [3.1, 8.7]], idleB = [[4.2, 8.4], [5.2, 8.7]];
      const inA = shot === 'strategy' ? mv(1, 4) : idx > 3 ? 1 : 0, inB = shot === 'priority' ? mv(2, 4) : idx > 4 ? 1 : 0;
      const out = evac;                                                      /* 긴급탈출: 건물 밖 집결 */
      idleA.forEach((p, i) => { let q = at([p, [-.4 + i * .8, 7.4], [-.2 + i * .5, 5.6]], inA), al = inA >= 1 ? 0 : 1; if (out > 0) { q = at([DOOR, [2, 6.8], [4.8 + i * .9, 8.2]], out); al = cl(out * 4); } man(q[0], q[1], 'f', { a: al * ap, walk: (inA > 0 && inA < 1) || (out > 0 && out < 1) }); });
      idleB.forEach((p, i) => { let q = at([p, [.8 + i * .7, 7.2], [.2 + i * .5, 5.6]], inB), al = inB >= 1 ? 0 : 1; if (out > 0) { q = at([DOOR, [2.4, 7.2], [5.2 + i * .9, 9.2]], out); al = cl(out * 4 - .6); } man(q[0], q[1], i ? 'f' : 'r', { a: al * ap, walk: (inB > 0 && inB < 1) || (out > 0 && out < 1) }); });
      if (shot === 'safety' && on(2) || idx > 9) { const al = shot === 'safety' ? a(2) : 1; if (!(evac > 0)) { man(-1, 6.4, 'f', { a: al }); man(.9, 6.5, 'f', { a: al }); } }
      if (p2 && p2Go >= 1) { man(10, 2.6, 'f'); man(9.3, 1.2, 'f'); man(13.6, 4.4, 'd'); }
      if (carIn >= 1) { const u = shot === 'handover' ? ez(cl((since(1) - 4) / 2.5)) : 1; const q = at([[19.4, 8.6], [13.9, 7.8]], u); man(q[0], q[1], 'c', { walk: u > 0 && u < 1, h: -1.2 }); } }
    /* 구조대상자(4층 창) */
    const saved = idx > 9 || (shot === 'safety' && step >= 3);
    if (!saved) sprite([-4.6, 10.4, 5.05], (q, s) => { const w = s * .55, wv = Math.sin(t * 6) * .25; g.fillStyle = '#E9D2B8'; g.beginPath(); g.arc(q[0], q[1] - s * .62, w * .42, 0, 7); g.fill(); g.fillStyle = '#3B6FB8'; g.fillRect(q[0] - w * .5, q[1] - s * .42, w, s * .5); g.strokeStyle = '#3B6FB8'; g.lineWidth = Math.max(2, s * .12); g.lineCap = 'round'; g.beginPath(); g.moveTo(q[0] + w * .4, q[1] - s * .34); g.lineTo(q[0] + w * (1 + wv), q[1] - s * .9); g.stroke(); });
    items.sort((p, q) => q.dep - p.dep); items.forEach(it => { if (it.al != null) { g.save(); g.globalAlpha = it.al; it.draw(); g.restore(); } else it.draw(); });
    /* ---------- 불 · 연기 · 물 ---------- */
    const front = CP[2] > 5, west = CP[0] < -7;
    const flame = (p, wd) => { const q = pr(p); if (!q) return; const s = cam.f / q[2] * wd; K.lit(() => { K.glow(q[0], q[1] - s * .3, s * 2.4, 'rgba(255,120,30,.9)', .34 * fireLv); }); for (let i = 0; i < 4; i++) { const ph = t * (5 + i) + i * 2 + p[0], hh = s * (1 + .35 * Math.sin(ph)) * (.7 + fireLv * .5), xx = q[0] + (i - 1.5) * s * .3; const gr = g.createLinearGradient(0, q[1], 0, q[1] - hh * 1.5); gr.addColorStop(0, 'rgba(255,214,90,.95)'); gr.addColorStop(.5, 'rgba(255,120,20,.85)'); gr.addColorStop(1, 'rgba(220,50,10,0)'); g.fillStyle = gr; g.beginPath(); g.moveTo(xx - s * .22, q[1]); g.quadraticCurveTo(xx - s * .3, q[1] - hh * .7, xx + Math.sin(ph * 1.3) * s * .16, q[1] - hh * 1.5); g.quadraticCurveTo(xx + s * .3, q[1] - hh * .7, xx + s * .22, q[1]); g.fill(); } };
    const smoke = (p, n, sz, dark) => { for (let i = 0; i < n; i++) { const u = (t * .16 + rnd(i * 3.1 + p[0])) % 1, q = pr([p[0] + (rnd(i + 5) - .5) * 1.6 + u * 3.2 + Math.sin(t * .7 + i) * .5, p[1] + u * 13, p[2] + u * 1.2 - .4]); if (!q) continue; const s = cam.f / q[2] * sz * (.6 + u * 2.1), sh = dark ? 52 + u * 60 : 120 + u * 50; g.globalAlpha = (1 - u) * (u < .08 ? u / .08 : 1) * .66 * (.45 + fireLv * .55); const cs2 = `${sh | 0},${sh | 0},${(sh + 6) | 0}`; g.fillStyle = `rgb(${cs2})`; const al0 = g.globalAlpha; g.globalAlpha = al0 * .55; g.beginPath(); g.arc(q[0], q[1], s * 1.15, 0, 7); g.fill(); g.globalAlpha = al0 * .75; g.beginPath(); g.arc(q[0], q[1], s * .78, 0, 7); g.fill(); } g.globalAlpha = 1; };
    if (front) { [WIN[0], WIN[1]].forEach(u => { const x = -7 + (u + .065) * 14; flame([x, 6.9, 5.05], 1.5); smoke([x, 8.4, 5.2], 9, .95, true); }); smoke([-7 + (WIN[0] + .065) * 14, 11.4, 5.2], 5, .8); }
    if (west) { flame([-7.05, 6.9, -2], 1.5); smoke([-7.2, 8.4, -2], 8, .95, true); }
    smoke([-3.5, 12.9, 1], 10, 1.25, false);
    if (h2U >= 1 && shot !== 'cover') { const A = pr([9.2, 1.4, 1.4]), B = pr([7.3, 6.6, .6]); if (A && B) { g.save(); g.strokeStyle = 'rgba(90,170,245,.8)'; g.lineWidth = 6; g.lineCap = 'round'; g.setLineDash([16, 10]); g.lineDashOffset = -t * 70; g.beginPath(); g.moveTo(A[0], A[1]); g.quadraticCurveTo((A[0] + B[0]) / 2, Math.min(A[1], B[1]) - 60, B[0], B[1]); g.stroke(); g.restore(); } }
    /* ---------- 구간별 표시 ---------- */
    const CM = [cmdP[0], 2.9, cmdP[1]];
    const cmdMark = shot === 'orbit' ? 0 : shot === 'declare' ? a(1) : shot === 'handover' ? 1 - a(3) : (idx >= 2 && idx <= 11) ? 1 : 0;
    if (shot !== 'cover') mark(CM, cmdMark);
    if (shot === 'enroute') { const PP = [pump.x, 3.4, pump.z]; if (on(1)) { waves(PP, BLU, a(1) * (on(2) ? .4 : 1)); tag(PP, '① 정보수집 — 상황실 · 지령서', BLU, a(1), { lift: 120, dx: -40 }); } if (on(2)) { link(PP, [tank.x, 3.4, tank.z], AMB, a(2)); tag([tank.x, 3.4, tank.z], '② 중요정보 전파 — 출동대 전체', AMB, a(2), { lift: 60, dx: 60 }); } }
    if (shot === 'declare' && on(1)) { waves(CM, TEAL, a(1)); }
    if (shot === 'sizeup') { if (on(1)) { tag([-4, 7.4, 5], '3층 화염 · 연기 분출', RED, a(1), { lift: 30, dx: -150 }); tag([-4.6, 10.6, 5], '4층 구조대상자', AMB, a(1), { lift: 120, dx: 120 }); tag([15, 9, 4.5], '인접 건물', INK, a(1), { lift: 60 }); }
      if (on(2)) { letter(0, 9, 'A', a(2)); letter(-10.5, 0, 'B', a(2)); letter(0, -8.5, 'C', a(2)); letter(10, 0, 'D', a(2)); }
      if (on(3)) tag([FIX[0], .1, FIX[1]], '고정지휘 위치 — A · D 두 면이 보이는 곳', TEAL, a(3), { lift: 150 }); }
    if (shot === 'strategy') { if (on(1)) tag([0, 2.4, 5.1], '공격전략 — 내부 진입', RED, a(1) * (on(2) ? .45 : 1), { lift: 110, dx: 150 }); if (on(2)) { const al = a(2); over.push(() => { const s = poly([[-7.2, 0, 5.2], [7.2, 0, 5.2], [7.2, 12.4, 5.2], [-7.2, 12.4, 5.2]]); if (!s) return; g.save(); g.globalAlpha = al * (.6 + .4 * Math.sin(t * 4)); trace(s); g.strokeStyle = BLU; g.lineWidth = 6; g.setLineDash([18, 12]); g.stroke(); g.restore(); }); tag([7, 11, 5.1], '상황 변화 → 방어전략으로 전환', BLU, al, { lift: 90, dx: 90 }); } }
    if (shot === 'priority') { if (on(1)) tag([DOOR[0], 2.2, DOOR[1]], '대원안전 — 2인 1조 · 진입 통제', GRN, a(1), { lift: 30, dx: 230 }); if (on(2)) tag([-4.6, 10.6, 5], '인명구조 — 4층 구조대상자', AMB, a(2), { lift: 110, dx: 110 }); if (on(3)) tag([-4, 7.2, 5], '사고안정화 — 3층 화점', RED, a(3), { lift: 20, dx: -170 }); }
    if (shot === 'deploy') { if (on(1)) { const al = a(1); over.push(() => { [[6, 9, RED], [9, 12, AMB]].forEach(([y0, y1, col]) => { const s = poly([[-7.1, y0, 5.12], [7.1, y0, 5.12], [7.1, y1, 5.12], [-7.1, y1, 5.12]]); if (!s) return; g.save(); g.globalAlpha = al; trace(s); g.strokeStyle = col; g.lineWidth = 6; g.stroke(); g.restore(); }); }); const a1 = al * (on(2) ? 0 : 1); tag([7, 7.5, 5.1], '발화층(3층)', RED, a1, { lift: 10, dx: 150 }); tag([7, 10.5, 5.1], '직상층(4층)', AMB, a1, { lift: 60, dx: 150 }); }
      if (on(2)) { const a2 = a(2) * (on(4) ? 0 : 1); tag([-9.5, .1, 9.5], '① 위험구역', RED, a2, { lift: 60, dx: -120 }); tag([2.6, .1, 6.6], '② 직전대기', AMB, a2, { lift: 230, dx: 60 }); tag([59, .1, 27], '③ 자원대기소', BLU, a(2), { lift: 110 }); }
      if (on(3) && p2) tag([p2.x, 3.2, p2.z], '대기 1단계 — 임무대기 보고', INK, a(3) * (on(5) ? 0 : 1), { lift: 70 });
      if (on(4)) { tag([pump.x, 3.2, pump.z], '1선 펌프', RED, a(4), { lift: 150, dx: -40 }); tag([tank.x, 3.3, tank.z], '중요 탱크', BLU, a(4), { lift: 110, dx: 40 }); }
      if (on(5)) tag([HYD[0], 1.2, HYD[1]], '소화전 점령 · 급수', BLU, a(5), { lift: 90, dx: -40 }); }
    if (shot === 'assign') { if (on(1)) { link(CM, [p2.x, 3.2, p2.z], TEAL, a(1) * (p2Go >= 1 ? .3 : 1)); tag([p2.x, 3.2, p2.z], p2Go >= 1 ? 'D방면 — 외부 연소확대 방지' : '임무지시: 목표 · 위치 · 임무', TEAL, a(1), { lift: 80 }); } if (on(2)) { tag([-3.5, 13, 1], '효과 확인 → 임무 조정', INK, a(2), { lift: 130 }); waves(CM, TEAL, a(2) * .7); } }
    if (shot === 'request') { if (on(1)) { waves(CM, AMB, a(1) * .8); tag([56, 2.6, 26], '추가 소방력 · 유관기관 도착', BLU, a(1), { lift: 90 }); } if (on(2)) tag(CM, '필요 시 대응단계 발령 · 통제단 가동 건의', AMB, a(2), { lift: 150, dx: 40 }); }
    if (shot === 'risk') { if (on(1)) { tag([-2, 9.5, 5.1], '외부 — 유리 · 외장재 낙하', AMB, a(1), { lift: 90, dx: 140 }); tag([-7.1, 3, 2], '외부 — 가스 배관 · 전선', AMB, a(1), { lift: 60, dx: -120 }); tag([0, 6.8, 5.1], '내부 — 급격한 연소 확대', RED, a(1), { lift: -110, dx: 210 }); } if (on(2)) tag([-8.8, .1, 3], '진입 금지 구역', RED, a(2), { lift: 40, dx: -40 }); }
    if (shot === 'safety') { if (on(1)) { tag([-4.6, 10.6, 5], '구조대상자 정보 공유 · 전파', AMB, a(1) * (on(3) ? 0 : 1), { lift: 110, dx: 120 }); waves(CM, AMB, a(1) * (on(2) ? 0 : .8)); } if (on(2)) tag([0, .1, 6.6], evac > 0 ? '신속동료구조팀(RIT) 대기' : '비상탈출로 확보 · 신속동료구조팀(RIT)', GRN, a(2), { lift: 170, dx: -170 }); if (on(3)) { tag([5.5, 2.6, 8.4], evac >= 1 ? '인원점검 — 4명 / 4명' : '긴급탈출 — 건물 밖 집결', BLU, a(3), { lift: 90, dx: 120 }); waves([pump.x, 3.2, pump.z], RED, a(3) * (evac >= 1 ? 0 : 1)); } }
    if (shot === 'radio') { if (on(1)) { link(CM, [DOOR[0], 2, DOOR[1]], TEAL, a(1)); waves(CM, TEAL, a(1) * .8); } if (on(2)) { link(CM, [pump.x, 3, pump.z], INK, a(2) * .7); if (p2) link(CM, [p2.x, 3, p2.z], INK, a(2) * .7); tag(CM, '무전 통제 — 지휘관 중심', INK, a(2) * (on(3) ? .4 : 1), { lift: 150 }); } if (on(3)) { waves([DOOR[0], 2, DOOR[1]], RED, a(3)); tag([DOOR[0], 2.4, DOOR[1]], '우선순위보고 — 끼어들기 허용', RED, a(3), { lift: 60, dx: -190 }); } }
    if (shot === 'handover') { const N = [13.9, 2.9, 7.8]; if (on(1) && carIn < 1) tag([lerp(90, 21.5, carIn), 2.6, 10.6], '지휘차 도착', INK, a(1), { lift: 60 }); if (on(2)) { gp(ring(13, 7.6, 2.3, 24), 'rgba(11,155,170,.18)', TEAL, 4, null, a(2)); tag([13, .1, 7.6], '대면 브리핑 — 인수 · 인계', TEAL, a(2) * (on(3) ? .4 : 1), { lift: 210, dx: -80 }); } if (on(3)) { mark(N, a(3)); waves(N, TEAL, a(3) * .8); } }
    if (talk && c.gl) { const ry = (GY[shot] == null ? .5 : GY[shot]) + .82, R = [Math.cos(ry), 0, -Math.sin(ry)], U = [-Math.sin(ry), 0, -Math.cos(ry)], sz = cam.dist * .07, d = cam.dist * .19;
      g.save(); g.font = '800 100px Pretendard, sans-serif'; const wd = g.measureText(c.gl).width * sz / 100; g.restore();
      const P = [cam.tx + Math.sin(ry) * d - R[0] * wd / 2, .06, cam.tz + Math.cos(ry) * d - R[2] * wd / 2], A = pr(P), B = pr([P[0] + R[0], P[1], P[2] + R[2]]), C = pr([P[0] + U[0], P[1], P[2] + U[2]]);
      if (A && B && C) { g.save(); g.globalAlpha = .5 * ez(cl((tt - 1.2) / 1.6)); g.transform(B[0] - A[0], B[1] - A[1], A[0] - C[0], A[1] - C[1], A[0], A[1]); g.scale(sz / 100, sz / 100); g.font = '800 100px Pretendard, sans-serif'; g.textAlign = 'left'; g.fillStyle = INK; g.fillText(c.gl, 0, 0); g.fillStyle = AMB; g.fillRect(0, 22, g.measureText(c.gl).width, 9); g.restore(); } }
    over.forEach(f => f());
    if (talk) { const k1 = ez(cl(tt / 2.2)), F = a => `rgba(243,245,249,${a})`; let gr = g.createLinearGradient(590, 0, 790, 0); gr.addColorStop(0, F(0)); gr.addColorStop(1, F(.95 * k1)); g.fillStyle = gr; g.fillRect(590, 0, 1330, 1080);
      gr = g.createLinearGradient(0, 0, 0, 250); gr.addColorStop(0, F(.96 * k1)); gr.addColorStop(.6, F(.8 * k1)); gr.addColorStop(1, F(0)); g.fillStyle = gr; g.fillRect(0, 0, 1920, 250);
      gr = g.createLinearGradient(0, 960, 0, 1030); gr.addColorStop(0, F(0)); gr.addColorStop(1, F(.92 * k1)); g.fillStyle = gr; g.fillRect(0, 960, 1920, 120); }
    if (shot === 'orbit') { const gr = g.createLinearGradient(880, 0, 1240, 0); gr.addColorStop(0, 'rgba(243,245,249,1)'); gr.addColorStop(1, 'rgba(243,245,249,0)'); g.fillStyle = gr; g.fillRect(0, 0, 1240, 1080); }
    if (shot !== 'cover' && shot !== 'orbit' && !talk) { g.save(); g.font = '600 24px Pretendard, sans-serif'; g.fillStyle = 'rgba(15,37,64,.55)'; g.textAlign = 'left'; g.fillText('교육용 가상 장면 · 축척 아님', 40, 1048); g.restore(); }
  }, 6);
