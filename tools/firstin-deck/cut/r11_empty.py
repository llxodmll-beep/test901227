# 43 · 44 · 46 · 47쪽(2026-12-26 사용자 요청): 41쪽에서 구조가 끝났으므로 4층 창가의 구조대상자를 지운 판 → firstin-g-<이름>-c4.jpg
import cv2, numpy as np
M = 'taestep/media/firstin-g-'
for n, b in (('cmd-n-i', (1120, 240, 1420, 470)), ('entry-n-i', (1120, 240, 1420, 470)), ('handover2-n-i', (1120, 240, 1420, 470)), ('cmd-w-f-i', (597, 215, 775, 352))):
    im = cv2.imread(M + n + '-c2.jpg'); x0, y0, x1, y1 = b; P = im[y0:y1, x0:x1]; U = cv2.resize(P, (600, 460), interpolation=cv2.INTER_CUBIC).astype(np.float32); E = U.copy(); m = np.zeros((460, 600), np.float32); yy, xx = np.mgrid[0:460, 0:600]
    r = (slice(94, 134), slice(326, 356)); E[r] = U[132:172, 326:356]; m[r] = 1                                   # 창틀에 걸친 손
    r = (slice(203, 228), slice(228, 268)); E[r] = U[200:225, 272:312]; m[r] = 1                                  # 창턱을 짚은 손
    q = np.zeros((460, 600), np.uint8); cv2.fillPoly(q, [np.int32([(217, 82), (326, 69), (326, 205), (217, 214)])], 255); q = cv2.GaussianBlur(q, (0, 0), 1.2).astype(np.float32) / 255
    d = np.float32([17, 11, 11]) + np.float32([12, 9, 9]) * np.clip((yy - 90) / 120, 0, 1)[..., None] * np.clip((xx - 215) / 110, 0, 1)[..., None]; E = E * (1 - q[..., None]) + d * q[..., None]; m = np.maximum(m, q)
    m = cv2.GaussianBlur(m, (0, 0), 1.5); sz = (x1 - x0, y1 - y0); w = cv2.resize(m, sz, interpolation=cv2.INTER_AREA)[..., None]; im[y0:y1, x0:x1] = (P * (1 - w) + cv2.resize(E, sz, interpolation=cv2.INTER_AREA) * w).clip(0, 255); cv2.imwrite(M + n + '-c4.jpg', im, [1, 92])
