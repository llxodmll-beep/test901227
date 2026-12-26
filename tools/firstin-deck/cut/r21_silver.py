"""등에 멘 공기용기를 검정 → 은색으로(2026-12-26 사용자 지적 「공기용기가 검정은 없어」). 용기 몸통만 바꾸고 고정 띠 · 밸브 · 등지게는 검정 그대로 둔다.
  python3 tools/firstin-deck/cut/r21_silver.py → 조각 원본의 은색 판 firstin-s-{re,re-d,en,en-d,team,team-d}2.png · iso/s-rescue-back-cd2.png · firstin-s-lens-ladder2.jpg (원본은 그대로)
  이어서 r21_run.py 가 걷는 띠 · 표지 구조대원 · 33쪽 방수조를 은색 원본으로 다시 만든다."""
import cv2, numpy as np, os
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/')
# (원점 x, y, 배율) 와 몸통 세 토막의 테두리(확대한 눈금 그림에서 손으로 딴 것), 용기 축 방향(위 → 아래)
C = {
 're': dict(o=(60, 40, 4), ax=(.06, 1), p=[[(272, 165), (274, 130), (297, 107), (330, 97), (362, 106), (383, 130), (389, 150), (391, 176), (283, 188)], [(293, 230), (400, 222), (404, 288), (297, 303)], [(297, 343), (411, 334), (411, 365), (403, 391), (385, 403), (365, 408), (330, 404), (310, 393), (298, 372)]]),
 'en': dict(o=(90, 0, 4), ax=(.42, 1), p=[[(156, 170), (164, 140), (190, 116), (225, 108), (259, 115), (284, 134), (301, 163), (313, 188), (285, 222), (245, 243), (215, 226), (176, 208)], [(270, 283), (300, 270), (335, 241), (401, 370), (370, 395), (333, 402)], [(335, 408), (372, 398), (403, 377), (404, 410), (386, 433), (355, 449), (338, 452), (330, 430)]]),
 't1': dict(o=(200, 40, 4), ax=(.38, 1), p=[[(42, 200), (50, 160), (80, 125), (130, 108), (180, 117), (216, 145), (236, 185), (263, 236), (240, 280), (200, 308), (172, 318), (150, 290), (115, 270), (75, 262), (72, 240)], [(203, 370), (255, 345), (286, 303), (346, 470), (346, 484), (300, 534), (248, 545), (240, 490), (215, 420)], [(250, 552), (305, 541), (350, 491), (370, 540), (357, 586), (320, 612), (285, 619), (248, 598)]]),
 't2': dict(o=(440, 20, 5), ax=(.38, 1), p=[[(82, 92), (95, 75), (130, 67), (185, 59), (236, 69), (276, 95), (301, 130), (326, 185), (333, 211), (300, 250), (255, 285), (230, 265), (200, 240), (130, 215), (125, 170), (95, 130)], [(303, 348), (340, 320), (371, 288), (436, 455), (412, 500), (395, 532), (370, 480), (340, 430)], [(400, 542), (438, 498), (454, 545), (452, 590), (428, 622), (413, 595)]]),
 'back': dict(o=(104, 105, 2), ax=(0, 1), p=[[(164, 110), (169, 90), (189, 71), (225, 67), (259, 74), (276, 95), (281, 120), (281, 156), (205, 166), (166, 166)], [(167, 204), (281, 198), (281, 292), (250, 300), (205, 304), (167, 304)], [(167, 338), (205, 342), (281, 333), (281, 350), (263, 369), (225, 376), (190, 369), (171, 355)]]),
 'lad': dict(o=(390, 500, 4), ax=(.05, 1), p=[[(131, 235), (136, 214), (170, 191), (215, 182), (261, 189), (291, 213), (306, 245), (308, 304), (230, 325), (140, 335), (133, 300)], [(150, 402), (230, 395), (319, 376), (326, 478), (250, 500), (155, 512)], [(157, 572), (240, 565), (336, 550), (338, 590), (321, 626), (285, 651), (250, 658), (200, 641), (164, 610)]])}


