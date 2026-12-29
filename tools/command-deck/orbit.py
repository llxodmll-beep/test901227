"""네 방면을 돌아보는 장면: 그린 90장(anim.py 의 orb, 한 장 = 4도)에 방면 이름표를 붙이고 영상 · 끌기 묶음을 만든다.
python3 orbit.py <그림 폴더> <나올 폴더> <작업 폴더> [판]"""
import sys, glob, math, os, subprocess, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, out, tmp = sys.argv[1:4]; V = sys.argv[4] if len(sys.argv) > 4 else 'a'; H = os.path.dirname(os.path.abspath(__file__)); shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
F = sorted(glob.glob(src + '/a_*.png')); N = 90; W0, H0 = Image.open(F[0]).size; f = 30 / 36 * W0; CW = round(H0 * 1456 / 1080); font = lambda s: ImageFont.truetype(os.environ.get('FONT', 'P700.ttf'), s)
P = dict(A=(20, -9, 1), B=(-6, 12, 1), C=(20, 29, 1), D=(59, 12, 1)); SUBT = dict(A='주도로 · 주출입구', B='', C='옆 공장 쪽', D='비움')
def cam(i):
    g = math.radians(-90 - 360 * i / N); p = (27 + 88 * math.cos(g), 9 + 82 * math.sin(g), 62); z = [a - b for a, b in zip((26, 9, 3), p)]; l = math.sqrt(sum(a * a for a in z)); z = [a / l for a in z]; h = math.hypot(z[0], z[1]); x = [z[1] / h, -z[0] / h, 0]; y = [x[1] * z[2], -x[0] * z[2], x[0] * z[1] - x[1] * z[0]]; return p, x, y, z
def proj(c, q):
    p, x, y, z = c; d = [a - b for a, b in zip(q, p)]; k = sum(a * b for a, b in zip(d, z)); return W0 / 2 + sum(a * b for a, b in zip(d, x)) / k * f, H0 / 2 - sum(a * b for a, b in zip(d, y)) / k * f, k
for n, fn in enumerate(F):
    i = int(fn[-8:-4]); im = Image.open(fn).convert('RGB'); im = im.crop(((W0 - CW) // 2, 0, (W0 - CW) // 2 + CW, H0)).resize((1456, 1080), 3).filter(ImageFilter.UnsharpMask(2, 45, 2)); o = Image.new('RGBA', im.size); D = ImageDraw.Draw(o); s = 1080 / H0; c = cam(i)
    for k in sorted(P, key=lambda k: -proj(c, P[k])[2]):
        x, y, d = proj(c, P[k]); x = (x - (W0 - CW) / 2) * s; y *= s; t = k + '방면'; w = 118; near = max(0, min(1, (118 - d) / 40)); a = round(175 + 80 * near)
        x = max(w / 2 + 10, min(1456 - w / 2 - 10, x)); y = max(110, min(1040, y)); D.line((x, y, x, y - 40), fill=(255, 255, 255, a), width=3); D.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(255, 255, 255, a)); D.rounded_rectangle((x - w / 2, y - 94, x + w / 2, y - 38), 9, fill=(200, 80, 15, a) if k != 'D' else (46, 60, 92, a), outline=(255, 255, 255, 150), width=2); D.text((x, y - 66), t, font=font(34), fill='white', anchor='mm')
    im = Image.alpha_composite(im.convert('RGBA'), o).convert('RGB'); im.save('%s/v%04d.jpg' % (tmp, n), quality=95); im.resize((1294, 960), 3).save('%s/d%07.2f.webp' % (tmp, i * 360 / N), quality=80, method=5)
Image.open(tmp + '/v0000.jpg').save('%s/command-v-orb-p-%s.webp' % (out, V), quality=84); shutil.copy('%s/command-v-orb-p-%s.webp' % (out, V), '%s/command-v-orb-e-%s.webp' % (out, V))
shutil.copy(tmp + '/v0000.jpg', '%s/v%04d.jpg' % (tmp, len(F)))      # 한 바퀴를 다 돌아 A방면에서 멈춘다
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', '12', '-i', tmp + '/v%04d.jpg', '-c:v', 'libx264', '-preset', 'slow', '-crf', '23', '-maxrate', '3600k', '-bufsize', '7200k', '-pix_fmt', 'yuv420p', '-r', '24', '-movflags', '+faststart', '%s/command-v-orb-%s.mp4' % (out, V)], check=True)
subprocess.run([sys.executable, H + '/../firstin-deck/town/orbit_pack.py', '%s/command-orbit-%s.bin' % (out, V), tmp], check=True)
