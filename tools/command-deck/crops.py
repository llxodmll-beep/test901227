"""해설 장의 작은 그림: 13컷에서 오린다.  python3 crops.py <컷 폴더(V6)> <나올 폴더> [확인용 모음 그림]
값 = (컷, 어느 때 0~1, 왼쪽, 위, 너비) — 1280×720 기준, 비율 16:10"""
import sys, glob
from PIL import Image, ImageFilter, ImageDraw
C = dict(tank=('crit', 0, 160, 455, 400), convoy=('go', .6, 590, 380, 380), smoke=('go', .6, 300, 40, 420), meet=('hand', .95, 215, 345, 560), entry=('hand', 0, 760, 200, 330), rit=('rit', .6, 740, 380, 360), ladder=('rit', .6, 230, 190, 330), line=('rit', .6, 850, 200, 420), window=('atk', .6, 700, 130, 480), inteam=('atk', .6, 440, 260, 330), cmd=('atk', .6, 130, 420, 280), workers=('in', .6, 170, 150, 230), rescuers=('in', .6, 330, 290, 300), inside=('in', .6, 640, 90, 460), roof=('crit', .6, 420, 80, 400), order=('crit', .6, 620, 510, 320), leave=('crit', .6, 620, 410, 300), fall=('col', .6, 540, 130, 480), out=('col', .6, 570, 400, 330), roll=('chk', .6, 180, 350, 480), report=('chk', .6, 740, 420, 400), staging=('area', .6, 90, 90, 440), medical=('area', .6, 200, 460, 300), hot=('area', .6, 720, 180, 440), post=('area', .6, 540, 450, 240), ready=('area', .6, 510, 350, 190), ladtruck=('def', .6, 420, 260, 420), nextfire=('def', .6, 720, 240, 300), under=('cho', .6, 300, 120, 700), check=('wan', .6, 620, 330, 400), meeting=('mtg', .6, 220, 250, 620), board=('mtg', .6, 470, 230, 290), drone=('mtg', .6, 810, 290, 250))
if __name__ == '__main__':
    W = Image.new('RGB', (6 * 420, 6 * 280)); D = ImageDraw.Draw(W)
    for i, (k, (cut, t, x, y, w)) in enumerate(C.items()):
        g = sorted(glob.glob('%s/%s/a_*.png' % (sys.argv[1], cut))); h = w * 10 / 16; im = Image.open(g[round((len(g) - 1) * t)]).convert('RGB').crop((x, y, x + w, round(y + h))).resize((720, 450), 3).filter(ImageFilter.UnsharpMask(2.2, 70, 2)); im.save('%s/command-s-%s-a.webp' % (sys.argv[2], k), quality=86, method=5)
        W.paste(im.resize((416, 260)), (i % 6 * 420, i // 6 * 280)); D.text((i % 6 * 420 + 6, i // 6 * 280 + 264), k, fill='white')
    if len(sys.argv) > 3: W.save(sys.argv[3], quality=90)
