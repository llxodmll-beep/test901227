"""「소방 그림 — 아이콘 50종」(taestep/media/ref-icon/icon-NN*.jpg)의 흰 바탕을 빼서 투명 조각 iso/i50-NN-a.webp 로 만든다(2026-12-28 사용자 결정: 글씨를 대신하는 작은 그림은 아이콘 50종으로).
쓰는 법: python3 r68_icon.py 번호…"""
import sys, os, glob, cv2, numpy as np
from PIL import Image
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/')
KEEP = {6: [[(50, 60), (66, 43), (82, 38), (138, 39), (152, 38), (162, 41), (169, 57), (176, 84), (177, 116), (100, 134), (40, 112), (14, 96)]], 37: [[(114 + 53 * np.cos(t), 77 + 54 * np.sin(t)) for t in np.linspace(0, 6.28, 40)], [(60, 80), (60, 112), (100, 128), (140, 124)], [(31, 88), (61, 100), (55, 128), (40, 134), (16, 122)]]}      # 흰 물건은 안쪽을 지켜 준다(512 원본을 186 으로 줄여 본 자리)
MAN = (26, 27, 28, 29, 30)      # 인물 · 직무 6종 새 그림: 바닥 그림자가 없고, 몸 안에 갇힌 흰 곳(태극기 바탕 · 버클)은 뚫지 않는다
KEEP[26] = [[(52.5, 101), (56, 96.5), (74, 95), (76, 109), (49, 114)]]
KEEP[28] = [[(65.5, 41), (65.5, 33), (68, 25), (73, 18), (80, 13), (88, 10.6), (96, 10.6), (104, 12.6), (111, 17), (116, 24), (119.5, 33), (120.5, 42), (100, 42), (80, 40)]]      # 구급대원 흰 헬멧
def src(n): c = sorted(glob.glob(M + 'ref-icon/icon-%02d*.jpg' % n)); return ([x for x in c if '-b.' in x] or c)[-1]
def cut(n):
    a = cv2.resize(cv2.imread(src(n)), None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC); h, w = a.shape[:2]; lab = cv2.cvtColor(a, cv2.COLOR_BGR2LAB).astype(int); L = lab[..., 0]; C = np.abs(lab[..., 1] - 128) + np.abs(lab[..., 2] - 128)
    edge = cv2.dilate(cv2.Canny(cv2.GaussianBlur(a, (0, 0), 1.6), 22, 60), np.ones((3, 3), np.uint8))
    free = ((L > (249 if n == 28 else 205)) & (C < 14) & (edge == 0)).astype(np.uint8); _, lb = cv2.connectedComponents(free, connectivity=4); ids = np.unique(np.concatenate([lb[2], lb[-3], lb[:, 2], lb[:, -3]])); out = np.isin(lb, ids[ids > 0]) & (free > 0)      # 가장자리에서 이어진 흰 바탕
    out = cv2.dilate(out.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    core = (((C > 34) | (L < 120)) & ~out); g = np.full((h, w), cv2.GC_PR_FGD, np.uint8); g[out] = cv2.GC_PR_BGD; g[cv2.erode(out.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0] = cv2.GC_BGD; g[core] = cv2.GC_FGD
    for q in KEEP.get(n, []): t = np.zeros((h, w), np.uint8); cv2.fillPoly(t, [(np.array(q) * w / 186).astype(np.int32)], 1); g[cv2.erode(t, np.ones((9, 9), np.uint8)) > 0] = cv2.GC_FGD      # 흰 몸통
    g[:4] = g[-4:] = 0; g[:, :4] = g[:, -4:] = 0
    cv2.grabCut(a, g, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK); al = ((g == 1) | (g == 3)).astype(np.uint8)
    k, lb, st, _ = cv2.connectedComponentsWithStats(al); big = st[1:, 4].max(); al = np.isin(lb, [i for i in range(1, k) if st[i, 4] > big * .01]).astype(np.uint8)
    y1 = np.where(al.any(1))[0][-1]; y0 = np.where(al.any(1))[0][0]; low = np.zeros_like(al, bool); low[int(y1 - (y1 - y0) * .07):] = True; al[low & (L > 150) & (C < 16) & (n not in MAN)] = 0      # 바닥 그림자 조각
    inv = 1 - al; k, lb, st, _ = cv2.connectedComponentsWithStats(inv); al[np.isin(lb, [i for i in range(1, k) if st[i, 4] < 700 or n in MAN and 0 < st[i, 0] and st[i, 0] + st[i, 2] < w and 0 < st[i, 1] and st[i, 1] + st[i, 3] < h])] = 1      # 작은 구멍 메움
    al = cv2.GaussianBlur(cv2.erode(al, np.ones((3, 3), np.uint8)) * 255, (0, 0), 1.2); o = Image.fromarray(np.dstack([cv2.cvtColor(a, cv2.COLOR_BGR2RGB), al])); return o.crop(o.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox())
if __name__ == '__main__':
    for n in map(int, sys.argv[1:]): cut(n).save(M + 'iso/i50-%02d-%s.webp' % (n, 'b' if n in MAN else 'a'), quality=94, method=5)      # -b = 인물 · 직무 6종 새 그림(2026-12-28)
