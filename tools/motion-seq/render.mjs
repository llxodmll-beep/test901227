// 모션 시퀀스 시연(demos.html)을 한 프레임씩 찍어 mp4 + 정지 그림으로 만든다.
// 쓰기: python3 tools/ref-daily/serve.py 8791 &  →  node tools/motion-seq/render.mjs [이름 … | all] [--sheet 폴더]
// 결과: taestep/media/mseq/<이름>.mp4(무음 · 30fps · faststart) + <이름>.jpg(정지 그림)
import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
import fs from 'fs'; import os from 'os'; import path from 'path'; import { execFileSync } from 'child_process';
const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..', '..');
const out = path.join(root, 'taestep', 'media', 'mseq'); fs.mkdirSync(out, { recursive: true });
let args = process.argv.slice(2), sheet = null; const si = args.indexOf('--sheet'); if (si >= 0) { sheet = args[si + 1]; args.splice(si, 2); }
const FPS = 30, STILL = { p1: .8, p2: .45, p3: .5, p4: .8, p5: .2, p6: .8, p7: .8, p8: .3, p9: .9, p10: .8, q5: .42, q6: .42, q7: .9, q13: .4, seq: .97, cover: 1 };
const b = await chromium.launch();
const pg = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
pg.on('pageerror', e => console.log('! 오류', String(e)));
await pg.goto('http://127.0.0.1:8791/tools/motion-seq/demos.html');
const all = await pg.evaluate(() => window.names());
const list = !args.length || args[0] === 'all' ? all : args;
for (const name of list) {
  const big = name === 'cover', W = big ? 1920 : 1280, H = big ? 1080 : 720;
  const dur = await pg.evaluate(([n, w, h]) => window.setup(n, w, h), [name, W, H]);
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'mseq-')), n = Math.round(dur * FPS), still = Math.min(n - 1, Math.round(n * (STILL[name] ?? .78)));
  for (let i = 0; i < n; i++) {
    await pg.evaluate(t => window.seek(t), i / FPS);
    await pg.screenshot({ path: path.join(tmp, String(i).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 95, clip: { x: 0, y: 0, width: W, height: H } });
  }
  fs.copyFileSync(path.join(tmp, String(still).padStart(5, '0') + '.jpg'), path.join(out, name + '.jpg'));
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-framerate', String(FPS), '-i', path.join(tmp, '%05d.jpg'), '-c:v', 'libx264', '-preset', 'slow', '-crf', '21', '-maxrate', '2600k', '-bufsize', '5200k', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', path.join(out, name + '.mp4')]);
  if (sheet) { fs.mkdirSync(sheet, { recursive: true }); execFileSync('ffmpeg', ['-v', 'error', '-y', '-framerate', String(FPS), '-i', path.join(tmp, '%05d.jpg'), '-vf', `select='not(mod(n\\,${Math.max(1, Math.round(n / 12))}))',scale=480:-1,tile=4x3`, '-frames:v', '1', path.join(sheet, name + '.jpg')]); }
  fs.rmSync(tmp, { recursive: true });
  console.log(name, dur.toFixed(1) + '초', (fs.statSync(path.join(out, name + '.mp4')).size / 1024 | 0) + 'KB');
}
await b.close();
