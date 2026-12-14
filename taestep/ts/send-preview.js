/* TAESTEP 전송함 — 첫 장 미리보기 만들기 (보내는 기기에서, 보내는 순간에 한 번)
   TSPreview.make(file) → { t:'img', d:dataURL, w, h, label } · { t:'tbl', rows, label } · { t:'txt', text, label } · null
   - 그림: 줄여서 JPEG
   - PDF: 첫 쪽(pdf.js — 앱에 들어 있음, PDF 를 보낼 때만 불러옴)
   - 한글 hwpx · hwp: 한글이 저장할 때 넣어 두는 첫 쪽 그림(PrvImage), 없으면 미리보기 글(PrvText)
   - 워드 · 엑셀 · PPT(새 형식): 저장된 첫 장 그림(docProps/thumbnail), 없으면 엑셀은 첫 시트 앞부분 표 · 워드/PPT 는 첫 쪽 글
   - 글 · csv: 앞부분
   만들지 못하면 null(그 파일은 미리보기 없이 보낸다). */
(function () {
  'use strict';
  const W = 520, H = 720;
  const ext = n => (String(n || '').split('.').pop() || '').toLowerCase();
  const sniff = u8 => u8[0] === 0x89 && u8[1] === 0x50 ? 'image/png' : u8[0] === 0xFF && u8[1] === 0xD8 ? 'image/jpeg' : u8[0] === 0x47 && u8[1] === 0x49 ? 'image/gif' : u8[0] === 0x42 && u8[1] === 0x4D ? 'image/bmp' : '';

  /* 그림 → 줄인 JPEG */
  async function shrink(blob, label) {
    let src = null, w = 0, h = 0;
    try { src = await createImageBitmap(blob); w = src.width; h = src.height; }
    catch { const u = URL.createObjectURL(blob); try { const im = new Image(); im.src = u; await im.decode(); src = im; w = im.naturalWidth; h = im.naturalHeight; } catch { return null; } finally { setTimeout(() => URL.revokeObjectURL(u), 2000); } }
    if (!w || !h) return null;
    const s = Math.min(1, W / w, H / h), cw = Math.max(1, Math.round(w * s)), ch = Math.max(1, Math.round(h * s));
    const c = document.createElement('canvas'); c.width = cw; c.height = ch; const x = c.getContext('2d');
    x.fillStyle = '#fff'; x.fillRect(0, 0, cw, ch); x.drawImage(src, 0, 0, cw, ch); try { src.close && src.close(); } catch {}
    return { t: 'img', d: c.toDataURL('image/jpeg', .82), w: cw, h: ch, label };
  }

  /* PDF 첫 쪽 */
  let pdfLib = null; const pdfBase = new URL('vendor/pdfjs/', (document.currentScript && document.currentScript.src) || new URL('ts/', location.href).href).href;
  async function pdf(u8) {
    if (!pdfLib) { pdfLib = await import(pdfBase + 'pdf.min.mjs'); pdfLib.GlobalWorkerOptions.workerSrc = pdfBase + 'pdf.worker.min.mjs'; }
    const doc = await pdfLib.getDocument({ data: u8, cMapUrl: pdfBase + 'cmaps/', cMapPacked: true, standardFontDataUrl: pdfBase + 'standard_fonts/' }).promise;
    try {
      const pg = await doc.getPage(1), b = pg.getViewport({ scale: 1 }), vp = pg.getViewport({ scale: Math.min(W / b.width, H / b.height) });
      const c = document.createElement('canvas'); c.width = Math.round(vp.width); c.height = Math.round(vp.height); const x = c.getContext('2d');
      x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); await pg.render({ canvasContext: x, viewport: vp }).promise;
      return { t: 'img', d: c.toDataURL('image/jpeg', .82), w: c.width, h: c.height, label: `PDF · 첫 쪽 / 전체 ${doc.numPages}쪽` };
    } finally { try { doc.destroy(); } catch {} }
  }

  /* ZIP(hwpx · docx · xlsx · pptx) — 필요한 항목만 푼다 */
  function zipDir(u8) {
    const dv = new DataView(u8.buffer, u8.byteOffset, u8.byteLength); let e = -1;
    for (let i = u8.length - 22; i >= Math.max(0, u8.length - 65557); i--) if (dv.getUint32(i, true) === 0x06054b50) { e = i; break; }
    if (e < 0) return null; const n = dv.getUint16(e + 10, true); let p = dv.getUint32(e + 16, true); const m = new Map(), td = new TextDecoder('utf-8');
    for (let k = 0; k < n && p + 46 <= u8.length; k++) {
      if (dv.getUint32(p, true) !== 0x02014b50) break;
      const meth = dv.getUint16(p + 10, true), cs = dv.getUint32(p + 20, true), nl = dv.getUint16(p + 28, true), xl = dv.getUint16(p + 30, true), cl = dv.getUint16(p + 32, true), lo = dv.getUint32(p + 42, true);
      m.set(td.decode(u8.subarray(p + 46, p + 46 + nl)), { meth, cs, lo }); p += 46 + nl + xl + cl;
    }
    return {
      names: [...m.keys()],
      async get(name) {
        const f = m.get(name); if (!f) return null; const st = f.lo + 30 + dv.getUint16(f.lo + 26, true) + dv.getUint16(f.lo + 28, true), raw = u8.subarray(st, st + f.cs);
        if (f.meth === 0) return raw.slice(); if (f.meth !== 8) return null;
        return new Uint8Array(await new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer());
      }
    };
  }
  const xml = u8 => new DOMParser().parseFromString(new TextDecoder('utf-8').decode(u8), 'application/xml');
  const tags = (d, n) => [...d.getElementsByTagName('*')].filter(e => e.localName === n);
  const clip = (s, n) => { s = s.replace(/\r/g, '').replace(/\n{3,}/g, '\n\n').trim(); return s.length > n ? s.slice(0, n) + '…' : s; };

  /* 거의 흰 종이뿐인 그림(빈 견본 썸네일)은 쓰지 않는다 */
  async function blank(d) {
    try { const im = new Image(); im.src = d; await im.decode(); const c = document.createElement('canvas'); c.width = c.height = 24; const x = c.getContext('2d'); x.drawImage(im, 0, 0, 24, 24);
      const px = x.getImageData(0, 0, 24, 24).data; let ink = 0; for (let i = 0; i < px.length; i += 4) if (px[i] < 235 || px[i + 1] < 235 || px[i + 2] < 235) ink++; return ink < 3; } catch { return false; }
  }
  async function zipThumb(z, label) {
    for (const n of z.names) if (/^(docProps\/thumbnail\.(jpe?g|png)|Preview\/PrvImage\.(png|jpe?g|gif|bmp))$/i.test(n)) {
      const u8 = await z.get(n); const mt = u8 && sniff(u8); if (mt) { const r = await shrink(new Blob([u8], { type: mt }), label); if (r && !(await blank(r.d))) return r; }
    }
    return null;
  }
  async function xlsx(z) {
    const ss = []; const sst = await z.get('xl/sharedStrings.xml');
    if (sst) for (const si of tags(xml(sst), 'si')) ss.push(tags(si, 't').map(t => t.textContent).join(''));
    let sheet = 'xl/worksheets/sheet1.xml'; if (!z.names.includes(sheet)) sheet = z.names.filter(n => /^xl\/worksheets\/[^/]+\.xml$/.test(n)).sort()[0];
    const sx = sheet && await z.get(sheet); if (!sx) return null;
    const col = r => { let c = 0; for (const ch of String(r).replace(/\d+/g, '')) c = c * 26 + ch.charCodeAt(0) - 64; return c - 1; };
    const rows = []; let maxC = 0;
    for (const row of tags(xml(sx), 'row')) {
      if (rows.length >= 14) break; const cells = [];
      for (const c of tags(row, 'c')) {
        const ci = col(c.getAttribute('r') || 'A'); if (ci > 7) continue; const t = c.getAttribute('t'); const v = tags(c, 'v')[0];
        let s = t === 's' && v ? (ss[+v.textContent] || '') : t === 'inlineStr' ? tags(c, 't').map(x => x.textContent).join('') : v ? v.textContent : '';
        if (/^-?\d+\.\d{5,}$/.test(s)) s = String(+(+s).toFixed(4)); cells[ci] = clip(s, 40);
      }
      if (cells.some(x => x)) { rows.push(cells); maxC = Math.max(maxC, cells.length); }
    }
    if (!rows.length) return null;
    return { t: 'tbl', rows: rows.map(r => Array.from({ length: maxC }, (_, i) => r[i] || '')), label: '엑셀 · 첫 시트 앞부분' };
  }
  async function docx(z) { const d = await z.get('word/document.xml'); if (!d) return null; const t = tags(xml(d), 'p').map(p => tags(p, 't').map(x => x.textContent).join('')).join('\n'); return t.trim() ? { t: 'txt', text: clip(t, 900), label: '워드 · 첫 쪽 글' } : null; }
  async function pptx(z) { const d = await z.get('ppt/slides/slide1.xml'); if (!d) return null; const t = tags(xml(d), 'p').map(p => tags(p, 't').map(x => x.textContent).join('')).filter(Boolean).join('\n'); return t.trim() ? { t: 'txt', text: clip(t, 700), label: 'PPT · 첫 장 글' } : null; }
  async function hwpxText(z) { const d = await z.get('Preview/PrvText.txt'); return d ? { t: 'txt', text: clip(new TextDecoder('utf-8').decode(d), 900), label: '한글 · 첫 쪽 글' } : null; }

  /* 옛 한글(hwp) — 복합 문서(CFB) 안의 PrvImage · PrvText */
  function cfb(u8) {
    const dv = new DataView(u8.buffer, u8.byteOffset, u8.byteLength);
    if (dv.getUint32(0, true) !== 0xE011CFD0) return null;
    const ss = 1 << dv.getUint16(30, true), ms = 1 << dv.getUint16(32, true), cut = dv.getUint32(56, true);
    const sec = i => 512 + i * ss; const fatIds = [];
    for (let i = 0; i < 109; i++) { const v = dv.getUint32(76 + i * 4, true); if (v >= 0xFFFFFFFA) break; fatIds.push(v); }
    let di = dv.getUint32(68, true), nd = dv.getUint32(72, true);
    while (nd-- > 0 && di < 0xFFFFFFFA && sec(di) + ss <= u8.length) { for (let i = 0; i < ss / 4 - 1; i++) { const v = dv.getUint32(sec(di) + i * 4, true); if (v < 0xFFFFFFFA) fatIds.push(v); } di = dv.getUint32(sec(di) + ss - 4, true); }
    const fat = []; for (const f of fatIds) for (let i = 0; i < ss / 4; i++) fat.push(dv.getUint32(sec(f) + i * 4, true));
    const chain = (s, max) => { const out = []; let n = 0; while (s < 0xFFFFFFFA && n++ < max) { out.push(s); s = fat[s]; } return out; };
    const read = (s, size) => { const ids = chain(s, Math.ceil(size / ss) + 2), o = new Uint8Array(ids.length * ss); ids.forEach((id, k) => o.set(u8.subarray(sec(id), sec(id) + ss), k * ss)); return o.subarray(0, size); };
    const dirS = dv.getUint32(48, true), dirB = read(dirS, chain(dirS, 1e5).length * ss), ents = [];
    for (let o = 0; o + 128 <= dirB.length; o += 128) {
      const d = new DataView(dirB.buffer, dirB.byteOffset + o, 128), nl = d.getUint16(64, true);
      ents.push({ name: new TextDecoder('utf-16le').decode(dirB.subarray(o, o + Math.max(0, nl - 2))), type: d.getUint8(66), start: d.getUint32(116, true), size: d.getUint32(120, true) });
    }
    const root = ents[0]; let mini = null, mfat = null;
    const get = name => {
      const e = ents.find(x => x.type === 2 && x.name === name); if (!e) return null;
      if (e.size >= cut) return read(e.start, e.size);
      if (!mini) { mini = read(root.start, root.size); const mf = dv.getUint32(60, true), mfn = dv.getUint32(64, true); const b = mfn ? read(mf, mfn * ss) : new Uint8Array(0); const mdv = new DataView(b.buffer, b.byteOffset, b.byteLength); mfat = []; for (let i = 0; i + 4 <= b.length; i += 4) mfat.push(mdv.getUint32(i, true)); }
      const o = new Uint8Array(e.size); let s = e.start, k = 0; while (s < 0xFFFFFFFA && k < e.size) { o.set(mini.subarray(s * ms, s * ms + Math.min(ms, e.size - k)), k); k += ms; s = mfat[s]; }
      return o;
    };
    return { get };
  }
  async function hwp(u8) {
    const c = cfb(u8); if (!c) return null;
    const im = c.get('PrvImage'); const mt = im && sniff(im);
    if (mt) { const r = await shrink(new Blob([im], { type: mt }), '한글 · 첫 쪽'); if (r) return r; }
    const tx = c.get('PrvText'); if (tx && tx.length) { const s = new TextDecoder('utf-16le').decode(tx).replace(/\0/g, ''); if (s.trim()) return { t: 'txt', text: clip(s.replace(/<([^<>]*)>/g, '$1'), 900), label: '한글 · 첫 쪽 글' }; }
    return null;
  }

  /* 글 · csv */
  async function text(file, e) {
    const u8 = new Uint8Array(await file.slice(0, 8192).arrayBuffer());
    let s = new TextDecoder('utf-8').decode(u8); if ((s.match(/�/g) || []).length > 3) { try { s = new TextDecoder('euc-kr').decode(u8); } catch {} }
    s = s.replace(/^﻿/, '');
    if (e === 'csv') { const rows = s.split(/\r?\n/).filter(Boolean).slice(0, 14).map(l => l.split(',').slice(0, 8).map(x => clip(x.replace(/^"|"$/g, ''), 40))); const n = Math.max(...rows.map(r => r.length)); return rows.length ? { t: 'tbl', rows: rows.map(r => Array.from({ length: n }, (_, i) => r[i] || '')), label: 'CSV · 앞부분' } : null; }
    return s.trim() ? { t: 'txt', text: clip(s, 900), label: '글 · 앞부분' } : null;
  }

  async function make(file) {
    const e = ext(file.name), type = file.type || '';
    if (/^image\//.test(type) || /^(jpe?g|png|gif|webp|bmp|avif)$/.test(e)) return shrink(file, '그림');
    if (e === 'pdf' || type === 'application/pdf') return pdf(new Uint8Array(await file.arrayBuffer()));
    if (/^(txt|md|csv|log)$/.test(e)) return text(file, e);
    if (file.size > 60 * 1024 * 1024) return null;
    if (e === 'hwp') return hwp(new Uint8Array(await file.arrayBuffer()));
    if (/^(hwpx|docx|xlsx|pptx)$/.test(e)) {
      const z = zipDir(new Uint8Array(await file.arrayBuffer())); if (!z) return null;
      const label = { hwpx: '한글 · 첫 쪽', docx: '워드 · 첫 쪽', xlsx: '엑셀 · 첫 장', pptx: 'PPT · 첫 장' }[e];
      const th = await zipThumb(z, label); if (th) return th;
      return e === 'xlsx' ? xlsx(z) : e === 'docx' ? docx(z) : e === 'pptx' ? pptx(z) : hwpxText(z);
    }
    return null;
  }
  /* 너무 오래 걸리면 미리보기 없이 보낸다 */
  async function safe(file, ms) {
    try { return await Promise.race([make(file), new Promise(z => setTimeout(() => z(null), ms || 15000))]); } catch (e) { return null; }
  }
  window.TSPreview = { make, safe, hwp, cfb, zipDir };
})();
