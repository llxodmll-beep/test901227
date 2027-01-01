"""옆으로 달리는 출동 그림(44 · 58쪽)의 앞문에 로고. 앞문의 바둑 띠는 그 아래 도장 색으로 덮고 창틀 · 손잡이(어두운 곳)는 남긴다"""
import cv2, numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from logo_door import door
M = os.environ.get('SRC', '/home/user/wt-fix/taestep/media/'); O_ = sys.argv[1]
def wipe(I, x0, x1, y0, y1, s):      # s = 도장 색을 뜨는 깨끗한 네모
    P = I.astype(np.float32); B = np.median(P[s[2]:s[3], s[0]:s[1]].reshape(-1, 3), 0); R = P[y0:y1, x0:x1]; v = np.clip((R.max(2) - 75) / 85, 0, 1)[..., None]
    N = B * v + R * (1 - v) * np.float32([1, .8, .6]); m = np.zeros(P.shape[:2], np.float32); m[y0:y1, x0:x1] = 1; m = cv2.GaussianBlur(m, (0, 0), .7)[y0:y1, x0:x1, None]; P[y0:y1, x0:x1] = R * (1 - m) + N * m; return np.uint8(np.clip(P, 0, 255))
def go(f, W, L, out):
    I = cv2.imread(M + f)
    for w in W: I = wipe(I, *w)
    for c, d in L: I = door(I, None, None, c, (d * .992, 0), (0, d), blur=.35)
    cv2.imwrite(O_ + '/' + out, I, [cv2.IMWRITE_WEBP_QUALITY, 90]); return I
A = go('command-v-go-e-b.webp', [(569, 642, 843, 857, (572, 600, 828, 840)), (1132, 1215, 786, 807, (1150, 1195, 810, 817))], [((588, 838), 28), ((1178, 808), 30), ((1572, 847.5), 22)], 'command-v-go-e-c.webp')
B = go('command-s-convoy-b.webp', [(266, 332, 300, 317, (285, 320, 320, 325))], [((302.5, 317.5), 24), ((629.7, 351), 18)], 'command-s-convoy-c.webp')
if len(sys.argv) > 2: z = lambda a, x, y, w, h: cv2.resize(a[y:y + h, x:x + w], (960, 600), interpolation=cv2.INTER_CUBIC); q = [z(A, 500, 780, 160, 100), z(A, 1100, 750, 160, 100), z(A, 1480, 780, 160, 100), z(B, 230, 270, 128, 80), z(B, 560, 300, 128, 80)]; q.append(q[0] * 0); cv2.imwrite(sys.argv[2], np.vstack([np.hstack(q[:3]), np.hstack(q[3:])]), [1, 92])
