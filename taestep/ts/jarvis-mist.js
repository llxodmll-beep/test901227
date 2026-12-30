/* TAESTEP 메인의 안개 · 기운(2026-12-30 사용자 요청 「자비스와 신비로운 느낌을 좀 더 가미」). 부르는 곳은 jarvis.js 의 frame().
   · 안개: 원판 바닥에 낮게 깔려 천천히 감돈다. 자비스 불꽃과 맨 앞 메뉴의 불빛을 머금고, 마우스 · 손가락이 지나가면 갈라졌다 다시 찬다. 대답할 때 물결이 퍼지고, 듣는 동안 자비스 쪽으로 모인다
   · 기운: 자비스에서 내려와 원판의 둘레를 타고 맨 앞 메뉴로 이어지는 가는 빛 세 가닥. 메뉴가 바뀌면 빛이 한 번 흘러가 닿고, 닿은 메뉴의 둘레 안개가 밝아진다(장식이 아니라 「자비스가 이 메뉴를 짚었다」는 뜻)
   · 자리: 인물 위 · 앞쪽 물건 아래(z 51). 글자 뒤로만 지나가고 아래 단축 줄에는 닿지 않는다. 안개는 작은 판에 그려 늘려 붙인다. 느리면 스스로 옅게 줄이고, WebGL 이 없으면 false */
