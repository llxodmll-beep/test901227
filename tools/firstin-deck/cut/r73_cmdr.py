"""새 현장지휘관 아이콘(25)과 「지휘권 이양 — 무전기 건네기」 투명 조각(2026-12-28 사용자 요청 「우리가 지금 활용하는 현장지휘관 모습으로」 · 「무전기를 건네는 모습으로」). 원본 = Codex 그림 A · B(흰 바탕).
그림 B 의 지휘봉을 걷어 내고 아이콘 15번 무전기를 쥐게 한다. 헬멧 새매는 공식 도안(r74_emblem.py). 쓰는 법: SRC=폴더 python3 r73_cmdr.py [시험 그림]"""
import os, sys, cv2, numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r74_emblem as EM
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/')


def cut(f):
    a = cv2.imread(f); h, w = a.shape[:2]; m = np.zeros((h + 2, w + 2), np.uint8); g = cv2.copyMakeBorder(a, 0, 0, 0, 0, cv2.BORDER_REPLICATE)
    for x in range(0, w, 40):
        for y in (0, h - 1):
            if not m[y + 1, x + 1]: cv2.floodFill(g, m, (x, y), 0, (7, 7, 7), (7, 7, 7), 4 | cv2.FLOODFILL_FIXED_RANGE | cv2.FLOODFILL_MASK_ONLY | (255 << 8))
    al = (m[1:-1, 1:-1] == 0).astype(np.uint8); k, lb, st, _ = cv2.connectedComponentsWithStats(al); al = np.isin(lb, [i for i in range(1, k) if st[i, 4] > 4000]).astype(np.uint8)
    al = cv2.morphologyEx(al, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); al = cv2.GaussianBlur(cv2.erode(al, np.ones((3, 3), np.uint8), iterations=2) * 255, (0, 0), 1.1); return np.dstack([a[..., ::-1], al])


def handover(q, near=112, rh=430):      # 봉을 걷어 내고 두 사람을 가까이 세워, 가운데 무전기(아이콘 50종 15번)를 함께 쥐게 한다
    h, w = q.shape[:2]; q = q.copy(); al = q[..., 3] > 128; run = [x for x in range(w // 3, w * 2 // 3) if al[:, x].any() and np.ptp(np.nonzero(al[:, x])[0]) < h * .07]; x0, x1 = run[0], run[-1]; print('봉', x0, x1)
    def poly(pts, soft=.7):
        m = np.zeros((h * 4, w * 4), np.uint8); cv2.fillPoly(m, [np.int32(np.array(pts, np.float32) * 4)], 255); return cv2.GaussianBlur(cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA), (0, 0), soft)[..., None] / 255.
    f = q[..., :3].astype(np.float32); a = q[..., 3].astype(np.float32); y0, y1, u0, u1 = 654, 721, 467, 521; k = f[y0:y1, u0:u1].copy(); k[1:-1, 1:-1] = 50      # 왼손: 은색 끝 → 장갑 등(둘레 색을 매끈하게 이음)
    for _ in range(4000): k[1:-1, 1:-1] = (k[:-2, 1:-1] + k[2:, 1:-1] + k[1:-1, :-2] + k[1:-1, 2:]) / 4
    f[y0:y1, u0:u1] = k + np.random.RandomState(1).normal(0, 1.2, k.shape[:2])[..., None]
    g = f.copy(); g[655:718, 1028:1090] = f[655:718, 1086:1090].mean(1)[:, None]; m = poly([(1036, 656), (1085, 655), (1086, 716), (1036, 716)]); f = g * m + f * (1 - m)      # 오른손: 은색 끝 → 가슴 반사띠 · 소매 끝 · 장갑
    t = f.copy(); row = f[718:722].mean(0); X = np.arange(w)      # 소매 끝은 바로 아래 줄의 빛깔을 곡선(바깥 끝 xo)을 따라 위로 잇는다
    for y in range(652, 719): xo = np.interp(y, [652, 670, 686, 700, 719], [1048, 1057, 1062.5, 1065.5, 1067.5]); t[y] = np.stack([np.interp(X + (1067.5 - xo) * .8, X, row[:, c]) for c in range(3)], 1) * (1 + .06 * (719 - y) / 67.)
    m = poly([(1033, 654), (1049.5, 654), (1057, 670), (1062.5, 686), (1065.5, 700), (1067.5, 719), (1033, 719)]); f = t * m + f * (1 - m)
    q[..., :3] = np.clip(f, 0, 255); La = a * (1 - poly([(629, 654), (621, 661), (630, 664), (637, 671), (641, 682), (642.5, 695), (642.5, 712), (720, 714), (720, 652)])[..., 0]); La[:, 700:] = 0; Ra = a * (1 - poly([(888, 655), (895, 664), (904, 667), (904, 674), (893, 677.5), (883, 685), (876.5, 695), (872, 712), (800, 714), (800, 653)])[..., 0]); Ra[:, :800] = 0
    L, R = np.dstack([q[..., :3], La.astype(np.uint8)]), np.dstack([q[..., :3], Ra.astype(np.uint8)])
    L, R = Image.fromarray(L), Image.fromarray(R); L = EM.put(L, 430, 146, 95, 27, 0, grow=1.22); R = EM.put(R, 1113, 146, 95, -27, 0, grow=1.22)
    d = (x1 - x0) - near; W = w - d; r = Image.open(M + 'iso/i50-15-a.webp').convert('RGBA'); t = np.array(r); t[..., 3] = cv2.erode(t[..., 3], np.ones((7, 7), np.uint8)); r = Image.fromarray(t); r = r.resize((round(r.width * rh / r.height), rh), Image.LANCZOS); r = r.filter(ImageFilter.UnsharpMask(1.4, 90, 0)); cx = x0 + near // 2; z = Image.new('RGBA', (W, h)); z.alpha_composite(r, (cx - r.width // 2, 800 - rh))
    ppl = Image.new('RGBA', (W, h)); ppl.alpha_composite(L.crop((0, 0, W, h))); ppl.alpha_composite(R.crop((d, 0, w, h))); g = cv2.GaussianBlur(np.array(ppl)[..., 3], (0, 0), 7)[..., None] / 255.; t = np.array(z).astype(np.float32); t[..., :3] = np.clip(t[..., :3] * 1.18 * (1 - .62 * g), 0, 255); z = Image.fromarray(t.astype(np.uint8)); z.alpha_composite(ppl); return z


if __name__ == '__main__':
    A = EM.put(Image.fromarray(cut(os.environ['SRC'] + '/A.png')), 538, 188, 122, -27, 0, grow=1.22); w_ = Image.new('RGB', A.size, (255, 255, 255)); w_.paste(A, (0, 0), A); w_.save(os.environ['SRC'] + '/icon-25.png'); A = A.transpose(Image.FLIP_LEFT_RIGHT); A = A.crop(A.getbbox()); A.save(M + 'iso/i50-25-b.webp', quality=94, method=5); B = handover(cut(os.environ['SRC'] + '/B.png')); B = B.crop(B.getbbox()); B.save(M + 'iso/i50-hand-b.webp', quality=94, method=5); print(A.size, B.size)
    if len(sys.argv) > 1:
        z = Image.new('RGB', (2200, 1700), (58, 76, 116)); z.paste((255, 0, 255), (0, 860, 2200, 1700))
        for y in (10, 865): a = A.resize((round(A.width * 830 / A.height), 830)); z.paste(a, (10, y), a); b = B.resize((1330, round(B.height * 1330 / B.width))); z.paste(b, (810, y), b)
        z.save(sys.argv[1], quality=93)
