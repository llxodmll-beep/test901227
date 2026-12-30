"""40쪽 단면 그림 두 컷(유리벽 · 단면 확대)의 작은 대원 헬멧을 새 헬멧으로(2026-12-30 사용자 요청).
옛 헬멧을 지우고 acts2 의 본(B 비스듬한 뒷모습 · K 정뒷모습 — 실물 사진 배치)을 얹는다. 원본 firstin-g-* 는 그대로 두고 칸용 판만 새 이름으로 만든다.
  python3 tools/iso-ref/cuthelm.py → iso/s-k-cut-firstin-g-cut-hm-b8.jpg · …-cutz-hm-b8.jpg(완전한 검정 판, 2026-12-31)"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); os.chdir(D + '/../..')
import cv2, numpy as np
from PIL import Image
import acts2, whole
U = 4      # 네 배로 키워 얹고 줄인다
H = {'cut': [('K', 1349, 672, 21, 20), ('B', 1384, 716, 27, 26), ('B', 1729, 790, 31, 28)],
     'cutz': [('K', 1186, 934, 36, 34.5), ('B', 1252, 1013, 46, 44)]}      # (본, 머리 가운데 x, y, 옛 너비, 새 너비)
def fix(k):
    im = cv2.imread('taestep/media/firstin-g-%s.jpg' % k)
    for K, x, y, ow, nw in H[k]:
        r = int(ow * 1.8); x0, y0 = int(x) - r, int(y) - r; T = im[y0:y0 + 2 * r, x0:x0 + 2 * r]; h, w = T.shape[:2]
        P = cv2.resize(T, (w * U, h * U), interpolation=cv2.INTER_CUBIC); cx, cy = (x - x0) * U, (y - y0) * U
        m = acts2.old(P, cx, cy, ow * U, False, .3); m = cv2.dilate(m, np.ones((27, 27) if x == 1729 else (13, 13))); m[int(cy + ow * U * .4):] = 0
        P = cv2.inpaint(P, m, 5, cv2.INPAINT_TELEA).astype(np.float32)
        P = acts2.put(P, K, 'black', cx, cy, nw * U).clip(0, 255).astype(np.uint8); n = cv2.resize(P, (w, h), interpolation=cv2.INTER_AREA)
        d = np.abs(n.astype(int) - T).max(2) > 9; d = cv2.dilate(cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3))), np.ones((5, 5))); a = cv2.GaussianBlur(d.astype(np.float32), (0, 0), .8)[..., None]
        im[y0:y0 + h, x0:x0 + w] = (n * a + T * (1 - a)).round().astype(np.uint8)      # 바뀐 자리만
    return im
if __name__ == '__main__':
    for k in H:
        a = fix(k)[..., ::-1]; whole.save(a[:, -round(a.shape[0] * 390 / 232):].copy(), 'k-cut', 'firstin-g-%s-hm-b8' % k, (390, 232))      # 칸(390×232) 비율로 오른쪽을 살려 자른다 — 소방차와 펌프 조작 대원이 잘리지 않게
        if len(sys.argv) > 1: Image.fromarray(a.copy()).save(sys.argv[1] + '/%s.png' % k)
