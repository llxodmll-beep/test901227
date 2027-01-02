"""30쪽 사람 · 차(2027-01-02 사용자 요청): 경찰은 29쪽과 같은 복장(자세 그대로), 뒤 소방차 앞모습은 미니어처 펌프차대로, 대피 안내는 웃지 않는 표정,
왼쪽 소방관은 29쪽 현장안전점검관(형광연두 헬멧 · 은색 새매 · 가슴 면체)으로. 그린 그림에서 달라진 곳만 원본 위에 얹는다. 빗금 띠는 파이어라인으로.
  python p30_people.py   (p30/{pol,trk,evc,off}/out.png 필요)"""
import cv2, numpy as np, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from tape import tex
S = '/tmp/claude-0/s/181949613437/scratchpad/'; M = '/home/user/wt-fix/taestep/media/'; F = np.float32
al = lambda src, dst: F(src)      # 그린 그림이 원본과 1화소 안으로 겹침(바탕으로 재어 봄: 0.3화소 이하)
def msk(a, b, th, box, k=9, grow=7, soft=2.2):      # 달라진 덩어리(box 안)
    d = cv2.GaussianBlur(np.abs(F(a) - F(b)).mean(2), (0, 0), 2.5) > th; z = np.zeros(d.shape, bool)
    for x0, y0, x1, y1 in box: z[y0:y1, x0:x1] = 1
    u = cv2.morphologyEx(np.uint8(d & z), cv2.MORPH_CLOSE, np.ones((k, k), np.uint8)); n, L, st, _ = cv2.connectedComponentsWithStats(u); u = np.uint8(np.isin(L, [i for i in range(1, n) if st[i, 4] > 260]))
    c, _ = cv2.findContours(u, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); u = cv2.drawContours(np.zeros_like(u), c, -1, 1, -1); u = cv2.dilate(u, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (grow, grow)))
    return cv2.GaussianBlur(F(u), (0, 0), soft)[..., None]
def save(a, n, q=92): a = np.uint8(np.clip(a, 0, 255)); cv2.imwrite(S + 'p30/' + n + '.png', a); cv2.imwrite(S + 'med/' + n + '.webp', a, [cv2.IMWRITE_WEBP_QUALITY, q])
# 교통 통제
P = F(cv2.imread(M + 'command-s-ns3p-a.webp')); q = al(cv2.imread(S + 'p30/pol/out.png'), P); m = msk(q, P, 11, [(85, 170, 590, 700), (255, 560, 560, 965)], 15, 9); P = P * (1 - m) + q * m
t = al(cv2.resize(cv2.imread(S + 'p30/trk/out.png'), (260, 260), interpolation=cv2.INTER_AREA), P[270:530, 484:744]); m = np.zeros((260, 260), F); m[8:248, 128:] = 1; m = cv2.GaussianBlur(cv2.copyMakeBorder(m, 0, 0, 0, 20, cv2.BORDER_REPLICATE), (0, 0), 4)[:, :260, None]; P[270:530, 484:744] = P[270:530, 484:744] * (1 - m) + t * m; save(P, 'command-s-ns3p-b')
# 대피 안내
E = F(cv2.imread(M + 'command-s-ns2p-a.webp')); R = E[150:600, 84:744]; e = al(cv2.resize(cv2.imread(S + 'p30/evc/out.png'), (660, 450), interpolation=cv2.INTER_AREA), R)
m = msk(e, R, 7, [(80, 85, 162, 185), (265, 160, 325, 225), (340, 185, 405, 262), (462, 200, 535, 275), (570, 180, 640, 255)], 13, 11, 2.5); E[150:600, 84:744] = R * (1 - m) + e * m; save(E, 'command-s-ns2p-b')
# 현장안전점검관
A = F(cv2.imread(M + 'command-s-nz1t-a.webp')); R = A[370:920, 230:670]; o = al(cv2.resize(cv2.imread(S + 'p30/off/out.png'), (440, 550), interpolation=cv2.INTER_AREA), R)
m = msk(o, R, 10, [(120, 10, 300, 225), (100, 180, 330, 445)], 21, 11); A[370:920, 230:670] = R * (1 - m) + o * m
T = tex(120); T = np.hstack([T] * 2); x0, x1, h = 22, 884, 58; w = x1 - x0; u = (np.arange(w) / w - .5) * 2; c = 1038 - 2 * u + 6 * (1 - u * u); Y, X = np.mgrid[0:1519, 0:w].astype(F); v = (Y - c) / h + .5; k = 120 / h
I = cv2.remap(cv2.resize(T, None, fx=1 / k * 1.0, fy=1 / k, interpolation=cv2.INTER_AREA), F(X + 40), F(v * h - .5), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); sh = (.80 + .13 * np.sin(X / 95 + 1) + .14 * (1 - v))[..., None]; I = I * sh
k = np.clip(np.minimum(v, 1 - v) * h + .5, 0, 1)[..., None]; A[:, x0:x1] = A[:, x0:x1] * (1 - k) + I * k; save(A, 'command-s-nz1t-b')
