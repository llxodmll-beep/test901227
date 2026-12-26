"""40 · 64장 뒷모습 · 걷는 인물 조각의 옛 헬멧(챙 달린 모자 모양)을 레퍼런스 헬멧으로 바꾼다(2026-12-26 사용자 요청 「40페이지도 대원들 헬멧」).
낮 조각에서 바꾸고, 저녁 조각은 같은 자리의 낮 → 저녁 색 비율로 새 헬멧을 어둡게 해서 얹는다. 뒷모습이라 새매 로고는 없다."""
import cv2, numpy as np
from acts2 import M, put, old, g_
P = {'s-cmdr-back-c': ('B', 'teal', 162, 60, 126, 114, 0, 0, 's-cmdr-back-cd'), 's-cmdr-back2-e': ('B', 'teal', 198, 55, 118, 106, 0, 0, 's-cmdr-back2-ed'), 'fig-walk1': ('B', 'black', 134, 46, 122, 102, 0, 0, None), 'fig-walk2': ('B', 'black', 245, 45, 116, 100, 0, 1, None), 's-crew-back-c': ('K', 'black', 163, 63, 136, 116, 0, 0, 's-crew-back-cd')}
def one(src, dst, a, k=None):
    K_, c, x, y, ow, nw, rot, fl = a; im = cv2.imread(M + 'iso/%s.png' % src, -1); W = P[k or src]; b = cv2.imread(M + 'iso/%s.png' % (k or src), -1)
    s = im.shape[0] / b.shape[0]; assert abs(s - 1) < .02 and abs(im.shape[1] - b.shape[1]) < 4, (im.shape, b.shape)
    m = old(b, x, y, ow, c == 'teal', .42); m = cv2.dilate(m, np.ones((5, 5)))[:im.shape[0], :im.shape[1]]; m = np.pad(m, ((0, im.shape[0] - m.shape[0]), (0, im.shape[1] - m.shape[1])))
    f = im.astype(np.float32); top = np.arange(im.shape[0])[:, None] < y + nw * .5; f[..., 3] *= 1 - g_((m * top).astype(np.float32), .7)
    if k == 's-cmdr-back-c' or src == 's-cmdr-back-c': f[:72, :, 3] = 0; f[72:128, 204:, 3] = 0      # 옛 챙의 밝은 테가 색으로 안 잡혀 남던 곳
    dk = 1.
    if k:
        q = (b[:im.shape[0], :im.shape[1], 3] > 250); q = q[:im.shape[0], :im.shape[1]]; A = im[:q.shape[0], :q.shape[1]][q][:, :3].astype(np.float32).mean(0); B = b[:im.shape[0], :im.shape[1]][q][:, :3].astype(np.float32).mean(0); dk = np.float32(A / B); print(src, 'dusk', dk)
    o = put(f, K_, c, x, y, nw, rot, fl, dk); cv2.imwrite(M + 'iso/%s.png' % dst, o.clip(0, 255).astype(np.uint8))
if __name__ == '__main__':
    for k, v in P.items():
        one(k, k + '-h', v[:8])
        if v[8]: one(v[8], v[8] + '-h', v[:8], k)
