"""깨진 조각 셋을 온전한 판으로 — 예전 조각과 같은 틀(크기 · 자리)에 맞춰 새 이름으로 만든다(2026-12-26).
  펌프차 · 물탱크차(저녁): 뒤 모서리의 구멍 → tools/iso-ref/piecefix.py 가 만든 iso/s-pump-ed · s-tank-ed
  지휘관 뒷모습(저녁): 손과 헬멧 사이에 남은 배경 → iso/s-cmdr-back2-ed 의 투명 자리를 따른다
쓰기: python3 tools/firstin-deck/cut/r7_whole.py  (이착륙장은 iso/s-lz-ed 가 이미 같은 틀이라 그대로 쓴다)"""
import cv2, numpy as np
M = 'taestep/media/'; rd = lambda f: cv2.imread(M + f + '.png', -1).astype(np.float32)
pre = lambda s: np.dstack([s[..., :3] * s[..., 3:] / 255, s[..., 3]])
def fit(old, new):
    """new 를 old 위에 겹치는 배율 · 자리(투명도와 밝기로 맞춘다)"""
    f = lambda s: cv2.cvtColor((pre(s)[..., :3] + 128 * (1 - s[..., 3:] / 255)).astype(np.uint8), cv2.COLOR_BGR2GRAY)
    H, W = old.shape[:2]; best = (-1,)
    for k in np.arange(.60, 1.30, .005):
        t = cv2.resize(f(new), None, fx=k, fy=k, interpolation=cv2.INTER_AREA); P = 40
        g = cv2.copyMakeBorder(f(old), P, P, P, P, cv2.BORDER_CONSTANT, value=128)
        if t.shape[0] > g.shape[0] or t.shape[1] > g.shape[1]: continue
        _, v, _, (x, y) = cv2.minMaxLoc(cv2.matchTemplate(g, t, cv2.TM_CCOEFF_NORMED)); best = max(best, (v, k, x - P, y - P))
    v, k, x, y = best; print('맞춤 %.4f 배율 %.3f 자리 %d,%d' % best)
    return cv2.warpAffine(pre(new), np.float32([[k, 0, x + (k - 1) / 2], [0, k, y + (k - 1) / 2]]), (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
def save(n, p): a = p[..., 3:].clip(0, 255); cv2.imwrite(M + n + '.png', np.dstack([p[..., :3] * 255 / np.maximum(a, 1), a]).clip(0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 9])
if __name__ == '__main__':
    for o, n, out in (('firstin-s-tank-c-dl', 'iso/s-tank-ed', 'firstin-s-tank-e-dl'), ('firstin-s-pump-c-dl', 'iso/s-pump-ed', 'firstin-s-pump-e-dl')): save(out, fit(rd(o), rd(n)))
    old = rd('iso/s-back-cmdr-cd'); p = fit(old, rd('iso/s-cmdr-back2-ed')); save('iso/s-back-cmdr-ed', p)
