// 「예시 붙이기」 시연 원본(tools/ref-examples/ex.html)을 한 프레임씩 찍어 되풀이 영상 + 멈춘 그림으로 만든다.
// 쓰기: python3 tools/ref-daily/serve.py 8765 &  →  node tools/ref-examples/render.mjs <이름 …> [--sheet 폴더]
// 결과: taestep/media/exlab/<이름>.mp4(무음 · 30fps · faststart · 처음과 끝이 이어짐) + <이름>.jpg
// 이미 올라간 이름은 덮어쓰지 않는다 — 고치면 새 이름(<이름>-b)으로 만든다(CLAUDE.md 「그림 교체」).
import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
import fs from 'fs'; import os from 'os'; import path from 'path'; import { execFileSync } from 'child_process';
const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..', '..');
const out = path.join(root, 'taestep', 'media', 'exlab'); fs.mkdirSync(out, { recursive: true });
let args = process.argv.slice(2), sheet = null; const si = args.indexOf('--sheet'); if (si >= 0) { sheet = args[si + 1]; args.splice(si, 2); }
const FPS = 30, K = 1.5, b = await chromium.launch();
for (const arg of args) {
  const [name, as = name] = arg.split(':');          // 원본 이름:저장 이름
  const pg = await b.newPage({ viewport: { width: 400, height: 300 }, deviceScaleFactor: K }); pg.on('pageerror', e => console.log('! 오류', String(e)));
  await pg.goto(`http://127.0.0.1:8765/tools/ref-examples/ex.html?d=${name}&still=1`, { waitUntil: 'networkidle' });
  const m = await pg.evaluate(() => window.setup()); await pg.setViewportSize({ width: m.w, height: m.h }); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(200);
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'exlab-')), n = Math.round(m.dur * FPS);
  for (let i = 0; i < n; i++) { await pg.evaluate(t => window.seek(t), i / FPS); await pg.screenshot({ path: path.join(tmp, String(i).padStart(5, '0') + '.png') }); }
  const even = 'scale=trunc(iw/2)*2:trunc(ih/2)*2:flags=lanczos';
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-framerate', String(FPS), '-i', path.join(tmp, '%05d.png'), '-vf', even, '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-maxrate', '2600k', '-bufsize', '5200k', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', path.join(out, as + '.mp4')]);
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', path.join(tmp, String(Math.min(n - 1, Math.round(m.rest * FPS))).padStart(5, '0') + '.png'), '-vf', even, '-q:v', '2', path.join(out, as + '.jpg')]);
  if (sheet) { fs.mkdirSync(sheet, { recursive: true }); const c = m.w > 1000 ? 1 : 3, r = Math.ceil(9 / c); execFileSync('ffmpeg', ['-v', 'error', '-y', '-framerate', String(FPS), '-i', path.join(tmp, '%05d.png'), '-vf', `select='not(mod(n\\,${Math.max(1, Math.floor(n / 9))}))',scale=${m.w > 1000 ? 1200 : 480}:-1,tile=${c}x${r}`, '-frames:v', '1', path.join(sheet, as + '.jpg')]); }
  fs.rmSync(tmp, { recursive: true }); await pg.close();
  console.log(as, m.w + '×' + m.h, m.dur.toFixed(1) + '초', (fs.statSync(path.join(out, as + '.mp4')).size / 1024 | 0) + 'KB');
}
await b.close();
