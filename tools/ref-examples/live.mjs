// 예시(되풀이 영상)가 발표 화면에서 실제로 도는지 본다 — 동작을 켠 채 모든 클릭 뒤 몇 초 간격으로 찍는다.
// 쓰기: node tools/ref-examples/live.mjs "<교안 이름>" <저장 폴더> <장,장…> [화면=1920x1080] [초=1.5,3] [base=http://127.0.0.1:8765]
import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
import fs from 'fs';
const [, , deck, out, which, vp = '1920x1080', secs = '1.5,3', base = 'http://127.0.0.1:8765'] = process.argv;
const [W, H] = vp.split('x').map(Number); fs.mkdirSync(out, { recursive: true });
const d = JSON.parse(fs.readFileSync(new URL('../../taestep/decks/' + deck + '.json', import.meta.url)));
const b = await chromium.launch(); const cx = await b.newContext({ viewport: { width: W, height: H }, serviceWorkers: 'block' });
const pg = await cx.newPage(); const errs = []; pg.on('pageerror', e => errs.push(String(e)));
for (const n of which.split(',').map(Number)) {
  const s = d.slides[n - 1], mx = Math.max(0, ...s.els.map(e => e.step || 0));
  await pg.goto('about:blank'); await pg.goto(`${base}/taestep/play.html?deck=${encodeURIComponent(deck)}#${n}`, { waitUntil: 'networkidle' }); await pg.waitForTimeout(900);
  for (let k = 0; k < mx; k++) { await pg.keyboard.press('ArrowRight'); await pg.waitForTimeout(700); }
  const fr = await pg.evaluate(() => [...document.querySelectorAll('.ts-slide.is-active video')].filter(v => !v.paused && v.currentTime > 0).length);
  let t = 0; for (const x of secs.split(',').map(Number)) { await pg.waitForTimeout((x - t) * 1000); t = x; await pg.screenshot({ path: `${out}/live-${W}-${String(n).padStart(2, '0')}-${x}.jpg`, type: 'jpeg', quality: 82 }); }
  console.log('장', n, '도는 영상', fr);
}
if (errs.length) console.log('! 오류', errs.slice(0, 5));
await b.close();
