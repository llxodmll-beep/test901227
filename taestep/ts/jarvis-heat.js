/* TAESTEP 메인의 열화상 렌즈(2026-12-30 사용자 요청 「좀 더 멋지게 — 레퍼런스를 참고하거나 더 좋은 것으로」)
   마우스를 따라다니는 둥근 렌즈 안이 열화상 화면으로 보이고, 지나온 자리는 부드럽게 식는다(2026-12-30 사용자 요청 「퀄리티를 높여 줘, 보기 좋게」 — 뜯긴 모양의 번짐을 원형 렌즈로). 빈 곳을 누르면 그 자리에서 스캔 물결이 한 번 퍼진다(처음 들어왔을 때는 불꽃에서 한 번).
   그림 = ts/art/hub-th<1~3>-<판>.webp(R 열 · G 윤곽선 · 배경 그림과 같은 자리 — tools/hub-mini/heat.py). 실제 온도가 아니라 연출이라 온도 숫자는 적지 않는다.
   그릴 것이 없으면 그리지 않는다(식고 나면 비용 없음). WebGL 이 없으면 false — 손전등 조명만 남는다 */
'use strict';
window.TSHeat = cv => {
  let gl; try { gl = cv.getContext('webgl', { alpha: true, antialias: false, premultipliedAlpha: true, powerPreference: 'low-power' }); } catch (e) { } if (!gl) return false;
  const N = `float h2(vec2 p){ p=fract(p*vec2(.1031,.1030)); p+=dot(p,p.yx+33.33); return fract((p.x+p.y)*p.x*7.13+p.y*3.7); } float n2(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h2(i),h2(i+vec2(1.,0.)),f.x),mix(h2(i+vec2(0.,1.)),h2(i+vec2(1.,1.)),f.x),f.y); }`;
  const V = 'attribute vec2 a; varying vec2 v; void main(){ v=a*.5+.5; gl_Position=vec4(a,0.,1.); }';
  const prog = f => { const p = gl.createProgram(); for (const [t, s] of [[gl.VERTEX_SHADER, V], [gl.FRAGMENT_SHADER, 'precision highp float; varying vec2 v; ' + f]]) { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(o)); gl.attachShader(p, o); } gl.bindAttribLocation(p, 0, 'a'); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error('link'); const L = {}; for (let i = 0, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i < n; i++) { const k = gl.getActiveUniform(p, i).name; L[k] = gl.getUniformLocation(p, k); } return { p, L }; };
  let sim, fin; try {
    /* 번짐: 앞 장을 살짝 위로 흘리며 식히고(뜨거운 공기처럼), 마우스가 지나간 선을 더한다 */
    sim = prog(`uniform sampler2D X; uniform vec2 S,A,B; uniform float T,R,D,P; ${N}
      void main(){ vec2 p=v*S; vec2 w=vec2(n2(p/(R*.55)+vec2(0.,-T*.8)),n2(p/(R*.55)+vec2(7.,-T*.7)))-.5; float o=texture2D(X,v-(w*vec2(1.5,1.1)+vec2(0.,.42))*R*D*.35/S).r;
        o=max(0.,o*(1.-D*2.1)-D*.16); vec2 q=B-A; float k=clamp(dot(p-A,q)/max(dot(q,q),.001),0.,1.); float d=length(p-A-q*k); gl_FragColor=vec4(max(o,P*smoothstep(R*.98,R*.35,d)),0.,0.,1.); }`);
    fin = prog(`uniform sampler2D X,Y,Z; uniform vec2 S,C; uniform vec4 Ya,Za; uniform float T,K,Q,W,G,E,U,Va; uniform vec3 Vl; ${N}
      vec2 tx(sampler2D s,vec4 r,vec2 p){ vec2 u=(p-r.xy)/r.zw; vec3 c=texture2D(s,clamp(u,0.,1.)).rgb; float o=max(smoothstep(0.,.1,u.x)*smoothstep(1.,.8,u.x),c.b*step(u.x,1.))*step(0.,u.x)*smoothstep(0.,.02,u.y)*smoothstep(1.,.98,u.y); return c.rg*o; }
      vec3 ramp(float h){ vec3 c=mix(vec3(.050,.044,.044),vec3(.38,.105,.035),smoothstep(0.,.30,h)); c=mix(c,vec3(.93,.43,.12),smoothstep(.26,.58,h)); c=mix(c,vec3(1.,.77,.41),smoothstep(.55,.82,h)); return mix(c,vec3(1.,.965,.88),smoothstep(.80,1.,h)); }
      void main(){ vec2 p=vec2(v.x,1.-v.y)*S; float m=texture2D(X,vec2(v.x,v.y)).r; 
        /* 렌즈: 또렷한 원 + 살짝 커 보이는 유리 + 가는 테두리 · 눈금. 지나온 자리는 테두리 없이 부드럽게 사라진다 */
        vec2 lv=p-Vl.xy; float ld=length(lv), ls=(1.-smoothstep(Vl.z-.8,Vl.z+.8,ld))*Va, a=max(smoothstep(.04,.9,m)*.82,ls), rim=0.;
        float line=1.-smoothstep(.5,1.7,abs(ld-Vl.z)), an=abs(fract(atan(lv.y,lv.x)/6.28318*4.+.5)-.5)*Vl.z*1.5708; float tick=(1.-smoothstep(.6,1.6,an))*step(Vl.z-9.,ld)*step(ld,Vl.z);
        float fine=(1.-smoothstep(.4,1.2,abs(ld-Vl.z*.93)))*step(.5,fract(atan(lv.y,lv.x)/6.28318*72.))*.35; rim=max(max(line*.95,tick),fine)*Va;
        vec2 pz=mix(p,Vl.xy+lv*mix(.90,1.,smoothstep(0.,1.,ld/Vl.z)),step(ld,Vl.z)*Va);
        /* 스캔 물결: 앞줄은 가는 빛, 뒤로 열화상이 남았다 사라진다 */
        if(Q>0.){ float d=length(p-C)+(n2(p/120.+T*.4)-.5)*7.; float b=(1.-smoothstep(Q-1.5,Q+1.5,d))*smoothstep(Q-W,Q-W*.35,d)*U; a=max(a,b); rim=max(rim,(exp(-pow((d-Q)/1.5,2.))+exp(-max(0.,Q-d)/26.)*step(d,Q)*.16)*U); }
        if(a+rim<.004){ gl_FragColor=vec4(0.); return; }
        vec2 h=mix(tx(Y,Ya,pz),tx(Z,Za,pz),K); float sw=fract(p.y/S.y*1.-T*.22); float bar=pow(sw,18.)*smoothstep(1.,.93,sw);
        vec3 c=ramp(h.x+bar*.05); c+=vec3(1.,.62,.34)*h.y*(.34+.2*bar); c*=1.-.34*smoothstep(.55,1.,ld/Vl.z)*ls;
        vec2 g=abs(fract(p/G)-.5)*G; float dt=smoothstep(1.5,.6,max(g.x,g.y)); c+=vec3(.95,.52,.24)*dt*.26*(1.-smoothstep(.1,.5,h.x)); c+=vec3(1.,.5,.18)*bar*.10;
        float fd=smoothstep(S.y,S.y-70.,p.y); a*=.97*fd; rim*=fd; vec3 o=c*a+vec3(1.,.80,.58)*rim*.9; gl_FragColor=vec4(o,min(1.,a+rim*.6)); }`);
  } catch (e) { return false; }
  const B = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, B); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
  const set = (w, h, d) => { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); if (d) gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, d); else gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, w, h, 0, gl.RGBA, gl.UNSIGNED_BYTE, null); for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v); return t; };
  let W = 0, H = 0, dp = 1, mw = 0, mh = 0, R = 100, buf = [], tex = {}, rc = {}, lost = false, T = 0, last = 0, hot = 0, ax = -1, ay = -1, nx = 0, ny = 0, put = 0, cur = 0, old = 0, K = 1, vx = 0, vy = 0, va = 0, q = null, box = null, avg = 30, cnt = 0, low = false;
  cv.addEventListener('webglcontextlost', e => { e.preventDefault(); lost = true; cv.style.display = 'none'; });
  const load = (f, u) => { if (tex[f] || lost) return Promise.resolve(); return new Promise(ok => { const im = new Image(); im.onload = () => (im.decode ? im.decode().catch(() => { }) : Promise.resolve()).then(() => { if (!lost) tex[f] = set(0, 0, im); ok(); }); im.onerror = ok; im.src = u; }); };
  const size = (w, h, d, r, big) => { W = w; H = h; rc = r; dp = Math.min(d, w < 1100 ? 1.5 : 1) * (low ? .6 : 1); cv.style.width = w + 'px'; cv.style.height = h + 'px'; cv.width = Math.round(w * dp); cv.height = Math.round(h * dp); R = big; const s = Math.min(1, 300 / Math.max(w, h)); mw = Math.round(w * s); mh = Math.round(h * s);
    buf.forEach(b => { gl.deleteTexture(b.t); gl.deleteFramebuffer(b.f); }); buf = [0, 1].map(() => { const t = set(mw, mh), f = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, t, 0); gl.clearColor(0, 0, 0, 1); gl.clear(gl.COLOR_BUFFER_BIT); return { t, f }; }); gl.bindFramebuffer(gl.FRAMEBUFFER, null); hot = 0; box = null; };
  /* 지금 마우스 자리(없으면 부르지 않는다) */
  const paint = (x, y) => { nx = x; ny = y; if (!put && !(hot > 0)) { ax = x; ay = y; } put = 1; };
  /* o.w = 가는 줄만(저절로 바뀔 때) · o.h = 다 퍼진 뒤 열화상으로 머무는 초 · o.v = 빠르기 */
  let no = 0; const pulse = (x, y, o = {}) => { q = { x, y, t: 0, id: ++no, w: o.w, h: o.h || 0, v: o.v || 1, r: 0, m: Math.max(Math.hypot(x, y), Math.hypot(W - x, y), Math.hypot(x, H - y), Math.hypot(W - x, H - y)) }; };
  const draw = (t, fig) => {
    const dt = Math.min(.05, Math.max(0, (t - last) / 1000)); last = t; if (lost || !W || !buf.length) return;
    if (fig && fig !== cur) { old = cur || fig; cur = fig; K = cur === old ? 1 : 0; } K = Math.min(1, K + dt / .5);
    const y = tex[old] || tex[cur], z = tex[cur]; if (!z) { put = 0; return; } if (put) hot = 1.9; else hot -= dt; const go = hot > 0 || q; if (!go) { if (cv.style.display !== 'none') { cv.style.display = 'none'; const b = buf[0]; for (const o of buf) { gl.bindFramebuffer(gl.FRAMEBUFFER, o.f); gl.clearColor(0, 0, 0, 1); gl.clear(gl.COLOR_BUFFER_BIT); } gl.bindFramebuffer(gl.FRAMEBUFFER, null); box = null; } return; }
    if (put) { if (va < .02) { vx = nx; vy = ny; } const e = 1 - Math.exp(-dt / .055); vx += (nx - vx) * e; vy += (ny - vy) * e; } va += ((put ? 1 : 0) - va) * (1 - Math.exp(-dt / .14)); if (va < .004) va = 0;
    cv.style.display = ''; if (!low) { avg += (dt * 1000 - avg) * .04; if (++cnt > 60 && avg > 58) { low = true; dp *= .6; cv.width = Math.round(W * dp); cv.height = Math.round(H * dp); } } /* 느린 기기에서는 화질을 한 번 낮춘다 */
    T = (T + dt) % 600; gl.disable(gl.BLEND);
    /* 번짐 한 장 */
    gl.useProgram(sim.p); gl.bindFramebuffer(gl.FRAMEBUFFER, buf[1].f); gl.viewport(0, 0, mw, mh); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, buf[0].t); let L = sim.L; gl.uniform1i(L.X, 0); gl.uniform2f(L.S, W, H); gl.uniform2f(L.A, ax, H - ay); gl.uniform2f(L.B, nx, H - ny); gl.uniform1f(L.T, T); gl.uniform1f(L.R, R); gl.uniform1f(L.D, dt); gl.uniform1f(L.P, put); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); buf.reverse(); ax = nx; ay = ny;
    /* 그릴 자리만 — 최근에 지나간 곳 둘레(물결이 퍼질 때는 전체) */
    if (put) { const p = [nx - R * 1.6, ny - R * 2.4, nx + R * 1.6, ny + R * 1.6]; box = box ? [Math.min(p[0], box[0] + (p[0] - box[0]) * dt * .7), Math.min(p[1], box[1] + (p[1] - box[1]) * dt * .7), Math.max(p[2], box[2] + (p[2] - box[2]) * dt * .7), Math.max(p[3], box[3] + (p[3] - box[3]) * dt * .7)] : p; }
    gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, cv.width, cv.height); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); if (!q && box) { const x0 = Math.max(0, box[0]), y0 = Math.max(0, box[1]), x1 = Math.min(W, box[2]), y1 = Math.min(H, box[3]); gl.enable(gl.SCISSOR_TEST); gl.scissor(x0 * dp | 0, (H - y1) * dp | 0, Math.max(0, Math.ceil((x1 - x0) * dp)), Math.max(0, Math.ceil((y1 - y0) * dp))); }
    gl.useProgram(fin.p); L = fin.L; [[buf[0].t, L.X], [y, L.Y], [z, L.Z]].forEach(([e, l], i) => { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, e); gl.uniform1i(l, i); });
    gl.uniform2f(L.S, W, H); gl.uniform4f(L.Ya, ...rc[tex[old] ? old : cur]); gl.uniform4f(L.Za, ...rc[cur]); gl.uniform1f(L.T, T); gl.uniform3f(L.Vl, vx, vy, R); gl.uniform1f(L.Va, va); gl.uniform1f(L.K, K); gl.uniform1f(L.G, W < 700 ? 20 : 28); gl.uniform1f(L.E, W < 1100 ? .8 : 1);
    let r = 0, u = 0; if (q) { q.t += dt / 1.7 * q.v; const e = 1 - Math.pow(1 - Math.min(1, q.t), 1.7); r = e * (q.m + H * .1); q.r = r; const z1 = q.h ? 1 + q.h * q.v / 1.7 : 1; u = Math.min(1, q.t * 8) * Math.min(1, (z1 - q.t) * 3.2) * (q.w ? .6 : 1); if (q.t >= z1) { q = null; r = 0; } else gl.uniform2f(L.C, q.x, q.y); } gl.uniform1f(L.Q, r); gl.uniform1f(L.W, q && q.h ? r * 4 : q && q.w ? 34 : H * .62); gl.uniform1f(L.U, Math.max(0, u));
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); gl.disable(gl.SCISSOR_TEST); put = 0;
  };
  return { size, load, paint, pulse, draw, get wave() { return q; } };
};
