"""logo3d.py 가 그린 문 둘레 조각을 이미 뽑아 둔 낱장에 끼운다.  python3 logo3d_comp.py <원래 낱장 폴더> <조각 폴더> <나올 폴더>"""
import sys, json, glob, os, cv2, numpy as np
def comp(I, P, n):
    J = json.load(open(f'{P}/p_{n:04d}.json')); O = I.astype(np.float32); H, W = I.shape[:2]; df = []
    for i, (a, b, c, e) in enumerate(J['B']):
        p = cv2.imread(f'{P}/p_{n:04d}_{i}.png'); h, w = min(e - b, p.shape[0]), min(c - a, p.shape[1]); p = p[:h, :w].astype(np.float32); m = np.zeros((h, w), np.float32)
        for d in J['L']: q = (np.float32(d['q']) - (a, b)); cv2.fillConvexPoly(m, np.int32(np.round(q * 16)), 1, cv2.LINE_AA, 4)
        m = cv2.GaussianBlur(m, (0, 0), .7)[..., None]; R = O[b:b + h, a:a + w]; ring = (cv2.dilate(m, np.ones((5, 5)))[..., None] if 0 else cv2.dilate(m[..., 0], np.ones((7, 7)))[..., None]) * (1 - m) > .5; df.append(round(float(np.abs(R - p)[ring[..., 0]].mean()), 1)); O[b:b + h, a:a + w] = R * (1 - m) + p * m
    return np.uint8(np.clip(O + .5, 0, 255)), df, J
if __name__ == '__main__':
    A, P, D = sys.argv[1:4]; os.makedirs(D, exist_ok=True); w = 0
    for f in sorted(glob.glob(A + '/a_*.png')):
        n = int(f[-8:-4]); I, df, J = comp(cv2.imread(f), P, n); w = max([w] + df); cv2.imwrite(f'{D}/a_{n:04d}.png', I, [16, 1])
    print(A, '끝', len(glob.glob(D + '/a_*.png')), '장 · 둘레 차이 최대', w)
