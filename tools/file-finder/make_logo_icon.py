# 지휘역량강화센터 패치(taestep/media/ref-logo/cmd-center-patch.jpg)로 아이콘 · 단추 그림 만들기
# 큰 크기(32 이상) = 패치 전체, 작은 크기(16 · 20 · 24) = 가운데 소방관 그림만(글자는 작으면 안 보임)
from PIL import Image, ImageDraw
import sys, os
SRC = os.path.join(os.path.dirname(__file__), '../../taestep/media/ref-logo/cmd-center-patch.jpg')
im = Image.open(SRC).convert('RGB')
cx, cy, r = 500, 490, 474

def circle(crop_r, out):
    box = (cx - crop_r, cy - crop_r, cx + crop_r, cy + crop_r)
    c = im.crop(box).resize((out * 4, out * 4), Image.LANCZOS).convert('RGBA')
    mask = Image.new('L', (out * 4, out * 4), 0)
    ImageDraw.Draw(mask).ellipse([2, 2, out * 4 - 3, out * 4 - 3], fill=255)
    c.putalpha(mask)
    return c.resize((out, out), Image.LANCZOS)

full = circle(r, 512)
full.save('src/logo.png')
inner = circle(int(r * 0.62), 256)
sizes_full = [256, 128, 64, 48, 40, 32]
sizes_small = [24, 20, 16]
imgs = [full.resize((s, s), Image.LANCZOS) for s in sizes_full] + [inner.resize((s, s), Image.LANCZOS) for s in sizes_small]
imgs[0].save('src/app.ico', format='ICO', sizes=[(i.width, i.height) for i in imgs], append_images=imgs[1:])
if len(sys.argv) > 1:
    out = sys.argv[1]
    bg = Image.new('RGBA', (256 + 20 + 48 * 4 + 20 + 32 * 4 + 20 + 16 * 6 + 40, 300), (235, 238, 243, 255))
    x = 20
    for im2, scale in [(imgs[0], 1), (imgs[3], 4), (imgs[5], 4), (imgs[8], 6)]:
        big = im2.resize((im2.width * scale, im2.height * scale), Image.NEAREST)
        bg.paste(big, (x, 20), big); x += big.width + 20
    bg.save(os.path.join(out, 'logo-icons.png'))
