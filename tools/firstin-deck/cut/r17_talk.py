# 표지 구조대원(2026-12-26 사용자 요청): 뛰어와 지휘관에게 보고(손짓 · 끄덕임 · 입) → 돌아서 건물을 올려다보며 살핌 → 불난 곳을 가리킴 → 다시 보고 …
# 지휘관은 보고를 듣고(무전) 건물을 가리킨다. 두 그림의 한 바퀴 길이가 같아 늘 맞물린다. 앞 LEAD 초는 뛰어오는 동안 가려진다.
#   python3 tools/firstin-deck/cut/r17_talk.py → firstin-s-retalk.webp · firstin-s-cmdr-listen.webp · firstin-s-cmdr-act-d.webp · firstin-s-cmdr-hd-d.webp
import sys; sys.argv = ['x']
from r17_act import *
import r8_gait, r16_cmdr
sys.argv = ['x', '/tmp/claude-0/s/007334237680/scratchpad/w8/o']; exec(open('tools/firstin-deck/cut/dusk.py', encoding='utf-8').read().split("if __name__")[0])
def spd(s, k=1.2, kp=.22): f = s[..., :3].astype(np.float32); d = grade(f.clip(0, 255).astype(np.uint8), k) * 255; return np.dstack([d * (1 - kp) + f * kp, s[..., 3]]).clip(0, 255).astype(np.uint8)
def duskarm(A): u = un(A.arm); A.arm = pre(spd(u)); return A
LEAD, S_ = 3450, 1.5; CW, CH, CX0, CY0 = 330, 430, 1030, 626      # 화면 좌표의 네모(표지 1920×1080)
def canvas(L, sx, tx, ty):      # L(곱한 색)을 배율 sx 로 (tx, ty) 화면 좌표에
    m = np.float32([[sx * S_, 0, (tx - CX0) * S_], [0, sx * S_, (ty - CY0) * S_]]); L = cv2.GaussianBlur(L, (0, 0), max(.01, .42 / (sx * S_) - .3)) if sx * S_ < .85 else L; return cv2.warpAffine(L, m, (int(CW * S_), int(CH * S_)), flags=cv2.INTER_LINEAR).clip(0, 255)
def squash(f, k, cx):
    m = np.float32([[k, 0, (cx - CX0) * S_ * (1 - k)], [0, 1, 0]]); return cv2.warpAffine(f, m, (f.shape[1], f.shape[0]), flags=cv2.INTER_LINEAR)
def talkframes(P, mouth):
    a = r8_gait.build('re', 'firstin-s-re-d.png', False, P); h, W = a.shape[:2]; w = W // len(P); o = []
    for i, (fa, na, hd) in enumerate(P):
        f = a[:, i * w:(i + 1) * w, [2, 1, 0, 3]].copy(); s = np.zeros((h + 12, w, 4), np.float32); sh = np.zeros((h + 12, w), np.float32); cv2.ellipse(sh, (112, h - 4), (78, 11), 0, 0, 360, .45, -1); sh = cv2.GaussianBlur(sh, (0, 0), 6); s[..., :3] = np.float32([26, 10, 8]) * sh[..., None]; s[..., 3] = sh * 255
        q = pre(f)
        if mouth[i]:
            r = math.radians(hd); x, y = 85 - 122, 71.5 - 122; mx, my = 122 + x + y * -math.sin(r) * -1, 122 + y - x * math.sin(r); big = cv2.resize(q, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC); cv2.ellipse(big, (int(mx * 4), int(my * 4)), (9, int(3 + 5 * mouth[i])), 8, 0, 360, (38, 26, 74, 255), -1, cv2.LINE_AA); q = cv2.resize(big, (w, h), interpolation=cv2.INTER_AREA)
        t = np.zeros_like(s); t[:h] = q; s = over(s, t); o.append(s[:, ::-1])
    return o
