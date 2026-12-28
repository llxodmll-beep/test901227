// 해설 장 왼쪽 그림의 원본: 앞 장(현장)의 마지막 모습에서 글 · 이름표 · 확대 창을 빼고 3배(43쪽은 조각이 많아 2배)로 뽑는다(2026-12-28)
//   서버: python3 tools/ref-daily/serve.py 8765  →  NODE_PATH=$(npm root -g) node tools/firstin-deck/cut/r58_exscene.mjs <나갈 폴더> <장 id:클릭> …
//   이어서 r58_exscene.py 로 자른다
import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
const [out, ...J] = process.argv.slice(2), N = encodeURIComponent('실기평가표 해설 (선착대장)'), B = 'http://127.0.0.1:8765/taestep/';
const D = await (await fetch(B + 'decks/' + N + '.json')).json();
await Promise.all(J.map(async j => {
  const [id, k] = j.split(':'), n = D.slides.findIndex(s => s.id === id) + 1, s = D.slides[n - 1];
  const hide = s.els.filter(e => !['image', 'video'].includes(e.type) || /lens|arrow/.test(e.src || '')).map(e => e.id);
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: id === 'sc-safety' ? 2 : 3 });
  await p.goto(`${B}play.html?deck=${N}#${n}`); await p.waitForSelector('.ts-slide.is-active'); await p.waitForTimeout(4000);
  for (let q = 0; q < +k; q++) { await p.keyboard.press('ArrowRight'); await p.waitForTimeout(q == k - 1 ? (id === 'sc-safety' ? 24000 : 9000) : 2500); }
  const c = await p.evaluate(h => { let c = 0; for (const e of document.querySelectorAll('.ts-slide.is-active [data-el]')) if (h.includes(e.dataset.el)) { e.style.setProperty('visibility', 'hidden', 'important'); e.querySelectorAll('*').forEach(x => x.style.setProperty('visibility', 'hidden', 'important')); c++; } return c; }, hide);
  await p.evaluate(() => { let e = document.querySelector('.ts-slide.is-active'); while (e && e !== document.body) { for (const x of e.parentElement.children) if (x !== e) x.style.setProperty('visibility', 'hidden', 'important'); e = e.parentElement; } });      // 쪽 번호 · 메뉴 손잡이는 찍지 않는다
  await p.waitForTimeout(300); await p.screenshot({ path: `${out}/${id}-${k}.png` }); console.log(id, n, 'hide', hide.length, c); await b.close();
}));
