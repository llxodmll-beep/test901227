// 견본 그림 뽑기 — HTML · CSS 로 그린 작은 견본을 Chromium 으로 그려 그림 파일로 저장한다(레퍼런스 교안의 스타일 · 차트 · 글꼴 견본).
// 쓰기: node tools/ref-daily/tiles.mjs <tiles.json> — [{ out: "taestep/media/dref/…jpg", w, h, html, css?, bg?, scale? }]
// html 안에서 Pretendard 는 바로 쓸 수 있고, 다른 글꼴은 css 에 @font-face(file:// 주소)를 적는다.
import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
import fs from 'fs'; import os from 'os'; import path from 'path'; import { fileURLToPath } from 'url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const tiles = JSON.parse(fs.readFileSync(process.argv[2]));
const b = await chromium.launch(); let seq = 0;
const font = 'file://' + path.join(ROOT, 'taestep/ts/fonts/PretendardVariable.woff2');
for (const t of tiles) {
  const pg = await b.newPage({ viewport: { width: t.w, height: t.h }, deviceScaleFactor: t.scale || 2 });
  // 파일로 써서 file:// 로 연다 — setContent(about:blank)에서는 file:// 글꼴 · 그림을 못 읽는다
  const tmp = path.join(os.tmpdir(), 'tile-' + process.pid + '-' + (seq++) + '.html');
  fs.writeFileSync(tmp, `<!doctype html><meta charset="utf-8"><style>@font-face{font-family:Pretendard;src:url("${font}") format("woff2");font-weight:100 900}
*{box-sizing:border-box;margin:0;padding:0}html,body{width:${t.w}px;height:${t.h}px;overflow:hidden;font-family:Pretendard,sans-serif;background:${t.bg || '#fff'}}
.abs{position:absolute}${t.css || ''}</style><body><div style="position:relative;width:100%;height:100%;overflow:hidden">${t.html}</div>`);
  await pg.goto('file://' + tmp, { waitUntil: 'load' });
  await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(60);
  const out = path.join(ROOT, t.out); fs.mkdirSync(path.dirname(out), { recursive: true });
  const png = out.endsWith('.png');
  await pg.screenshot({ path: out, type: png ? 'png' : 'jpeg', ...(png ? {} : { quality: 88 }) });
  await pg.close(); fs.unlinkSync(tmp);
}
await b.close(); console.log('tiles', tiles.length);
