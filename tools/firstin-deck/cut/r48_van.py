"""47쪽 지휘차 자리(2026-12-27 사용자 요청 「지휘차 뒤가 짤리게 된다 … 앞쪽으로 당겨서 물탱크차랑 겹치지 않게」): 인계 배경의 지휘차를 길을 따라 앞으로 DX px 당긴다. 빈 자리는 차 없는 길 그림(street)으로 메운다.
  python3 r48_van.py → firstin-g-handover2-n-i-c13h.jpg(← c12h) · c14h.jpg(← c10h)"""
import os, sys, cv2, numpy as np
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/firstin-g-'); DX, DY = -66, 20; X0, Y0, X1, Y1 = 1440, 520, 1960, 900
def lit():
    """47쪽 드론 조명 조각(s-lit-hand-rh)에 남은 예전 지휘차도 새 배경의 밝기로 바꾼다 → firstin-s-lit-hand-v.webp"""
    from PIL import Image
    G = M[:-2]; L = np.array(Image.open(G + 's-lit-hand2-rh.webp').convert('RGBA')).astype(np.float32); f = lambda n: cv2.imread(M + n).astype(np.float32)[645:645 + L.shape[0], 900:900 + L.shape[1], ::-1]; a, b = f('handover2-n-i-c12h.jpg'), f('handover2-n-i-c13h.jpg'); ch = cv2.GaussianBlur((np.abs(a - b).max(2) > 5).astype(np.float32), (0, 0), 3); ch = np.clip(ch * 2.2, 0, 1)[..., None]
    g = cv2.GaussianBlur(L[..., :3], (0, 0), 22) / np.maximum(cv2.GaussianBlur(a, (0, 0), 22), 1); L[..., :3] = L[..., :3] * (1 - ch) + b * g * ch; Image.fromarray(L.clip(0, 255).astype(np.uint8), 'RGBA').save(G + 's-lit-hand-v.webp', quality=90)
def go(a, b):
    im = cv2.imread(M + a).astype(np.float32); st = cv2.imread(M + 'street-n-h-c6.jpg').astype(np.float32); p = im[Y0:Y1, X0:X1].copy(); s = st[Y0:Y1, X0:X1].copy(); h, w = p.shape[:2]
    m = np.zeros((h, w), np.uint8); cv2.grabCut(p.astype(np.uint8), m, (1572 - X0, 608 - Y0, 292, 196), np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_RECT); m = ((m == 1) | (m == 3)).astype(np.uint8); m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); n, l, q, _ = cv2.connectedComponentsWithStats(m); m = (l == 1 + q[1:, 4].argmax()).astype(np.uint8); c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m = cv2.drawContours(np.zeros_like(m), c, -1, 1, -1)
    ppl = cv2.morphologyEx((((p[..., 2] - p[..., 0]) > 6) & (cv2.dilate(m, np.ones((7, 7))) == 0)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)); yy, xx = np.mgrid[0:h, 0:w]; ppl[(yy + Y0 < 772) | (xx + X0 > 1632)] = 0; ppl = cv2.morphologyEx(ppl, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    away = 1 - np.maximum(cv2.dilate(m, np.ones((61, 61), np.uint8)), cv2.dilate(ppl, np.ones((41, 41), np.uint8))).astype(np.float32); B = lambda v: cv2.GaussianBlur(v, (0, 0), 40); g = (B(p * away[..., None]) / (B(away)[..., None] + 1e-3)) / (B(s * away[..., None]) / (B(away)[..., None] + 1e-3)); s2 = s * g      # 빈 길을 이 그림의 밝기로
    best = min((float((np.abs(np.roll(np.roll(s2, j, 0), i, 1) - p).mean(2) * (cv2.dilate(m, np.ones((51, 51))) - cv2.dilate(m, np.ones((11, 11))))[...] * (yy + Y0 < 690)).sum()), i, j) for i in range(-8, 9) for j in range(-8, 9)); print('길 그림 맞춤', best[1:]); s2 = np.roll(np.roll(s2, best[2], 0), best[1], 1)
    hd = ((xx + X0 > 1522) & (xx + X0 < 1558) & (yy + Y0 > 786) & (yy + Y0 < 812) & (p.mean(2) > cv2.GaussianBlur(p, (0, 0), 25).mean(2) + 10)); ppl = np.maximum(ppl, cv2.dilate(hd.astype(np.uint8), np.ones((3, 3), np.uint8)))      # 가리키는 손
    lum = lambda v: cv2.GaussianBlur(v.mean(2), (0, 0), 2.2); sh = np.clip(lum(p) / np.maximum(lum(s2), 1), .25, 1); near = cv2.GaussianBlur(cv2.dilate(m, np.ones((45, 45), np.uint8)).astype(np.float32), (0, 0), 7); road = np.clip((yy + Y0 - (735 - (xx + X0 - 1600) * .30)) / 8., 0, 1); near = near * road; sh = 1 - (1 - sh) * near      # 차 밑 그늘(길 위만)
    T = np.float32([[1, 0, DX], [0, 1, DY]]); mv = lambda v, bv=0: cv2.warpAffine(v, T, (w, h), borderValue=bv, flags=cv2.INTER_LINEAR); ms = cv2.GaussianBlur(m.astype(np.float32), (0, 0), .7)
    old = cv2.GaussianBlur(np.maximum(cv2.dilate(m, np.ones((9, 9), np.uint8)), (near > .25)).astype(np.float32), (0, 0), 4)[..., None]; o = p * (1 - old) + s2 * old; o *= mv(sh.astype(np.float32), 1.)[..., None]; a_ = mv(ms)[..., None]; pv = mv(p); o = o * (1 - a_) + pv * a_; k = cv2.GaussianBlur(ppl.astype(np.float32), (0, 0), .8)[..., None]; o = o * (1 - k) + p * k
    e = np.clip(np.minimum(np.minimum(xx, w - 1 - xx), np.minimum(yy, h - 1 - yy)) / 20., 0, 1)[..., None]; im[Y0:Y1, X0:X1] = p * (1 - e) + o * e; cv2.imwrite(M + b, im.clip(0, 255).astype(np.uint8), [1, 92]); return im
if __name__ == '__main__':
    r = go('handover2-n-i-c12h.jpg', 'handover2-n-i-c13h.jpg'); go('handover2-n-i-c10h.jpg', 'handover2-n-i-c14h.jpg')
    lit()
    if len(sys.argv) > 1: cv2.imwrite(sys.argv[1], cv2.resize(r[540:920, 1420:2020], None, fx=2.6, fy=2.6))
