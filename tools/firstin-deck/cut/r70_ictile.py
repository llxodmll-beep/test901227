"""해설 쪽의 작은 그림 가운데 「소방 그림 — 아이콘 50종」으로 온전히 대신되는 다섯 쪽(22 · 25 · 40 · 47 · 52)의 칸(2026-12-28 사용자 결정).
바탕색 하나 · 보이는 면적 같게 · 가운데. 정사각(300×300 = 화면 120) -s, 가로(690×276 = 화면 250×100) -t. 쓰는 법: python3 r70_ictile.py [시험 그림]"""
import sys, os, numpy as np
from PIL import Image, ImageFilter
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/'); BUST = {25, 26, 27, 30}
def tile(n, w, h, area):
    H = h; h = round(h * .9) if w > h else h      # 가로 칸은 보이는 아래 끝에서 이름표가 덮는다 → 그 위에 맞춘다
    a = Image.open(M + ('iso/ic-horn-n.png' if n == 21 else 'iso/i50-25-b.webp' if n == 25 else 'iso/i50-%02d-a.webp' % n)).convert('RGBA'); vis = np.count_nonzero(np.array(a.getchannel('A')) > 128); k = min((area / vis) ** .5, h * (.92 if n in BUST else .84) / a.height, w * .86 / a.width); a = a.resize((round(a.width * k), round(a.height * k)), Image.LANCZOS)
    z = Image.new('RGBA', (w, H), (58, 76, 116, 255)); x = round((w - a.width) / 2); y = h - a.height if n in BUST else round((h - a.height) / 2); s = Image.new('L', (w, H)); s.paste(a.getchannel('A'), (x, y + 6)); q = Image.new('RGBA', (w, H), (10, 16, 34, 0)); q.putalpha(s.filter(ImageFilter.GaussianBlur(7)).point(lambda p: int(p * .42))); z.alpha_composite(q); q = Image.new('RGBA', (w, H)); q.paste(a, (x, y)); z.alpha_composite(q); return z.convert('RGB')
SQ, WD = (17, 47, 19, 1, 15, 18, 21, 25, 24, 16, 30), (1, 21, 25, 18, 26, 15)
if __name__ == '__main__':
    t = Image.new('RGB', (1900, 700), (17, 24, 42))
    for i, n in enumerate(SQ): z = tile(n, 300, 300, 42000); z.save(M + 'firstin-s-i50-%02d-s%s.webp' % (n, 'b' if n == 25 else 'a'), quality=92, method=6); t.paste(z.resize((168, 168)), (i * 172, 5))
    for i, n in enumerate(WD): z = tile(n, 690, 276, 42000); z.save(M + 'firstin-s-i50-%02d-t%s.webp' % (n, 'b' if n == 25 else 'a'), quality=92, method=6); t.paste(z.resize((600, 240)), (i % 3 * 620, 185 + i // 3 * 250))
    if len(sys.argv) > 1: t.save(sys.argv[1], quality=93)
