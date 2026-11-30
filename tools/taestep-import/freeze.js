/* DPV 교안 → TAESTEP 교안 (브라우저 쪽)
   DPV 의 그리는 코드(app/common.js 의 renderSlide)로 한 장을 실제로 그린 뒤, 그려진 모습을 재서 옮긴다.
   · 그림 · 영상은 TAESTEP 의 그림 · 영상 요소로 (그림 바꾸기 · 자르기 · 재생이 그대로 됨)
   · 글 · 도형 · 표 · 차트 · 수식은 "옮겨 온 요소(dpv)"로: 계산된 꾸밈을 글에 박아 넣어 모습이 그대로 유지된다. 글은 그 자리에서 고칠 수 있다.
   · 클릭 단계 · 효과 · 강조 · 사라지기 · 링크 · 숨김 · 묶음 · 장 넘김 · 노트는 TAESTEP 의 것으로 바꾼다. */
'use strict';
const TSI = (() => {
  const stage = document.getElementById('stage');
  const INH = new Set(['color', 'font-family', 'font-size', 'font-weight', 'font-style', 'font-variant-numeric', 'line-height', 'letter-spacing', 'word-spacing', 'text-align', 'text-transform', 'text-indent', 'white-space', 'word-break', 'overflow-wrap', 'text-shadow', 'list-style-type', 'list-style-position', 'writing-mode', '-webkit-text-stroke-width', '-webkit-text-stroke-color', 'visibility', 'fill', 'stroke', 'stroke-width', 'stroke-linecap', 'stroke-linejoin', 'stroke-dasharray', 'text-anchor', 'dominant-baseline', 'border-collapse', 'border-spacing', 'direction', 'tab-size']);
  const BOX = ['display', 'position', 'left', 'top', 'right', 'bottom', 'width', 'height', 'min-width', 'min-height', 'max-width', 'max-height', 'margin-top', 'margin-right', 'margin-bottom', 'margin-left', 'padding-top', 'padding-right', 'padding-bottom', 'padding-left', 'box-sizing', 'flex-direction', 'flex-wrap', 'justify-content', 'align-items', 'align-content', 'align-self', 'flex-grow', 'flex-shrink', 'flex-basis', 'order', 'row-gap', 'column-gap', 'grid-template-columns', 'grid-template-rows', 'grid-column-start', 'grid-column-end', 'grid-row-start', 'grid-row-end', 'overflow-x', 'overflow-y', 'text-overflow', 'vertical-align', 'text-decoration-line', 'text-decoration-color', 'text-decoration-style', 'background-color', 'background-image', 'background-size', 'background-position-x', 'background-position-y', 'background-repeat', 'background-clip', 'border-top-width', 'border-right-width', 'border-bottom-width', 'border-left-width', 'border-top-style', 'border-right-style', 'border-bottom-style', 'border-left-style', 'border-top-color', 'border-right-color', 'border-bottom-color', 'border-left-color', 'border-top-left-radius', 'border-top-right-radius', 'border-bottom-right-radius', 'border-bottom-left-radius', 'box-shadow', 'opacity', 'transform', 'transform-origin', 'clip-path', 'filter', 'mix-blend-mode', 'z-index', 'object-fit', 'object-position', 'aspect-ratio', 'table-layout', 'fill-opacity', 'stroke-opacity', 'stroke-dashoffset', 'paint-order', 'outline-style', 'outline-width', 'outline-color', 'outline-offset', 'float', 'clear', 'column-count', 'break-inside', 'isolation', 'backdrop-filter'];
  const PROPS = [...INH, ...BOX];
  const sand = document.createElement('div'); sand.style.cssText = 'all:initial;position:absolute;left:-99999px;top:0;display:block'; document.body.appendChild(sand);
  const defs = {};
  const val = (m, p) => { try { const v = m.get(p); return v == null ? '' : v.toString(); } catch (e) { return ''; } };
  function defOf(el) { const svg = el.namespaceURI === 'http://www.w3.org/2000/svg'; const k = (svg ? 'svg:' : '') + el.tagName; if (defs[k]) return defs[k];
    let n; if (svg) { const s = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); n = el.tagName.toLowerCase() === 'svg' ? s : s.appendChild(document.createElementNS('http://www.w3.org/2000/svg', el.tagName)); sand.appendChild(s); } else { n = document.createElement(el.tagName); sand.appendChild(n); }
    const m = n.computedStyleMap(); const o = {}; PROPS.forEach(p => { o[p] = val(m, p); }); defs[k] = o; return o; }
  const rootDef = (() => { const m = sand.computedStyleMap(); const o = {}; PROPS.forEach(p => { o[p] = val(m, p); }); return o; })();
  const site = new URL('.', document.baseURI).href;
  /* 저장소 안의 파일 주소 → TAESTEP(taestep/ 폴더)에서 본 주소. '#이름'(같은 그림 안의 그라데이션)은 그대로 두고, 그림(svg) 안의 id 도 남긴다 */
  const fixSrc = src => { if (!src || /^(data:|blob:|#)/i.test(src)) return src; let u; try { u = new URL(src, document.baseURI).href; } catch (e) { return src; } return u.startsWith(site) ? '../' + decodeURI(u.slice(site.length)) : src; };
  const fixCssUrls = v => v.replace(/url\((["']?)([^"')]+)\1\)/g, (m, q, u) => `url("${fixSrc(u)}")`);
  const SKIP_ATTR = /^(class|id|style|contenteditable|draggable|decoding|loading|data-(?!mk|edit|pg))/i;
  /* 그려진 노드를 "꾸밈이 박힌 글"로 얼린다. root = 요소의 바깥 상자(자리 · 크기 · 회전은 TAESTEP 이 맡는다) */
  function freeze(el, parentVals, root) {
    if (el.nodeType === 3) return el.nodeValue.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
    if (el.nodeType !== 1 || /^(SCRIPT|STYLE|LINK|META|IFRAME)$/.test(el.tagName)) return '';
    const m = el.computedStyleMap(); if (val(m, 'display') === 'none') return '';
    const def = defOf(el); const mine = {}; const st = [];
    PROPS.forEach(p => { mine[p] = val(m, p); });
    const off = { 'border-top-color': mine['border-top-style'] === 'none', 'border-right-color': mine['border-right-style'] === 'none', 'border-bottom-color': mine['border-bottom-style'] === 'none', 'border-left-color': mine['border-left-style'] === 'none', 'text-decoration-color': mine['text-decoration-line'] === 'none', 'text-decoration-style': mine['text-decoration-line'] === 'none', '-webkit-text-stroke-color': parseFloat(mine['-webkit-text-stroke-width']) === 0, 'outline-color': mine['outline-style'] === 'none', 'outline-width': mine['outline-style'] === 'none', 'outline-offset': mine['outline-style'] === 'none', 'cursor': true, 'visibility': mine.visibility === 'visible' }; // 쓰이지 않는 꾸밈은 적지 않는다
    PROPS.forEach(p => { let v = mine[p]; if (off[p]) return; if (root && /^(left|top|right|bottom|transform|opacity|z-index|width|height)$/.test(p)) return;
      const base = INH.has(p) ? (parentVals ? parentVals[p] : null) : def[p]; // 바깥 상자에는 물려받는 꾸밈을 모두 적는다 (TAESTEP 장의 글자 설정이 스며들지 않게)
      if (v !== base && v !== '') { if (/url\(/.test(v)) v = fixCssUrls(v); st.push(p + ':' + v); } });
    if (root) st.unshift('position:absolute', 'left:0', 'top:0', `width:${root.w}px`, `height:${root.h}px`);
    const svg = el.namespaceURI === 'http://www.w3.org/2000/svg'; const tag = svg ? el.localName : el.tagName.toLowerCase(); let attrs = '';
    for (const a of el.attributes) { if (SKIP_ATTR.test(a.name) && !(svg && a.name === 'id')) continue; let v = a.value; if ((a.name === 'src' || a.name === 'href' || a.name === 'xlink:href') && tag !== 'a') v = fixSrc(v); attrs += ` ${a.name}="${v.replace(/&/g, '&amp;').replace(/"/g, '&quot;')}"`; }
    if (el.classList.contains('el-text-inner') || tag === 'td' || tag === 'th') attrs += ' data-edit="1"';
    /* 차트가 자라나는 움직임: 어떤 조각인지와 늦춤을 적어 둔다 (TAESTEP 이 발표 때 같은 움직임을 건다) */
    if (svg) { const ca = ['cbar-h', 'cbar', 'cline', 'cslice', 'carea', 'cdot', 'cval'].find(c => el.classList.contains(c)); if (ca) { attrs += ` data-ca="${{ 'cbar-h': 'x', cbar: 'y', cline: 'draw', cslice: 'pop' }[ca] || 'fade'}"`; const dl = parseFloat(getComputedStyle(el).animationDelay) || 0; if (dl) attrs += ` data-cd="${dl}"`; } }
    if (tag === 'li') { const mk = getComputedStyle(el, '::marker'); if (mk.color && mk.color !== getComputedStyle(el).color) st.push('--mk:' + mk.color); if (mk.fontWeight && mk.fontWeight !== getComputedStyle(el).fontWeight) st.push('--mkw:' + mk.fontWeight);
      const c = mk.content; if (c && c !== 'normal' && c !== 'none' && /^["']/.test(c)) { attrs += ` data-mk="${c.slice(1, -1).replace(/"/g, '&quot;')}"`; const r = parseFloat(mk.fontSize) / parseFloat(getComputedStyle(el).fontSize); if (r && Math.abs(r - 1) > .02) st.push('--mks:' + Math.round(r * 100) / 100 + 'em'); } }
    const pseudo = which => { const cs = getComputedStyle(el, which); const c = cs.content; if (!c || c === 'none' || c === 'normal') return ''; const txt = /^["']/.test(c) ? c.slice(1, -1).replace(/\\a/gi, '\n').replace(/[&<>]/g, x => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[x])) : '';
      const ps = []; [...INH, ...BOX].forEach(p => { const v = cs.getPropertyValue(p); if (v && v !== (INH.has(p) ? mine[p] : rootDef[p]) && !(p === 'display' && v === 'inline')) ps.push(p + ':' + (/url\(/.test(v) ? fixCssUrls(v) : v)); }); return `<span style="${ps.join(';').replace(/"/g, "'")}">${txt}</span>`; };
    if (/^(img|br|hr|input|path|circle|rect|line|polygon|polyline|ellipse|use|stop)$/i.test(tag)) return `<${tag}${attrs}${st.length ? ` style="${st.join(';').replace(/"/g, "'")}"` : ''}${tag === 'img' || tag === 'br' || tag === 'hr' || tag === 'input' ? '>' : '/>'}`;
    let inner = pseudo('::before'); el.childNodes.forEach(ch => { inner += freeze(ch, mine, null); }); inner += pseudo('::after');
    return `<${tag}${attrs}${st.length ? ` style="${st.join(';').replace(/"/g, "'")}"` : ''}>${inner}</${tag}>`;
  }
  const ANIM = { fade: 'fade', up: 'rise', down: 'drop', left: 'left', right: 'right', zoom: 'zoom', pop: 'pop', wipe: 'wipe', blur: 'blur', spin: 'flip', none: 'none' };
  const EM = { pulse: 'pulse', shake: 'shake', glow: 'glow' }; const MASK = { circle: 'circle', hexagon: 'hexagon', diamond: 'diamond', arch: 'arch' };
  let deck = null, node = null;
  function show(d, i) { deck = d; stage.innerHTML = ''; node = renderSlide(d.slides[i], d, { mode: 'present', step: Infinity }); stage.appendChild(node);
    const imgs = [...node.querySelectorAll('img')].map(im => im.complete ? null : new Promise(r => { im.onload = im.onerror = r; setTimeout(r, 8000); }));
    const bg = (d.slides[i].bg || {}).image; if (bg) imgs.push(new Promise(r => { const t = new Image(); t.onload = t.onerror = r; t.src = API.resolveSrc(bg); setTimeout(r, 8000); }));
    /* 차트가 자라나는 움직임이 끝난 모습을 옮긴다 */
    return Promise.all(imgs).then(() => document.fonts.ready).then(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))).then(() => new Promise(r => { const t0 = Date.now(); const tick = () => (!document.querySelector('.math-pending') || Date.now() - t0 > 10000) ? r() : setTimeout(tick, 80); tick(); })).then(() => document.fonts.ready).then(() => Promise.race([Promise.all(document.getAnimations().map(a => a.finished.catch(() => { }))), new Promise(r => setTimeout(r, 5000))])).then(() => new Promise(r => requestAnimationFrame(r))); }
  function convert(i) {
    const s = deck.slides[i]; const out = { id: s.id || uid(), layout: 'free', bare: true, notes: s.notes || '', els: [] }; const used = new Set();
    const cs = getComputedStyle(node); const bg = s.bg || {};
    if (bg.image) out.bg = Object.assign({ src: fixSrc(API.resolveSrc(bg.image)), motion: 'none', tone: bg.dim ? 'full' : 'none', dim: +bg.dim || 0, shade: '0,0,0', fill: cs.backgroundColor }, bg.fit === 'contain' ? { fit: 'contain' } : {});
    else out.bg = { fill: cs.backgroundImage && cs.backgroundImage !== 'none' ? cs.backgroundImage : cs.backgroundColor, off: true };
    if (s.hidden) out.hidden = true; const tr = s.transition || deck.transition || 'fade'; out.tr = { fade: 'fade', morph: 'morph', zoom: 'zoom', slide: 'slide', push: 'slide', up: 'up', cover: 'cover', wipe: 'wipe', blur: 'blur', none: 'none' }[tr] || 'fade';
    const r0 = node.getBoundingClientRect();
    const raw = (n, kind, more) => { const r = n.getBoundingClientRect(); const w = Math.round(n.offsetWidth), h = Math.round(n.offsetHeight); return Object.assign({ id: uid(), type: 'dpv', kind, x: Math.round(r.left - r0.left), y: Math.round(r.top - r0.top), w, h, bw: w, bh: h, anim: 'none', html: freeze(n, null, { w, h }) }, more || {}); };
    node.querySelectorAll(':scope > .decor').forEach(n => out.els.push(raw(n, 'decor', { lock: true })));
    s.elements.forEach(e => {
      const n = node.querySelector(`:scope > .el[data-id="${CSS.escape(e.id)}"]`); if (!n) return; let id = e.mk || e.id; while (used.has(id)) id += '_'; used.add(id);
      const b = { id, x: Math.round(e.x), y: Math.round(e.y), w: Math.round(e.w), h: Math.round(e.h) }; if (e.rotate) b.rot = e.rotate; const st = +e.step || 0;
      if (st > 0) { b.step = st; b.anim = ANIM[e.anim] || 'fade'; if (e.dur) b.dur = +e.dur; if (e.delay) b.delay = +e.delay; } else b.anim = 'none';
      if (e.emStep > st) { b.emph = EM[e.emAnim] || 'pulse'; b.emphAt = e.emStep; } if (e.outStep > st) b.exit = e.outStep;
      if (e.link) b.link = e.link; if (e.locked) b.lock = true; if (e.hide) b.hide = true; if (e.group) b.g = e.group; if (e.opacity != null && e.opacity !== 1) b.alpha = +e.opacity;
      if (e.type === 'image' && e.src && (!e.mask || MASK[e.mask])) { const fx = e.fx || {};
        out.els.push(Object.assign(b, { type: 'image', src: fixSrc(API.resolveSrc(e.src)), fit: e.fit === 'cover' ? 'cover' : e.fit === 'fill' ? 'fill' : 'contain', px: e.cropX == null ? 50 : e.cropX, py: e.cropY == null ? 50 : e.cropY, zoom: e.zoom || 1, mask: e.mask ? MASK[e.mask] : e.radius ? 'round' : 'none', radius: +e.radius || 0 },
          e.border ? { stroke: themeColor(e.borderColor || '#ffffff', deckTheme(deck)), sw: +e.border } : {}, e.shadow ? { shadow: true } : {}, fx.b != null && fx.b !== 100 ? { br: fx.b } : {}, fx.c != null && fx.c !== 100 ? { ct: fx.c } : {}, fx.s != null && fx.s !== 100 ? { sat: fx.s } : {}, fx.sepia ? { sepia: fx.sepia } : {}, fx.blur ? { blur: fx.blur } : {}, e.flip ? { flip: true } : {}, e.flipV ? { flipV: true } : {})); return; }
      if (e.type === 'embed') { out.els.push(Object.assign(b, { type: 'embed', url: /^https?:/i.test(e.url || '') ? e.url : fixSrc(e.url || ''), radius: +e.radius || 0 }, e.poster && e.posterOf === e.url ? { poster: fixSrc(API.resolveSrc(e.poster)) } : {}, e.start ? { start: +e.start } : {}, e.end ? { end: +e.end } : {}, e.autoplay ? { autoplay: true } : {}, e.muted ? { muted: true } : {}, e.loop ? { loop: true } : {}, e.shadow ? { shadow: true } : {})); return; }
      let fz = freeze(n, null, { w: b.w, h: b.h });
      /* 목록을 한 줄씩(listSteps): 맨 위 항목마다 나오는 클릭 번호를 적는다 */
      if (e.type === 'text' && e.listSteps) { const t = document.createElement('template'); t.innerHTML = fz; const base = st > 0 ? st : 1; [...t.content.querySelectorAll('li')].filter(li => !li.parentElement.closest('li')).forEach((li, k) => li.setAttribute('data-step', base + k)); fz = t.innerHTML; }
      out.els.push(Object.assign(b, { type: 'dpv', kind: e.type, bw: b.w, bh: b.h, html: fz }));
    });
    const ft = node.querySelector(':scope > .slide-footer'); if (ft) { const num = ft.querySelector('.ft-num'); const f = deck.footer || {}; if (num && f.num) num.textContent = '⟦n⟧' + (f.total ? ' / ⟦N⟧' : ''); out.els.push(raw(ft, 'footer', { lock: true, pg: true })); }
    return out;
  }
  const dark = () => { const m = (getComputedStyle(node).backgroundColor.match(/[\d.]+/g) || [255, 255, 255]).map(Number); return (m[0] * .299 + m[1] * .587 + m[2] * .114) < 110; };
  return { show, convert, dark };
})();
