# TAE PLAN 아이콘: 입체 센터 로고 배지(빠른 파일 찾기와 같은 그림) + 오른쪽 아래 달력장
# 작은 크기(16 · 20 · 24)는 달력장만 크게 그린다(로고가 뭉개지지 않게).
import sys, os, importlib.util
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('ff', os.path.join(HERE, '../file-finder/make_logo_icon.py'))
# 빠른 파일 찾기의 배지 함수만 빌려 쓴다(그 스크립트는 실행하면 파일을 쓰므로 소스에서 함수만 꺼냄)
src = open(os.path.join(HERE, '../file-finder/make_logo_icon.py'), encoding='utf-8').read()
src = src.split('full = badge(512)')[0].replace("os.path.dirname(os.path.abspath(__file__))", repr(os.path.join(HERE, '../file-finder')))
ns = {}; exec(src, ns)
badge, with_shadow = ns['badge'], ns['with_shadow']

NAVY, NAVY2, ORANGE, ORANGE2 = (10, 21, 48), (6, 14, 34), (255, 154, 85), (226, 98, 28)

def page(S, rings=True, grid=True):
    """S×S 투명 바탕에 꽉 차는 달력장"""
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    r = S * 0.16
    top = S * 0.08
    # 그림자
    sh = Image.new('L', (S, S), 0)
    ImageDraw.Draw(sh).rounded_rectangle([S*0.04, top + S*0.06, S*0.96, S*0.99], r, fill=140)
    sh = sh.filter(ImageFilter.GaussianBlur(S * 0.03))
    im = Image.alpha_composite(im, Image.merge('RGBA', [Image.new('L', (S, S), 0)] * 3 + [sh]))
    d = ImageDraw.Draw(im)
    box = [S*0.04, top, S*0.96, S*0.95]
    # 몸통(흰색 → 옅은 하늘 그라데이션)
    body = Image.new('RGBA', (S, S))
    bd = ImageDraw.Draw(body)
    for y in range(S):
        t = y / S
        bd.line([(0, y), (S, y)], fill=(int(255 - 35*t), int(255 - 25*t), int(255 - 8*t), 255))
    m = Image.new('L', (S, S), 0); ImageDraw.Draw(m).rounded_rectangle(box, r, fill=255)
    im.paste(body, (0, 0), m)
    # 머리(주황 그라데이션)
    hb = top + (box[3] - top) * 0.32
    head = Image.new('RGBA', (S, S))
    hd = ImageDraw.Draw(head)
    for y in range(S):
        t = min(1, max(0, (y - top) / max(1, hb - top)))
        hd.line([(0, y), (S, y)], fill=tuple(int(ORANGE[i] * (1-t) + ORANGE2[i] * t) for i in range(3)) + (255,))
    hm = Image.new('L', (S, S), 0); ImageDraw.Draw(hm).rounded_rectangle(box, r, fill=255)
    ImageDraw.Draw(hm).rectangle([0, hb, S, S], fill=0)
    im.paste(head, (0, 0), hm)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(box, r, outline=NAVY2 + (200,), width=max(1, int(S * 0.03)))
    if rings:
        for fx in (0.32, 0.68):
            d.rounded_rectangle([S*fx - S*0.045, top - S*0.06, S*fx + S*0.045, top + S*0.09], S*0.04, fill=NAVY2)
    if grid:
        # 3×2 칸, 한 칸은 주황(오늘)
        gx0, gy0 = S*0.20, hb + S*0.12
        cw, chh = S*0.17, S*0.15
        for row in range(2):
            for col in range(3):
                x = gx0 + col * (cw + S*0.035); y = gy0 + row * (chh + S*0.05)
                fill = ORANGE2 if (row, col) == (1, 1) else NAVY
                d.rounded_rectangle([x, y, x + cw, y + chh], S*0.03, fill=fill + (255,))
    else:
        # 아주 작은 크기: 가운데 선 두 줄
        for i, yy in enumerate((0.58, 0.76)):
            d.rounded_rectangle([S*0.22, S*yy, S*(0.78 if i == 0 else 0.60), S*yy + S*0.08], S*0.03, fill=NAVY + (255,))
    return im

def composed(N):
    S = N * 4
    base = with_shadow(badge(512), S)
    ps = int(S * 0.50)
    pg = page(ps)
    base.paste(pg, (S - ps - int(S*0.005), S - ps - int(S*0.005)), pg)
    return base.resize((N, N), Image.LANCZOS)

if __name__ == '__main__':
    Image.open(os.path.join(HERE, '../file-finder/src/logo.png')).save(os.path.join(HERE, 'src/logo.png'))
    big = composed(256)
    imgs = [big] + [big.resize((s, s), Image.LANCZOS) for s in (128, 64, 48, 40, 32)]
    sm = page(256, rings=True, grid=False)
    imgs += [sm.resize((s, s), Image.LANCZOS) for s in (24, 20, 16)]
    imgs[0].save(os.path.join(HERE, 'src/app.ico'), format='ICO', sizes=[(i.width, i.height) for i in imgs], append_images=imgs[1:])
    if len(sys.argv) > 1:
        bg = Image.new('RGBA', (1000, 300), (235, 238, 243, 255))
        x = 20
        for im2, sc in [(imgs[0], 1), (imgs[3], 3), (imgs[5], 4), (imgs[6], 4), (imgs[8], 6)]:
            b2 = im2.resize((im2.width * sc, im2.height * sc), Image.NEAREST)
            bg.paste(b2, (x, 20), b2); x += b2.width + 20
        bg.save(os.path.join(sys.argv[1], 'planicon.png'))
