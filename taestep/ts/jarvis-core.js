/* TAESTEP 메인 오른쪽 위의 자비스(2026-12-25 사용자 요청 「우측상단에 정말 고퀄리티 자비스」)
   WebGL 로 그때그때 그린다(그림 파일 없음). 소방용(사용자 요청): 안에서부터 — 살아 있는 불꽃 · 회로 껍질 세 겹 · 오르는 불티 · 소방호스 결합구 모양 고리 · 천천히 도는 경광등 빛줄기.
   듣는 동안에는 안으로 모이고 말하는 동안에는 물결친다(en · mode 는 jarvis.js 가 준다). 뜻 없는 숫자 · 글자는 없다.
   느린 기기에서는 스스로 가볍게 바꾼다(또렷함 → 번짐, 장면은 건너뛰지 않는다). WebGL 이 없으면 false 를 돌려주고 자리를 비운다 */
'use strict';
window.TSCore = cv => {
  let gl; try { gl = cv.getContext('webgl', { alpha: true, antialias: true, premultipliedAlpha: true, powerPreference: 'low-power' }); } catch (e) { } if (!gl) return false;
  const sh = (t, s) => { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(o)); return o; };
  const prog = (v, f) => { const p = gl.createProgram(); gl.attachShader(p, sh(gl.VERTEX_SHADER, v)); gl.attachShader(p, sh(gl.FRAGMENT_SHADER, f)); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error('link'); const L = {}; for (let i = 0, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i < n; i++) { const k = gl.getActiveUniform(p, i).name; L[k] = gl.getUniformLocation(p, k); } return { p, L }; };
  const PAD = 1.2; /* 말할 때 고리가 물결쳐 커져도 잘리지 않게 그림판을 자리보다 크게 둔다(jarvis.css 의 .jv-ai canvas 와 같은 값) */
  const COM = `precision highp float; uniform float T,P1,E,O,S,M; uniform vec2 V,W;
    vec3 rot(vec3 p, vec3 k, float a){ float c=cos(a),s=sin(a); return p*c+cross(k,p)*s+k*dot(k,p)*(1.-c); }
    vec3 place(vec3 p, vec4 ax, float sd){ vec3 q=rot(p,ax.xyz,P1*ax.w); float r=length(q); vec3 n=q/max(r,.001);
      float w=sin(n.y*7.+T*5.+sd*2.)*cos(n.x*5.-T*3.6); q*=1.+w*E*M*.13-(1.-M)*E*.1*step(.5,r)+(1.-O)*(1.2+sd*2.4);
      q=rot(q,normalize(vec3(.12,1.,.05)),T*.16); q=rot(q,vec3(1.,0.,0.),.36+sin(T*.21)*.1-W.y*.26); return rot(q,vec3(0.,1.,0.),W.x*.42); }
    vec4 proj(vec3 q){ float z=3.4-q.z; return vec4(q.xy*2.98/z,0.,1.)*vec4(vec2(.94/${PAD}),1.,1.); }`;
  const HOT = `vec3 hot(float v){ return mix(vec3(.86,.34,.08),mix(vec3(1.,.6,.24),vec3(1.,.93,.82),smoothstep(.55,1.25,v)),smoothstep(.05,.6,v)); }`;
  let lineP, dotP, coreP, texP; try {
    lineP = prog(`attribute vec3 a,b; attribute vec4 ax; attribute vec4 m; attribute vec2 sd; varying vec4 vm; varying float vz,ve,vf; ${COM} uniform float G;
      void main(){ vec3 p=place(a,ax,sd.y),q=place(b,ax,sd.y); vec4 P=proj(p),Q=proj(q); vec2 d=(Q.xy-P.xy)*V; d=length(d)>.0001?normalize(d):vec2(1.,0.); vec2 n=vec2(-d.y,d.x); float w=m.y*S*G; P.xy+=n*sd.x*w/V; vz=smoothstep(-1.1,1.1,p.z); ve=sd.x; vm=m; vf=m.z<2.?mix(.34,1.,smoothstep(.22,.66,length(P.xy*${PAD}*vec2(1.25,.8)))):1.; gl_Position=P; }`,
      `precision highp float; varying vec4 vm; varying float vz,ve,vf; uniform float T,P2,E,O,G; ${HOT} float pulse(float x,float n){ return pow(.5+.5*cos(6.2831853*x),n); }
      void main(){ float u=vm.x,k=vm.z,sd=vm.w,a; float edge=G>1.5?pow(1.-abs(ve),2.2):smoothstep(1.,.45,abs(ve));
        if(k<.5){ a=.30+pulse(u-P2*(.10+sd*.22)+sd*7.,12.)*1.35; a*=smoothstep(0.,.22,u)*smoothstep(1.,.78,u); a*=.72+.28*sin(T*(1.+sd*3.)+sd*40.); }
        else if(k<1.5){ a=.05+pulse(u-P2*(.35+sd*.5)+sd*9.,18.)*1.7; }
        else if(k>4.5){ a=.46; } else if(k>3.5){ a=.72+.5*pulse(u*2.-T*.2,8.); }
        else if(k<2.5){ float c=fract(u*120.); a=(step(.5,c)*.75+.12)*(.55+.45*step(.35,fract(u*3.+T*.02))); }
        else { a=.46+.30*pulse(u*2.-T*.06,1.)+.62*pulse(u*2.-T*.16,10.); }
        a*=mix(.2,1.18,vz)*(1.12+E*.8)*O*vf; if(G>1.5)a*=.21; vec3 c=hot(a*.95+E*.12)*a*edge; gl_FragColor=vec4(c,max(c.r,max(c.g,c.b))*.55); }`);
    dotP = prog(`attribute vec3 a; attribute vec4 ax; attribute vec2 sd; varying float vz,vs; ${COM} void main(){ vec3 p; float z=1.; if(ax.w>50.){ float l=fract(a.y+P1*(.10+a.z*.16)); float q=.05+l*(.16+a.z*.42); p=vec3(cos(a.x+l*2.2+sin(T*.7+a.x)*.4)*q,-.25+l*1.3,sin(a.x+l*2.2)*q); z=smoothstep(0.,.08,l)*pow(1.-l,1.3)*1.7; } else p=place(a,ax,sd.y);
      gl_Position=proj(p); vz=smoothstep(-1.1,1.1,p.z)*z; vs=.55+.45*sin(T*(.8+sd.y*3.)+sd.y*60.); gl_PointSize=max(1.,sd.x*S*(.55+vz*.8)*(1.+E*.5)); }`,
      `precision highp float; varying float vz,vs; uniform float O,E; ${HOT} void main(){ float d=length(gl_PointCoord-.5)*2.; float a=smoothstep(1.,.1,d)*mix(.1,1.2,vz)*vs*O*(1.+E*.6); vec3 c=hot(a)*a; gl_FragColor=vec4(c,max(c.r,max(c.g,c.b))*.55); }`);
    coreP = prog(`attribute vec2 a; varying vec2 v; void main(){ v=a*${PAD}; gl_Position=vec4(a,0.,1.); }`,
      `precision highp float; varying vec2 v; uniform float T,E,O,M; uniform vec2 W; ${HOT}
      float h2(vec2 p){ p=fract(p*vec2(.1031,.1030)); p+=dot(p,p.yx+33.33); return fract((p.x+p.y)*p.x*7.13+p.y*3.7); } float n2(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*f*(f*(f*6.-15.)+10.); return mix(mix(h2(i),h2(i+vec2(1.,0.)),f.x),mix(h2(i+vec2(0.,1.)),h2(i+vec2(1.,1.)),f.x),f.y); }
      float fb(vec2 p){ float a=.5,s=0.; for(int i=0;i<4;i++){ s+=a*n2(p); p=mat2(1.6,1.2,-1.2,1.6)*p; a*=.5; } return s/.9375; }
      void main(){ float r=length(v); vec3 c=vec3(1.,.44,.12)*exp(-r*2.7)*(.42+E*.4);
        /* 경광등: 두 갈래 빛이 돌고, 이쪽을 볼 때 밝아진다 */
        for(int i=0;i<2;i++){ float a=T*.95+float(i)*3.14159; float sx=sin(a),cz=cos(a); vec2 q=vec2(v.x*sign(sx),v.y+.02+v.x*sx*.10); float w=.035+q.x*.36; float b=smoothstep(w,0.,abs(q.y))*smoothstep(.02,.22,q.x)*abs(sx)*(.5+.5*cz*.8); c+=vec3(1.,.52,.18)*b*exp(-r*1.25)*(.62+E*.35); c+=vec3(1.,.6,.26)*pow(max(cz,0.),6.)*exp(-r*4.2)*.32; }
        /* 불꽃: 일그러뜨린 잡음을 위로 흘려 혀가 말려 오르고 끝이 끊겨 나간다. 뒤 · 앞 두 겹, 색은 온도 순서(검붉음 → 주황 → 노랑 → 흰빛) */
        float gust=1.+E*mix(.08,.22+.16*sin(T*8.),M); vec2 f=vec2(v.x,(v.y+.62)/(1.44*gust));
        if(abs(f.x)<.8&&f.y>-.06&&f.y<1.1){ vec3 fl=vec3(0.); float up=clamp(f.y,0.,1.);
          for(int i=0;i<2;i++){ float k=float(i),t=T*(1.05+k*.35)+k*37.; vec2 q=vec2(f.x*(3.1+k*.9),f.y*(2.5+k*.6));
            vec2 wv=vec2(fb(q*.9+vec2(k*5.,-t*.9)),fb(q*.9+vec2(9.2,-t*1.05)))-.5; q+=wv*(.5+up*1.7); float n=fb(vec2(q.x*1.25,q.y-t*1.75)); float m=fb(vec2(q.x*2.9+4.,q.y*1.5-t*2.9));
            float x=f.x-W.x*.24*up*up+(wv.x*.34+sin(t*1.3+f.y*4.)*.03)*up; float w=(.40-k*.07)*pow(max(0.,f.y+.05),.34)*pow(max(0.,1.03-f.y),.72)*1.72; float e=1.-abs(x)/max(w,.001);
            float h=e*1.05+(n-.52)*(1.1+up*2.5)+(m-.5)*(.45+up*.7)-up*.36; h*=smoothstep(-.05,.07,f.y);
            float a=smoothstep(.02,.40,h); float tt=clamp(h*.95+.04-up*up*.62,0.,1.25); vec3 z=mix(vec3(.30,.03,.0),vec3(.90,.20,.02),smoothstep(.02,.32,tt)); z=mix(z,vec3(1.,.47,.08),smoothstep(.28,.56,tt)); z=mix(z,vec3(1.,.74,.27),smoothstep(.55,.86,tt)); z=mix(z,vec3(1.,.95,.78),smoothstep(.86,1.18,tt));
            z*=a*(.72+.5*m); fl=k<.5?z*vec3(.78,.42,.22):mix(fl,z,a*.86); }
          c=mix(c,c*.35,clamp(max(fl.r,fl.g)*1.4,0.,1.))+fl*(1.+E*.35); }
        c*=O*smoothstep(1.,.6,r); gl_FragColor=vec4(c,max(c.r,max(c.g,c.b))*.6); }`);
    texP = prog(`attribute vec2 a; varying vec2 v; void main(){ v=a*.5+.5; gl_Position=vec4(a,0.,1.); }`, `precision mediump float; varying vec2 v; uniform sampler2D X; void main(){ gl_FragColor=texture2D(X,v); }`);
  } catch (e) { return false; }
  /* 불꽃과 번진 빛은 부드러운 그림이라 작은 판에 그려 늘려 붙인다 — 계산량이 넷 중 하나로 줄어 움직임이 끊기지 않는다 */
  const tex = gl.createTexture(), fbo = gl.createFramebuffer(); let tn = 0;
  const plate = n => { if (n === tn) return; tn = n; gl.bindTexture(gl.TEXTURE_2D, tex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, n, n, 0, gl.RGBA, gl.UNSIGNED_BYTE, null); for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v); gl.bindFramebuffer(gl.FRAMEBUFFER, fbo); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, tex, 0); gl.bindFramebuffer(gl.FRAMEBUFFER, null); };
  /* ── 모양 ── 같은 모양이 나오게 씨앗을 고정한다 */
  let s = 20261225; const R = () => (s = (s * 16807) % 2147483647) / 2147483647, TAU = 6.283185, norm = v => { const l = Math.hypot(...v) || 1; return v.map(x => x / l); }, cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const AX = [[0, 1, 0], [1, .25, 0], [.2, .3, 1], [.7, .7, 0], [-.6, .7, .4]].map(norm), LN = [], DT = [];
  const strip = (pts, ax, w, k) => { const sd = R(); for (let i = 0; i < pts.length - 1; i++) { const a = pts[i], b = pts[i + 1], c = pts[i + 2] || b.map((x, j) => 2 * x - a[j]), n = pts.length - 1, u0 = i / n, u1 = (i + 1) / n; const P = (p, q, u, e) => LN.push(...p, ...q, ...ax, u, w, k, sd, e, sd); P(a, b, u0, -1); P(a, b, u0, 1); P(b, c, u1, -1); P(b, c, u1, -1); P(a, b, u0, 1); P(b, c, u1, 1); } };
  const arc = (n, r, lat, t0, len, sp, w, k, seg) => { const u = norm(cross(n, Math.abs(n[1]) > .9 ? [1, 0, 0] : [0, 1, 0])), v = cross(n, u), rr = Math.cos(lat) * r, h = Math.sin(lat) * r, l = []; for (let i = 0; i <= seg; i++) { const e = t0 + len * i / seg; l.push([0, 1, 2].map(j => u[j] * Math.cos(e) * rr + v[j] * Math.sin(e) * rr + n[j] * h)); } strip(l, [...n, sp], w, k); return l; };
  [[.50, 26, .30], [.68, 84, -.17], [.88, 128, .11]].forEach(([r, n, sp], q) => { for (let i = 0; i < n; i++) { const a = AX[(R() * 5) | 0], lat = (Math.round((R() - .5) * 13) / 13) * 2.4, len = .25 + Math.pow(R(), 2) * 3.4, r2 = r + (R() - .5) * .07; if (Math.abs(lat) > 1.35) continue; const l = arc(a, r2, lat, R() * TAU, len, sp * (.6 + R() * .8) * (R() < .5 ? -1 : 1), .0032 + R() * .0032, 0, 8 + (len * 9 | 0)); if (q && R() < .45) { const e = l[l.length - 1], o = 1 + .05 + R() * .08; strip([e, e.map(x => x * o)], [...a, 0], .004, 0); } } });
  for (let i = 0; i < 70; i++) { const y = R() * 2 - 1, e = R() * TAU, c = Math.sqrt(1 - y * y), d = [c * Math.cos(e), y, c * Math.sin(e)], l = []; for (let k = 0; k <= 6; k++) { const r = .42 + (.46 + R() * .02) * k / 6; l.push(d.map(x => x * r)); } strip(l, [0, 1, 0, .11], .0036, 1); }
  /* 바깥: 소방호스 결합구 — 테두리 두 줄 + 미끄럼막이 골 + 맞물림 돌기 여섯, 그 밖으로 굵은 고리 · 가는 고리 */
  const ring = (n, r, sp) => { n = norm(n); const u = norm(cross(n, Math.abs(n[1]) > .9 ? [1, 0, 0] : [0, 1, 0])), v = cross(n, u), ax = [...n, sp], at3 = (e, q, h) => [0, 1, 2].map(j => (u[j] * Math.cos(e) + v[j] * Math.sin(e)) * q + n[j] * h);
    for (const [q, h, w] of [[r, .075, .011], [r, -.075, .011], [r * .955, .075, .005], [r * .955, -.075, .005]]) arc(n, Math.hypot(q, h), Math.atan2(h, q), 0, TAU, sp, w, 4, 150);
    for (let i = 0; i < 132; i++) { const e = i / 132 * TAU; strip([at3(e, r, -.06), at3(e, r, .06)], ax, .006, 5); }
    for (let i = 0; i < 6; i++) { const e = i / 6 * TAU, b = .085, o = r * 1.075, P = [[e - b, r], [e - b, o], [e - b / 3, o], [e + b / 3, o], [e + b, o], [e + b, r]]; for (const h of [.055, -.055]) strip(P.map(([a, q]) => at3(a, q, h)), ax, .011, 4); for (const a of [e - b, e + b]) strip([at3(a, o, -.055), at3(a, o, .055)], ax, .011, 4); } };
  ring([.26, 1, .1], 1.03, .16); arc(norm([-.55, 1, .35]), 1.13, 0, 0, TAU, -.16, .014, 3, 150); arc(norm([1, .35, .2]), 1.0, 0, 0, TAU, .13, .005, 3, 140);
  for (let i = 0; i < 3400; i++) { const q = R(), r = q < .1 ? .50 : q < .5 ? .68 : .89, a = AX[(R() * 5) | 0]; let p; if (R() < .55) { const lat = Math.round((R() - .5) * 15) / 15 * 2.5, e = R() * TAU, u = norm(cross(a, Math.abs(a[1]) > .9 ? [1, 0, 0] : [0, 1, 0])), v = cross(a, u); p = [0, 1, 2].map(j => (u[j] * Math.cos(e) + v[j] * Math.sin(e)) * Math.cos(lat) * r + a[j] * Math.sin(lat) * r); } else { const y = R() * 2 - 1, e = R() * TAU, c = Math.sqrt(1 - y * y), o = r * (.97 + R() * .1); p = [c * Math.cos(e) * o, y * o, c * Math.sin(e) * o]; } DT.push(...p, ...a, (r < .5 ? .22 : r < .7 ? -.14 : .09), .006 + Math.pow(R(), 5) * .022, R()); }
  /* 불티: 불꽃에서 올라 껍질 밖으로 흩어진다(ax.w = 99) */
  for (let i = 0; i < 260; i++) DT.push(R() * TAU, R(), R(), 0, 1, 0, 99, .012 + Math.pow(R(), 3) * .03, R());
  const buf = d => { const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(d), gl.STATIC_DRAW); return b; }, B1 = buf(LN), B2 = buf(DT), B3 = buf([-1, -1, 1, -1, -1, 1, 1, 1]);
  const at = (P, n, c, st, off) => { const l = gl.getAttribLocation(P.p, n); if (l < 0) return; gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, c, gl.FLOAT, false, st * 4, off * 4); };
  let wx = 0, wy = 0, px = 0, dpr = 1, lvl = 0, slow = 16, last = 0, lost = false, T = 0, P1 = 0, P2 = 0, M = 0, e = .12, ck = 0, was = 0, stop = false; cv.addEventListener('webglcontextlost', e => { e.preventDefault(); lost = true; cv.style.visibility = 'hidden'; });
  const size = (p, d) => { px = p; dpr = d; const n = Math.round(p * PAD * [d, Math.min(d, 1.25), 1, .8][lvl]); if (cv.width !== n || cv.height !== n) { cv.width = n; cv.height = n; } /* 높이도 함께 본다 — 그림판의 처음 크기가 300×150 이라 폭만 보면 폭이 300 인 휴대전화에서 위아래로 늘어나 잘린다 */ };
  /* 느리면(초당 45장 아래) 한 단계씩 가볍게. 장면을 건너뛰지는 않는다(끊겨 보인다). 가볍게 해도 빨라지지 않으면 원래대로 두고 그만둔다(초당 30장짜리 화면 등) */
  const tune = (t, dt) => { slow += (dt - slow) * .04; if (stop || t < 4000) return; if (was) { if (t - ck < 2500) return; if (slow > was * .9) { lvl--; stop = true; size(px, dpr); } was = 0; ck = t; return; } if (slow > 22 && lvl < 3 && t - ck > 1500) { was = slow; lvl++; ck = t; size(px, dpr); } };
  const draw = (t, en, say, o, lx = 0, ly = 0) => { wx = lx; wy = ly; /* 마우스 쪽으로 기우는 만큼(jarvis-focus.js) */ if (lost || !px) return; const dt = t - last; last = t; if (dt > 0 && dt < 400) tune(t, dt);
    /* 빨라지고 느려지는 것은 지나온 시간에 곱하지 않고 매 장 더해 간다 — 곱하면 말하거나 누를 때 고리가 한 번에 튄다 */
    const d = Math.min(.1, Math.max(0, dt / 1000)), k = Math.min(1, d * 5); e += (Math.min(1, en) - e) * k; T = (T + d) % 3600; P1 = (P1 + d * (1 + e * .9)) % 3600; P2 = (P2 + d * (1 + e * 2)) % 3600; M += ((say ? 1 : 0) - M) * k;
    const n = cv.width, set = (P, w = n) => { gl.useProgram(P.p); const L = P.L, f = (k, v) => L[k] && gl.uniform1f(L[k], v); f('T', T); f('P1', P1); f('P2', P2); f('E', e); f('O', o); f('S', w / 2 / PAD); f('M', M); L.V && gl.uniform2f(L.V, w / 2, w / 2); L.W && gl.uniform2f(L.W, wx, wy); return L; }, quad = P => { gl.bindBuffer(gl.ARRAY_BUFFER, B3); at(P, 'a', 2, 2, 0); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); }, lines = (G, w) => { const L = set(lineP, w); gl.uniform1f(L.G, G); gl.bindBuffer(gl.ARRAY_BUFFER, B1); at(lineP, 'a', 3, 16, 0); at(lineP, 'b', 3, 16, 3); at(lineP, 'ax', 4, 16, 6); at(lineP, 'm', 4, 16, 10); at(lineP, 'sd', 2, 16, 14); gl.drawArrays(gl.TRIANGLES, 0, LN.length / 16); };
    plate(Math.max(Math.min(n, 160), Math.round(n * (lvl > 1 ? .4 : .5)))); gl.disable(gl.BLEND); gl.bindFramebuffer(gl.FRAMEBUFFER, fbo); gl.viewport(0, 0, tn, tn); set(coreP); quad(coreP); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); if (lvl < 3) lines(5, tn); gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    gl.viewport(0, 0, n, n); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); gl.bindTexture(gl.TEXTURE_2D, tex); set(texP); quad(texP);
    lines(1, n);
    set(dotP); gl.bindBuffer(gl.ARRAY_BUFFER, B2); at(dotP, 'a', 3, 9, 0); at(dotP, 'ax', 4, 9, 3); at(dotP, 'sd', 2, 9, 7); gl.drawArrays(gl.POINTS, 0, DT.length / 9); };
  return { size, draw, get level() { return lvl; } };
};
