"""29쪽 바탕 고치기(2027-01-02 사용자 요청): 통제선을 지키는 대원 → 현장안전점검관(형광연두 헬멧, 레퍼런스 helmet-safety), 옆에 제2통제선을 맡은 경찰. → z29/s/plate.png · top1.png"""
import cv2, numpy as np
S = '/tmp/claude-0/s/181949613437/scratchpad/'; F = np.float32; P = F(cv2.imread(S + 'l4/plate28.png')); G = P.copy(); G[330:530, 140:340] = cv2.resize(F(cv2.imread(S + 'z29/h2/out.png')), (200, 200), interpolation=cv2.INTER_AREA)      # 헬멧만 크게 다시 그린 판(「조금만 멋지게」 · 「밸런스도 맞게」): 원래 헬멧과 크기 · 기울기가 같다
H, W = P.shape[:2]; Y, X = np.mgrid[0:H, 0:W].astype(F)
d = cv2.GaussianBlur(np.abs(P - G).max(2), (0, 0), 2); m = np.uint8((d > 16) & (X > 172) & (X < 312) & (Y > 345) & (Y < 486)); n, L, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9)))); j = 1 + int(np.argmax(st[1:, 4])); m = np.uint8(L == j); c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(m, c, -1, 1, -1); m = cv2.GaussianBlur(F(cv2.dilate(m, np.ones((3, 3)))), (0, 0), 1.2)[..., None]; P = P * (1 - m) + G * m
O = F(cv2.imread(S + 'z29/officer.png', -1)); O[..., :3] *= O[..., 3:] / 255      # 최근 교통경찰 복장(흰 정모 · 형광 점퍼 · 검은 외근조끼 · 흰 장갑)
def put(B, x, y, h, dim=1., refl=.16):      # x = 가운데, y = 발, h = 키
    s = h / O.shape[0]; q = cv2.resize(O, (round(O.shape[1] * s), round(h)), interpolation=cv2.INTER_AREA); a, b = q.shape[:2]; x0, y0 = round(x - b / 2), round(y - a); gy, gx = np.mgrid[0:B.shape[0], 0:B.shape[1]].astype(F)
    fx = x - .06 * h; B *= (1 - .5 * np.exp(-((gx - fx) / (.2 * h)) ** 2 - ((gy - y + 4) / (.022 * h)) ** 2))[..., None]
    r = cv2.resize(q[::-1], (b, round(a * .55))); hh = min(r.shape[0], B.shape[0] - round(y)); r = r[:hh]; f = (refl * np.clip(1 - np.arange(hh) / (h * .4), 0, 1))[:, None, None]; r = cv2.GaussianBlur(r, (0, 0), .008 * h); t = B[round(y):round(y) + hh, x0:x0 + b]; t[:] = t * (1 - r[..., 3:] / 255 * f) + r[..., :3] * f
    t = B[y0:y0 + a, x0:x0 + b]; t[:] = t * (1 - q[..., 3:] / 255) + q[..., :3] * dim
put(P, 600, 947, 556, .96); cv2.imwrite(S + 'z29/s/plate.png', np.uint8(np.clip(P, 0, 255)))
T = F(cv2.imread(S + 'l4/top1.png')); Y, X = np.mgrid[0:T.shape[0], 0:T.shape[1]].astype(F); e = np.clip(1.5 - 1.5 * (((X - 1028.3) / 9.2) ** 2 + ((Y - 788.5) / 8.6) ** 2), 0, 1) ** .6; l = T.mean(2) / 255; lime = F([30, 225, 190]) * (.62 + .9 * l)[..., None]; e = (e * (Y < 796))[..., None]; T = T * (1 - e) + np.clip(lime, 0, 255) * e; put(T, 1100, 866, 84, .95, .1); cv2.imwrite(S + 'z29/s/top1.png', np.uint8(np.clip(T, 0, 255)))
