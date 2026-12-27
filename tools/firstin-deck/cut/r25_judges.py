"""3쪽 평가관 세 명(2026-12-27 사용자 요청 "평가관 동그라미를 레퍼런스의 평가관 그림으로" · "좋게 극대화해서"):
49쪽 평가실 그림에서 평가관 칸을 오리고, 모니터 세 대에 3쪽 현장(빌라 전체 · 불난 창 · 지휘관)을 실제 움직임으로 넣은 영상을 만든다.
쓰는 법: FR=<3쪽 현장을 찍은 폴더(번호.jpg + t.json)> python3 r25_judges.py  → firstin-v-judges.mp4 · .jpg. 원본 그림은 그대로 둔다."""
import cv2, numpy as np, os, json, subprocess
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/'); FR = os.environ['FR'] + '/'
base = cv2.imread(M + 'firstin-g-evalroom3.jpg')
X0, Y0, W, H = 1712, 612, 1435, 990            # 오려 낼 자리(원본 px)
OW, OH, FPS, T, XF = 1600, 1104, 24, 9.0, 1.2
# (모니터 화면 자리), (현장에서 볼 자리 x, y, 너비)
SC = [((1790, 649, 2122, 863), (950, 24, 790)), ((2196, 649, 2559, 863), (1086, 236, 480)), ((2626, 649, 2961, 863), (1230, 660, 640))]
HEAD = [(1905, 1990, 856), (2362, 2420, 859)]  # 화면 아래쪽에 겹친 평가관 머리
L = json.load(open(FR + 't.json')); ts = np.array([t for _, t in L]) - L[0][1]
def frame(t): return cv2.imread(FR + '%04d.jpg' % L[int(np.abs(ts - t).argmin())][0])
out = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (OW, OH), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '21', '-maxrate', '2200k', '-bufsize', '4400k', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', M + 'firstin-v-judges.mp4'], stdin=subprocess.PIPE)
for n in range(int(T * FPS)):
    t = n / FPS; f = frame(t + .2).astype(np.float32)
    if t < XF: k = t / XF; k = k * k * (3 - 2 * k); f = f * k + frame(t + T + .2) * (1 - k)      # 처음과 끝이 이어지게
    a = base.copy()
    for (x0, y0, x1, y1), (cx, cy, cw) in SC:
        w, h = x1 - x0, y1 - y0; c = f[cy:cy + round(cw * h / w), cx:cx + cw]; c = cv2.resize(c, (w, h), interpolation=cv2.INTER_AREA)
        yy, xx = np.mgrid[0:h, 0:w]; e = np.minimum.reduce([xx, w - 1 - xx, yy, h - 1 - yy])
        a[y0:y1, x0:x1] = np.clip(c * 1.16 * (1 - .35 * np.exp(-e / 3.))[..., None], 0, 255)
    for x0, x1, y in HEAD: a[y:864, x0:x1] = base[y:864, x0:x1]
    a = cv2.resize(a[Y0:Y0 + H, X0:X0 + W], (OW, OH), interpolation=cv2.INTER_CUBIC)
    if n == 0: cv2.imwrite(M + 'firstin-v-judges.jpg', a, [1, 88])
    out.stdin.write(a.tobytes())
out.stdin.close(); out.wait()
