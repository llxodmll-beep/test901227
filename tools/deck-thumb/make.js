/* 교안 목록 카드의 작은 그림 만들기 — taestep/decks-thumb/<교안>.webp (4장을 2×2 로 담은 한 장) + index.json
   저장소를 python3 -m http.server 8765 로 연 뒤:  NODE_PATH=$(npm root -g) node tools/deck-thumb/make.js [--all]
   내용이 바뀐 교안만 다시 만든다. 암호화된 교안(enc)은 만들지 않고, 전에 만든 것이 있으면 지운다. */
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), crypto = require('crypto');
const ROOT = path.join(__dirname, '../../taestep'), OUT = path.join(ROOT, 'decks-thumb'), IX = path.join(OUT, 'index.json'), URL0 = process.env.BASE || 'http://localhost:8765/taestep/';
const out = ix => '{\n' + Object.keys(ix).sort().map(k => JSON.stringify(k) + ': ' + JSON.stringify(ix[k])).join(',\n') + '\n}\n';
(async () => {
  const items = JSON.parse(fs.readFileSync(path.join(ROOT, 'decks/index.json'), 'utf8')).items; let old = {}; try { old = JSON.parse(fs.readFileSync(IX, 'utf8')); } catch (e) { }
  const ix = {}, todo = [];
  for (const x of items) { const f = path.join(ROOT, 'decks', x.id + '.json'); if (!fs.existsSync(f)) continue; const raw = fs.readFileSync(f, 'utf8'), d = JSON.parse(raw); if (d.enc || !(d.slides || []).length) continue;
    const h = crypto.createHash('sha1').update(raw).digest('hex').slice(0, 10), o = old[x.id];
    if (!process.argv.includes('--all') && o && o.h === h && fs.existsSync(path.join(OUT, x.id + '.webp'))) ix[x.id] = Object.assign(o, { m: x.modified }); else todo.push([x, h, d]); }
  if (!todo.length && Object.keys(ix).every(k => ix[k].s) && Object.keys(old).length === Object.keys(ix).length) { fs.writeFileSync(IX, out(ix)); console.log('모두 그대로'); return; }
  const b = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {}); const c = await b.newContext({ viewport: { width: 960, height: 540 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
  const work = async () => { const p = await c.newPage(); await p.route('**/admin.json*', r => r.fulfill({ status: 404, body: '' })); await p.goto(URL0 + 'device.html');
    for (let t; (t = todo.shift());) { const [x, h, d] = t;
      const n = await p.evaluate(async ({ d }) => { document.body.innerHTML = '<div id="Z" style="position:fixed;inset:0;z-index:9999;background:#121314;display:grid;grid-template-columns:1fr 1fr;gap:2px"></div>'; const Z = document.getElementById('Z');
        const L = TS.pick4(d); if (L.length === 1) Z.style.display = 'block';
        for (const [s, i] of L) { const q = document.createElement('div'); q.style.cssText = 'position:relative;overflow:hidden;background:#161516;' + (L.length === 1 ? 'width:960px;height:540px' : 'height:269px'); Z.appendChild(q); TS.thumb(d, s, i, d.slides.length, q); q.querySelectorAll('video').forEach(v => { if (v.getAttribute('poster')) { v.preload = 'none'; v.removeAttribute('src'); v.load(); } }); }
        await TS.settled(Z, 15000); return L.map(l => l[1] + 1); }, { d });
      await p.waitForTimeout(250); const png = await p.screenshot(); // webp 로 줄이기는 브라우저 캔버스로
      const w = await p.evaluate(async u => { const im = new Image(); im.src = u; await im.decode(); const k = document.createElement('canvas'); k.width = 960; k.height = 540; k.getContext('2d').drawImage(im, 0, 0); return k.toDataURL('image/webp', .8).split(',')[1]; }, 'data:image/png;base64,' + png.toString('base64'));
      fs.writeFileSync(path.join(OUT, x.id + '.webp'), Buffer.from(w, 'base64')); ix[x.id] = { m: x.modified, h, n }; console.log(x.id, n.join(',')); }
    await p.close(); };
  await Promise.all([work(), work(), work()]);
  /* s = 아주 작게 줄인 그림(28×16, 글자로 담음) — 카드 그림을 받는 동안 검은 칸 대신 바탕에 깔린다(2026-12-29) */
  const q = await c.newPage(); await q.goto(URL0 + 'device.html'); for (const id of Object.keys(ix)) if (!ix[id].s) ix[id].s = await q.evaluate(async u => { const im = new Image(); im.src = u; await im.decode(); const k = document.createElement('canvas'); k.width = 28; k.height = 16; const g = k.getContext('2d'); g.imageSmoothingQuality = 'high'; g.drawImage(im, 0, 0, 28, 16); return k.toDataURL('image/webp', .3).split(',')[1]; }, 'data:image/webp;base64,' + fs.readFileSync(path.join(OUT, id + '.webp')).toString('base64'));
  await b.close();
  for (const f of fs.readdirSync(OUT)) if (f.endsWith('.webp') && !ix[f.slice(0, -5)]) { fs.unlinkSync(path.join(OUT, f)); console.log('지움', f); }
  fs.writeFileSync(IX, out(ix)); console.log(Object.keys(ix).length + '개');
})();
