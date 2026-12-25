# 3차 보완: 서 있는 컷(진압대원 · 구조대원 · 지휘관) + 저녁 색 판, 단면 그림의 왼쪽 골목 얼룩 고침(전기차 포함)
import cv2, numpy as np
exec(open('tools/firstin-deck/cut/r3_bake.py', encoding='utf-8').read().split("st, rq = rd(")[0])
S_ = 'taestep/media/firstin-s-'
def spd(s, k, kp=0): f = s[..., :3].astype(np.float32); d = grade(f.clip(0, 255).astype(np.uint8), k) * 255; return np.dstack([d * (1 - kp) + f * kp, s[..., 3]]).clip(0, 255).astype(np.uint8)
for n in ('ff4', 'rs', 'cm'):
    a = cv2.imread(S_ + n + '.png', -1); s = a[:, :248]; cv2.imwrite(S_ + n + '0.png', s)
    if n != 'ff4': cv2.imwrite(S_ + n + '-d.png', spd(a, 1.2, .22)); cv2.imwrite(S_ + n + '0-d.png', spd(s, 1.2, .22))
    else: cv2.imwrite(S_ + 'ff40-d.png', cv2.imread(S_ + 'ff4-d.png', -1)[:, :248])
cv2.imwrite(S_ + 'nozzle-d.png', spd(cv2.imread(S_ + 'nozzle.png', -1), 1.2, .22))
c = cv2.imread('taestep/media/firstin-g-cutz2-n-d.jpg').astype(np.float32); e = cv2.imread('taestep/media/firstin-g-entry-n-e.jpg'); h, w = c.shape[:2]; print(c.shape)
W_ = cv2.warpAffine(e, np.float32([[1.8011, 0, -1240.6], [0, 1.8011, -277 + 5 - 5 * 1.8011]]), (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
m = np.zeros((h, w), np.float32); cv2.fillPoly(m, [np.int32([(-20, 560), (300, 560), (420, 800), (560, 1075), (520, 1120), (-20, 1120)])], 1); m = cv2.GaussianBlur(m, (0, 0), 14)[..., None]
o = c * (1 - m) + W_ * m; cv2.imwrite('taestep/media/firstin-g-cutz2-n-e.jpg', o.clip(0, 255).astype(np.uint8), [1, 88]); cv2.imwrite('/tmp/claude-0/s/007334237680/scratchpad/r3/cz.jpg', cv2.resize(o[:, :1500], None, fx=.7, fy=.7).clip(0, 255).astype(np.uint8))
