# 표지 구조대원 2명 등장(2026-12-26 사용자 요청 「접근하는 과정에서 2명으로 겹쳐 보여 — 보완하면서 더 퀄리티 높혀」)
# 한 명씩 차례로 뛰어 들어와(달리기 → 감속 → 멈춤, 디딘 발은 땅에 고정) 첫째는 지휘관에게 보고, 둘째는 뒤 빈자리에 서서 건물을 살핀다. 서로 지나치지 않는다.
#   python3 tools/firstin-deck/cut/r19_in.py → firstin-s-rescue-in2.webp(한 번) · firstin-s-retalk3.webp(되풀이) · firstin-s-cmdr-listen3.webp
# 이음매: 두 그림이 HOLD 구간(같은 자세로 가만히)에서 겹치므로 기기마다 시작이 조금 어긋나도 한 사람으로 보인다.
import sys; sys.argv = ['x']
import r17_talk as t17, r8_gait
from r17_talk import *
S_ = t17.S_ = 1.3; k = 325 / 349; bk = .482; MS = 40
XB, XA = 1152, 985      # 멈춰 서는 자리(첫째 보고 · 둘째 살핌), 화면 px
fx = lambda X: X - 243.1 / 2 + (213 - 103) * k; FY = 1051 - 325 * .988 + 333 * k
def view(x0, w): t17.CX0, t17.CW = x0, w
side = lambda L, X, dy=0: t17.canvas(L, k, X - 243.1 / 2 + (243.1 - 213 * k) / 2, 1051 - 325 * .988 + dy)
sq = lambda f, a, X: t17.squash(f, a, fx(X))
def run():
    """달리기 → 감속 → 멈춤. 돌려줌: 그림들, 멈춘 자리에서 본 x(px, 끝 = 0)"""
    seq, ph = [], .1
    for i in range(200):      # 뒤에서부터 정한 빠르기: 달리기 0.5초 한 바퀴 → 마지막 1초에 늦춘다
        seq.append(ph); ph += MS / 450
        if i > 70: break
    P = [(p, 1, 0) for p in seq]; n = 20
    for i in range(n): u = E((i + 1) / n); ph += MS / (450 + 520 * u); P.append((ph, 1 - u, 0))
    m = 9; end = math.ceil(ph * 2) / 2 + .02; ph0 = ph      # 발을 모으며 선다
    for i in range(m): u = E((i + 1) / m); P.append((ph0 + (end - ph0) * u, 0, u))
    a = r8_gait.build('re', 'firstin-s-re-d.png', False, None, P); F = np.array(r8_gait.FEET); w = 213; h = a.shape[0]; fr = []
    x = [0.0]
    for i in range(1, len(P)):      # 디딘(더 낮은) 발이 땅에 붙어 있게 나아간다
        j = 0 if F[i][1] + F[i - 1][1] > F[i][3] + F[i - 1][3] else 1; x.append(x[-1] + max(0, F[i][2 * j] - F[i - 1][2 * j]))
    x = np.array(x); v = np.diff(x, prepend=0); v[0] = v[1]; v = np.convolve(np.pad(v, 2, 'edge'), [.1, .2, .4, .2, .1], 'valid'); v[:66] = v[:66] * .45 + v[5:60].mean() * .55; x = np.cumsum(v)
    for i in range(len(P)):
        f = a[:, i * w:(i + 1) * w, [2, 1, 0, 3]].copy(); s = np.zeros((h + 12, w, 4), np.float32); sh = np.zeros((h + 12, w), np.float32); cv2.ellipse(sh, (112, h - 4), (78, 11), 0, 0, 360, .45, -1); sh = cv2.GaussianBlur(sh, (0, 0), 6); s[..., :3] = np.float32([26, 10, 8]) * sh[..., None]; s[..., 3] = sh * 255; t = np.zeros_like(s); t[:h] = pre(f); fr.append(over(s, t)[:, ::-1])
    return fr, (x - x[-1]) * k
