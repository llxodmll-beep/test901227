"""15쪽 「오늘의 현장」 영상 조립: v0(옅은 연기) → v1(창밖 불길) → v3(펌프차 · 물탱크차 · 선착대장) → v4(지휘차 · 구조공작차 · 구조버스 · 지휘대장)
  python op_scene.py v3            → command-v-now-v3-<판>.mp4 + 첫 화면 webp
  python op_scene.py v3 1.2 4.0    → 그때만 시험 그림(op/st/)"""
import os, sys, math, subprocess, numpy as np, cv2
from concurrent.futures import ProcessPoolExecutor
import op_fire as O
S, F, W, H = O.S, np.float32, 1664, 936; VER = os.environ.get('VER', 'a'); OUT = os.environ.get('TO', S + '../med/'); FPS = 25; cv2.setNumThreads(1)
E = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1, max(0, u))); ramp = lambda t, a, b: E((t - a) / (b - a)); lin = lambda t, a, b: min(1, max(0, (t - a) / (b - a)))
WORK = O.WORK; EMP = cv2.imread(S + 'e_empty/out.png').astype(F)
d = O.poly([(264, 352), (446, 352), (446, 494), (264, 505)], 1.2, H)[..., None]; BASE0 = WORK * (1 - d) + EMP * d
SP = {}
for n in ('pump', 'cmdcar', 'rescue', 'hose', 'oper', 'tank', 'offi', 'cmdr'):
    q = np.load(S + f'sp_{n}.npz'); r = q['rgba'].astype(F)
    if n == 'cmdcar':
        m = np.zeros(r.shape[:2], np.uint8); p = lambda x, y: tuple(int(round(v * 8)) for v in (x - q['at'][0], y - q['at'][1])); cv2.line(m, p(868.6, 475), p(869.8, 441), 255, 1, cv2.LINE_AA, 3); a = m.astype(F)[..., None] / 255; r = r * (1 - a) + np.dstack([np.full(m.shape, 34), np.full(m.shape, 32), np.full(m.shape, 34), np.full(m.shape, 255)]).astype(F) * a
    SP[n] = (r, q['sh'].astype(F) / 255, q['at'].astype(F))
VP = F([962, 322])
def put(f, n, s=1., about=VP, dx=0, dy=0, a=1., rot=0, wipe=None, sy=1.):
    """그림 n 을 about 을 중심으로 s 배, (dx, dy) 옮겨 얹는다"""
    r, sh, at = SP[n]; about = F(about); c, z = math.cos(math.radians(rot)), math.sin(math.radians(rot)); L = F([[c * s, -z * s], [z * s * sy, c * s * sy]]); T = about + F([dx, dy]) + L @ (at - about); h, w = sh.shape
    C = F([[0, 0], [w, 0], [0, h], [w, h]]) @ L.T + T; x0, y0 = np.maximum(np.floor(C.min(0)).astype(int), 0); x1, y1 = np.minimum(np.ceil(C.max(0)).astype(int) + 1, (W, H))
    if x1 <= x0 or y1 <= y0 or a <= 0: return
    M = np.hstack([L, (T - F([x0, y0]))[:, None]]); sz = (int(x1 - x0), int(y1 - y0)); R, Q = r, sh
    if s < .7: R, Q = cv2.GaussianBlur(r, (0, 0), .38 / s), cv2.GaussianBlur(sh, (0, 0), .38 / s)
    I = cv2.INTER_LINEAR if s < 1 else cv2.INTER_CUBIC; R = cv2.warpAffine(R, M, sz, flags=I).clip(0, 255) * a; Q = cv2.warpAffine(Q, M, sz) * a
    if wipe is not None: m = np.clip((wipe - np.arange(y0, y1)[:, None]) / 8, 0, 1).astype(F); R, Q = R * m[..., None], Q * m
    g = f[y0:y1, x0:x1]; g *= (1 - Q)[..., None]; g *= 1 - R[..., 3:] / 255; g += R[..., :3]
def lamp(f, pts, s, t, r=26, k=.8, ph=0):      # 경광등: 좌우 번갈아 번쩍, 주변에 붉은 빛
    for i, (x, y) in enumerate(pts):
        on = max(0, math.sin(2 * math.pi * (t * 2 + ph + i * .5))) ** 2; x, y = VP + (F([x, y]) - VP) * s; R = max(4, r * s) * 3; x0, y0, x1, y1 = max(0, int(x - R)), max(0, int(y - R)), min(W, int(x + R) + 1), min(H, int(y + R) + 1)
        if x1 <= x0 or y1 <= y0: continue
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(F); d = np.hypot(xx - x, yy - y) / R; g = (np.clip(1 - d, 0, 1) ** 2.4 * .42 + np.exp(-(d * 5) ** 2) * .5) * on * k; f[y0:y1, x0:x1] = 255 - (255 - f[y0:y1, x0:x1]) * (1 - g[..., None] * F([70, 60, 255]) / 255)
def drive(t, a, b, far):      # 멀리서 다가와 멈춤: 거리로 셈한 크기
    u = lin(t, a, b); u = 1 - (1 - u) ** 2.1; return 1 / (1 + (1 / far - 1) * (1 - u))