if __name__ == '__main__':
    k = 325 / 349; FX = 1189 - 243.1 / 2 + (213 - 103) * k; FY = 1051 - 325 * .988 + 333 * k      # 디딘 발 자리
    side = lambda L: canvas(L, k, 1189 - 243.1 / 2 + (243.1 - 213 * k) / 2, 1051 - 325 * .988)
    R = duskarm(Act(cv2.imread(RM + 'iso/s-rescue-back-cd.png', -1), True)); bk = .482; back = lambda **q: canvas(R.frame(**q), bk, FX - (162 + PL) * bk, FY - (600 + PT) * bk + 2)
    n = 26; rest = (-33, 16, 0); g = [(-33, 16, 0), (-20, 18, 2), (4, 22, -2), (22, 25, 3), (30, 24, 5), (22, 22, 1), (14, 21, -2), (27, 24, 4), (32, 25, 5), (20, 22, 0), (10, 20, -3), (25, 23, 2), (36, 25, 5), (30, 24, 2), (18, 21, -2), (30, 24, 3), (40, 24, 4), (52, 20, -4), (58, 19, -6), (54, 19, -5), (58, 19, -6), (30, 18, -1), (0, 17, 3), (-18, 16, 5), (-30, 16, 3), (-33, 16, 0)]
    M_ = [0, .5, 1, .3, .9, 0, .7, 1, .3, 0, .8, 1, .4, .8, 0, 1, .5, .9, .3, 1, 0, .5, .2, 0, 0, 0]; TF = [side(f) for f in talkframes(g, M_)]; TD = [130] * len(g); TD[18] = 260; TD[-1] = 220
    turn = lambda a, b: ([squash(a, .86, FX), squash(a, .70, FX), squash(b, .72, FX), squash(b, .88, FX), squash(b, 1.03, FX)], [45, 45, 45, 45, 60])
    F, D = [], []
    def add(f, d): F.append(f); D.append(d)
    t1 = turn(back(), TF[0]); lead = LEAD - sum(t1[1])
    for i, (hd, tp) in enumerate(((0, 4), (-2, 5), (-3, 6), (-3, 3), (0, 2), (2, 3), (2.5, 5), (1, 3))): add(back(head=hd, tip=tp, rad=1.2 * math.sin(i)), lead // 8 if i else lead - 7 * (lead // 8))
    for f, d in zip(*t1): add(f, d)
    for f, d in zip(TF, TD): add(f, d)
    for f, d in zip(*turn(TF[-1], back())): add(f, d)
    for hd, tp, d in ((0, 2, 160), (-1.5, 5, 140), (-3, 8, 700), (-1, 6, 140), (1.5, 5, 140), (3, 6, 600), (1, 5, 130)): add(back(head=hd, tip=tp), d)
    for i in range(1, 8): u = E(i / 7); add(back(up=150 * u, tip=5 + 3 * u, head=1 + u), 50)
    for up, d in ((153, 60), (150, 650), (143, 70), (139, 70), (146, 60), (152, 60), (150, 900)): add(back(up=up, tip=8, head=2), d)
    for i in range(1, 8): u = 1 - E(i / 7); add(back(up=150 * u, tip=4 + 4 * u, head=2 * u), 55)
    TOT = sum(D); save(F, D, 'firstin-s-retalk.webp', int(CH * S_), loop=200); print('한 바퀴', TOT)
    # 지휘관
    c = spd(r16_cmdr.build(), 1.28, .5); Image.fromarray(cv2.cvtColor(cv2.copyMakeBorder(c, 0, 0, 5, 5, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)), cv2.COLOR_BGRA2RGBA)).save(RM + 'firstin-s-cmdr-hd-d.webp', quality=93, method=5); C = duskarm(Act(c)); C.arm = C.arm
    f, d = point(C); save(f, d, 'firstin-s-cmdr-act-d.webp', 520)
    F, D = [], []; tl = LEAD + sum(TD) + 900; i = 0
    while sum(D) < tl: t = i / 14; d_ = min(150, tl - sum(D)); D.append(d_); F.append(C.frame(head=2.2 * math.sin(2 * math.pi * t), tip=2 * math.sin(4 * math.pi * t), rad=1.4 * math.sin(4 * math.pi * t))); i += 1
    # 같은 자세가 이어지는 장은 하나로 묶는다(용량)
    F, D = F[:14] * 1, D
    seq = [F[j % 14] for j in range(len(D))]
    for i in range(1, 9): u = E(i / 8); seq.append(C.frame(up=160 * u, head=2.2 * u, tip=4 * u)); D.append(50)
    for up, d in ((163, 60), (160, 700), (153, 70), (149, 70), (156, 60), (162, 60), (160, 900)): seq.append(C.frame(up=up, head=2.2, tip=4)); D.append(d)
    for i in range(1, 9): u = 1 - E(i / 8); seq.append(C.frame(up=160 * u, head=2.2 * u, tip=4 * u)); D.append(55)
    seq.append(C.frame(tip=2)); D.append(TOT - sum(D)); assert D[-1] > 0, D[-1]; save(seq, D, 'firstin-s-cmdr-listen.webp', 520, loop=200)
