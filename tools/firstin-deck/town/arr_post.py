"""21쪽 도착 영상 마무리(2026-12-28 사용자 지적 「4층 구조대상자 가리키는 위치가 바뀌지 않게 · 구조대상자와 화재 디테일」).
예전: 표시가 화면 위에 따로 얹혀 영상과 어긋날 수 있었고, 구조대상자는 작은 흐린 조각이 연기에 반쯤 가렸으며, 다 도착하면 불이 멈췄다.
→ 표시를 창의 실제 자리에 붙여 영상 안에 함께 그리고, 고화질 인물 · 살아 있는 불길을 창에 넣고, 연기는 창 오른쪽으로 빼고, 도착 뒤에도 불 · 연기가 이어지게 한다(뒤 6초 반복 = 교안의 loopAt).
쓰는 법: python3 arr_post.py <그림 폴더> <나올 폴더> <시작> <끝> [건너뛰기]   그다음 ffmpeg 로 묶는다(끝에 적음)"""
import sys, os, json, math
import numpy as np, cv2
from PIL import Image, ImageDraw
D, O, A0, A1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); ST = int(sys.argv[5]) if len(sys.argv) > 5 else 1; os.makedirs(O, exist_ok=True); NOTAG = os.environ.get('NOTAG')
cv2.setNumThreads(1); sys.argv = ['post.py', 'arr', D, O + '/_t%d' % A0]; src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'post.py'), encoding='utf8').read().split("out = 0\ndef write")[0]; exec(src)
sys.path.insert(0, HERE); import types; puff = types.ModuleType('puff'); exec(open(HERE + '/puff.py', encoding='utf8').read().replace('h = 8.15 +', 'h = 8.50 +').replace('* .72 * dens', '* .58 * dens').replace('x = -2.95 + 1.15', 'x = -2.55 + .95'), puff.__dict__)      # 창 앞을 덮던 얇은 연기는 창 윗변 위로 올린다
puff.path = lambda a: ((-2.1 + 2.7 * (1 - math.exp(-a / .34)) + .60 * a, -4.85 - .30 * (1 - math.exp(-a / .45)) - .10 * a, 8.45 + 2.45 * (a - .26 * (1 - math.exp(-a / .26))) - .07 * a * a), .40 + .50 * a ** .86)
N = 375; HOLD, XF = 180, 24      # 도착 뒤 6초 + 이음매
VIC = cv2.imread(M + 'iso/fig-victim.png', -1).astype(np.float32); VIC[..., :3] *= np.linspace(.86, 1.0, VIC.shape[0])[:, None, None] * np.float32([.84, .92, 1.06]); VIC[..., :3] *= VIC[..., 3:] / 255
_f = Image.open(M + 'firstin-s-winfire2-l-k.webp'); FIRE = []
for i in range(_f.n_frames): _f.seek(i); FIRE.append(np.asarray(_f.convert('RGBA')).astype(np.float32))
_ys, _xs = np.where(np.max([f[..., 3] for f in FIRE[::6]], 0) > 60); FB = (_xs.min(), _ys.min(), _xs.max() + 1, _ys.max() + 1)
W4, W3 = (-3.37, -1.80, 10.07, 11.35), (-3.40, -1.78, 7.04, 8.40); MF = lambda j: np.clip(area(quad(j, W3)) + area(quad(j, (-3.36, -1.82, 8.36, 9.0), -4.9), 2.2), 0, 1)      # 불길은 창 윗변 밖으로도 넘실거린다
def proj(j, p): v = (np.array(p) - np.array(j['loc'])) @ np.array(j['rot']); f = j['lens'] / 36 * W; return W / 2 - v[0] / v[2] * f, H / 2 + v[1] / v[2] * f, -v[2]
def quad(j, w, y=-4.62): return np.float32([proj(j, (x, y, z))[:2] for x, z in ((w[0], w[3]), (w[1], w[3]), (w[1], w[2]), (w[0], w[2]))])
def area(q, s=.7): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(q * 16)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(m, (0, 0), s).astype(np.float32)[..., None] / 255
def room(a, j, q):
    """3층 창 = 방 가득 도는 불, 4층 창 = 어둑한 방 안의 구조대상자"""
    t = q / R; h = math.sin
    q3 = quad(j, W3); m3 = area(q3); mf = MF(j); f = FIRE[(q * 2 // 3) % len(FIRE)]; w0, h0 = FB[2] - FB[0], FB[3] - FB[1]
    P = cv2.getPerspectiveTransform(np.float32([(0, 0), (1, 0), (1, 1), (0, 1)]), q3); y, x = np.mgrid[0:200, 0:240].astype(np.float32); x /= 240; y /= 200
    back = np.dstack([18 + 30 * y, 40 + 120 * y ** 1.3, 96 + 158 * y]) * (.86 + .10 * h(7 * t) + .05 * h(17 * t))      # 방 안쪽 붉은 빛
    back = cv2.warpPerspective(back.astype(np.float32), P @ np.diag([1 / 240, 1 / 200, 1]), (W, H), borderMode=cv2.BORDER_REPLICATE); a = a * (1 - m3) + back * m3
    for k, (sx, ox, hh, dt) in enumerate(((1.1, -.06, 1.30, 0), (.74, .42, 1.12, 23), (.70, -.12, .95, 41))):
        f = FIRE[(q * 2 // 3 + dt) % len(FIRE)][FB[1]:FB[3], FB[0]:FB[2]]; f = np.dstack([f[..., :3] * f[..., 3:] / 255, f[..., 3]]); f = cv2.GaussianBlur(f, (0, 0), max(.3, .42 * w0 * sx / max(8, abs(q3[1][0] - q3[0][0])))); f = np.dstack([f[..., :3] * 255 / np.maximum(f[..., 3:], 1), f[..., 3]]); S_ = np.float32([[sx / w0, 0, ox], [0, hh / h0, 1.02 - hh], [0, 0, 1]]); w_ = cv2.warpPerspective(np.dstack([f[..., 2::-1] * f[..., 3:] / 255, f[..., 3]]), P @ S_, (W, H)); al = w_[..., 3:] / 255 * mf * (.95 if k == 0 else .85); a = a * (1 - al) + np.clip(w_[..., :3] * 1.12 + 8, 0, 255) * mf * (.95 if k == 0 else .85)
    q4 = quad(j, W4); m4 = area(q4); P4 = cv2.getPerspectiveTransform(np.float32([(0, 0), (1, 0), (1, 1), (0, 1)]), q4); bk = np.dstack([44 + 18 * y, 36 + 26 * y, 40 + 58 * y]) * (.95 + .08 * h(6 * t)); bk = cv2.warpPerspective(bk.astype(np.float32), P4 @ np.diag([1 / 240, 1 / 200, 1]), (W, H), borderMode=cv2.BORDER_REPLICATE); a = a * (1 - m4) + bk * m4
    # 사람: 창턱에 한 손을 짚고 다른 팔을 흔든다. 창틀 앞에 선다
    X, Y, dz = proj(j, (-2.62, -4.86, 10.10)); s_ = j['lens'] / 36 * W / dz * 1.52 / VIC.shape[0]; th = 2.6 * h(t * 2 * math.pi * .9); ax = cv2.getRotationMatrix2D((250., 660.), th, 1.); ax = np.vstack([ax, [0, 0, 1]]); B_ = np.array([[s_ * .9, 0, X - 300 * s_ * .9], [0, s_, Y - 676 * s_]])
    w_ = cv2.warpAffine(cv2.GaussianBlur(VIC, (0, 0), max(.1, .42 / s_)), B_ @ ax, (W, H), flags=cv2.INTER_LINEAR); a = a * (1 - w_[..., 3:] / 255) + w_[..., :3]
    return a, (proj(j, (-2.42, -4.86, 10.42)), proj(j, (-2.45, -4.7, 7.62)))
def side(d, x, y, t, col, u, x1, fs=30):
    """대상 위 고리 점 → 오른쪽으로 가는 선 → 글 판. u = 나타나는 정도"""
    if u <= 0: return
    f = F(fs, 'Bold'); w = d.textlength(t, font=f) + 44; h = 58; al = int(255 * min(1, u * 2)); d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(255, 255, 255, al)); d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=col + (al,)); xe = x + 9 + (x1 - x - 9) * ease(u * 1.6); d.line((x + 9, y, xe, y), fill=(255, 255, 255, al), width=3); v = ease((u - .45) / .55)
    if v > 0: d.rounded_rectangle((x1, y - h / 2, x1 + max(16, w * v), y + h / 2), 8, fill=(10, 17, 38, 236)); d.rectangle((x1, y - h / 2, x1 + 8, y + h / 2), fill=col + (255,))
    if v > .7: d.text((x1 + 26, y), t, font=f, fill=(255, 255, 255, int(255 * (v - .7) / .3)), anchor='lm')
def frame(q, tags=True):
    i = min(q, N - 1); b = '%s/arr_%04d.jpg' % (D, i); j = json.load(open(b[:-4] + '.json')); a = np.asarray(bloom(b))[..., ::-1].astype(np.float32); z = cv2.resize(np.load(b[:-4] + '.npz')['z'].astype(np.float32), (W, H), interpolation=cv2.INTER_NEAREST); pt = None
    X, Y, dz = proj(j, (-2.6, -4.6, 9.2))
    if dz > 2 and -300 < X < W + 300 and -200 < Y < H + 300:
        see = np.median(z[max(0, min(H - 9, int(Y) - 4)):max(9, min(H, int(Y) + 5)), max(0, min(W - 9, int(X) - 4)):max(9, min(W, int(X) + 5))]) > dz - 1.2
        if see: a, pt = room(a, j, q)
        # 옥상 구조대상자는 도착 때 보이지 않는다(위험성 평가 장면에서 드론으로 찾는다) — 연기가 가리던 자리라 지운다
        x_, y_, dr = proj(j, (-2.8, -2.0, 12.06)); k_ = j['lens'] / 36 * W / dr; x0, x1, y0, y1 = int(x_ - 1.25 * k_), int(x_ + 1.25 * k_), int(y_ - 2.6 * k_), int(y_ + 1.6 * k_)
        if x0 > 4 and y0 > 4 and x1 < W - 4 and y1 < H - 4:
            c = a[y0:y1, x0:x1].clip(0, 255).astype(np.uint8); hv = cv2.cvtColor(c, cv2.COLOR_BGR2HSV); ref = z[y0:y1, x0:x1]; mk = (ref > dr - 1.15) & (ref < dr + .55) & (np.abs(np.arange(x0, x1)[None] - x_) < 1.2 * k_); hh = mk & ((np.arange(y0, y1)[:, None] < y_ + .62 * k_) | ((hv[..., 0] > 60) & (hv[..., 0] < 100) & (hv[..., 1] > 90)) | (hv[..., 2] < 75) | ((hv[..., 0] < 22) & (hv[..., 1] > 60))); hh = cv2.dilate(hh.astype(np.uint8), np.ones((max(3, int(.13 * k_) | 1),) * 2)); a[y0:y1, x0:x1] = cv2.inpaint(c, hh, 3, cv2.INPAINT_TELEA)
        gl = proj(j, (-2.4, -4.7, 7.9)); g = np.zeros((H // 4, W // 4), np.float32); cv2.circle(g, (int(gl[0] / 4), int(gl[1] / 4)), max(2, int(j['lens'] / 36 * W / dz * 1.5 / 4)), 1, -1); g = cv2.resize(cv2.GaussianBlur(g, (0, 0), max(1, j['lens'] / 36 * W / dz * 1.5 / 4)), (W, H)) * np.clip(1 - np.abs(z - dz) / 9, 0, 1)
        a = a * (1 + g[..., None] * np.float32([.02, .16, .34]) * (1 + .25 * math.sin(q * .43) + .15 * math.sin(q * 1.07)))
    a = np.clip(a, 0, 255).astype(np.uint8); t = q / fps + 9; im = Image.fromarray(puff.add(puff.soot(a, z, j['loc'], j['rot'], j['lens']), z, j['loc'], j['rot'], j['lens'], t)[..., ::-1]).convert('RGBA'); L = Image.new('RGBA', im.size); d = ImageDraw.Draw(L)
    if tags:
        for c in ('pump', 'tank', 'amb'):
            x, y, zz = pos(c, min(n - 1.001, i))
            if zz > 0 and .11 < x < .86 and .06 < y < 1.0: pill(d, x * W, y * H + 6 + (1.25 * 31 / 36 * W * .85 / zz if c == 'amb' else 0), NAME[c], (255, 106, 26) if c != 'amb' else (198, 224, 17))
        if pt: side(d, *pt[1][:2], '3층 화재', (226, 74, 58), (q - 336) / 20, pt[1][0] + 92); side(d, *pt[0][:2], '4층 구조대상자', (255, 106, 26), (q - 348) / 20, pt[0][0] + 178)
    im = Image.alpha_composite(im, L).convert('RGB'); u = min(1, max(0, (i / R - 8.4) / 2.8)); sh = -120 * u * u * (3 - 2 * u); return cv2.warpAffine(np.asarray(im), np.float32([[1, 0, sh], [0, 1, 0]]), im.size, borderMode=cv2.BORDER_REFLECT), pt and [(p[0] + sh, p[1]) for p in pt]
if __name__ == '__main__':
    for q in range(A0, A1, ST):
        a, pt = frame(q, not NOTAG)
        if q >= N + HOLD: u = ease((q - N - HOLD + 1) / XF); b, _ = frame(q - HOLD, not NOTAG); a = (a * (1 - u) + b * u).astype(np.uint8)      # 끝을 앞과 겹쳐 이음매 없이
        Image.fromarray(a).save('%s/e%04d.jpg' % (O, q), quality=95)
        if q % 50 == 0 or NOTAG: print(q, pt, flush=True)
# 묶기: ffmpeg -framerate 30 -i 나올폴더/e%04d.jpg -c:v libx264 -preset slow -crf 23 -maxrate 3000k -bufsize 6000k -pix_fmt yuv420p -movflags +faststart taestep/media/firstin-v-follow-arr-d.mp4
