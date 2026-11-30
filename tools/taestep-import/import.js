/* DPV 교안(decks/*.json)을 TAESTEP 교안(taestep/decks/*.json)으로 옮긴다
   쓰는 법:  저장소 폴더에서  python3 -m http.server 8765  를 띄워 두고
             node tools/taestep-import/import.js [--force] [--port 8765] [--out 대조그림폴더] [--katex katex/dist 폴더] [교안 이름 …]   (이름이 없으면 전부)
   한 장씩 DPV 로 그린 그림과 TAESTEP 으로 그린 그림을 대조해 차이를 적는다(대조표: taestep-import-report.json).
   DPV 의 교안 파일은 읽기만 한다. */
'use strict';
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const args = process.argv.slice(2); const opt = (k, d) => { const i = args.indexOf(k); if (i < 0) return d; const v = args[i + 1]; args.splice(i, 2); return v; };
const force = args.includes('--force'); if (force) args.splice(args.indexOf('--force'), 1);
const katex = opt('--katex', '');
const port = opt('--port', '8765'), outDir = opt('--out', ''), root = path.resolve(__dirname, '../..'); const base = `http://localhost:${port}/`;
const WEB = ['Noto Sans KR', 'Nanum Gothic', 'Gowun Dodum', 'IBM Plex Sans KR', 'Gothic A1', 'Sunflower', 'Orbit', 'Dongle', 'Noto Serif KR', 'Nanum Myeongjo', 'Gowun Batang', 'Hahmlet', 'Song Myung', 'Diphylleia', 'Black Han Sans', 'Do Hyeon', 'Jua', 'Gugi', 'Yeon Sung', 'Stylish', 'Black And White Picture', 'Kirang Haerang', 'Bagel Fat One', 'Gasoek One', 'Nanum Pen Script', 'Nanum Brush Script', 'Gaegu', 'Hi Melody', 'Poor Story', 'Gamja Flower', 'Cute Font', 'Single Day', 'East Sea Dokdo', 'Dokdo', 'Nanum Gothic Coding'];
(async () => {
  const names = args.length ? args : fs.readdirSync(path.join(root, 'decks')).filter(f => f.endsWith('.json')).map(f => f.slice(0, -5)).sort();
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  /* 수식 도구(KaTeX)를 CDN 에서 못 받는 곳에서는 --katex <katex/dist 폴더> 로 대신 준다 */
  if (katex) await ctx.route(/^https:\/\/cdn\.jsdelivr\.net\/npm\/katex@[^/]+\/dist\//, r => { const f = path.join(katex, new URL(r.request().url()).pathname.replace(/^.*\/dist\//, '')); return fs.existsSync(f) ? r.fulfill({ path: f }) : r.abort(); });
  const A = await ctx.newPage(), B = await ctx.newPage(); const errs = []; A.on('pageerror', e => errs.push('DPV ' + e)); B.on('pageerror', e => errs.push('TS ' + e));
  await A.goto(base + 'tools/taestep-import/harness.html'); await B.goto(base + 'tools/taestep-import/view.html'); await A.waitForFunction(() => typeof TSI !== 'undefined' && typeof renderSlide === 'function'); await B.waitForFunction(() => typeof TS !== 'undefined' && typeof showT === 'function');
  /* DPV 의 폴더(gyoan-folders.json: 교안 이름 → 폴더) */
  let fold = {}; try { const j = JSON.parse(fs.readFileSync(path.join(root, 'gyoan-folders.json'), 'utf8')); const nm = {}; (j.folders || []).forEach(f => { nm[f.id] = f.name; }); Object.keys(j.decks || {}).forEach(k => { if (nm[j.decks[k]]) fold[k] = nm[j.decks[k]]; }); } catch (e) { }
  const ixPath = path.join(root, 'taestep/decks/index.json'); const ix = JSON.parse(fs.readFileSync(ixPath, 'utf8')); const report = [];
  for (const name of names) {
    /* 이미 옮긴 교안은 TAESTEP 에서 고쳤을 수 있으므로 --force 없이는 덮어쓰지 않는다 */
    /* 암호화된(잠근 폴더) 교안은 --force 로도 덮어쓰지 않는다 */
    try { if (JSON.parse(fs.readFileSync(path.join(root, 'taestep/decks', name + '.json'), 'utf8')).enc) { console.log(`${name} — 암호화된 교안이라 건너뜀`); continue; } } catch (e) { }
    if (!force && fs.existsSync(path.join(root, 'taestep/decks', name + '.json'))) { console.log(`${name} — 이미 있어 건너뜀 (--force 로 다시 옮김)`); continue; }
    const src = JSON.parse(fs.readFileSync(path.join(root, 'decks', name + '.json'), 'utf8')); const N = src.slides.length; const slides = [], shots = []; let dark = false; const t0 = Date.now();
    await A.evaluate(d => { window.__deck = typeof normalizeDeck === 'function' ? (normalizeDeck(d) || d) : d; }, src);
    /* 첫 장은 그림 · 글꼴을 받는 시간이 필요하다: 한 번 그려 두고 잠깐 기다린 뒤에 시작 */
    await A.evaluate(() => TSI.show(window.__deck, 0)); await A.waitForTimeout(1500);
    for (let i = 0; i < N; i++) { await A.evaluate(i => TSI.show(window.__deck, i), i); shots.push(await A.locator('#stage').screenshot({ type: 'png' })); if (i === 0) dark = await A.evaluate(() => TSI.dark()); slides.push(await A.evaluate(i => TSI.convert(i), i)); }
    const now = new Date().toISOString();
    const deck = { app: 'taestep', v: 1, id: name, title: src.title || name, theme: dark ? 'midnight' : 'paper', transition: 'fade', from: 'dpv', created: src.created || now, modified: now, slides }; if (fold[name]) deck.folder = fold[name];
    /* 원본이 Google Fonts 로 불러 쓰던 글꼴 이름을 적어 둔다 (TAESTEP 이 같은 글꼴을 불러온다) */
    const fams = new Set(); slides.forEach(s => s.els.forEach(e => { if (e.type === 'dpv') (e.html.match(/font-family:\s*'?[^,;'"]+/g) || []).forEach(m => fams.add(m.replace(/font-family:\s*'?/, '').trim())); })); const web = [...fams].filter(f => WEB.includes(f)); if ([...fams].some(f => /^KaTeX_/.test(f))) web.push('KaTeX'); if (web.length) deck.fonts = web;
    const rows = []; let worst = 0;
    await B.evaluate(d => { window.__deck = d; }, deck);
    await B.evaluate(() => showT(window.__deck, 0)); await B.waitForTimeout(1500); if (N > 1) { await B.evaluate(() => showT(window.__deck, 1)); await B.waitForTimeout(800); }
    for (let i = 0; i < N; i++) { await B.evaluate(i => showT(window.__deck, i), i); const shot = await B.locator('#stage').screenshot({ type: 'png' }); const d = await B.evaluate(([a, c]) => diff(a, c), ['data:image/png;base64,' + shots[i].toString('base64'), 'data:image/png;base64,' + shot.toString('base64')]);
      rows.push(Object.assign({ slide: i + 1 }, d)); worst = Math.max(worst, d.bad);
      if (outDir && (d.bad > 0.6 || i < 2)) { fs.mkdirSync(outDir, { recursive: true }); const f = path.join(outDir, `${name.slice(0, 20).replace(/[^\w가-힣]+/g, '_')}-${String(i + 1).padStart(3, '0')}`); fs.writeFileSync(f + '-a.png', shots[i]); fs.writeFileSync(f + '-b.png', shot); } }
    const text = JSON.stringify(deck, null, 1); fs.writeFileSync(path.join(root, 'taestep/decks', name + '.json'), text);
    ix.items = (ix.items || []).filter(x => x.id !== name); ix.items.push({ id: name, title: deck.title, subtitle: 'DPV 에서 옮김', audience: '', minutes: 0, slides: N, theme: deck.theme, modified: now, folder: deck.folder || '' });
    const bad = rows.filter(r => r.bad > 0.6); const kinds = {}; slides.forEach(s => s.els.forEach(e => { kinds[e.type] = (kinds[e.type] || 0) + 1; }));
    report.push({ name, slides: N, kb: Math.round(text.length / 1024), els: kinds, avgBad: Math.round(rows.reduce((a, r) => a + r.bad, 0) / N * 100) / 100, worst, differ: bad.map(r => `${r.slide}(${r.bad}%)`) });
    console.log(`${name} — ${N}장 · ${Math.round(text.length / 1024)}KB · 요소 ${JSON.stringify(kinds)} · 평균 차이 ${report[report.length - 1].avgBad}% · 가장 큰 차이 ${worst}% · 다른 장 ${bad.length ? bad.map(r => `${r.slide}(${r.bad}%)`).join(' ') : '없음'} · ${Math.round((Date.now() - t0) / 1000)}초`);
  }
  fs.writeFileSync(ixPath, JSON.stringify(ix, null, 1)); /* 대조표는 교안별로 쌓는다 (일부만 다시 옮겨도 나머지 기록이 남게) */
  const rp = path.join(root, 'tools/taestep-import/report.json'); let old = []; try { old = JSON.parse(fs.readFileSync(rp, 'utf8')).report || []; } catch (e) { }
  const done = new Set(report.map(r => r.name)); const all = old.filter(r => !done.has(r.name)).concat(report.map(r => Object.assign({ at: new Date().toISOString() }, r))).sort((a, b) => a.name.localeCompare(b.name, 'ko'));
  fs.writeFileSync(rp, JSON.stringify({ at: new Date().toISOString(), report: all }, null, 1));
  if (errs.length) console.log('오류:', [...new Set(errs)].slice(0, 8).join(' | ')); await b.close();
})();
