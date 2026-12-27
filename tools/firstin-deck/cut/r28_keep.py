"""37쪽 뒤 장면에도 중요 탱크가 그대로 서 있게(2026-12-26 사용자 요청 "계속 누적된 상황"): 같은 구도의 두 그림 차이로 물탱크차 · 사다리차를 오려 낸다.
→ firstin-s-keytank.png(deploy 판 - entry 판) · firstin-s-aerial.png(request2 판 - entry 판) · firstin-g-request3-nw-h-c9.jpg(사다리차를 뺀 판). 쓰는 법: python r28_keep.py <나올 폴더>"""
import sys, cv2, numpy as np
OUT = sys.argv[1]; M = 'taestep/media/firstin-g-'; r = lambda n: cv2.imread(M + n + '-nw-h-c9.jpg')
en, de, rq = r('entry'), r('deploy'), r('request2')
def cut(a, box, thr=16, k=9):
    x0, y0, x1, y1 = box; p, q = a[y0:y1, x0:x1].astype(np.float32), en[y0:y1, x0:x1].astype(np.float32); d = np.abs(cv2.GaussianBlur(p, (0, 0), 1.2) - cv2.GaussianBlur(q, (0, 0), 1.2)).max(2)
    m = cv2.morphologyEx((d > thr).astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))); n, l, st, _ = cv2.connectedComponentsWithStats(m); m = (l == 1 + st[1:, 4].argmax()).astype(np.uint8)
    c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m = np.zeros_like(m); cv2.drawContours(m, c, -1, 1, -1); m = cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.0); return p, m
T, A = (1190, 540, 1510, 780), (1240, 430, 1790, 800)
PT = [(85, 205), (100, 172), (140, 148), (205, 162), (240, 138), (300, 112), (375, 92), (440, 88), (500, 105), (537, 160), (548, 270), (530, 312), (400, 348), (230, 382), (130, 376), (80, 330)]      # 물탱크차 둘레(오려 낸 그림의 2배 좌표)
PA = [(100, 180), (270, 130), (900, 0), (990, 0), (990, 440), (960, 455), (880, 478), (872, 500), (800, 520), (700, 535), (470, 585), (440, 612), (400, 634), (330, 632), (220, 612), (150, 580), (136, 520), (112, 440), (100, 380)]      # 사다리차 둘레(차선은 빼고)
for n, a, b in (('keytank', de, T), ('aerial', rq, A)):
    p, m = cut(a, b); full = m.copy(); q = np.zeros((m.shape[0] * 2, m.shape[1] * 2), np.uint8); cv2.fillPoly(q, [np.int32(PT if n == 'keytank' else PA)], 255); q = cv2.resize(q, (m.shape[1], m.shape[0]), interpolation=cv2.INTER_AREA) / 255.; m = m * cv2.GaussianBlur(q.astype(np.float32), (0, 0), 1.2)
    if n == 'aerial':      # 바퀴 밑 그늘은 새로 깐다
        sh = np.zeros_like(m); cv2.fillPoly(sh, [np.int32([(60, 250), (75, 300), (150, 322), (240, 312), (360, 280), (470, 248), (500, 225), (480, 190), (90, 230)])], 1.); sh = cv2.GaussianBlur(sh, (0, 0), 9) * .55; t = m + sh * (1 - m); p = (p * m[..., None] + np.float32([44, 34, 34]) * (sh * (1 - m))[..., None]) / np.maximum(t, 1e-3)[..., None]; m = t
    o = np.dstack([p, m * 255]); o[m < .01] = 0; cv2.imwrite('%s/firstin-s-%s.png' % (OUT, n), o.clip(0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 9])
    if n == 'aerial': g = rq.astype(np.float32); w = cv2.GaussianBlur(cv2.dilate((full > .01).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), 2)[..., None]; x0, y0, x1, y1 = b; g[y0:y1, x0:x1] = g[y0:y1, x0:x1] * (1 - w) + en[y0:y1, x0:x1] * w; cv2.imwrite(OUT + '/firstin-g-request3-nw-h-c9.jpg', g.clip(0, 255).astype(np.uint8), [1, 92])
