# -*- coding: utf-8 -*-
"""5쪽 「학습목표」 세 칸의 움직이는 그림(8초 반복).  python3 goals_pics.py <작업 폴더>
바탕 = 4쪽 현장 영상 command-v-ask-c.mp4. room 평가장(앞 화면 · 모니터 세 대에 현장 영상) / fire 불타는 공장 / say 불빛을 받으며 무전하는 지휘관.
선착대장 5쪽과 같은 짜임(평가장 · 불난 건물 · 무전하는 지휘관)을 공장 화재로 바꾼 것."""
import sys, os, subprocess, glob
import numpy as np, cv2
from PIL import Image, ImageFilter, ImageEnhance
W_ = sys.argv[1]; os.makedirs(W_, exist_ok=True); H = os.path.dirname(os.path.abspath(__file__)); M = H + '/../../taestep/media/'
OW, OH = 1064, 540; N = 192; V = 'a'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', M + 'command-v-ask-c.mp4', W_ + '/f%03d.jpg', '-q:v', '2'], check=True) if not os.path.exists(W_ + '/f192.jpg') else 0
# ---- 평가장: 앞사람을 떼어 화면 위에 다시 얹는다
R0 = np.array(Image.open(M + 'firstin-g-evalroom3-nt2-k.webp').convert('RGB')); rh, rw = R0.shape[:2]
def person():
    x0, y0, x1, y1 = 470, 560, 800, 930; a = cv2.cvtColor(R0[y0:y1, x0:x1], cv2.COLOR_RGB2BGR); m = np.full(a.shape[:2], cv2.GC_BGD, np.uint8)
    P = lambda L: np.array([[x + 460 - x0, y + 240 - y0] for x, y in L], np.int32)
    cv2.fillPoly(m, [P([(84, 340), (228, 340), (260, 425), (262, 490), (282, 520), (284, 700), (10, 700), (28, 530), (92, 480)])], cv2.GC_PR_FGD)
    cv2.fillPoly(m, [P([(100, 372), (160, 360), (212, 385), (205, 460), (195, 500), (240, 560), (262, 580), (262, 690), (30, 690), (45, 560), (110, 500)])], cv2.GC_FGD)
    cv2.fillPoly(m, [P([(236, 440), (244, 440), (248, 500), (262, 520), (255, 560), (228, 545), (222, 490)])], cv2.GC_FGD)
    b = R0[y0:y1, x0:x1].astype(int); sky = (b[..., 2] > 165) & (b[..., 2] - b[..., 0] > 12); xx, yy = np.meshgrid(np.arange(x0, x1), np.arange(y0, y1)); sky &= (xx > 660) & (yy < 790)      # 얼굴과 무전기 사이에 비치는 하늘
    m[sky] = cv2.GC_BGD
    cv2.grabCut(a, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
    k = (np.isin(m, (1, 3)) & ~cv2.dilate(sky.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)).astype(np.uint8) * 255; k = cv2.erode(k, np.ones((3, 3), np.uint8), iterations=2); k = cv2.GaussianBlur(k, (0, 0), 1.2)
    A = np.zeros((rh, rw), np.float32); A[y0:y1, x0:x1] = k / 255.; return A
PA = person()
SC = [((524, 288, 1471, 893), (735, 30, 1905, 777)), ((1713, 621, 2034, 830), (850, 545, 1430, 922)), ((2101, 621, 2452, 830), (1290, 60, 1915, 432)), ((2513, 621, 2838, 830), (1330, 740, 1885, 1097))]
# 모니터 아래쪽에 걸친 평가관 머리는 그대로 둔다(머리 = 어두운 픽셀, 화면 아래 12줄 안)
CY = (rh - round(rw * OH / OW)) // 2
# ---- 무전하는 지휘관
Cm = Image.open(M + 'firstin-s-prac-cmdr-a.webp').convert('RGBA'); s = 520 / Cm.height; Cm = Cm.resize((round(Cm.width * s), 520), Image.LANCZOS)
ca = np.array(Cm).astype(np.float32); al = ca[..., 3] / 255.; cx = 300
rim = np.clip(al - cv2.GaussianBlur(np.roll(al, -10, 1), (0, 0), 7), 0, 1) * al; rim[:, :] *= cv2.GaussianBlur(cv2.erode(al, np.ones((31, 31), np.uint8)), (0, 0), 16) ** .6      # 가는 안테나는 물들지 않게. 오른쪽(불 쪽) 가장자리 빛
sh = np.linspace(.62, 1.04, ca.shape[1])[None, :, None]                              # 불에서 먼 쪽은 어둡게
def crop(f, b, w, h):
    x0, y0, x1, y1 = b; a = f[y0:min(y1, 1080), x0:x1]; return cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA if w < x1 - x0 else cv2.INTER_CUBIC)
def frames(n, f):
    if n == 'room':
        a = R0.astype(np.float32).copy()
        for i, (q, b) in enumerate(SC):
            w, h = q[2] - q[0], q[3] - q[1]; z = crop(f, b, w, h).astype(np.float32)
            if i == 0: k = 1 - PA[q[1]:q[3], q[0]:q[2], None]; a[q[1]:q[3], q[0]:q[2]] = z * k + a[q[1]:q[3], q[0]:q[2]] * (1 - k)
            else: a[q[1]:q[3], q[0]:q[2]] = z
        return cv2.resize(a[CY:CY + round(rw * OH / OW)], (OW, OH), interpolation=cv2.INTER_AREA)
    if n == 'fire': return crop(f, (1000, 88, 1920, 555), OW, OH).astype(np.float32)
    b = cv2.GaussianBlur(crop(f, (1040, 120, 1840, 526), OW, OH), (0, 0), 11).astype(np.float32); lum = float(b[60:300, 600:].mean()); LUM.append(lum)
    b = b * .80 + np.array([16, 20, 40], np.float32) * .20; k = 1 + (lum / LUM[0] - 1) * 2.2
    y0 = OH - 520; w = ca.shape[1]; c = ca[..., :3] * sh + rim[..., None] * np.array([255, 128, 40], np.float32) * .95 * k
    b[y0:, cx:cx + w] = b[y0:, cx:cx + w] * (1 - al[..., None]) + np.clip(c, 0, 255) * al[..., None]; return b
for n in ('room', 'fire', 'say'):
    LUM = []; o = M + 'command-v-goal-%s-%s.mp4' % (n, V)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (OW, OH), '-r', '24', '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', '23', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', o], stdin=subprocess.PIPE)
    for i in range(1, N + 1):
        a = np.clip(frames(n, cv2.cvtColor(cv2.imread(W_ + '/f%03d.jpg' % i), cv2.COLOR_BGR2RGB)), 0, 255).astype(np.uint8); p.stdin.write(a.tobytes())
        if i == 1: Image.fromarray(a).save(M + 'command-s-goal-%s-%s.webp' % (n, V), quality=88, method=6)
        if len(sys.argv) > 2: break
    p.stdin.close(); p.wait(); print(n, os.path.getsize(o))