sway = lambda t, ph=0: math.sin(2 * math.pi * (t / 4 + ph))
def first(f, t, done=False):
    q = 99 if done else t; s = drive(q, 0, 2.9, .16); nod = 0 if done else 3 * math.exp(-max(0, q - 2.75) * 5) * math.sin(max(0, q - 2.75) * 14)
    k_ = lin(q, 3.1, 4.2); w = abs(math.sin(k_ * math.pi * 3)) * (1 - k_); offi = lambda: put(f, 'offi', .8, (532, 800), dx=-128 * (1 - E(k_)), dy=-5 * w - 10 * (1 - k_), rot=(.35 * sway(t, .2) if k_ >= 1 else 1.2 * w), sy=1 + (.003 * sway(t, .4) if k_ >= 1 else 0))
    if 0 < k_ < 1: offi()      # 펌프차 뒤에서 걸어 나온다
    put(f, 'pump', s, dy=nod * .5, a=lin(q, 0, .25)); lamp(f, [(108, 520), (213, 520)], s, t)
    if q > 3.: k = ramp(q, 3., 3.5); put(f, 'oper', 1, (425, 820), dx=26 * (1 - k), a=k, sy=1 + .003 * sway(t))
    if q > 3.6: put(f, 'hose', wipe=672 + 280 * ramp(q, 3.6, 4.5))
    k = ramp(q, 1.7, 3.3)
    if k > 0: put(f, 'tank', dx=-250 * (1 - k), dy=70 * (1 - k))
    if k_ >= 1: offi()
def second(f, t):
    s2 = drive(t, .35, 3.1, .34); put(f, 'rescue', s2, a=lin(t, .35, .7)); lamp(f, [(836, 358), (873, 358), (938, 320), (958, 320)], s2, t, 13, .75, .2)
    s1 = drive(t, 0, 2.7, .24); put(f, 'cmdcar', s1, a=lin(t, 0, .3)); lamp(f, [(784, 481), (824, 481)], s1, t, 15, .85, .35)
def boss(f, t):      # 지휘대장: 화면 앞에서 걸어 들어와 선다
    if t < 2.5: return
    u = lin(t, 2.5, 4.1); k = 1 - (1 - u) ** 1.7; w = math.sin(u * math.pi * 4) * (1 - u); put(f, 'cmdr', .88 * (1 + .42 * (1 - k)), (690, 850), dx=30 * (1 - k), dy=235 * (1 - k) - abs(w) * 9, rot=w * 1.1 + .3 * sway(t, .6) * u, sy=1 + .003 * sway(t) * u)
DUR = dict(v0=4, v1=8, v3=9, v4=9); LOOP = dict(v0=0, v1=4, v3=5, v4=5)
def frame(k, t):
    p = (t / 4) % 1
    if k == 'v0': f = O.fire(BASE0.copy(), p, .40, 0, 250)
    elif k == 'v1': f = O.fire(BASE0.copy(), p, .42 + .58 * ramp(t, 0, 1.4), ramp(t, .2, 2.6), 250 + 560 * lin(t, .1, 3.7) ** 1.25)
    else:
        f = O.fire(WORK.copy(), p)
        if k == 'v4': second(f, t)
        first(f, t, k == 'v4')
        if k == 'v4': boss(f, t)
    f = cv2.resize(f.clip(0, 255), (1920, 1080), interpolation=cv2.INTER_CUBIC); f = f + .35 * (f - cv2.GaussianBlur(f, (0, 0), 1.3)); return f.clip(0, 255).astype(np.uint8)
def job(a): return frame(*a).tobytes()
if __name__ == '__main__':
    k, ts = sys.argv[1], [float(v) for v in sys.argv[2:]]
    if ts:
        os.makedirs(S + 'st', exist_ok=True)
        for t in ts: cv2.imwrite(S + f'st/{k}-{t:05.2f}.jpg', frame(k, t), [1, 93])
        sys.exit()
    o = f'{OUT}command-v-now-{k}-{VER}'; cv2.imwrite(o + '.webp', frame(k, 0), [cv2.IMWRITE_WEBP_QUALITY, 86])
    p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r {FPS} -i - -c:v libx264 -preset slow -crf 24 -maxrate 2700k -bufsize 5400k -g 25 -pix_fmt yuv420p -movflags +faststart {o}.mp4'.split(), stdin=subprocess.PIPE)
    with ProcessPoolExecutor(int(os.environ.get('N', 4))) as e:
        for b in e.map(job, [(k, i / FPS) for i in range(DUR[k] * FPS)], chunksize=4): p.stdin.write(b)
    p.stdin.close(); p.wait(); print(o, os.path.getsize(o + '.mp4') // 1024, 'KB')