def silver(a, key, shift=(0, 0), dusk=False):
    """a = BGRA(0~255 float) 조각. 은색 = 원래 음영을 늘리고 원통의 세로 반사(밝은 줄 · 어두운 가장자리)를 더한다"""
    c = C[key]; ox, oy, k = c['o']; SS = 4; h, w = a.shape[:2]
    m = np.zeros((h * SS, w * SS), np.uint8)
    for p in c['p']: cv2.fillPoly(m, [np.int32([((x / k + ox + shift[0]) * SS, (y / k + oy + shift[1]) * SS) for x, y in p])], 255)
    m = cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    b = a[..., :3]; al = np.maximum(a[..., 3:] / 255, .01); L = b @ np.float32([.114, .587, .299]); sat = b.max(2) - b.min(2)
    gate = np.clip((62 - sat) / 22, 0, 1) * np.clip((175 - L) / 40, 0, 1)      # 주황 옷 · 형광띠 · 흰 틈은 건드리지 않는다
    gate = cv2.GaussianBlur(gate, (0, 0), .5); m = m * gate
    P = np.float32([(x / k + ox + shift[0], y / k + oy + shift[1]) for p in c['p'] for x, y in p]); d = np.float32(c['ax']); d /= np.hypot(*d); n = np.float32([d[1], -d[0]])
    yy, xx = np.mgrid[:h, :w].astype(np.float32); u = xx * n[0] + yy * n[1]; q = P @ n; u = np.clip((u - q.min()) / (q.max() - q.min()), 0, 1)
    s = m > .5; lo, hi = np.percentile(L[s], [4, 99]); t = np.clip((L - lo) / max(hi - lo, 1), 0, 1) ** .75
    prof = 118 + 104 * np.exp(-((u - .36) / .17) ** 2) + 46 * np.exp(-((u - .80) / .09) ** 2) - 34 * np.exp(-((u - 1) / .10) ** 2) - 30 * np.exp(-(u / .10) ** 2)
    e = cv2.distanceTransform((m > .4).astype(np.uint8), cv2.DIST_L2, 5) / (q.max() - q.min()); prof *= .74 + .26 * np.clip(e / .10, 0, 1)      # 띠에 닿는 곳 · 둥근 끝은 조금 어둡게
    v = np.clip(prof * (.80 + .34 * t) + 26 * t, 0, 250)[..., None]; col = v * np.float32([1.02, 1.0, .985])
    if dusk: col = col * np.float32([.98, .84, .86])
    o = a.copy(); o[..., :3] = b * (1 - m[..., None]) + col * m[..., None]; return o


def cells(name, key, w, dusk):
    a = cv2.imread(M + 'firstin-s-%s.png' % name, -1).astype(np.float32); o = a.copy(); g = lambda x: cv2.cvtColor(x[..., :3].clip(0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY)
    ox, oy, k = C[key]['o']; P = np.float32([(x / k + ox, y / k + oy) for p in C[key]['p'] for x, y in p]); x0, y0 = (P.min(0) - 3).astype(int); x1, y1 = (P.max(0) + 4).astype(int); T = g(a[y0:y1, x0:x1])
    for i in range(a.shape[1] // w):
        c = a[:, i * w:i * w + w]; r = cv2.matchTemplate(g(c)[max(0, y0 - 12):y1 + 12, max(0, x0 - 14):min(w, x1 + 14)], T, cv2.TM_CCOEFF_NORMED); _, v, _, (px, py) = cv2.minMaxLoc(r); sh = (px + max(0, x0 - 14) - x0, py + max(0, y0 - 12) - y0); print(name, i, sh, round(v, 3))
        o[:, i * w:i * w + w] = silver(c, key, sh, dusk)
    cv2.imwrite(M + 'firstin-s-%s2.png' % name, o.clip(0, 255).astype(np.uint8))


if __name__ == '__main__':
    for n, k, w in (('re', 're', 213), ('en', 'en', 265)):
        for s in ('', '-d'): cells(n + s, k, w, bool(s))
    for s in ('', '-d'):
        a = cv2.imread(M + 'firstin-s-team%s.png' % s, -1).astype(np.float32); cv2.imwrite(M + 'firstin-s-team%s2.png' % s, silver(silver(a, 't1', dusk=bool(s)), 't2', dusk=bool(s)).clip(0, 255).astype(np.uint8))
    a = cv2.imread(M + 'iso/s-rescue-back-cd.png', -1).astype(np.float32); cv2.imwrite(M + 'iso/s-rescue-back-cd2.png', silver(a, 'back', dusk=True).clip(0, 255).astype(np.uint8))
    a = cv2.imread(M + 'firstin-s-lens-ladder.jpg').astype(np.float32); a = np.dstack([a, np.full(a.shape[:2], 255, np.float32)]); cv2.imwrite(M + 'firstin-s-lens-ladder2.jpg', silver(a, 'lad')[..., :3].clip(0, 255).astype(np.uint8), [1, 93])
