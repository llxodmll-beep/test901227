/* TAESTEP → PowerPoint(PPTX) 내보내기  (PptxGenJS, MIT License — ts/vendor/pptxgen.bundle.js)
   글은 고칠 수 있는 글상자로, 카드 · 사각형 · 원 · 선 · 표는 PowerPoint 도형으로 옮긴다.
   배경(그림 + 어둡게 덮기), 자른 그림, 별 · 화살 같은 도형, 아이콘, 차트는 화면과 똑같이 그림으로 굽는다.
   장 유형으로 만든 장은 TS.explode 로 자리를 재서 옮긴다. PowerPoint 에 글꼴(Pretendard)이 없으면 기본 글꼴로 바뀌어 줄바꿈이 조금 달라질 수 있다. */
'use strict';
const TSPptx = (() => {
  const IN = 144; // 1920px = 13.333in
  const cache = {};
  const img = src => cache[src] || (cache[src] = new Promise(res => { const i = new Image(); i.onload = () => res(i); i.onerror = () => res(null); i.src = src; }));
  const b64 = url => url.replace(/^data:/, '');
  function colorOf(v, pal) {
    if (!v || v === 'none' || v === 'transparent') return null;
    if (pal[v] && typeof pal[v] === 'string') return { c: pal[v].slice(1).toUpperCase(), t: 0 };
    if (v === 'card') return { c: pal.bg2.slice(1).toUpperCase(), t: 35 }; if (v === 'line') return { c: pal.fg.slice(1).toUpperCase(), t: 84 };
    const tk = String(v).match(/var\(--([\w-]+)\)/); if (tk) { const k = Object.keys(TS.TOKENS).find(k => TS.TOKENS[k] === '--' + tk[1]); return colorOf(k, pal); }
    let m = String(v).match(/^#([0-9a-f]{6})/i); if (m) return { c: m[1].toUpperCase(), t: 0 };
    m = String(v).match(/^#([0-9a-f])([0-9a-f])([0-9a-f])$/i); if (m) return { c: (m[1] + m[1] + m[2] + m[2] + m[3] + m[3]).toUpperCase(), t: 0 };
    m = String(v).match(/[\d.]+/g); if (m && m.length >= 3) return { c: m.slice(0, 3).map(x => (+x | 0).toString(16).padStart(2, '0')).join('').toUpperCase(), t: m[3] == null ? 0 : Math.round((1 - +m[3]) * 100) };
    return null;
  }
  const cssColor = (v, pal) => { const c = colorOf(v, pal); return c ? `rgba(${parseInt(c.c.slice(0, 2), 16)},${parseInt(c.c.slice(2, 4), 16)},${parseInt(c.c.slice(4), 16)},${1 - c.t / 100})` : 'rgba(0,0,0,0)'; };
  const solve = (svg, pal) => svg.replace(/var\(--[\w-]+(?:,[^)]*)?\)/g, m => cssColor(m, pal)).replace(/currentColor/g, pal.title);

  /* 배경: 바탕색 → 그림(자르기 반영) → 어둡게 덮기 를 한 장으로 굽는다 */
  /* 배경 한 장을 그림으로 (scale = 축소 배율 · 디자인 점검이 글자 밑의 밝기를 잴 때도 쓴다) */
  async function bgCanvas(deck, s, scale) {
    const pal = TS.palette(deck); const L = TS.LAYOUTS[s.layout] || TS.LAYOUTS.bullets; const g = TS.bgOf(s, L, deck); const k = scale || 1;
    const c = document.createElement('canvas'); c.width = Math.round(1920 * k); c.height = Math.round(1080 * k); const x = c.getContext('2d'); x.scale(k, k);
    const gr = x.createLinearGradient(0, 0, 1920, 1080); gr.addColorStop(0, pal.bg2); gr.addColorStop(.62, pal.bg); x.fillStyle = gr; x.fillRect(0, 0, 1920, 1080);
    if (s.bare && !g.fill) { x.fillStyle = pal.bg; x.fillRect(0, 0, 1920, 1080); }
    if (g.fill) { const f = await htmlImage(`<div style="position:absolute;left:0;top:0;width:1920px;height:1080px;background:${String(g.fill).replace(/"/g, "'")}"></div>`, 1920, 1080); if (f) { try { x.drawImage(f, 0, 0, 1920, 1080); } catch (err) { } } }
    const im = g.src && !TS.isVideo(g.src) ? await img(g.src) : null;
    if (im && g.shade) { const [px, py] = g.pos.split(' ').map(parseFloat); if (g.fit === 'contain') { const k0 = Math.min(1920 / im.width, 1080 / im.height); x.drawImage(im, (1920 - im.width * k0) / 2, (1080 - im.height * k0) / 2, im.width * k0, im.height * k0); } else cover(x, im, 1920, 1080, g.zoom, px, py); x.fillStyle = `rgba(${g.shade},${Math.max(0, Math.min(1, g.dim))})`; x.fillRect(0, 0, 1920, 1080); }
    else if (im) {
      const [px, py] = g.pos.split(' ').map(parseFloat); if (g.fit === 'contain') { const k0 = Math.min(1920 / im.width, 1080 / im.height); x.drawImage(im, (1920 - im.width * k0) / 2, (1080 - im.height * k0) / 2, im.width * k0, im.height * k0); } else cover(x, im, 1920, 1080, g.zoom, px, py);
      const sh = a => `rgba(${pal.shade.join(',')},${Math.max(0, Math.min(1, a))})`; const d = g.dim; const paper = TS.isLight(deck); // engine.css 의 덮는 규칙과 같게
      if (g.tone === 'full') { x.fillStyle = sh(paper ? Math.max(d, .9) : d); x.fillRect(0, 0, 1920, 1080); }
      else if (g.tone !== 'none') {
        const v = g.tone === 'bottom'; const k = x.createLinearGradient(g.tone === 'left' ? 0 : g.tone === 'right' ? 1920 : 0, v ? 1080 : 0, g.tone === 'left' ? 1920 : g.tone === 'right' ? 0 : 0, 0);
        const stops = paper ? (v ? [[0, .98], [.3, .95], [.48, .55], [.74, 0], [1, 0]] : [[0, .98], [.46, .96], [.64, .62], [.86, .14], [1, 0]]) : (v ? [[0, d + .25], [.3, d], [.62, d * .2], [1, 0]] : [[0, d + .25], [.38, d], [.72, d * .25], [1, 0]]);
        stops.forEach(([o, a]) => k.addColorStop(o, sh(a))); x.fillStyle = k; x.fillRect(0, 0, 1920, 1080);
      }
    }
    return c;
  }
  const background = async (deck, s) => (await bgCanvas(deck, s, 1)).toDataURL('image/jpeg', .82);
  function cover(x, im, w, h, z, px, py) {
    const s0 = Math.max(w / im.width, h / im.height); const bw = im.width * s0, bh = im.height * s0; const bx = (w - bw) * px / 100, by = (h - bh) * py / 100; const ox = w * px / 100, oy = h * py / 100;
    x.drawImage(im, ox + (bx - ox) * z, oy + (by - oy) * z, bw * z, bh * z);
  }
  function opaque(c) { try { const t = document.createElement('canvas'); t.width = 48; t.height = 48; const x = t.getContext('2d'); x.drawImage(c, 0, 0, 48, 48); const d = x.getImageData(0, 0, 48, 48).data; for (let i = 3; i < d.length; i += 4) if (d[i] < 250) return false; return true; } catch (err) { return false; } }
  async function rasterImage(e, pal) {
    const im = await img(e.src); if (!im) return null; const k = Math.max(.5, Math.min(2, (e.mask && e.mask !== 'none' ? 1300 : 2400) / Math.max(e.w, e.h, 1))); const c = document.createElement('canvas'); c.width = Math.max(2, Math.round(e.w * k)); c.height = Math.max(2, Math.round(e.h * k)); const x = c.getContext('2d'); x.scale(k, k);
    const w = e.w, h = e.h, m = e.mask || 'none'; x.beginPath();
    const rr = (r1, r2) => { x.moveTo(r1, 0); x.arcTo(w, 0, w, h, r1); x.arcTo(w, h, 0, h, r2); x.arcTo(0, h, 0, 0, r2); x.arcTo(0, 0, w, 0, r1); }; // roundRect 가 없는 브라우저(옛 사파리)에서도 되게
    if (m === 'circle') x.ellipse(w / 2, h / 2, w / 2, h / 2, 0, 0, Math.PI * 2); else if (m === 'round') { const r = Math.min(e.radius == null ? 24 : +e.radius, w / 2, h / 2); rr(r, r); }
    else if (m === 'arch') rr(Math.min(w, h * 2) / 2, 0); else if (m === 'hexagon') [[.25, 0], [.75, 0], [1, .5], [.75, 1], [.25, 1], [0, .5]].forEach((p, i) => i ? x.lineTo(p[0] * w, p[1] * h) : x.moveTo(p[0] * w, p[1] * h));
    else if (m === 'diamond') [[.5, 0], [1, .5], [.5, 1], [0, .5]].forEach((p, i) => i ? x.lineTo(p[0] * w, p[1] * h) : x.moveTo(p[0] * w, p[1] * h)); else x.rect(0, 0, w, h);
    x.closePath(); x.save(); x.clip();
    x.filter = [e.br != null ? `brightness(${e.br}%)` : '', e.ct != null ? `contrast(${e.ct}%)` : '', e.sat != null ? `saturate(${e.sat}%)` : '', e.gray ? 'grayscale(1)' : ''].filter(Boolean).join(' ') || 'none';
    if (e.flip || e.flipV) { x.translate(e.flip ? w : 0, e.flipV ? h : 0); x.scale(e.flip ? -1 : 1, e.flipV ? -1 : 1); }
    if (e.fit === 'fill') x.drawImage(im, 0, 0, w, h); else if (e.fit === 'contain') { const k0 = Math.min(w / im.width, h / im.height), z = Math.max(1, +e.zoom || 1); const px = e.px == null ? 50 : +e.px, py = e.py == null ? 50 : +e.py; const dw = im.width * k0, dh = im.height * k0, dx = (w - dw) * px / 100, dy = (h - dh) * py / 100, ox = w * px / 100, oy = h * py / 100; x.drawImage(im, ox + (dx - ox) * z, oy + (dy - oy) * z, dw * z, dh * z); }
    else cover(x, im, w, h, Math.max(1, +e.zoom || 1), e.px == null ? 50 : +e.px, e.py == null ? 50 : +e.py); x.restore();
    if (e.stroke && +e.sw) { x.lineWidth = +e.sw * 2; x.strokeStyle = cssColor(e.stroke, pal); x.save(); x.clip(); x.stroke(); x.restore(); }
    /* 비치는 곳이 없는 사진은 JPEG 로 (파일이 훨씬 작다) */
    if ((m === 'none' || !e.mask) && opaque(c)) return c.toDataURL('image/jpeg', .86);
    return c.toDataURL('image/png');
  }
  async function rasterSvg(svg, w, h, pal) {
    let s = solve(svg, pal).replace(/width="100%" height="100%"/, '').replace(/^<svg /, `<svg width="${w}" height="${h}" `); if (!/xmlns=/.test(s)) s = s.replace(/^<svg /, '<svg xmlns="http://www.w3.org/2000/svg" ');
    const im = await img('data:image/svg+xml;charset=utf-8,' + encodeURIComponent(s)); if (!im) return null;
    const k = 2, c = document.createElement('canvas'); c.width = Math.max(2, w * k); c.height = Math.max(2, h * k); c.getContext('2d').drawImage(im, 0, 0, c.width, c.height); return c.toDataURL('image/png');
  }
  /* 글상자 안의 서식 → PowerPoint 글 조각 */
  function runs(html, base, pal) {
    const t = document.createElement('template'); t.innerHTML = TS.clean(html); const out = [];
    const brk = () => { if (out.length) out[out.length - 1].options.breakLine = true; };
    const walk = (n, st) => [...n.childNodes].forEach(ch => {
      if (ch.nodeType === 3) { if (ch.textContent) out.push({ text: ch.textContent, options: Object.assign({}, st) }); return; }
      if (ch.nodeType !== 1) return; const tag = ch.tagName; if (tag === 'BR') { if (!out.length) out.push({ text: '', options: Object.assign({}, st) }); brk(); return; }
      const s2 = Object.assign({}, st); const cs = ch.style;
      if (tag === 'B' || tag === 'STRONG') s2.bold = true; if (tag === 'I') s2.italic = true; if (tag === 'U') s2.underline = { style: 'sng' }; if (tag === 'EM') s2.color = pal.accent.slice(1);
      if (tag === 'MARK') { s2.highlight = pal.accent.slice(1); s2.color = pal.ink.slice(1); }
      if (cs.color) { const c = colorOf(cs.color, pal); if (c) s2.color = c.c; } if (cs.backgroundColor) { const c = colorOf(cs.backgroundColor, pal); if (c) s2.highlight = c.c; }
      if (cs.fontSize) { const v = parseFloat(cs.fontSize); s2.fontSize = Math.round((/em$/.test(cs.fontSize) ? (st.fontSize || base) * v : v * .5) * 10) / 10; }
      if (cs.fontWeight) s2.bold = (+cs.fontWeight || (cs.fontWeight === 'bold' ? 700 : 400)) >= 600; if (cs.fontStyle === 'italic') s2.italic = true; if (/underline/.test(cs.textDecoration + cs.textDecorationLine)) s2.underline = { style: 'sng' };
      const block = /^(DIV|P|LI)$/.test(tag); if (block && out.length && !out[out.length - 1].options.breakLine) brk();
      if (tag === 'LI') s2.bullet = ch.parentNode.tagName === 'OL' ? { type: 'number' } : true;
      const n0 = out.length; walk(ch, s2); if (block && out.length > n0) brk();
    });
    walk(t.content, {}); if (out.length) delete out[out.length - 1].options.breakLine;
    return out.length ? out : [{ text: '', options: {} }];
  }
  /* ---------- 다른 앱(DPV)에서 옮겨 온 요소 ----------
     꾸밈(바탕 · 테두리 · 도형)은 그림으로 굽고, 글은 그 위에 고칠 수 있는 글상자로 얹는다. */
  let fontCss = null;
  const fontFace = () => fontCss || (fontCss = fetch('ts/fonts/PretendardVariable.woff2').then(r => r.ok ? r.blob() : Promise.reject()).then(b => new Promise(res => { const f = new FileReader(); f.onload = () => res(`@font-face{font-family:'Pretendard Variable';font-weight:45 920;src:url(${f.result}) format('woff2')}@font-face{font-family:Pretendard;font-weight:45 920;src:url(${f.result}) format('woff2')}`); f.readAsDataURL(b); })).catch(() => ''));
  async function htmlImage(html, w, h, o) {
    o = o || {}; const d = document.createElement('div'); d.innerHTML = html; d.querySelectorAll('script,iframe,video,audio,link,meta').forEach(n => n.remove());
    const css = (o.font ? await fontFace() : '') + (o.hideText ? '*{-webkit-text-fill-color:transparent!important;text-shadow:none!important}svg *{-webkit-text-fill-color:currentcolor!important}' : '') + 'li::marker{color:var(--mk,currentColor);font-weight:var(--mkw,inherit);font-size:var(--mks,1em)}li[data-mk]::marker{content:attr(data-mk)}';
    const body = new XMLSerializer().serializeToString(d).replace(/^<div xmlns="[^"]*">/, '').replace(/<\/div>$/, '');
    const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}"><foreignObject x="0" y="0" width="${w}" height="${h}"><div xmlns="http://www.w3.org/1999/xhtml" style="position:relative;width:${w}px;height:${h}px;overflow:hidden"><style>${css}</style>${body}</div></foreignObject></svg>`;
    return new Promise(res => { const i = new Image(); i.onload = () => res(i); i.onerror = () => res(null); i.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg); });
  }
  async function rasterHtml(html, w, h, o) {
    const im = await htmlImage(html, w, h, o); if (!im) return null; const k = Math.max(1, Math.min(2, Math.sqrt(900000 / Math.max(1, w * h)))), c = document.createElement('canvas'); c.width = Math.max(2, Math.round(w * k)); c.height = Math.max(2, Math.round(h * k));
    try { c.getContext('2d').drawImage(im, 0, 0, c.width, c.height); return c.toDataURL('image/png'); } catch (err) { return null; }
  }
  const rgbHex = v => { const m = String(v).match(/[\d.]+/g); return m && m.length >= 3 && (m[3] == null || +m[3] > .02) ? m.slice(0, 3).map(x => Math.round(+x).toString(16).padStart(2, '0')).join('').toUpperCase() : null; };
  let bench = null;
  /* 옮겨 온 요소 안의 글을 문단(칸)마다 재서 글상자로 */
  function dpvTexts(e, html) {
    const bw = +e.bw || e.w, bh = +e.bh || e.h, sx = e.w / bw, sy = e.h / bh;
    if (!bench) { bench = document.createElement('div'); bench.style.cssText = 'position:fixed;left:-99999px;top:0;width:1920px;height:1080px;overflow:hidden;pointer-events:none;contain:strict'; document.body.appendChild(bench); }
    bench.innerHTML = `<div class="dpv-box" style="width:${bw}px;height:${bh}px">${html}</div>`; const box = bench.firstChild; const o = box.getBoundingClientRect(); const out = [];
    const blockOf = n => { let p = n.parentElement; while (p && p !== box) { const d = getComputedStyle(p).display; if (!/^inline/.test(d) && d !== 'contents') return p; p = p.parentElement; } return box; };
    const groups = new Map(); const w = document.createTreeWalker(box, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT);
    for (let n = w.nextNode(); n; n = w.nextNode()) {
      if (n.nodeType === 1) { if (n.tagName === 'BR') { const b = blockOf(n); const g = groups.get(b); if (g && g.length) g[g.length - 1].br = true; } continue; }
      if (n.parentElement.closest('svg')) continue; const pre = /pre/.test(getComputedStyle(n.parentElement).whiteSpace); const raw = pre ? n.textContent : n.textContent.replace(/\s+/g, ' '); if (!raw.trim() && !(pre && /\n/.test(raw))) continue;
      const b = blockOf(n); if (!groups.has(b)) groups.set(b, []); groups.get(b).push({ n, text: raw });
    }
    groups.forEach((list, b) => {
      const r = document.createRange(); r.setStartBefore(list[0].n); r.setEndAfter(list[list.length - 1].n); const tr = r.getBoundingClientRect(); if (tr.width < 1 || tr.height < 1) return;
      const bs = getComputedStyle(b); if (bs.visibility === 'hidden' || +bs.opacity === 0) return; const br = b.getBoundingClientRect(); const pl = parseFloat(bs.paddingLeft) || 0, pr = parseFloat(bs.paddingRight) || 0;
      const al = { center: 'center', right: 'right', end: 'right', justify: 'justify' }[bs.textAlign] || 'left'; const fs0 = parseFloat(bs.fontSize) || 24; const lh = parseFloat(bs.lineHeight) / fs0 || 1.4;
      let x = br.left + pl, wd = br.width - pl - pr; if (wd < tr.width) { x = tr.left; wd = tr.width; } const lines = Math.max(1, Math.round(tr.height / (fs0 * lh))); const one = lines === 1;
      if (al === 'left') wd = Math.max(wd, tr.width) * (one ? 1.25 : 1.05) + 6; else if (one && al === 'center') { x -= wd * .1; wd *= 1.2; }
      const runs = []; list.forEach(it => { const cs = getComputedStyle(it.n.parentElement); const hi = rgbHex(cs.backgroundColor); const inl = /^inline/.test(cs.display);
        String(it.text).split('\n').forEach((part, pi, arr) => { const op = { fontSize: Math.round(parseFloat(cs.fontSize) * sy * .5 * 10) / 10, color: rgbHex(cs.webkitTextFillColor || cs.color) || rgbHex(cs.color) || '000000', bold: (+cs.fontWeight || 400) >= 600, fontFace: /mono|Consolas|Cascadia/i.test(cs.fontFamily.split(',')[0]) ? 'Consolas' : 'Pretendard' };
          if (cs.fontStyle === 'italic') op.italic = true; if (/underline/.test(cs.textDecorationLine)) op.underline = { style: 'sng' }; if (hi && inl) op.highlight = hi; const ls = parseFloat(cs.letterSpacing); if (ls) op.charSpacing = Math.round(ls * sy * .5 * 10) / 10;
          if (pi < arr.length - 1 || it.br) op.breakLine = true; if (part || op.breakLine) runs.push({ text: part, options: op }); }); });
      if (!runs.length) return; delete runs[runs.length - 1].options.breakLine;
      const li = b.closest('li[data-step]');
      out.push({ ls: li ? +li.dataset.step || 0 : 0, runs, x: e.x + (x - o.left) * sx, y: e.y + (tr.top - o.top) * sy, w: wd * sx, h: tr.height * sy, align: al, lh, one });
    });
    let paint = false; for (const n of box.querySelectorAll('*')) { if (n.closest('svg') || /^(HR|LI|IMG|CANVAS)$/.test(n.tagName)) { paint = true; break; } const c = getComputedStyle(n);
      if (rgbHex(c.backgroundColor) || c.backgroundImage !== 'none' || c.boxShadow !== 'none' || ['Top', 'Right', 'Bottom', 'Left'].some(k => parseFloat(c['border' + k + 'Width']) > 0 && c['border' + k + 'Style'] !== 'none' && rgbHex(c['border' + k + 'Color'])) || /underline|line-through/.test(c.textDecorationLine)) { paint = true; break; } }
    out.paint = paint; bench.innerHTML = ''; return out;
  }
  async function addDpv(sl, e, box, i, N) {
    let html = TS.cleanRaw(e.html); if (e.pg) html = html.replace(/⟦n⟧/g, i + 1).replace(/⟦N⟧/g, N);
    const bw = +e.bw || e.w, bh = +e.bh || e.h; const frame = h => `<div style="position:absolute;left:0;top:0;width:${bw}px;height:${bh}px;transform-origin:0 0;transform:scale(${e.w / bw},${e.h / bh})">${h}</div>`;
    const whole = !!e.rot; const texts = dpvTexts(e, html); const tr = e.alpha != null ? { transparency: Math.round((1 - +e.alpha) * 100) } : {}; let k = 0; const info = { li: [] };
    /* 차트: PowerPoint 에서는 '닦아내기'로 자라나게 (세로 막대 = 아래에서, 가로 막대 · 선 = 왼쪽에서) */
    if (e.kind === 'chart') info.chart = /data-ca="x"|data-ca="draw"/.test(html) ? 'left' : /data-ca="y"/.test(html) ? 'down' : 'fade';
    if (whole || texts.paint) { const d = await rasterHtml(frame(html), e.w, e.h, { hideText: !whole, font: whole || /<text[\s>]/.test(html) }); if (d) { sl.addImage(Object.assign({ data: b64(d) }, box, tr)); k++; } }
    if (whole) return info;
    texts.forEach(t => { sl.addText(t.runs, { x: t.x / IN, y: t.y / IN, w: Math.max(.05, t.w / IN), h: Math.max(.05, t.h / IN), align: t.align, valign: 'top', margin: 0, fit: 'none', wrap: !t.one || t.align !== 'left', lineSpacingMultiple: Math.round(t.lh / 1.2 * 100) / 100, fontFace: 'Pretendard' }); if (t.ls > 0) info.li.push({ k, step: t.ls }); k++; });
    return info;
  }
  async function addEl(p, sl, e, pal, i, N) {
    if (e.hide) return; const box = { x: e.x / IN, y: e.y / IN, w: Math.max(.02, e.w / IN), h: Math.max(.02, e.h / IN) }; if (e.rot) box.rotate = +e.rot;
    const text = (html, o) => {
      const fs = Math.round((+o.fs || 32) * .5 * 10) / 10; const c = colorOf(o.color || 'fg', pal) || { c: 'FFFFFF' }; const al = o.align || 'left'; const oneLine = e.h <= (+o.fs || 32) * (+o.lh || 1.4) * 1.6 && al === 'left'; const grow = al === 'left' && !oneLine ? e.w * .06 : 0; // 한 줄짜리는 줄바꿈 없이 그대로
      sl.addText(runs(html, fs, pal), Object.assign({}, box, { w: (e.w + grow) / IN, fontSize: fs, color: c.c, fontFace: o.font === 'mono' ? 'Consolas' : 'Pretendard', bold: (+o.weight || 400) >= 600, align: al === 'justify' ? 'justify' : al, valign: { middle: 'middle', bottom: 'bottom' }[o.valign] || 'top', margin: o.pad ? (+o.pad * .5) : 0, lineSpacingMultiple: Math.round((+o.lh || 1.4) / 1.2 * 100) / 100, fit: 'none', wrap: !oneLine }, o.ls ? { charSpacing: Math.round(o.ls * fs * 10) / 10 } : {}, o.fillc ? { fill: { color: o.fillc.c, transparency: o.fillc.t } } : {}));
    };
    if (e.type === 'widget' && e.kind === 'countdown') { const ac = colorOf('accent', pal) || { c: 'FF7A29', t: 0 }; sl.addShape(p.ShapeType.ellipse, Object.assign({}, box, { fill: { type: 'none' }, line: { color: ac.c, width: 3 } }));
      return text(`<b>${Math.max(1, Math.round(+e.sec || 10))}</b> ${TS.E(e.unit || '초')}`, { fs: Math.round(Math.min(e.w, e.h) * .34), color: 'title', align: 'center', valign: 'middle', weight: 800, lh: 1 }); } /* 초시계: 파워포인트에서는 움직이지 않는 숫자 */
    if (e.type === 'widget' && e.kind === 'fill') return text(TS.E(String(e.q || '').replace(/\[[^\[\]\n]*[^\[\]\s][^\[\]\n]*\]/g, '(            )')).replace(/\n/g, '<br>'), { fs: +e.fs || 48, color: 'title', align: e.align === 'center' ? 'center' : 'left', valign: 'middle', weight: 800, lh: 1.5 }); /* 빈칸 채우기: 파워포인트에서는 괄호 빈칸 */
    if (e.type === 'text') return text(e.html, Object.assign({}, e, { fillc: colorOf(e.fill, pal) }));
    if (e.type === 'dpv') return addDpv(sl, e, box, i, N);
    if (e.type === 'embed') { const k = TS.embedKind(e.url); const poster = k.kind === 'youtube' ? '' : e.poster || ''; const d = poster ? await rasterImage({ src: poster, w: e.w, h: e.h }, pal) : null;
      if (d) sl.addImage(Object.assign({ data: b64(d) }, box)); else sl.addShape(p.ShapeType.rect, Object.assign({}, box, { fill: { color: '0B1220' }, line: { type: 'none' } }));
      const web = /^https?:/i.test(e.url || ''); sl.addText([{ text: (k.kind === 'web' ? '◎ 웹 페이지' : '▶ 영상') + (web ? '\n' + String(e.url).slice(0, 90) : ''), options: web ? { hyperlink: { url: e.url } } : {} }], Object.assign({}, box, { align: 'center', valign: 'middle', fontSize: 14, color: 'FFFFFF', fontFace: 'Pretendard', fit: 'none' })); return; }
    if (e.type === 'image') { if (!e.src) return; const alt = String(e.alt || '').replace(/\s+/g, ' ').trim(); const tr = e.alpha != null ? { transparency: Math.round((1 - +e.alpha) * 100) } : {}; const mk = e.mask || 'none';
      /* 둥근 모서리 · 원으로 자른 사진: 사진은 JPEG 로 넣고 모양은 PowerPoint 의 그림 도형(둥근 사각형 · 타원)으로 자른다 — PNG 로 구우면 파일이 몇 배 커진다 */
      if ((mk === 'round' || mk === 'circle') && !(e.stroke && +e.sw)) { const d0 = await rasterImage(Object.assign({}, e, { mask: 'none' }), pal);
        if (d0 && /^data:image\/jpeg/.test(d0)) { const adj = Math.round(Math.min(.5, (e.radius == null ? 24 : +e.radius) / Math.max(1, Math.min(e.w, e.h))) * 100000); sl.addImage(Object.assign({ data: b64(d0), altText: (mk === 'circle' ? 'tsgeom:ellipse' : 'tsgeom:round:' + adj) + '|' + alt }, box, tr)); p._tsGeom = true; return; } }
      const d = await rasterImage(e, pal); if (d) sl.addImage(Object.assign({ data: b64(d), altText: alt }, box, tr)); return; }
    if (e.type === 'shape') {
      const sh = e.shape || 'rect';
      if (/^(rect|round|ellipse|card)$/.test(sh)) {
        const f = sh === 'card' ? colorOf('card', pal) : colorOf(e.fill || 'accent', pal); const ln = e.stroke && +e.sw ? colorOf(e.stroke, pal) : sh === 'card' ? { c: pal.fg.slice(1), t: 80 } : null; const op = e.op == null ? 1 : +e.op;
        sl.addShape(sh === 'ellipse' ? p.ShapeType.ellipse : sh === 'rect' ? p.ShapeType.rect : p.ShapeType.roundRect, Object.assign({}, box, { fill: f ? { color: f.c, transparency: Math.round(100 - (100 - f.t) * op) } : { type: 'none' }, line: ln ? { color: ln.c, width: Math.max(.5, (+e.sw || 1) * .5), transparency: ln.t || 0, dashType: e.dash ? 'dash' : 'solid' } : { type: 'none' } }, sh === 'rect' || sh === 'ellipse' ? {} : { rectRadius: Math.min(.5, (e.radius == null ? 22 : +e.radius) / Math.max(1, Math.min(e.w, e.h))) }));
      } else { const d = await rasterSvg(TS.elInner(Object.assign({}, e, { html: '' })).replace(/<div class="tx[\s\S]*$/, ''), e.w, e.h, pal); if (d) sl.addImage(Object.assign({ data: b64(d) }, box)); }
      if (e.html && e.html.replace(/<[^>]+>/g, '').trim()) text(e.html, { fs: e.fs || 30, color: e.color || 'title', align: e.align || 'center', weight: e.weight || 600, lh: e.lh || 1.35, valign: 'middle' });
      return;
    }
    if (e.type === 'line') { const c = colorOf(e.stroke || 'accent', pal) || { c: 'FFFFFF', t: 0 }; const end = e.arrow === 'end' || e.arrow === 'both', both = e.arrow === 'both';
      sl.addShape(p.ShapeType.line, { x: e.x / IN, y: e.y / IN, w: e.w / IN, h: e.h / IN, flipV: !!e.flip, line: { color: c.c, transparency: c.t, width: Math.max(.5, (+e.sw || 4) * .5), dashType: e.dash ? 'dash' : 'solid', beginArrowType: both || (end && e.rev) ? 'triangle' : 'none', endArrowType: both || (end && !e.rev) ? 'triangle' : 'none' } }); return; }
    if (e.type === 'icon' || e.type === 'chart') { const d = await rasterSvg(TS.elInner(e), e.w, e.h, pal); if (d) sl.addImage(Object.assign({ data: b64(d) }, box)); return; }
    if (e.type === 'table') {
      const rows = (e.rows || []).filter(r => r.length); if (!rows.length) return; const fs = Math.round((+e.fs || 28) * .5 * 10) / 10; const n = rows[0].length;
      sl.addTable(rows.map((r, ri) => r.map(v => ({ text: String(v == null ? '' : v).replace(/\*/g, ''), options: Object.assign({ color: pal.fg.slice(1), fill: { color: pal.bg2.slice(1), transparency: e.plain ? 100 : (e.stripe && ri % 2 ? 20 : 35) } }, e.head !== false && ri === 0 ? { bold: true, color: pal.accent.slice(1) } : {}) }))),
        { x: e.x / IN, y: e.y / IN, w: e.w / IN, colW: Array(n).fill(e.w / IN / n), rowH: e.h / IN / rows.length, fontSize: fs, fontFace: 'Pretendard', valign: 'middle', border: { type: 'solid', pt: .5, color: pal.muted.slice(1) } });
    }
  }
  async function build(deck, say) {
    const p = new PptxGenJS(); p.defineLayout({ name: 'TAESTEP', width: 1920 / IN, height: 1080 / IN }); p.layout = 'TAESTEP'; p.title = deck.title || ''; p.company = deck.org || '';
    const pal = TS.palette(deck); const N = deck.slides.length; const meta = []; p._tsMeta = meta;
    for (let i = 0; i < N; i++) {
      const s = deck.slides[i]; if (say) say(`PPTX 를 만드는 중… ${i + 1} / ${N}`); const sl = p.addSlide();
      let count = 0; ['addText', 'addShape', 'addImage', 'addTable'].forEach(m => { const f = sl[m].bind(sl); sl[m] = (...a) => { count++; return f(...a); }; }); const marks = []; // 요소가 PPTX 의 몇 번째 개체가 됐는지 적어 둔다 (모션을 걸 때 씀)
      sl.background = { data: b64(await background(deck, s, pal)) };
      const list = [...(s.layout === 'free' ? [] : TS.explode(deck, s, i, N)), ...(Array.isArray(s.els) ? s.els : [])];
      for (const e of list) { const n0 = count; let info = null; try { info = await addEl(p, sl, e, pal, i, N); } catch (err) { console.warn('PPTX 요소 건너뜀', e.type, err); } if (count <= n0) continue;
        const st = Math.round(+e.step || 0), ex = Math.round(+e.exit || 0), dur = +e.dur > 0 ? +e.dur : .8; const li = (info && info.li) || []; const ch = info && info.chart;
        /* 한 줄씩 나오는 목록: 줄마다 그 클릭에, 나머지 개체는 요소의 클릭에. 차트: 클릭 없이 열리는 것은 장이 열릴 때 저절로 자라난다 */
        if (li.length) { const own = new Set(li.map(x => n0 + x.k)); for (let q = n0; q < count; q++) { if (own.has(q)) continue; if (st > 0 || ex > 0) marks.push({ from: q, to: q + 1, step: st, exit: ex, anim: e.anim || 'rise', dur }); } li.forEach(x => marks.push({ from: n0 + x.k, to: n0 + x.k + 1, step: x.step, exit: ex, anim: 'fade', dur: .5 })); }
        else if (ch && ch !== 'fade') { marks.push({ from: n0, to: n0 + 1, step: st, exit: ex, anim: 'wipe', dir: ch, dur: .8, auto: st === 0 }); if (count > n0 + 1) marks.push({ from: n0 + 1, to: count, step: st, exit: ex, anim: 'fade', dur: .5, auto: st === 0, late: true }); }
        else if (st > 0 || ex > 0) marks.push({ from: n0, to: count, step: st, exit: ex, anim: e.anim || 'rise', dur }); }
      const elCount = count;
      if (s.source && !s.bare) sl.addText(String(s.source).replace(/\*/g, ''), { x: 128 / IN, y: 978 / IN, w: 1664 / IN, h: 30 / IN, fontSize: 12, color: pal.muted.slice(1), fontFace: 'Pretendard', margin: 0 });
      if (s.layout !== 'cover' && !s.bare) {
        sl.addText(deck.footer || deck.title || '', { x: 128 / IN, y: 1020 / IN, w: 1400 / IN, h: 30 / IN, fontSize: 9.5, color: pal.muted.slice(1), fontFace: 'Pretendard', margin: 0, valign: 'middle' });
        sl.addText(`${TS.pad(i + 1)} / ${TS.pad(N)}`, { x: 1592 / IN, y: 1020 / IN, w: 200 / IN, h: 30 / IN, fontSize: 9.5, bold: true, color: pal.fg.slice(1), fontFace: 'Consolas', align: 'right', margin: 0, valign: 'middle' });
        sl.addShape(p.ShapeType.rect, { x: 0, y: 1075 / IN, w: 1920 / IN * (i + 1) / N, h: 5 / IN, fill: { color: pal.accent.slice(1) }, line: { type: 'none' } });
      }
      if (s.notes) sl.addNotes(String(s.notes));
      if (s.hidden) sl.hidden = true;
      meta.push({ marks, elCount, tr: i ? TS.trOf(deck, s) : 'none' });
    }
    return p;
  }
  /* ---------- 모션 · 장 넘김 ----------
     PptxGenJS 는 애니메이션을 쓰지 못하므로, 만든 파일을 다시 열어 장마다 <p:transition> 과 <p:timing> 을 적어 넣는다.
     · 클릭마다 나타나는 요소 → PowerPoint 의 "클릭할 때 나타내기(밝기 변화 · 닦아내기 · 나타내기)"
     · 사라지는 요소 → "끝내기(밝기 변화)"   · 강조 효과와 세부 효과 종류는 옮기지 않는다(가장 가까운 것으로) */
  const TR = { fade: '<p:fade/>', slide: '<p:push dir="l"/>', up: '<p:push dir="u"/>', cover: '<p:cover dir="l"/>', wipe: '<p:wipe dir="r"/>', zoom: '<p:zoom dir="in"/>', blur: '<p:fade/>', morph: '<p:fade/>' };
  function timingXml(marks, ids) {
    const steps = {}; marks.forEach(m => { const sp = ids.slice(m.from, m.to); if (!sp.length) return; if (m.step > 0 || m.auto) (steps[m.step > 0 ? m.step : 0] = steps[m.step > 0 ? m.step : 0] || []).push({ sp, kind: 'in', m }); if (m.exit > m.step) (steps[m.exit] = steps[m.exit] || []).push({ sp, kind: 'out', m }); });
    const keys = Object.keys(steps).map(Number).sort((a, b) => a - b); if (!keys.length) return ''; let id = 2; const nid = () => ++id;
    const eff = (spid, it, first, auto) => { const node = first ? (auto ? 'afterEffect' : 'clickEffect') : 'withEffect'; const down = it.m.dir === 'down'; const late = it.m.late ? 600 : 0; const dur = Math.max(100, Math.round(it.m.dur * 1000)); const tgt = `<p:tgtEl><p:spTgt spid="${spid}"/></p:tgtEl>`;
      const vis = (v, delay) => `<p:set><p:cBhvr><p:cTn id="${nid()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="${delay}"/></p:stCondLst></p:cTn>${tgt}<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="${v}"/></p:to></p:set>`;
      if (it.kind === 'in') { const none = it.m.anim === 'none', wipe = it.m.anim === 'wipe';
        return `<p:par><p:cTn id="${nid()}" presetID="${none ? 1 : wipe ? 22 : 10}" presetClass="entr" presetSubtype="${wipe ? (down ? 4 : 8) : 0}" fill="hold" nodeType="${node}"><p:stCondLst><p:cond delay="${late}"/></p:stCondLst><p:childTnLst>${vis('visible', 0)}${none ? '' : `<p:animEffect transition="in" filter="${wipe ? (down ? 'wipe(down)' : 'wipe(left)') : 'fade'}"><p:cBhvr><p:cTn id="${nid()}" dur="${dur}"/>${tgt}</p:cBhvr></p:animEffect>`}</p:childTnLst></p:cTn></p:par>`; }
      return `<p:par><p:cTn id="${nid()}" presetID="10" presetClass="exit" presetSubtype="0" fill="hold" nodeType="${node}"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:animEffect transition="out" filter="fade"><p:cBhvr><p:cTn id="${nid()}" dur="500"/>${tgt}</p:cBhvr></p:animEffect>${vis('hidden', 499)}</p:childTnLst></p:cTn></p:par>`; };
    const clicks = keys.map(k => { let first = true; const inner = steps[k].map(it => it.sp.map(spid => { const x = eff(spid, it, first, k === 0); first = false; return x; }).join('')).join('');
      /* 0 = 클릭 없이 장이 열릴 때 저절로 (PowerPoint 의 '이전 효과 다음에') */
      return `<p:par><p:cTn id="${nid()}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/>${k === 0 ? '<p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond>' : ''}</p:stCondLst><p:childTnLst><p:par><p:cTn id="${nid()}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>${inner}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>`; }).join('');
    return `<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>${clicks}</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>`;
  }
  async function finish(p) {
    const meta = p._tsMeta || []; const Zip = typeof JSZip !== 'undefined' ? JSZip : (typeof window !== 'undefined' && window.JSZip); const info = { transitions: 0, animated: 0, skipped: 0 };
    const buf = await p.write({ outputType: 'arraybuffer' }); if (!Zip || !(p._tsGeom || meta.some(m => m.marks.length || TR[m.tr]))) return { blob: new Blob([buf], { type: 'application/vnd.openxmlformats-officedocument.presentationml.presentation' }), info };
    const zip = await Zip.loadAsync(buf);
    for (let i = 0; i < meta.length; i++) { const f = zip.file(`ppt/slides/slide${i + 1}.xml`); if (!f) continue; let xml = await f.async('string'); const m = meta[i]; let add = '';
      if (TR[m.tr]) { add += `<p:transition spd="med">${TR[m.tr]}</p:transition>`; info.transitions++; }
      if (m.marks.length) { const ids = [...xml.matchAll(/<p:cNvPr id="(\d+)"/g)].map(x => x[1]).slice(1); // 첫 번째는 묶음 뿌리 — 그 뒤가 넣은 순서대로의 개체
        if (ids.length >= m.elCount) { const t = timingXml(m.marks, ids); if (t) { add += t; info.animated++; } } else info.skipped++; }
      const x0 = xml; xml = xml.replace(/descr="tsgeom:(round|ellipse)(?::(\d+))?(?:\|([^"]*))?"([\s\S]*?)<a:prstGeom prst="rect"><a:avLst\/><\/a:prstGeom>/g, (all, kind, adj, alt, mid) => `descr="${alt || ''}"${mid}<a:prstGeom prst="${kind === 'ellipse' ? 'ellipse' : 'roundRect'}"><a:avLst>${kind === 'ellipse' ? '' : `<a:gd name="adj" fmla="val ${adj || 0}"/>`}</a:avLst></a:prstGeom>`);
      if ((add || xml !== x0) && xml.includes('</p:sld>')) zip.file(`ppt/slides/slide${i + 1}.xml`, add ? xml.replace('</p:sld>', add + '</p:sld>') : xml);
    }
    return { blob: await zip.generateAsync({ type: 'blob', mimeType: 'application/vnd.openxmlformats-officedocument.presentationml.presentation', compression: 'DEFLATE' }), info };
  }
  const down = (blob, name) => { const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 5000); };
  return { build, bgCanvas, async save(deck, say) { const p = await build(deck, say); if (say) say('PPTX 에 모션 · 장 넘김을 넣는 중…'); const r = await finish(p); down(r.blob, (deck.id || deck.title || 'TAESTEP') + '.pptx'); return r.info; }, async blob(deck) { return (await finish(await build(deck))).blob; }, async info(deck) { return (await finish(await build(deck))).info; } };
})();