if __name__ == '__main__':
    R = duskarm(Act(r16_cmdr.nomark(cv2.imread(RM + 'iso/s-rescue-back-cd.png', -1)), True)); back = lambda X, **q: t17.canvas(R.frame(**q), bk, fx(X) - (162 + PL) * bk, FY - (600 + PT) * bk + 2)
    rf, rx = run(); n = len(rf); tB, tA = 200, 1000; H0_ = tA + n * MS + 460; H1_ = H0_ + 1000; print('달리는 장', n, '거리', round(-rx[0]), '초', n * MS / 1000)
    ease = [.86, .70]; tb = ([(0, z) for z in (.86, .70)] + [(1, z) for z in (.72, .88, 1.03)])      # 옆 → 뒤로 돌기
    rest = t17.talkframes([(-33, 16, 0)], [0])[0]
    if 'loop' not in sys.argv:
        view(0, 1360); O, D = [], []; T_ = 0; none = np.zeros((int(t17.CH * S_), int(1360 * S_), 4), np.float32)
        def who(X, t, turn):
            i = int(t // MS)
            if i < 0: return none
            if i < n: return side(rf[i], X + rx[i]) if X + rx[i] > -130 else none
            j = i - n
            if turn and j >= 4: q = (j - 4) * MS // 45; return (sq(side(rest, X) if tb[q][0] == 0 else back(X), tb[q][1], X)) if q < 5 else back(X)
            return side(rest, X)
        while T_ < H0_: O.append(over(who(XA, T_ - tA, True), who(XB, T_ - tB, False))); D.append(MS); T_ += MS
        print('이음매 구간(초)', H0_ / 1000, H1_ / 1000); O.append(O[-1]); D.append(H0_ + 700 - T_); O.append(none); D.append(100); save(O, D, 'firstin-s-rescue-in2.webp', int(t17.CH * S_), loop=1)
    # 되풀이: 앞 H0_ 은 처음엔 가려져 있고(되풀이 때는 건물을 살피는 시간), H0_~H1_ 은 뛰어 들어온 마지막 모습과 같다
    view(890, 470); n_ = 26
    g = [(-33, 16, 0), (-20, 18, 2), (4, 22, -2), (22, 25, 3), (30, 24, 5), (22, 22, 1), (14, 21, -2), (27, 24, 4), (32, 25, 5), (20, 22, 0), (10, 20, -3), (25, 23, 2), (36, 25, 5), (30, 24, 2), (18, 21, -2), (30, 24, 3), (40, 24, 4), (52, 20, -4), (58, 19, -6), (54, 19, -5), (58, 19, -6), (30, 18, -1), (0, 17, 3), (-18, 16, 5), (-30, 16, 3), (-33, 16, 0)]
    M_ = [0, .5, 1, .3, .9, 0, .7, 1, .3, 0, .8, 1, .4, .8, 0, 1, .5, .9, .3, 1, 0, .5, .2, 0, 0, 0]; TF = [side(f, XB) for f in t17.talkframes(g, M_)]; TD = [130] * len(g); TD[18] = 260; TD[-1] = 220
    F, D = [], []
    def add(f, d): F.append(f); D.append(d)
    def turn(a, b): [add(f, d) for f, d in zip((sq(a, .86, XB), sq(a, .70, XB), sq(b, .72, XB), sq(b, .88, XB), sq(b, 1.03, XB)), (45, 45, 45, 45, 60))]
    L = H0_ - 240 - 200; [add(back(XB, head=hd, tip=tp, rad=1.2 * math.sin(i)), L // 8 if i else L - 7 * (L // 8)) for i, (hd, tp) in enumerate(((0, 4), (-2, 5), (-3, 6), (-3, 3), (0, 2), (2, 3), (2.5, 5), (1, 3)))]
    turn(back(XB), TF[0]); add(side(rest, XB), H1_ - H0_ + 200); i0 = len(F) - 1
    for f, d in zip(TF[1:], TD[1:]): add(f, d)
    turn(TF[-1], back(XB)); t_pt = 0
    for hd, tp, d in ((0, 2, 160), (-1.5, 5, 140), (-3, 8, 700), (-1, 6, 140), (1.5, 5, 140), (3, 6, 600), (1, 5, 130)): add(back(XB, head=hd, tip=tp), d)
    for i in range(1, 8): u = E(i / 7); add(back(XB, up=150 * u, tip=5 + 3 * u, head=1 + u), 50)
    for up, d in ((153, 60), (150, 650), (143, 70), (139, 70), (146, 60), (152, 60), (150, 900)): add(back(XB, up=up, tip=8, head=2), d)
    for i in range(1, 8): u = 1 - E(i / 7); add(back(XB, up=150 * u, tip=4 + 4 * u, head=2 * u), 55)
    TOT = sum(D); at = 0
    for i, d in enumerate(D):      # 둘째: 이음매 구간에는 가만히, 그 밖에는 무전하며 살핀다(뒤에 서므로 먼저 그린다)
        q = 0 if i <= i0 + 1 and at >= H0_ - 500 else math.sin(2 * math.pi * at / TOT * 4); q2 = 0 if q == 0 else math.sin(2 * math.pi * at / TOT * 9); F[i] = over(back(XA, head=2.4 * q, tip=3 * abs(q), rad=1.4 * q2) if q else back(XA), F[i]); at += d
    save(F, D, 'firstin-s-retalk3.webp', int(t17.CH * S_), loop=200); print('한 바퀴', TOT)
    # 지휘관: 듣는 동안 고개 · 무전기, 보고가 끝나면 함께 건물을 가리킨다
    c = spd(r16_cmdr.build(), 1.28, .5); Image.fromarray(cv2.cvtColor(cv2.copyMakeBorder(c, 0, 0, 5, 5, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)), cv2.COLOR_BGRA2RGBA)).save(RM + 'firstin-s-cmdr-hd2-d.webp', quality=93, method=5)
    f, d = point(duskarm(Act(c))); save(f, d, 'firstin-s-cmdr-act2-d.webp', 520); C = duskarm(Act(c)); tl = H1_ + sum(TD[1:]) + 900; D = []; seq = []
    N14 = [C.frame(head=2.2 * math.sin(2 * math.pi * i / 14), tip=2 * math.sin(4 * math.pi * i / 14), rad=1.4 * math.sin(4 * math.pi * i / 14)) for i in range(14)]
    while sum(D) < tl: seq.append(N14[len(D) % 14]); D.append(min(150, tl - sum(D)))
    for i in range(1, 9): u = E(i / 8); seq.append(C.frame(up=160 * u, head=2.2 * u, tip=4 * u)); D.append(50)
    for up, d in ((163, 60), (160, 700), (153, 70), (149, 70), (156, 60), (162, 60), (160, 900)): seq.append(C.frame(up=up, head=2.2, tip=4)); D.append(d)
    for i in range(1, 9): u = 1 - E(i / 8); seq.append(C.frame(up=160 * u, head=2.2 * u, tip=4 * u)); D.append(55)
    seq.append(C.frame(tip=2)); D.append(TOT - sum(D)); assert D[-1] > 0, D[-1]; save(seq, D, 'firstin-s-cmdr-listen3.webp', 520, loop=200)
