# -*- coding: utf-8 -*-
"""25쪽 한 바퀴 영상 끝(2026-12-27 사용자 요청): A방면으로 돌아와 멈출 때 4층 구조대상자를 고리 + 확대 창으로 또렷하게 보여 준다.
    python3 tools/firstin-deck/town/orbit_end.py   v-orbit-d.mp4 → v-orbit-e.mp4 · .jpg (원본은 그대로)"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'taestep', 'media', ''); W, H, FPS = 1920, 1080, 30
import sys; SRC, OUT = (sys.argv[1], M + 'firstin-v-orbit-%s.mp4' % sys.argv[2]) if len(sys.argv) > 2 else (M + 'firstin-v-orbit-d.mp4', M + 'firstin-v-orbit-e.mp4')      # 새 판: orbit_end.py <묶은 영상> <판 글자>
FT = ImageFont.truetype(M + '../../.claude/skills/bookforge/assets/fonts/Pretendard-Bold.ttf', 38)
OR, NV = (255, 122, 41), (11, 17, 33)
rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', SRC, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryslow', '-crf', '20', '-maxrate', '3200k', '-bufsize', '6400k', '-g', '30', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
N = 557; HOLD = 27; S0 = N - 16                    # 움직임이 거의 멎는 마지막 0.5초부터 창이 열리고, 끝 화면에서 0.9초 더 머문다
WIN = (736, 356, 864, 432); BX = (60, 300, 600, 684)
if os.environ.get('BIGV'): BX = (48, 250, 640, 670)      # 고화질 새 그림(bigvictim.py)은 창도 크게  # 창문 · 확대 창(머리 60 + 그림 324)
# 확대 창은 영상을 키우면 얼굴이 뭉개진다 → 교안의 현장 그림에 있는 같은 구조대상자(같은 자세)를 선명하게 쓴다(2026-12-27)
_x, _y, _w = 697, 370, 129; _b = Image.open(M + 'firstin-g-entry-nw-h-c9.jpg').crop((_x, _y, _x + _w, _y + round(_w * .6))); BIG = _b.resize((1080, 648), Image.LANCZOS).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.UnsharpMask(5, 110, 2)).resize((540, 324), Image.LANCZOS); BIG = ImageEnhance.Brightness(BIG).enhance(1.1)
BW, BH = BX[2] - BX[0], BX[3] - BX[1] - 60
if os.environ.get('BIGV'): _b = Image.open(os.environ['BIGV']).convert('RGB'); _k = max(BW / _b.width, BH / _b.height); _b = _b.resize((round(_b.width * _k), round(_b.height * _k)), Image.LANCZOS); _x, _y = (_b.width - BW) // 2, (_b.height - BH) // 2; BIG = _b.crop((_x, _y, _x + BW, _y + BH)).filter(ImageFilter.UnsharpMask(1.2, 60, 1))
if len(sys.argv) > 3: BIG.save(sys.argv[3]); sys.exit()      # 확대 창만 시험
ez = lambda t: 1 - (1 - max(0, min(1, t))) ** 3
def deco(im, k):
    a, b, c = ez(k / 12), ez((k - 8) / 9), ez((k - 14) / 12)    # 고리 → 이음선 → 확대 창
    big = BIG
    lay = Image.new('RGBA', (W * 2, H * 2)); d = ImageDraw.Draw(lay); g = (1 - a) * 26
    d.rounded_rectangle([(WIN[0] - 8 - g) * 2, (WIN[1] - 8 - g) * 2, (WIN[2] + 8 + g) * 2, (WIN[3] + 8 + g) * 2], 16, outline=OR + (int(255 * a),), width=12)
    if b > 0: x1 = WIN[0] - 8; x0 = x1 + (BX[2] - x1) * b; d.line([(x1 * 2, 394 * 2), (x0 * 2, 394 * 2)], fill=OR + (255,), width=10)
    im = Image.alpha_composite(im.convert('RGBA'), lay.resize((W, H), Image.LANCZOS))
    if c > 0:
        p = Image.new('RGBA', (BW + 8, BH + 68), OR + (255,)); q = ImageDraw.Draw(p); q.rectangle([4, 4, BW + 3, 63], fill=NV + (255,)); q.rectangle([4, 4, 14, 63], fill=OR + (255,)); q.text((34, 34), '4층 구조대상자 1명', font=FT, fill='white', anchor='lm'); p.paste(big, (4, 64))
        m = Image.new('L', p.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, BW + 7, BH + 67], 10, fill=int(255 * c)); im.paste(p, (BX[0] - 4 + round((1 - c) * 30), BX[1] - 4), m)
    return im.convert('RGB')
i = 0; last = None
while True:
    b = rd.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    if i >= S0: last = Image.frombytes('RGB', (W, H), b); b = deco(last, i - S0).tobytes()
    wr.stdin.write(b); i += 1
for q in range(HOLD): wr.stdin.write(deco(last, i + q - S0).tobytes())
wr.stdin.close(); wr.wait(); print(i, '장면')
