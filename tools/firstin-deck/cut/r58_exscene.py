"""해설 장 36 · 38 · 40 · 44 · 47쪽의 왼쪽 그림: 같은 그림 두 장을 되풀이하던 것을 바로 앞 장의 그 장면으로(2026-12-28).
39쪽 119종합상황실 · 43쪽 복식사다리 작은 그림의 흰 바탕은 밤 배경색으로.
  python3 tools/firstin-deck/cut/r58_exscene.py <r58_exscene.mjs 가 뽑은 폴더>  (원본은 그대로, 새 이름)"""
import cv2, numpy as np, sys, os
M = 'taestep/media/firstin-'; NIGHT = np.float32([0x21, 0x11, 0x0B]); D = sys.argv[1] if len(sys.argv) > 1 else ''
# 이름: (뽑은 장, 왼쪽 x, 위 y, 폭) — 1920×1080 화면 좌표, 높이 = 폭 × 1.08
CROP = {'deploy': ('sc-deploy-6', 600, 262, 755), 'assign': ('sc-assign-1', 700, 170, 720), 'request': ('sc-request-2', 1060, 190, 590),
        'safety': ('sc-safety-3', 570, 350, 640), 'radio': ('sc-radio-1', 590, 384, 644),
        'priority': ('sc-priority-3', 370, -90, 900), 'risk': ('sc-risk-5', 200, 200, 800)}      # 4회차(2026-12-28): 27쪽과 같은 창 그림이 34 · 42쪽에 되풀이되던 것. y 가 음수면 위를 비춰 늘린다(제목 뒤 어두운 자리)
for k, (f, x, y, w) in CROP.items():
    p = os.path.join(D, f + '.png')
    if not D or not os.path.exists(p): continue
    a = cv2.imread(p); q = a.shape[1] / 1920; h = w * 1.08; t0 = max(0, -y)
    if t0: a = cv2.copyMakeBorder(a, round(t0 * q), 0, 0, 0, cv2.BORDER_REFLECT); y = 0; h = min(h, 1080)
    assert y + h <= 1080, k
    c = a[round(y * q):round((y + h) * q), round(x * q):round((x + w) * q)]
    cv2.imwrite(M + 'g-ex-%s.jpg' % k, cv2.resize(c, (2000, 2160), interpolation=cv2.INTER_CUBIC if c.shape[1] < 2000 else cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 86])
for s, d in (('g-control3', 'g-control3-nt'), ('s-lens-ladder3', 's-lens-ladder3-nt')):
    a = cv2.imread(M + s + '.jpg'); H, W = a.shape[:2]
    if 'control' in s:        # 테두리(밝은 회색)가 파이지 않게: 모서리에서 아주 비슷한 흰색만 채우고 경계를 고른다
        g = cv2.GaussianBlur(a, (0, 0), 1.2); f = np.zeros((H + 2, W + 2), np.uint8)
        for q in ((2, 2), (W - 3, 2), (2, H - 3), (W - 3, H - 3), (W // 2, 3)): cv2.floodFill(g.copy(), f, q, 0, (7, 7, 7), (7, 7, 7), 4 | (255 << 8) | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE)
        m = f[1:-1, 1:-1]; k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)); m = cv2.morphologyEx(cv2.morphologyEx(cv2.copyMakeBorder(m, 40, 40, 40, 40, cv2.BORDER_CONSTANT, value=255), cv2.MORPH_CLOSE, k), cv2.MORPH_OPEN, k)[40:-40, 40:-40]
        t = np.clip((cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 6) - .22) / .18, 0, 1)[..., None]
    else:                      # 사다리 칸 사이 · 팔다리 사이에 갇힌 흰 바탕까지
        wh = (a.min(-1) > 236).astype(np.uint8); n, lab, st, ce = cv2.connectedComponentsWithStats(wh, connectivity=4)
        m = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 70 and (ce[i, 0] > 225 or st[i, 4] > 9000)]).astype(np.uint8); m = cv2.dilate(m, np.ones((3, 3), np.uint8)).astype(np.float32); t = np.clip(cv2.GaussianBlur(m, (0, 0), 1.0) * 1.25, 0, 1)[..., None]
    f = a.astype(np.float32)
    cv2.imwrite(M + d + '.jpg', (f * (1 - t) + NIGHT * t).clip(0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92]); print(s, W, H)