'use strict';
window.TSMist = cv => {
  let gl; try { gl = cv.getContext('webgl', { alpha: true, antialias: false, premultipliedAlpha: true, powerPreference: 'low-power' }); } catch (e) { } if (!gl) return false;
  const mk = (v, f) => { const p = gl.createProgram(); for (const [t, s] of [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]]) { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(o)); gl.attachShader(p, o); } gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error('link'); const c = {}; return { p, u: n => c[n] === undefined ? c[n] = gl.getUniformLocation(p, n) : c[n] }; };
  let fog, tex, rib; try {
    /* C = 원판 가운데 · 반지름(그림판 px), A = 자비스 자리, K = 손길 자리 + 세기 */
    fog = mk('attribute vec2 a; varying vec2 v; void main(){ v=vec2(a.x*.5+.5,.5-a.y*.5); gl_Position=vec4(a,0.,1.); }', `precision highp float; varying vec2 v; uniform vec2 Z; uniform vec4 C; uniform vec3 A,K,J; uniform float T,O,E,M,Q,Y;
      float h(vec2 p){ p=fract(p*vec2(.1031,.1030)); p+=dot(p,p.yx+33.33); return fract((p.x+p.y)*p.x*7.13+p.y*3.7); }
      float n(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1.,0.)),f.x),mix(h(i+vec2(0.,1.)),h(i+vec2(1.,1.)),f.x),f.y); }
      float fb(vec2 p){ float a=.5,s=0.; for(int i=0;i<4;i++){ s+=a*n(p); p=mat2(1.6,1.2,-1.2,1.6)*p+3.1; a*=.5; } return s/.9375; }
      float f2(vec2 p){ return n(p)*.66+n(mat2(1.6,1.2,-1.2,1.6)*p+3.1)*.34; }
      void main(){ vec2 s=v*Z; float den=0.,lit=0.; 
        for(int i=0;i<3;i++){ float k=float(i); vec2 q=vec2((s.x-C.x)/C.z,(s.y+k*C.w*.62-C.y-C.w*.12)/(C.w*1.32)); float r=length(q);
          vec2 d=q-K.xy; d.y*=.8; float g=exp(-dot(d,d)*(20.-k*3.))*K.z; vec2 d2=q-J.xy; float g2=exp(-dot(d2,d2)*13.)*J.z; q+=d*g*1.1+d2*g2*.5;
          float w=T*(.055+k*.018)*(1.-r*.35)+Q*.5*exp(-r*1.4); vec2 z=mat2(cos(w),-sin(w),sin(w),cos(w))*q; z=z*vec2(2.1,2.1)+k*7.3;
          vec2 b=vec2(f2(z*1.1+vec2(T*.05,0.)),f2(z*1.1+vec2(4.7,-T*.06))); float f=fb(z+b*1.9-vec2(0.,T*.035*(1.+k)));
          float x=smoothstep(.30+k*.05,.74,f+(b.x-.5)*.35)*smoothstep(1.52,.45+k*.1,r)*(1.-.92*g)*(1.-.55*g2); x*=1.+M*.55*sin(r*15.-T*7.)*smoothstep(1.2,.2,r); den+=x*(.74-k*.15); lit+=x*(.15+b.y*1.35)*(.70-k*.12); 
        }
        float ed=smoothstep(0.,.45,v.y)*smoothstep(1.,.84,v.y)*smoothstep(0.,.08,v.x)*smoothstep(1.,.92,v.x);
        vec2 f=vec2((s.x-C.x)/C.z,(s.y-C.y-C.w)/C.w); float lamp=exp(-(f.x*f.x*11.+f.y*f.y*.55)); vec2 a=(s-A.xy)/A.z; float orb=exp(-dot(a,a)*1.15); float fl=.86+.14*sin(T*2.3+sin(T*5.1))+E*.25;
        vec3 c=vec3(.56,.54,.52)*(.50+lit*.85)+vec3(1.,.42,.09)*(lamp*(.30+Y*.75)+orb*.78*fl)*(.30+lit);
        float al=clamp(den*(.72+lamp*.15+orb*.30),0.,.80)*ed*O; gl_FragColor=vec4(c*al,al); }`);
    tex = mk('attribute vec2 a; varying vec2 v; void main(){ v=a*.5+.5; gl_Position=vec4(a,0.,1.); }', 'precision mediump float; varying vec2 v; uniform sampler2D X; void main(){ gl_FragColor=texture2D(X,v); }');
    rib = mk('attribute vec4 a; uniform vec2 Z; varying vec2 v; void main(){ v=a.zw; gl_Position=vec4(a.x/Z.x*2.-1.,1.-a.y/Z.y*2.,0.,1.); }', `precision highp float; varying vec2 v; uniform float T,O,H,E,G,N;
      void main(){ float u=v.x,e=1.-abs(v.y); e=G>.5?pow(e,2.2)*.34:smoothstep(0.,.75,e); float p=.5+.5*cos(6.2831853*(u*1.6-T*.17+N*.37)); float a=.30+.80*p*p*p*p*p*p; float d=u-H; a+=(d<0.?exp(d*5.5):exp(-d*42.))*1.35*step(-.5,H)*smoothstep(1.6,1.,H); 
      a*=smoothstep(0.,.13,u)*smoothstep(1.02,.90,u)*O*(.8+E*.7)*e*(1.-N*.22); vec3 c=mix(vec3(.94,.45,.16),vec3(1.,.86,.66),clamp(a*1.1,0.,1.)); gl_FragColor=vec4(c*a,a*.35); }`);
  } catch (e) { return false; }
  const quad = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, quad); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
  const SEG = 72, buf = gl.createBuffer(), D3 = new Float32Array((SEG + 1) * 2 * 4), tx = gl.createTexture(), fb = gl.createFramebuffer();
  let d = 1, w = 0, h = 0, tw = 0, th = 0, G = null, x0 = 0, y0 = 0, T = 0, last = 0, en = .1, M = 0, Q = 0, Y = 0, H = 9, sent = -1, k1 = [0, 0, 0], k2 = [0, 0, 0], slow = 16, lvl = 0, chk = 0, lost = false, ref = null;
  cv.addEventListener('webglcontextlost', e => { e.preventDefault(); lost = true; cv.style.visibility = 'hidden'; });
  const plate = () => { const s = [.20, .16, .12][lvl]; tw = Math.max(64, Math.min(320, Math.round(w * s))); th = Math.max(24, Math.round(tw * h / w)); gl.bindTexture(gl.TEXTURE_2D, tx); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, tw, th, 0, gl.RGBA, gl.UNSIGNED_BYTE, null); for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v); gl.bindFramebuffer(gl.FRAMEBUFFER, fb); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, tx, 0); gl.bindFramebuffer(gl.FRAMEBUFFER, null); };
  /* L = jarvis.js 의 자리표 */
  const size = (W, HH, D, L) => { G = L; const top = L.ai ? Math.min(L.cy - L.ry * 3.4, L.ai[1] + L.ai[2] * .3) : L.cy - L.ry * 3.4; y0 = Math.max(0, Math.floor(top)); const y1 = Math.min(HH, Math.ceil(L.cy + L.ry * 1.9)); x0 = 0; w = W; h = y1 - y0; d = Math.min(D, w > 1500 ? 1 : 1.5) * [1, .7, .5][lvl]; cv.width = Math.round(w * d); cv.height = Math.round(h * d); cv.style.cssText = `left:0;top:${y0}px;width:${w}px;height:${h}px`; plate();
    /* 기운이 지나는 길: 자비스 아래 끝 → 원판 둘레 → 맨 앞 */
    ref = null; if (L.ai) { const [ax, ay, ad] = L.ai, a0 = Math.asin(Math.max(-.8, Math.min(.8, (ax - L.cx) / L.rx))), P = [], n = 26, m = SEG - n, sx = ax, sy = ay + ad * .40, ex = L.cx + Math.sin(a0) * L.rx, ey = L.cy + Math.cos(a0) * L.ry, tx1 = Math.cos(a0) * L.rx, ty1 = -Math.sin(a0) * L.ry, tl = Math.hypot(tx1, ty1) || 1, g = Math.max(30, ey - sy) * .8;
      for (let i = 0; i < n; i++) { const t = i / n, q = 1 - t, c1 = [Math.min(W - 14, sx + (ex - sx) * .1 + g * .35), sy + g * .75], c2 = [Math.min(W - 14, ex + tx1 / tl * g * .8), ey + ty1 / tl * g * .8]; P.push([q * q * q * sx + 3 * q * q * t * c1[0] + 3 * q * t * t * c2[0] + t * t * t * ex, q * q * q * sy + 3 * q * q * t * c1[1] + 3 * q * t * t * c2[1] + t * t * t * ey]); }
      for (let i = 0; i <= m; i++) { const a = a0 * (1 - i / m); P.push([L.cx + Math.sin(a) * L.rx, L.cy + Math.cos(a) * L.ry]); } ref = P; } };
  const at = (P, n, c, s, o) => { const l = gl.getAttribLocation(P.p, n); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, c, gl.FLOAT, false, s * 4, o * 4); };
  const band = (k, wd) => { const P = ref; for (let i = 0; i <= SEG; i++) { const u = i / SEG, a = P[Math.max(0, i - 1)], b = P[Math.min(SEG, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, nx = -(b[1] - a[1]) / l, ny = (b[0] - a[0]) / l, env = Math.sin(Math.min(1, u * 1.05) * Math.PI) * G.s * .17, s = env * Math.sin(u * (7 + k * 2.3) - T * (.9 + k * .23) + k * 2.1); const x = Math.min(w - 4, P[i][0] + nx * s), y = P[i][1] + ny * s - y0;
      D3.set([x + nx * wd, y + ny * wd, u, 1, x - nx * wd, y - ny * wd, u, -1], i * 8); } gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.bufferData(gl.ARRAY_BUFFER, D3, gl.DYNAMIC_DRAW); at(rib, 'a', 4, 4, 0); gl.drawArrays(gl.TRIANGLE_STRIP, 0, (SEG + 1) * 2); };
  /* o = 켜진 정도, pt = 손길 자리(화면 px) 또는 null, front = 맨 앞 메뉴, e = 기운, mode */
  const draw = (t, { o = 1, pt = null, front = 0, e = .12, mode = '' }) => { if (lost || !w || !G) return; const dt = Math.min(100, Math.max(0, t - last)); last = t; const s = dt / 1000, q = Math.min(1, s * 5); T = (T + s) % 3600;
    if (dt > 0) slow += (dt - slow) * .03; if (t > 5000 && t - chk > 2500) { chk = t; if (slow > 24 && lvl < 2) { lvl++; d *= .7; cv.width = Math.round(w * d); cv.height = Math.round(h * d); plate(); } /* 느리면 붙이는 판도 줄인다 — 안개는 흐릿해서 차이가 거의 안 보인다 */ }
    en += (Math.min(1, e) - en) * q; M += ((mode === 'say' ? 1 : 0) - M) * q * .6; Q += ((mode === 'ear' ? 1 : 0) - Q) * q * .3;
    if (front !== sent) { if (sent >= 0 || o > .9) { H = 0; } sent = front; } if (H < 1.6) { H += s * 1.05; } Y += ((H > .9 && H < 1.5 ? 1 : .12) - Y) * Math.min(1, s * (H > .9 && H < 1.5 ? 7 : 1.6));
    const u = pt ? [(pt[0] - G.cx) / G.rx, (pt[1] - G.cy) / (G.ry * 1.25)] : null; for (const [k, a, b] of [[k1, 9, 2.2], [k2, 2.2, 1]]) { if (u) { if (k[2] < .02) { k[0] = u[0]; k[1] = u[1]; } const f = Math.min(1, s * a); k[0] += (u[0] - k[0]) * f; k[1] += (u[1] - k[1]) * f; } k[2] += ((u ? 1 : 0) - k[2]) * Math.min(1, s * (u ? 4 : b)); }
    gl.disable(gl.BLEND); /* 안개도 매 장 그린다 — 한 장씩 걸러 그리면 화면 절반이 빠진 채 나온 일이 있었다(2026-12-30) */ gl.bindFramebuffer(gl.FRAMEBUFFER, fb); gl.viewport(0, 0, tw, th); gl.useProgram(fog.p); const U = fog.u; gl.uniform2f(U('Z'), w, h); gl.uniform4f(U('C'), G.cx, G.cy - y0, G.rx, G.ry); const ai = G.ai || [-9999, -9999, 1]; gl.uniform3f(U('A'), ai[0], ai[1] + ai[2] * .5 - y0, ai[2] * .62); gl.uniform3f(U('K'), ...k1); gl.uniform3f(U('J'), ...k2); for (const [k, v] of [['T', T], ['O', o], ['E', en], ['M', M], ['Q', Q], ['Y', Y]]) gl.uniform1f(U(k), v); gl.bindBuffer(gl.ARRAY_BUFFER, quad); at(fog, 'a', 2, 2, 0); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, cv.width, cv.height); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.useProgram(tex.p); gl.bindTexture(gl.TEXTURE_2D, tx); at(tex, 'a', 2, 2, 0); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    if (ref) { gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.useProgram(rib.p); const R = rib.u; gl.uniform2f(R('Z'), w, h); gl.uniform1f(R('T'), T); gl.uniform1f(R('O'), o * o); gl.uniform1f(R('H'), H > 1.55 ? 9 : H); gl.uniform1f(R('E'), en); for (let k = 0; k < 3; k++) { gl.uniform1f(R('N'), k); if (!lvl) { gl.uniform1f(R('G'), 1); band(k, 13); } gl.uniform1f(R('G'), 0); band(k, k ? 1.3 : 2); } } };
  return { size, draw, get level() { return lvl; } };
};
