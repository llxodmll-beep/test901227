/* 실시간 입체 평면도(살아 있는 장치 floor3d · 2026-12-28 사용자 요청 「매끄럽게 컨트롤이 안돼 · 더 대단하다 느낄 정도로」)
   영상을 갈아 끼우지 않고 화면에서 바로 그린다: 클릭하면 지금 자리 · 지금 빠르기에서 이어서 날아가고, 뒤로 가기도 같은 길로 돌아온다. 끌면 돌아간다.
   자료 = media/<cfg.data>.bin(그물 · 임의 단위) + .webp(미리 구운 빛) + cfg.ppl(인물). WebGL2 가 없으면 장치 안의 정지 그림(cfg.stills)만 바꾼다. 처음 쓸 때 engine.js 가 부른다 */
(function () {
  'use strict';
  const R = Math.PI / 180, cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), sm = x => { x = cl(x); return x * x * (3 - 2 * x); }, hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255);
  const VS = `#version 300 es
  precision highp float; in vec3 p; in float d; in vec2 uv; in vec3 n; in float e; in vec3 c; in float gl;
  uniform mat4 M; uniform vec3 lo, hi; uniform float g; out vec3 w; out vec2 t; out vec3 N, C; out float E, G, S;
  void main(){ w = mix(lo, hi, p); float k = d > 0. ? clamp((g - d) / .16, 0., 1.) : 1.; float q = k - 1.; float s = d > 0. ? 1. + 2.1 * q * q * q + 1.1 * q * q : 1.; S = d > 0. ? k : 1.; if (w.z > 0.) w.z *= max(s, .001); t = uv; N = n; C = c; E = e; G = gl; gl_Position = M * vec4(w, 1.); }`;
  const FS = `#version 300 es
  precision highp float; in vec3 w; in vec2 t; in vec3 N, C; in float E, G, S; uniform sampler2D L; uniform vec3 eye, bg; uniform float g, dim, lit; uniform vec4 rm[3]; uniform vec3 act, rc[3], sp[3]; uniform vec2 org; uniform float rad; out vec4 o;
  void main(){ if (S < .004) discard; vec3 n = normalize(N), v = normalize(eye - w); vec3 a = pow(C, vec3(2.2)); vec3 l = texture(L, vec2(t.x, 1. - t.y)).rgb; l = l * l * 2.2; l = mix(vec3(.42, .5, .72), l, lit);
    vec3 sun = normalize(vec3(-.45, -.75, 1.1)), h = normalize(sun + v); float sh = smoothstep(.5, .9, l.r);
    vec3 x = a * l + E * a * .55; x += sh * (.05 + .5 * G) * pow(max(dot(n, h), 0.), 24. + 60. * G) * vec3(1., .95, .88); x += .10 * pow(1. - max(dot(n, v), 0.), 4.) * vec3(.55, .7, 1.) * (.3 + G);
    float in_ = 0.; for (int i = 0; i < 3; i++) { vec4 r = rm[i]; vec2 q = max(r.xy - w.xy, w.xy - r.zw); float k = 1. - smoothstep(-.1, 1.4, max(q.x, q.y)); in_ = max(in_, k * act[i]);
      vec3 to = sp[i] - w; float D = dot(to, to); x += a * act[i] * k * vec3(.35, .62, 1.) * 9. * max(dot(n, normalize(to)), 0.) / (14. + D); }
    x = pow(max(x, 0.), vec3(1. / 2.2)); float m = 1. - dim * (1. - in_); x = mix(bg * 1.15, x, .16 + .84 * m) * (.55 + .45 * m);
    float f = smoothstep(rad, rad - 26., distance(w.xy, org)); x = mix(bg * 1.5, x, f);
    float ring = exp(-pow((distance(w.xy, org) - rad + 6.) / 3.5, 2.)) * step(g, .999); x += ring * vec3(1., .5, .2) * .55; o = vec4(x, 1.); }`;
  const VB = `#version 300 es
  precision highp float; in vec2 q; uniform mat4 M; uniform vec3 at, rt, up, fw; uniform vec2 sz; uniform vec4 uvr; out vec2 t; void main(){ vec3 w = at + rt * (q.x - .5) * sz.x + up * q.y * sz.y; gl_Position = M * vec4(w, 1.); vec4 z = M * vec4(at + fw + vec3(0., 0., q.y * sz.y * .82), 1.); gl_Position.z = (z.z / z.w - .0006) * gl_Position.w; t = uvr.xy + vec2(q.x, 1. - q.y) * uvr.zw; }`;
  const FB = `#version 300 es
  precision highp float; in vec2 t; uniform sampler2D L; uniform float al, mu; out vec4 o; void main(){ vec4 c = texture(L, t); if (c.a * al < .02) discard; o = vec4(c.rgb * mu, 1.) * c.a * al; }`;
  /* 입체 사람(cfg.men · 2026-12-28 사용자 요청 「다리가 안 보여 · 상체도 입체로」): 그림에 색과 빛이 함께 구워져 있다 */
  const VM = `#version 300 es
  precision highp float; in vec3 p; in float m; in vec2 uv; in vec3 n; uniform mat4 M; uniform vec3 lo, hi; uniform float bob, u, fz; out vec3 w, N; out vec2 t; out float G; void main(){ w = mix(lo, hi, p); w.z += bob * smoothstep(.55 * u, 1.1 * u, w.z - fz); N = n; t = uv; G = m; gl_Position = M * vec4(w, 1.); }`;
  const FM = `#version 300 es
  precision highp float; in vec3 w, N; in vec2 t; in float G; uniform sampler2D L; uniform vec3 eye, sp; uniform float al, mu, act; out vec4 o;
  void main(){ vec3 n = normalize(N), v = normalize(eye - w), a = pow(texture(L, t).rgb, vec3(2.2)), to = sp - w, h = normalize(normalize(vec3(-.45, -.75, 1.1)) + v); vec3 x = a + a * act * vec3(.35, .62, 1.) * 9. * max(dot(n, normalize(to)), 0.) / (14. + dot(to, to));
    x += (.012 + .10 * G) * pow(max(dot(n, h), 0.), 18. + 30. * G) * vec3(1., .95, .88) + .05 * pow(1. - max(dot(n, v), 0.), 3.5) * vec3(.55, .7, 1.); x = pow(max(x, 0.), vec3(1. / 2.2)) * mu; o = vec4(x * al, al); }`;
  const VQ = `#version 300 es
  precision highp float; in vec3 p; in vec2 q; uniform mat4 M; out vec2 t; void main(){ t = q; gl_Position = M * vec4(p, 1.); gl_Position.z -= .0004 * gl_Position.w; }`;
  const FQ = `#version 300 es
  precision highp float; in vec2 t; uniform sampler2D L; uniform float al, mu; out vec4 o; void main(){ o = vec4(texture(L, t).rgb * mu * al, al); }`;
  const VL = `#version 300 es
  precision highp float; in vec3 a, b; in vec4 k; uniform mat4 M; uniform vec2 vp; uniform float wd; out vec2 u; out float s; void main(){ vec4 A = M * vec4(a, 1.), B = M * vec4(b, 1.); vec2 x = A.xy / A.w * vp, y = B.xy / B.w * vp, D = normalize(y - x + 1e-5), n = vec2(-D.y, D.x); vec4 P = k.x < .5 ? A : B; P.xy += (n * k.y + D * (k.x * 2. - 1.) * .5) * wd / vp * P.w; gl_Position = P; u = vec2(mix(k.z, k.w, k.x), k.y); s = k.x; }`;
  /* md 0 = 도면 선(차례로 그려짐) · 1 = 무전 신호 · 2 = 그대로 · 3 = 바닥 격자(멀수록 흐리게) */
  const FL = `#version 300 es
  precision highp float; in vec2 u; in float s; uniform vec3 c; uniform float al, tm, md; out vec4 o; void main(){ float e = 1. - smoothstep(.55, 1., abs(u.y)), a = al;
    if (md < .5) { float q = tm - u.x; if (q < s) discard; a *= 1. + 1.6 * exp(-q * 2.2); } else if (md < 1.5) { float q = 0.; for (int i = 0; i < 3; i++) { float h = fract(tm + float(i) / 3.), d = h - u.x; if (d > 0. && d < .2) q = max(q, pow(1. - d / .2, 2.)); } a *= (.22 + 1.1 * q) * smoothstep(0., .06, u.x) * smoothstep(1., .94, u.x); } else if (md > 2.5) a *= u.x;
    a = clamp(a * e, 0., 1.); o = vec4(c * a, a); }`;
  const mul = (a, b) => { const o = new Float32Array(16); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { let s = 0; for (let k = 0; k < 4; k++) s += a[k * 4 + j] * b[i * 4 + k]; o[i * 4 + j] = s; } return o; };
  const add = (a, b, k) => [a[0] + b[0] * k, a[1] + b[1] * k, a[2] + b[2] * k], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const img = u => new Promise((k, x) => { const i = new Image(); i.onload = () => k(i); i.onerror = x; i.src = u; }), nap = t => new Promise(r => setTimeout(r, t));
  /* 파일 받기(2026-12-29 사용자 지적 「가끔 늦게 켜져」): 끊기거나 6초 동안 한 조각도 안 오면 그만두고 다시 받는다(다섯 번까지) */
  async function grab(u, fresh) {
    for (let k = 0; ; k++) {
      const ac = new AbortController(); let tm = 0; const live = () => { clearTimeout(tm); tm = setTimeout(() => ac.abort(), 6000); };
      try { live(); const r = await fetch(u, { signal: ac.signal, priority: 'high', cache: k || fresh ? 'reload' : 'default' }); if (!r.ok) throw new Error(u + ' ' + r.status); const L = [], rd = r.body.getReader(); for (;;) { const { done, value } = await rd.read(); if (done) break; live(); L.push(value); } clearTimeout(tm); return new Blob(L); }
      catch (e) { clearTimeout(tm); if (k >= 4) throw e; await nap([250, 700, 1500, 3000][k]); }
    }
  }
  const unzip = b => new Response(b.stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
  const pic = async b => { const u = URL.createObjectURL(b); try { const i = await img(u); if (i.decode) await i.decode().catch(() => { }); return i; } finally { setTimeout(() => URL.revokeObjectURL(u), 4000); } };

  function make(n, c, ov) {
    let cv = n.querySelector('canvas'), D0 = null, wantS = '', rounds = 0, nextTry = 0, lost = [], hard = false, since = 0; const slide = n.closest('.ts-slide'), RM = c.rooms, small = Math.min(screen.width, screen.height) < 600, calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
    let gl = null, H = null, AW = 1024, AH = 1024, step = 0, state = 'idle', raf = 0, on = false, last = 0, clock = 0, intro = 0, fast = 1, seg = null, P = null, V = [0, 0, 0, 0, 0, 0], scale = 1, slow = [], acts = [0, 0, 0], allA = 0, dimA = 0, sigA = {}, drag = null, od = [0, 0], ov2 = [0, 0], ow = [0, 0], touched = false, G = {}, vid = null, vidT = 0;
    const still = s => { const i = n.querySelector('img'); if (i && c.stills) { i.loading = 'eager'; const u = c.stills[Math.min(s, c.stills.length - 1)]; wantS = u; if (i.getAttribute('src') !== u) img(u).then(x => x.decode ? x.decode().catch(() => { }) : 0).then(() => { if (wantS === u) i.setAttribute('src', u); }).catch(() => { }); } };      /* 다 받은 뒤에 바꿔 끼운다(빈틈 없이) */
    /* 못 켰으면 정지 그림을 보이며 잠시 뒤 다시 켠다(장치가 아예 지원하지 않을 때만 그만둔다) */
    const fail = () => { state = 'bad'; n.classList.remove('gl', 'late'); n.classList.add('bad'); still(step); cancelAnimationFrame(raf); raf = 0; rounds++; nextTry = Date.now() + Math.min(8000, 500 * 2 ** Math.min(rounds, 5)); };
    /* 그래픽 연결이 끊기면(절전 · 화면 전환 · 메모리 부족) 새 판을 깔고, 받아 둔 자료로 바로 다시 만든다 */
    const watch = () => cv.addEventListener('webglcontextlost', e => { e.preventDefault(); if (e.target !== cv || state === 'load') return; fail(); const t = Date.now(); lost = lost.filter(x => t - x < 20000).concat(t); nextTry = t + Math.min(4000, 100 * 2 ** lost.length); });      /* 자꾸 끊기면 간격만 늘리고 그만두지는 않는다 */
    const recanvas = () => { const x = cv.cloneNode(false); cv.replaceWith(x); cv = x; watch(); };
    const prog = (v, f) => { const p = gl.createProgram(); [[v, gl.VERTEX_SHADER], [f, gl.FRAGMENT_SHADER]].forEach(([s, t]) => { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); gl.attachShader(p, x); }); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p) || 'shader'); const u = {}, k = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); for (let i = 0; i < k; i++) { const a = gl.getActiveUniform(p, i).name.replace('[0]', ''); u[a] = gl.getUniformLocation(p, a); } return { p, u, a: x => gl.getAttribLocation(p, x) }; };
    const vao = (pr, buf, L, st) => { const v = gl.createVertexArray(); gl.bindVertexArray(v); gl.bindBuffer(gl.ARRAY_BUFFER, buf); L.forEach(([nm, k, ty, nr, off]) => { const a = pr.a(nm); if (a < 0) return; gl.enableVertexAttribArray(a); gl.vertexAttribPointer(a, k, ty, nr, st, off); }); return v; };
    const buf = (d, t) => { const b = gl.createBuffer(); gl.bindBuffer(t || gl.ARRAY_BUFFER, b); gl.bufferData(t || gl.ARRAY_BUFFER, d, gl.STATIC_DRAW); return b; };
    const tex = (im, mip) => { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, mip ? gl.LINEAR_MIPMAP_LINEAR : gl.LINEAR); if (im) { gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, im); if (mip) gl.generateMipmap(gl.TEXTURE_2D); } return t; };
    /* 두께 있는 선: 점 둘 + (끝, 쪽, 값 둘) */
    const lines = L => { const f = []; for (const [a, b, u, w] of L) for (const [e, s] of [[0, -1], [1, -1], [1, 1], [0, -1], [1, 1], [0, 1]]) f.push(...a, ...b, e, s, u, w); const b = buf(new Float32Array(f)); return { v: vao(G.L, b, [['a', 3, gl.FLOAT, false, 0], ['b', 3, gl.FLOAT, false, 12], ['k', 4, gl.FLOAT, false, 24]], 40), n: L.length * 6 }; };
    async function load() {
      if (state !== 'idle') return; state = 'load'; still(step);
      try {
        if (typeof DecompressionStream !== 'function' || !window.WebGL2RenderingContext) { hard = true; throw new Error('gl'); }
        if (gl) recanvas(); G = {}; vidT = 0;
        gl = cv.getContext('webgl2', { antialias: true, alpha: false, powerPreference: 'high-performance' }); if (!gl) throw new Error('gl');
        const lo = small || gl.getParameter(gl.MAX_TEXTURE_SIZE) < 4096 ? '-s' : '', re = rounds > 0;
        D0 = D0 || await Promise.all([grab(c.data + '.bin', re).then(unzip), grab(c.data + lo + '.webp', re).then(pic), c.men ? document.createElement('canvas') : grab(c.ppl, re).then(pic), c.men && grab(c.men + '.bin', re).then(unzip), c.men && grab(c.men + lo + '.webp', re).then(pic)]);
        const [bin, li, pp, mb, mi] = D0; if (gl.isContextLost()) throw new Error('lost');
        const jl = new DataView(bin).getUint32(0, true); H = JSON.parse(new TextDecoder().decode(new Uint8Array(bin, 4, jl))); const o = 4 + jl;
        G.M = prog(VS, FS); G.B = prog(VB, FB); G.Q = prog(VQ, FQ); G.L = prog(VL, FL); const S = gl.UNSIGNED_SHORT, B = gl.UNSIGNED_BYTE;
        G.mv = vao(G.M, buf(new Uint8Array(bin, o, H.nv * 20)), [['p', 3, S, true, 0], ['d', 1, S, true, 6], ['uv', 2, S, true, 8], ['n', 3, gl.BYTE, true, 12], ['e', 1, B, true, 15], ['c', 3, B, true, 16], ['gl', 1, B, true, 19]], 20); buf(new Uint8Array(bin, o + H.nv * 20, H.ni * 4), gl.ELEMENT_ARRAY_BUFFER);
        G.bv = vao(G.B, buf(new Float32Array([0, 0, 1, 0, 0, 1, 1, 1])), [['q', 2, gl.FLOAT, false, 0]], 8);
        const tv = []; for (const [x, y, z, w, h, ax, r] of H.tv) { const [a, c0, b, d0] = [[0, 0, 1, .6686], [0, .6696, .497, 1], [.503, .6696, 1, 1]][r], q = [[-1, 1, a, c0], [1, 1, b, c0], [1, -1, b, d0], [-1, 1, a, c0], [1, -1, b, d0], [-1, -1, a, d0]]; for (const [i, j, s, t] of q) tv.push(...(ax === 'x' ? [x + i * w / 2, y - .06 * H.u, z + j * h / 2] : [x + .06 * H.u, y + i * w / 2, z + j * h / 2]), s, t); }
        G.qv = vao(G.Q, buf(new Float32Array(tv)), [['p', 3, gl.FLOAT, false, 0], ['q', 2, gl.FLOAT, false, 12]], 20); G.qn = H.tv.length * 6;
        const W = [], K = H.wall.length; H.wall.forEach((w, i) => W.push([[w[0], w[1], .15], [w[2], w[3], .15], i / K * 6, i / K * 6])); G.wl = lines(W);
        const D = []; H.desk.forEach((d, i) => { const z = 2.6 + i / H.desk.length * 4; [[0, 1, 2, 1], [2, 1, 2, 3], [2, 3, 0, 3], [0, 3, 0, 1]].forEach(q => D.push([[d[q[0]], d[q[1]], .15], [d[q[2]], d[q[3]], .15], z, z])); }); G.dl = lines(D);
        const g = [], fa = (x, y) => Math.pow(cl(1 - Math.hypot(x - 45, y - 52) / 150), 1.4); for (let i = -110; i <= 210; i += 10) for (let j = -110; j < 210; j += 20) { g.push([[i, j, -1.2], [i, j + 20, -1.2], fa(i, j), fa(i, j + 20)]); g.push([[j, i, -1.2], [j + 20, i, -1.2], fa(j, i), fa(j + 20, i)]); } G.gd = lines(g);
        RM.forEach((r, i) => { const [x0, y0, x1, y1] = H.room[r.k], z = .5; G['r' + i] = lines([[[x0, y0, z], [x1, y0, z], 0, 0], [[x1, y0, z], [x1, y1, z], 0, 0], [[x1, y1, z], [x0, y1, z], 0, 0], [[x0, y1, z], [x0, y0, z], 0, 0]]); });
        const hd = i => { const L = H.ppl[RM[i].k], p = L[Math.floor(L.length / 2)]; return [p[0], p[1], p[2] + (i ? 1.45 : 1.75) * H.u]; }; G.hd = [0, 1, 2].map(hd);
        for (const [a, b] of [[0, 1], [1, 0], [0, 2], [1, 2], [2, 0]]) { const A = G.hd[a], Z = G.hd[b], l = Math.hypot(A[0] - Z[0], A[1] - Z[1]) * .2 + 3 + (a > b ? 3 : 0), at = u => [A[0] + (Z[0] - A[0]) * u, A[1] + (Z[1] - A[1]) * u, A[2] + (Z[2] - A[2]) * u + 4 * l * u * (1 - u)], L = []; for (let i = 0; i < 40; i++) L.push([at(i / 40), at((i + 1) / 40), i / 40, (i + 1) / 40]); G['s' + a + b] = lines(L); }
        { const L = []; for (let i = 0; i < 36; i++) { const f = q => [Math.cos(q / 36 * 6.2832), Math.sin(q / 36 * 6.2832), 0]; L.push([f(i), f(i + 1), 0, 0]); } G.ring = lines(L); }
        AW = pp.width; AH = pp.height; G.lm = tex(li, true); G.pt = tex(null); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true); gl.bindTexture(gl.TEXTURE_2D, G.pt); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, pp); gl.generateMipmap(gl.TEXTURE_2D); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
        if (mb) { const l = new DataView(mb).getUint32(0, true), h = G.mh = JSON.parse(new TextDecoder().decode(new Uint8Array(mb, 4, l))), q = 4 + l; G.P = prog(VM, FM); G.pv = vao(G.P, buf(new Uint8Array(mb, q, h.nv * 16)), [['p', 3, S, true, 0], ['m', 1, S, true, 6], ['uv', 2, S, true, 8], ['n', 3, gl.BYTE, true, 12]], 16); buf(new Uint8Array(mb, q + h.nv * 16, h.ni * 4), gl.ELEMENT_ARRAY_BUFFER); gl.bindVertexArray(null); G.pm = tex(mi, true); }
        const an = gl.getExtension('EXT_texture_filter_anisotropic'); if (an) { for (const t of [G.lm, G.pm]) if (t) { gl.bindTexture(gl.TEXTURE_2D, t); gl.texParameterf(gl.TEXTURE_2D, an.TEXTURE_MAX_ANISOTROPY_EXT, 4); } }
        G.vt = tex(null); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array([16, 28, 52, 255])); gl.generateMipmap(gl.TEXTURE_2D);
        if (!vid) { vid = document.createElement('video'); vid.muted = true; vid.loop = true; vid.playsInline = true; vid.preload = 'auto'; vid.src = c.screen; } img(c.screen.replace(/\.mp4$/, '.jpg')).then(i => { if (!vidT && state === 'ok') { gl.bindTexture(gl.TEXTURE_2D, G.vt); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, i); gl.generateMipmap(gl.TEXTURE_2D); } }).catch(() => { });
        /* 다 만들었으면 한 장을 미리 그려 둔다(처음 보일 때 멈칫하지 않게). 이 장이 이미 떠 있던 중이면 도입 움직임 없이 정지 그림 위로 같은 자리에서 겹쳐 나온다 */
        state = 'ok'; const late = on && Date.now() - since > 400; enter(true, true); draw(16); if (gl.isContextLost()) throw new Error('lost'); if (!late) { enter(true); draw(0); }
        rounds = 0; n.classList.remove('bad'); n.classList.toggle('late', late); void cv.offsetWidth; n.classList.add('gl'); if (on && !raf) { last = 0; raf = requestAnimationFrame(frame); }
      } catch (e) { if (window.console) console.warn('floor3d', e && e.message); if (!gl || !gl.isContextLost()) D0 = null; fail(); }
    }
    /* 자리: [x, y, z, 방위, 내려보는 각, log 거리] */
    const pose = s => { const u = H.u; if (s === -1) return [34, 50, 0, 0, 89 * R, Math.log(272)]; const q = c.pose[s]; const ctr = q.r != null ? H.room[RM[q.r].k] : null; return [ctr ? (ctr[0] + ctr[2]) / 2 + (q.x || 0) * u : 45 + (q.x || 0) * u, ctr ? (ctr[1] + ctr[3]) / 2 + (q.y || 0) * u : 52 + (q.y || 0) * u, (q.z || 0) * u, q.az * R, q.el * R, Math.log(q.d * u)]; };
    const go = (to, T, lift) => { seg = { a: P.slice(), v: V.slice(), b: to, t: 0, T, l: lift || 0 }; };
    const run = dt => { if (!seg) { V = [0, 0, 0, 0, 0, 0]; return; } const q = seg; q.t += dt; const s = cl(q.t / q.T), A = s - 6 * s ** 3 + 8 * s ** 4 - 3 * s ** 5, B = s ** 3 * (10 - 15 * s + 6 * s * s), O = P; P = q.b.map((b, i) => q.a[i] + q.v[i] * q.T * A + (b - q.a[i]) * B); P[5] += q.l * 16 * s * s * (1 - s) * (1 - s); if (dt > 0) V = P.map((x, i) => (x - O[i]) / dt); if (s >= 1) { seg = null; V = [0, 0, 0, 0, 0, 0]; } };
    const enter = (first, late) => { if (!H) return; const top = step === 0 && !calm && !late; intro = top ? 0 : 99; fast = 1; P = pose(top ? -1 : step); V = [0, 0, 0, 0, 0, 0]; seg = null; clock = first ? 0 : clock; od = [0, 0]; ow = [0, 0]; ov2 = [0, 0]; acts = [0, 1, 2].map(i => step === i + 1 ? 1 : 0); allA = step >= 4 ? 1 : 0; dimA = top ? 0 : step && step < 4 ? .82 : .1; G.tilt = !top; sigA = {}; };
    const jump = s => { const a = step; step = s; if (state !== 'ok') return still(s); if (!on || !H) return; if (intro < 5) { fast = 3.2; G.tilt = true; } ow = [0, 0]; const near = a > 0 && a < 4 && s > 0 && s < 4; go(pose(s), calm ? .01 : s === 4 || s === 0 ? 2.3 : near ? 2.1 : 2.2, near ? .55 : 0); };
    const mats = () => { const az = P[3] + od[0] + (calm ? 0 : .022 * Math.sin(clock * .42) * sm((intro - 4) / 2)), el = cl(P[4] + od[1], 12 * R, 89.4 * R), D = Math.exp(P[5]), v = [Math.sin(az) * Math.cos(el), Math.cos(az) * Math.cos(el), -Math.sin(el)], rt = [Math.cos(az), -Math.sin(az), 0], up = cross(rt, v), eye = add(P, v, -D), f = 1 / Math.tan(c.fov / 2 * R), nr = D * .12, fr = D + 320;
      const Vw = new Float32Array([rt[0], up[0], -v[0], 0, rt[1], up[1], -v[1], 0, rt[2], up[2], -v[2], 0, -dot(rt, eye), -dot(up, eye), dot(v, eye), 1]), Pj = new Float32Array([f * 9 / 16, 0, 0, 0, 0, f, 0, 0, 0, 0, -(fr + nr) / (fr - nr), -1, 0, 0, -2 * fr * nr / (fr - nr), 0]); return { M: mul(Pj, Vw), eye, rt, up }; };
    const proj = (M, p) => { const w = M[3] * p[0] + M[7] * p[1] + M[11] * p[2] + M[15]; return [(1 + (M[0] * p[0] + M[4] * p[1] + M[8] * p[2] + M[12]) / w) * 960, (1 - (M[1] * p[0] + M[5] * p[1] + M[9] * p[2] + M[13]) / w) * 540, w]; };
    function size() { const r = cv.getBoundingClientRect(), k = Math.min(window.devicePixelRatio || 1, 2) * scale, cap = Math.min(1, 2560 / Math.max(1, r.width * k)), w = Math.max(320, Math.round(r.width * k * cap)), h = Math.round(w * 9 / 16); if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; } return w; }
    const pills = ov.map((x, i) => ({ el: x, a: 0, i }));
    function frame(now) {
      raf = 0; if (!on || state !== 'ok') return; raf = requestAnimationFrame(frame); const ms = last ? now - last : 16; last = now; draw(ms);
    }
    function draw(ms) {
      const dt = Math.min(.1, ms / 1000);
      if (ms < 400) { slow.push(ms); if (slow.length >= 40) { slow.sort((a, b) => a - b); const md = slow[20]; slow = []; if (md > 27 && scale > .5 && !window.TSF3full) scale = Math.max(.5, scale * .78); } }      /* 느린 기기에서는 그리는 크기를 줄여 움직임을 지킨다 */
      clock += dt; intro += dt * fast; if (intro > 5) fast = 1; if (!G.tilt && intro > 1.55) { G.tilt = true; go(pose(0), 2.9); } run(dt);
      if (drag && drag.on) { od[0] += (ov2[0] - od[0]) * (1 - Math.exp(-dt / .045)); od[1] += (ov2[1] - od[1]) * (1 - Math.exp(-dt / .045)); } else { ov2[0] += ow[0] * dt; ow[0] *= Math.exp(-dt / .35); if (seg) { ov2[0] *= Math.exp(-dt / .3); ov2[1] *= Math.exp(-dt / .3); } od[0] += (ov2[0] - od[0]) * (1 - Math.exp(-dt / .07)); od[1] += (ov2[1] - od[1]) * (1 - Math.exp(-dt / .07)); }
      const ap = (a, b, t) => a + (b - a) * (1 - Math.exp(-dt / t)); for (let i = 0; i < 3; i++) acts[i] = ap(acts[i], step === i + 1 ? 1 : 0, .32); allA = ap(allA, step >= 4 ? 1 : 0, .4); const up = sm((intro - 4) / .8); dimA = ap(dimA, intro < 4 ? 0 : step && step < 4 ? .82 : .1, .4);
      const g = cl((intro - 1.75) / 2.5), W = size(), k = W / 1920; const { M, eye, rt, up: U } = mats(), bg = hex(c.bg), A = acts.map(x => Math.max(x, allA, .5 * up * (step === 0 ? 1 : 0)));
      gl.viewport(0, 0, cv.width, cv.height); gl.clearColor(...bg, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
      const L = (o, col, al, wd, md, tm) => { if (al <= .003) return; const p = G.L; gl.useProgram(p.p); gl.bindVertexArray(o.v); gl.uniformMatrix4fv(p.u.M, false, o.M || M); gl.uniform2f(p.u.vp, cv.width, cv.height); gl.uniform1f(p.u.wd, wd * k); gl.uniform3fv(p.u.c, hex(col)); gl.uniform1f(p.u.al, al); gl.uniform1f(p.u.md, md); gl.uniform1f(p.u.tm, tm || 0); gl.drawArrays(gl.TRIANGLES, 0, o.n); };
      gl.disable(gl.DEPTH_TEST); gl.depthMask(false); L(G.gd, '#5EA0FF', .16 * sm(intro / .8), 2.2, 3);
      gl.enable(gl.DEPTH_TEST); gl.depthMask(true);
      { const p = G.M, u = p.u; gl.useProgram(p.p); gl.bindVertexArray(G.mv); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, G.lm); gl.uniform1i(u.L, 0); gl.uniformMatrix4fv(u.M, false, M); gl.uniform3fv(u.lo, H.lo); gl.uniform3fv(u.hi, H.hi); gl.uniform3fv(u.eye, eye); gl.uniform3fv(u.bg, bg); gl.uniform1f(u.g, g >= 1 ? 1.2 : g * 1.05); gl.uniform1f(u.lit, sm((intro - 2.2) / 1.8)); gl.uniform1f(u.dim, dimA); gl.uniform2f(u.org, 4, 100); gl.uniform1f(u.rad, intro > 5 ? 9999 : cl((intro - 1.5) / 2.3) * 215);
        gl.uniform4fv(u.rm, RM.flatMap(r => H.room[r.k])); gl.uniform3fv(u.act, A); gl.uniform3fv(u.rc, RM.flatMap(r => hex(r.c))); const t = H.tv; gl.uniform3fv(u.sp, [t[0][0], t[0][1] - 1.2, t[0][2], t[7][0] + 1, t[7][1], t[7][2], t[4][0], t[4][1] - 1, t[4][2]]); if (intro > 1.5) gl.drawElements(gl.TRIANGLES, H.ni, gl.UNSIGNED_INT, 0); }
      const tv = sm((intro - 3.9) / .6);
      if (tv > 0) { if (vid.paused && !calm) vid.play().catch(() => { }); gl.bindTexture(gl.TEXTURE_2D, G.vt); if (vid.readyState > 2 && vid.currentTime !== vidT) { vidT = vid.currentTime; gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, vid); gl.generateMipmap(gl.TEXTURE_2D); } const p = G.Q; gl.useProgram(p.p); gl.bindVertexArray(G.qv); gl.uniformMatrix4fv(p.u.M, false, M); gl.uniform1i(p.u.L, 0); gl.uniform1f(p.u.al, tv); gl.uniform1f(p.u.mu, 1.04); gl.drawArrays(gl.TRIANGLES, 0, G.qn); }
      { const p = G.B, u = p.u; gl.useProgram(p.p); gl.bindVertexArray(G.bv); gl.bindTexture(gl.TEXTURE_2D, G.pt); gl.uniform1i(u.L, 0); gl.uniformMatrix4fv(u.M, false, M); gl.depthMask(false); gl.uniform3f(u.fw, 0, 0, 0); gl.uniform3f(u.rt, 1, 0, 0); gl.uniform3f(u.up, 0, 1, 0); { const e = c.shade || [956, 2]; gl.uniform4f(u.uvr, e[0] / AW, e[1] / AH, 64 / AW, 64 / AH); }; gl.uniform1f(u.mu, 1); gl.uniform1f(u.al, G.pv ? 0 : sm((intro - 3.9) / .5)); { const q = H.ppl[RM[0].k][0], z = 1.25 * H.u; gl.uniform3f(u.at, q[0] + .1 * H.u, q[1] - z * .42, q[2] + .03 * H.u); gl.uniform2f(u.sz, z, z); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); } gl.depthMask(true);
        if (G.pv) { const p = G.P, u = p.u, h = G.mh, t = H.tv, sp = [[t[0][0], t[0][1] - 1.2, t[0][2]], [t[7][0] + 1, t[7][1], t[7][2]], [t[4][0], t[4][1] - 1, t[4][2]]]; gl.useProgram(p.p); gl.bindVertexArray(G.pv); gl.bindTexture(gl.TEXTURE_2D, G.pm); gl.uniform1i(u.L, 0); gl.uniformMatrix4fv(u.M, false, M); gl.uniform3fv(u.lo, h.lo); gl.uniform3fv(u.hi, h.hi); gl.uniform3fv(u.eye, eye); gl.uniform1f(u.u, H.u); gl.enable(gl.CULL_FACE);
          RM.forEach((r, ri) => h.k[r.k].forEach(([a, n], i) => { const al = sm((intro - 3.7 - .15 * i - .15 * ri) / .5); if (al <= 0) return; gl.uniform3fv(u.sp, sp[ri]); gl.uniform1f(u.act, A[ri]); gl.uniform1f(u.al, al); gl.uniform1f(u.mu, 1 - .55 * dimA * (1 - A[ri])); gl.uniform1f(u.fz, 0); gl.uniform1f(u.bob, calm ? 0 : Math.sin(clock * 2.1 + i * 1.9 + ri) * .0035 * H.u); gl.drawElements(gl.TRIANGLES, n, gl.UNSIGNED_INT, a * 4); })); gl.disable(gl.CULL_FACE); }
        else { gl.uniform3fv(u.rt, rt); gl.uniform3fv(u.up, U); RM.forEach((r, ri) => H.ppl[r.k].forEach((q, i) => { const s = r.spr[i % r.spr.length], a = sm((intro - 3.7 - .15 * i - .15 * ri) / .5); if (a <= 0) return; const h = r.h * H.u, bob = calm ? 0 : Math.sin(clock * 2.1 + i * 1.9 + ri) * .005 * h; { const w = add(eye, q, -1), l = (r.fw || .12) * H.u / Math.hypot(...w); gl.uniform3f(u.fw, w[0] * l, w[1] * l, w[2] * l); } gl.uniform3f(u.at, q[0], q[1], q[2] + (r.lift || 0) * H.u + (1 - a) * 2 + bob); gl.uniform2f(u.sz, h * s[2] / s[3], h); gl.uniform4f(u.uvr, s[0] / AW, s[1] / AH, s[2] / AW, s[3] / AH); gl.uniform1f(u.al, a); gl.uniform1f(u.mu, 1 - .55 * dimA * (1 - A[ri])); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); })); } }
      gl.depthMask(false); const bl = 1 - sm((intro - 2.2) / 1.6); L(G.wl, '#9CCBFF', .95 * bl, 4.5, 0, (intro - .15) * 4.6); L(G.dl, '#5EA0FF', .6 * bl, 2.6, 0, (intro - .15) * 4.6);
      gl.disable(gl.DEPTH_TEST); RM.forEach((r, i) => { const fl = up * (step === 0 ? .85 : 0); L(G['r' + i], r.c, Math.max(fl, allA * .9, acts[i] * .34), 5, 2); });
      /* 말하는 사람 둘레로 번지는 무전 고리 */
      const wv = acts[0] * (step === 1 ? 1 : 0); if (wv > .02) for (let j = 0; j < 3; j++) { const u = (clock * .55 + j / 3) % 1, q = H.ppl[RM[0].k][0], s = (.35 + 1.5 * u) * H.u, T = new Float32Array([s, 0, 0, 0, 0, s, 0, 0, 0, 0, 1, 0, q[0], q[1], q[2] + .06 * H.u, 1]); L(Object.assign({ M: mul(M, T) }, { v: G.ring.v, n: G.ring.n }), RM[0].c, wv * (1 - u) * .9 * sm(u * 6), 5, 2); }
      const want = { '01': step === 2 || step === 4, '10': step === 2 || step === 4, '02': step === 3 || step === 4, '12': step === 4 }; for (const q in want) { sigA[q] = ap(sigA[q] || 0, want[q] ? 1 : 0, .35); L(G['s' + q], RM[+q[0]].c, sigA[q], 9, 1, clock * .62); }
      for (const p of pills) { const r = RM[p.i], q = H.room[r.k], x = proj(M, [(q[0] + q[2]) / 2, (q[1] + q[3]) / 2, 2.5 * H.u]), t = (step === 0 || step === 4) && !(seg && seg.t < seg.T * .55) ? sm((intro - 4.1 - .2 * p.i) / .4) : 0; p.a = ap(p.a, t, .12); const w = p.w || (p.w = p.el.offsetWidth || 260), long = step === 4; if (p.l !== long) { p.l = long; p.el.classList.toggle('long', long); p.w = 0; } const X = cl(x[0] - w / 2, 40, 1880 - w), Y = cl(x[1] - 96, 24, 860); p.el.style.transform = `translate(${X.toFixed(1)}px,${(Y + (1 - p.a) * 14).toFixed(1)}px)`; p.el.style.opacity = p.a.toFixed(3); }
      n.classList.toggle('tip', !touched && !seg && intro > 5.5 && intro < 16 && !small);
    }
    const wake = v => { if (v === on) return; on = v; if (v) { since = Date.now(); last = 0; slow = []; if (state === 'ok') { n.classList.remove('late'); enter(); if (!raf) raf = requestAnimationFrame(frame); } } else { cancelAnimationFrame(raf); raf = 0; if (vid) vid.pause(); } };
    /* 끌어서 돌려 보기: 누르기(다음)와 헷갈리지 않게 8px 넘게 움직였을 때만 */
    const down = (x, y, e) => { if (!on || state !== 'ok' || (e.target.closest && e.target.closest('button, a, input'))) return; drag = { x, y, on: false, ox: ov2[0], oy: ov2[1], px: x, pt: 0, v: 0 }; };
    const move = (x, y) => { if (!drag) return false; const w = cv.getBoundingClientRect().width || 1; if (!drag.on) { if (Math.hypot(x - drag.x, y - drag.y) < 8) return false; drag.on = true; drag.x = x; drag.y = y; drag.ox = od[0]; drag.oy = od[1]; touched = true; n.classList.add('grab'); } const t = performance.now(); if (drag.pt) drag.v = drag.v * .6 + (x - drag.px) / w * 2.6 / Math.max(.008, (t - drag.pt) / 1000) * .4; drag.px = x; drag.pt = t; const f = v => { const m = 1.15; return m * Math.tanh(v / m); }; ov2 = [f(drag.ox + (x - drag.x) / w * 2.6), cl(drag.oy + (y - drag.y) / w * 1.8, -.4, .7)]; return true; };
    const drop = () => { const d = drag; drag = null; n.classList.remove('grab'); if (d && d.on) { ow = [performance.now() - d.pt > 90 ? 0 : cl(d.v, -2, 2) * (Math.abs(ov2[0]) > .9 ? .1 : .6), 0]; return true; } return false; };
    let eat = 0; const sl = slide || n; sl.addEventListener('mousedown', e => { if (e.button === 0) down(e.clientX, e.clientY, e); }); addEventListener('mousemove', e => { if (drag) { if (!e.buttons) drop(); else move(e.clientX, e.clientY); } }); addEventListener('mouseup', () => { if (drop()) eat = Date.now() + 300; }, true);
    sl.addEventListener('click', e => { if (Date.now() < eat) { e.stopPropagation(); e.preventDefault(); } }, true); sl.addEventListener('dragstart', e => { if (drag) e.preventDefault(); });
    sl.addEventListener('touchstart', e => { if (e.touches.length === 1) down(e.touches[0].clientX, e.touches[0].clientY, e); else drag = null; }, { passive: true }); sl.addEventListener('touchmove', e => { if (e.touches.length === 1 && move(e.touches[0].clientX, e.touches[0].clientY) && e.cancelable) e.preventDefault(); }, { passive: false }); sl.addEventListener('touchend', e => { if (drop()) { eat = Date.now() + 400; e.stopPropagation(); } }); sl.addEventListener('touchcancel', drop);
    /* 앞 장에 왔을 때 미리 받고, 이 장이 보일 때만 그린다 */
    const look = () => { if (!n.isConnected) return; const a = slide.classList.contains('is-active'), q = slide.parentNode ? [...slide.parentNode.querySelectorAll('.ts-slide')] : [], d = a ? 0 : q.indexOf(slide) - q.findIndex(x => x.classList.contains('is-active')); if (state === 'bad' && !hard && Math.abs(d) <= 3 && Date.now() > nextTry && !document.hidden) state = 'idle'; if (state === 'idle' && Math.abs(d) <= 4) load(); wake(a && !document.hidden); };
    watch(); still(0);
    setInterval(look, 160); document.addEventListener('visibilitychange', look); new MutationObserver(look).observe(slide, { attributes: true, attributeFilter: ['class'] }); look();
    return { step: s => { if (s === step) return; if (on) jump(s); else { step = s; if (state !== 'ok') still(s); } }, dbg: () => ({ P, V, step, state, intro, scale, on, seg: !!seg, od, rounds }) };
  }
  window.TSFloor3d = { make };
})();
