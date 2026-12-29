"""평가관 3명 영상(선착대장 firstin-v-judges)의 모니터 세 칸만 공장 화재 장면으로 바꾼다.
python3 judge_screens.py <평가관 영상> <배경 움직임 장 폴더(c_*.png)> <나올 폴더> <x,y,w ×3 : 1920x1080 배경에서 오릴 자리>"""
import sys, os, glob, subprocess
import numpy as np, cv2
V, BGD, OUT = sys.argv[1:4]; CR = [tuple(map(float, a.split(','))) for a in sys.argv[4:7]]; os.makedirs(OUT, exist_ok=True)
SC = [(86, 40, 374, 241), (539, 40, 408, 242), (1018, 40, 377, 241)]; L = sorted(glob.glob(BGD + '/c_*.png')); cap = cv2.VideoCapture(V); i = 0
hair = [cv2.GaussianBlur(cv2.ellipse(np.zeros((1104, 1600), np.float32), (cx, cy), (66, 72), 0, 0, 360, 1, -1), (0, 0), 1.2) for cx, cy in ((255, 345), (759, 351), (1285, 358))]
hm = np.clip(sum(hair), 0, 1)[..., None]
while True:
    ok, f = cap.read()
    if not ok: break
    b = cv2.imread(L[i % len(L)]); g = f.astype(np.float32).copy()
    for (x, y, w, h), (cx, cy, cw) in zip(SC, CR):
        ch = cw * h / w; p = cv2.warpAffine(b, np.float32([[w / cw, 0, -cx * w / cw], [0, h / ch, -cy * h / ch]]), (w, h), flags=cv2.INTER_AREA).astype(np.float32) * 1.06 + 4; g[y:y + h, x:x + w] = p
    cv2.imwrite('%s/j_%04d.png' % (OUT, i), np.clip(f * hm + g * (1 - hm), 0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 1]); i += 1
print(i, '장')
