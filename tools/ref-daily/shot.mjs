// 레퍼런스 교안 화면 점검 — 발표 화면을 띄워 장마다 모든 클릭을 누른 뒤 캡처한다.
// 쓰기: node tools/ref-daily/shot.mjs "<교안 이름>" <저장 폴더> [화면=1920x1080] [장=all | 1,3,5 | 2-6] [base=http://127.0.0.1:8765]
// 결과: <폴더>/<가로>-<장>.jpg + 넘침 · 작은 글자 점검 줄
import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
import fs from 'fs';
const [, , deck, out, vp = '1920x1080', which = 'all', base = 'http://127.0.0.1:8765'] = process.argv;
const [W, H] = vp.split('x').map(Number);
fs.mkdirSync(out, { recursive: true });
const d = JSON.parse(fs.readFileSync(new URL('../../taestep/decks/' + deck + '.json', import.meta.url)));
const N = d.slides.length;
let list = [];
if (which === 'all') list = [...Array(N).keys()].map(i => i + 1);
else for (const p of which.split(',')) { const [a, b] = p.split('-').map(Number); for (let i = a; i <= (b || a); i++) list.push(i); }
const b = await chromium.launch();
const pg = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
const errs = []; pg.on('pageerror', e => errs.push(String(e)));
for (const n of list) {
  const s = d.slides[n - 1]; const mx = Math.max(0, ...s.els.map(e => Math.max(e.step || 0, e.exit ? 0 : 0)));
  await pg.goto('about:blank');
  await pg.goto(`${base}/taestep/play.html?deck=${encodeURIComponent(deck)}&motion=0#${n}`, { waitUntil: 'networkidle' });
  await pg.waitForTimeout(500);
  for (let k = 0; k < mx; k++) { await pg.keyboard.press('ArrowRight'); await pg.waitForTimeout(120); }
  await pg.waitForTimeout(700);
  await pg.screenshot({ path: `${out}/${W}-${String(n).padStart(2, '0')}.jpg`, type: 'jpeg', quality: 80 });
  // 글상자 넘침(글이 상자보다 큼) 점검 — 1920 기준 요소 좌표로
  const over = await pg.evaluate(() => [...document.querySelectorAll('.ts-slide.is-active .ts-el-text')].map(e => { const t = e.querySelector('.tx-in'); if (!t) return null; const r = t.getBoundingClientRect(), b = e.getBoundingClientRect(); return (r.height > b.height + 8 || r.width > b.width + 8) ? e.dataset.el + ':' + t.textContent.trim().slice(0, 16) + '(' + Math.round(r.height - b.height) + ')' : null; }).filter(Boolean).slice(0, 12));
  if (over.length) console.log('! 넘침?', n, over.join(' | '));
}
if (errs.length) console.log('! 오류', errs.slice(0, 5));
await b.close(); console.log('shot', deck.slice(0, 14), vp, list.length, '장');
