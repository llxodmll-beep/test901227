"""네 컷 영상 장에 이름표를 얹는다. 자리는 anim.py 가 적은 label_*.jsonl(화면 좌표). 쓰는 법: label.py <장 그림 폴더> <나올 폴더> <글꼴>"""
import sys, os, json, glob
from PIL import Image, ImageDraw, ImageFont
src, dst, font = sys.argv[1:4]; os.makedirs(dst, exist_ok=True); J = {}
for f in glob.glob(src + '/label_*.jsonl'):
    for l in open(f): k, v = json.loads(l); J[k] = v
AREA = {'위험구역': '#C7361A', '직전대기': '#A85C00', '자원대기소 · 대기 2단계': '#1F5FA8', '대기 1단계': '#1F5FA8', '임시의료소': '#2C7A33', '현장지휘소': '#3A3F45', 'D방면 비움': '#3A3F45', 'A방면': '#3A3F45', 'B방면': '#3A3F45', 'C방면': '#3A3F45'}
for p in sorted(glob.glob(src + '/a_*.png')):
    k = int(p[-8:-4]); im = Image.open(p).convert('RGB'); W, H = im.size; D = ImageDraw.Draw(im); s = max(16, round(W / 1920 * 30)); F = ImageFont.truetype(font, s); B = []
    for n, x, y, z in J.get(k, []):
        if z < 0 or not (-.02 < x < 1.02 and 0 < y < 1): continue
        n = n.strip(); w = D.textlength(n, font=F); X, Y = x * W, (1 - y) * H; pad = s * .42; h = s * 1.55; bx = min(max(X - w / 2 - pad, 6), W - w - 2 * pad - 6); by = max(6, Y - h - s * .9)
        for _ in range(12):      # 겹치면 위로 비킨다
            hit = [b for b in B if bx < b[2] + 4 and b[0] < bx + w + 2 * pad + 4 and by < b[3] + 4 and b[1] < by + h + 4]
            if not hit: break
            by = min(b[1] for b in hit) - h - 5
        B.append((bx, by, bx + w + 2 * pad, by + h)); D.line((X, by + h, X, Y), fill='white', width=max(2, W // 640)); D.rounded_rectangle(B[-1], s * .25, fill=AREA.get(n, '#1B1D1F')); D.text((bx + pad, by + h / 2), n, font=F, fill='white', anchor='lm')
    im.save(os.path.join(dst, os.path.basename(p)))
