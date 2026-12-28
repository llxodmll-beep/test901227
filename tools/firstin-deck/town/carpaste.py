"""주차 차량만 새로 그린 장(CARBOX=1 · .box)을 전에 그린 장에 붙인다(2026-12-28 21쪽 「주정차량 실제 차량처럼」). 쓰는 법: carpaste.py <옛 폴더> <새 폴더> <나올 폴더> <loop|arr> <장 수>
테두리는 16px 에 걸쳐 옅어지게 섞어 자국이 남지 않게 한다. 깊이(npz)와 자리(json)는 새 장의 것이 있으면 그 자리만 바꿔 쓴다."""
import sys, os, json, shutil, numpy as np; from PIL import Image, ImageFilter, ImageDraw
A, B, O, M, N = *sys.argv[1:5], int(sys.argv[5]); os.makedirs(O, exist_ok=True); n = 0
for f in range(N):
    k = '%s_%04d' % (M, f); a = Image.open('%s/%s.jpg' % (A, k)).convert('RGB'); W, H = a.size
    for x in ('.json', '.npz'):
        if os.path.exists(A + '/' + k + x): shutil.copy(A + '/' + k + x, O + '/' + k + x)
    if os.path.exists('%s/%s.box' % (B, k)):
        x0, x1, y0, y1 = json.load(open('%s/%s.box' % (B, k))); q = (round(x0 * W), round((1 - y1) * H), round(x1 * W), round((1 - y0) * H)); b = Image.open('%s/%s.jpg' % (B, k)).convert('RGB'); m = Image.new('L', (W + 80, H + 80)); D = ImageDraw.Draw(m); e = lambda v, lim, s: v + 40 + (-40 if s < 0 and v <= 0 else 40 if s > 0 and v >= lim else -s * 10); D.rectangle((e(q[0], W, -1), e(q[1], H, -1), e(q[2], W, 1), e(q[3], H, 1)), fill=255)
        a.paste(b, (0, 0), m.filter(ImageFilter.GaussianBlur(4)).crop((40, 40, 40 + W, 40 + H))); n += 1
    a.save('%s/%s.jpg' % (O, k), quality=96, subsampling=0)
for x in (M + '.json',):
    if os.path.exists(A + '/' + x): shutil.copy(A + '/' + x, O + '/' + x)
print(M, '붙인 장', n, '/', N)
