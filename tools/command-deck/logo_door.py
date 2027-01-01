"""13 · 14 · 26 · 28쪽 차량 앞문에 인천소방 로고(2027-01-01 사용자 요청): 문의 노란 칸을 떼고 문 기울기에 맞춰 로고 한 개를 얹는다.
  로고 = lg/inc.png(uv_mk.py 가 레퍼런스 원본에서 뜬 것).  python logo_door.py  → l4/ 에 새 판"""
import os, cv2, numpy as np
SP = '/tmp/claude-0/s/181949613437/scratchpad/'; F = np.float32; INC = cv2.imread(SP + 'lg/inc.png', -1).astype(F)
def door(I, wipe, keep, c, u, v, lit=.93, blur=.5):
    """wipe: (x0, y위0, y아래0, x1, y위1, y아래1) 노란 칸 자리 / keep: 손잡이 네모 / c · u · v: 로고 가운데 · 가로 · 세로 벡터"""
    I = I.copy(); H, W = I.shape[:2]
    if wipe:
        x0, a0, b0, x1, a1, b1 = wipe; O = F(I)
        cols = []
        for x in range(x0, x1 + 1):      # 세로 줄마다 칸 바로 위 · 아래의 도장 색을 이어 채운다
            k = (x - x0) / max(1, x1 - x0); a = int(round(a0 + (a1 - a0) * k)); b = int(round(b0 + (b1 - b0) * k)); n = max(1, (b - a) // 8); up = np.median(O[a - n - 1:a, x], 0); dn = np.median(O[b + 1:b + n + 2, x], 0); cols.append((a, b, up, dn))
        ups, dns = F([q[2] for q in cols]), F([q[3] for q in cols]); lu, ld = ups @ F([.1, .5, .4]), dns @ F([.1, .5, .4]); r_ = np.percentile(np.r_[lu, ld], 70); gu, gd = lu > .78 * r_, ld > .78 * r_; gu &= lu < 1.5 * r_; gd &= ld < 1.5 * r_; md = np.median(np.r_[ups[gu], dns[gd]], 0)      # 거울 · 바퀴 덮개 · 손잡이처럼 어두운 자리는 본보기로 쓰지 않는다
        for j in range(len(cols)): ups[j], dns[j] = (ups[j] if gu[j] else dns[j] if gd[j] else md), (dns[j] if gd[j] else ups[j] if gu[j] else md)
        w = max(3, len(cols) // 5) | 1; sm = lambda m: cv2.blur(cv2.medianBlur(m.reshape(-1, 1, 3), 5), (1, w), borderType=cv2.BORDER_REPLICATE).reshape(-1, 3)
        ups, dns = sm(ups), sm(dns); P = O.copy(); M = np.zeros((H, W), F)
        for j, x in enumerate(range(x0, x1 + 1)):
            a, b = cols[j][:2]; t = np.linspace(0, 1, b - a + 1)[:, None]; P[a:b + 1, x] = ups[j] * (1 - t) + dns[j] * t; M[a:b + 1, x] = 1
        for q in (keep if keep and isinstance(keep[0], tuple) else [keep] if keep else []): M[q[1]:q[3], q[0]:q[2]] = 0
        M = cv2.GaussianBlur(M, (0, 0), .6)[..., None]; I = np.uint8(np.clip(O * (1 - M) + P * M, 0, 255))
    S = 4; h, w = INC.shape[:2]; c, u, v = map(np.float64, (c, u, v)); r = int(max(np.abs(u).sum(), np.abs(v).sum())) + 4; X0, Y0 = int(c[0]) - r, int(c[1]) - r; n = 2 * r
    o = (c - u / 2 - v / 2 - (X0, Y0)) * S; A = np.float64([[u[0] / w * S, v[0] / h * S, o[0]], [u[1] / w * S, v[1] / h * S, o[1]]]); al = INC[..., 3:] / 255
    L = cv2.warpAffine(cv2.GaussianBlur(np.dstack([INC[..., :3] * al, al]), (0, 0), max(.1, w / np.hypot(*u) / S / 2.2)), A, (n * S, n * S), flags=cv2.INTER_LINEAR); L = cv2.GaussianBlur(cv2.resize(L, (n, n), interpolation=cv2.INTER_AREA), (0, 0), blur)
    B = F(I[Y0:Y0 + n, X0:X0 + n]); sh = cv2.GaussianBlur(B.mean(2), (0, 0), r / 3); sh = np.clip(sh / sh[r, r], .8, 1.15)[..., None]; I[Y0:Y0 + n, X0:X0 + n] = np.uint8(np.clip(B * (1 - L[..., 3:]) + L[..., :3] * lit * sh, 0, 255)); return I
ALL = {
 'plate4': ('z13/plate4.png', [((3926, 1129, 1156, 4040, 1103, 1136), (4012, 1117, 4035, 1136), (3956, 1149), (46, -9), (1, 54)), ((3688, 1464, 1499, 3780, 1464, 1501), (3760, 1487, 3781, 1510), (3722, 1489), (50, 3), (0, 56))]),
 's6-go': ('/home/user/wt-fix/taestep/media/command-s6-go-c.webp', [(None, None, (235, 499), (21, -7), (1, 25)), ((443, 306, 328, 478, 296, 318), (472, 308, 478, 315), (456, 322), (20, -4), (1, 24)), ((702, 210, 225, 726, 202, 217), None, (713, 214), (16, -4), (.6, 18))]),
 'top26': ('x6/plate/out.png', [((421, 996, 1009, 485, 996, 1009), (473, 991, 486, 1003), (454, 999), (33, 0), (0, 34))]),
 'h1raw': ('z8/h1raw.png', [((349, 428, 445, 385, 426, 441), None, (367, 437), (28, 2), (1, 31)), (None, None, (721, 338), (13, 2), (0, 18))]),
 'plate28': ('z8/plate.png', [((349, 428, 445, 385, 426, 441), None, (367, 437), (28, 2), (1, 31)), (None, None, (721, 338), (13, 2), (0, 18))]),
 'top0': ('z8/top0.png', [((326, 436, 445, 365, 436, 445), None, (347, 440), (17, 0), (0, 18))]),
 'top1': ('z8/top1.png', [((326, 436, 445, 365, 436, 445), None, (347, 440), (17, 0), (0, 18)), (None, None, (456, 801), (15, 1), (0, 15))])}
if __name__ == '__main__':
    os.chdir(SP); os.makedirs('l4', exist_ok=True)
    for k, (f, L) in ALL.items():
        I = cv2.imread(f)
        for q in L: I = door(I, *q)
        cv2.imwrite(f'l4/{k}.png', I, [16, 1])
