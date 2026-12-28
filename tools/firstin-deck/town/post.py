"""입체 동네 영상 마무리: 뽑은 장(15 · 20장/초)을 30장/초로 부드럽게 잇고 이름표 · 나침반을 얹어 교안용 mp4 를 만든다.
쓰는 법: python3 post.py <loop|arr|orb|climb> <그림 폴더> [작업 폴더]   → taestep/media/firstin-v-<이름>.mp4 + .jpg"""
import sys, os, json, math, glob, subprocess, shutil
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '../../..')); M = os.path.join(ROOT, 'taestep/media/')
MODE, D = sys.argv[1], sys.argv[2]; T = sys.argv[3] if len(sys.argv) > 3 else '/tmp/town_' + MODE; RE = os.environ.get('REUSE') and os.path.exists(T + '/b00001.jpg')  # 글자만 고칠 때: 이미 이은 장면을 다시 쓴다
if not RE: shutil.rmtree(T, ignore_errors=True); os.makedirs(T)
FT = os.path.join(ROOT, '.claude/skills/bookforge/assets/fonts/Pretendard-%s.ttf')
F = lambda s, w='Black': ImageFont.truetype(FT % w, s)
J = json.load(open('%s/%s.json' % (D, MODE))); n, fps = J['n'], J['fps']; W, H = (1728, 450) if MODE == 'climb' else (1920, 1080)
OUTN = dict(loop='follow', arr='follow-arr', orb='orbit', climb='climb')[MODE] + (sys.argv[4] if len(sys.argv) > 4 else ''); R = 30
ease = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0, min(1, u)))
def ff(*a): r = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a]); assert r.returncode == 0
# 30장/초로 잇기(반복 영상은 앞뒤를 한 장씩 더 붙여 이음매까지 이어지게)
seq = list(range(n)); PAD = 3
if MODE in ('loop', 'orb'): seq = [(i % n) for i in range(-PAD, n + PAD)]
for k, i in enumerate(seq if not RE and MODE != 'orb' else []): os.symlink(os.path.abspath('%s/%s_%04d.jpg' % (D, MODE, i)), '%s/a%04d.jpg' % (T, k))
UP = 60 if MODE == 'orb' else R; RAW = MODE in ('loop', 'arr') and fps == R      # 초당 30장을 다 그린 고화질 판은 잇지 않고 그대로 쓴다
if not RE and MODE != 'orb' and not RAW: ff('-framerate', str(fps), '-i', T + '/a%04d.jpg', '-vf', 'minterpolate=fps=%d:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,scale=%d:%d:flags=lanczos,unsharp=5:5:.55' % (UP, W, H), '-q:v', '2', T + '/b%05d.jpg')
B = sorted(glob.glob(T + '/b*.jpg')); k = UP / fps; B = B[int(PAD * k):int((PAD + n) * k)] if MODE in ('loop', 'orb') and B else B
if RAW: B = ['%s/%s_%04d.jpg' % (D, MODE, i) for i in range(n)]
print('이은 장', len(B))
NAME = dict(pump='펌프차', tank='물탱크차', amb='구급차')
def pill(d, x, y, t, col=(255, 164, 92), fs=30, stem=34):
    f = F(fs, 'Bold'); w = d.textlength(t, font=f) + 40; h = fs + 24; x0 = max(12, min(W - w - 12, x - w / 2)); y0 = y - stem - h
    if y0 < 4: return
    d.line((x, y - stem, x, y - 6), fill=(255, 255, 255, 235), width=3); d.ellipse((x - 6, y - 8, x + 6, y + 4), fill=col + (255,), outline=(255, 255, 255, 255), width=2)
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 8, fill=(10, 17, 38, 225)); d.rectangle((x0, y0 + 6, x0 + 6, y0 + h - 6), fill=col + (255,)); d.text((x0 + 22, y0 + h / 2), t, font=f, fill=(255, 255, 255, 255), anchor='lm')
def pos(key, q):
    p = J['pos']; i = int(math.floor(q)); a, b = p[str(i % n)][key], p[str((i + 1) % n if MODE == 'loop' else min(n - 1, i + 1))][key]; u = q - i; return [a[j] + (b[j] - a[j]) * u for j in range(3)]
def bloom(b):
    """밝은 불빛이 은은하게 번지고 가장자리가 살짝 어두워진다(고화질 판)"""
    a = cv2.resize(cv2.imread(b), (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32); hi = np.clip(a - 175, 0, 80) * (a.max(2, keepdims=True) > 215); q = cv2.resize(hi, (W // 4, H // 4), interpolation=cv2.INTER_AREA); g = cv2.resize(cv2.GaussianBlur(q, (0, 0), 3) * .55 + cv2.GaussianBlur(q, (0, 0), 12) * .8, (W, H))
    a = cv2.addWeighted(a, 1.18, cv2.GaussianBlur(a, (0, 0), 1.1), -.18, 0); y, x = np.mgrid[-1:1:H * 1j, -1:1:W * 1j]; v = 1 - .16 * np.clip((x * x + y * y) - .7, 0, 1)[..., None]; return Image.fromarray(np.clip((a + g) * v, 0, 255).astype(np.uint8)[..., ::-1])
out = 0
def write(im): global out; im.convert('RGB').save(T + '/c%05d.jpg' % out, quality=95); out += 1
if MODE in ('loop', 'arr'):
    sys.path.insert(0, HERE); import puff
    def smoke(im, b):      # 연기 없이 그린 장(깊이 파일이 있는 장)에는 입체 연기를 얹는다
        c = b[:-4]
        if not os.path.exists(c + '.npz'): return im
        j = json.load(open(c + '.json')); z = cv2.resize(np.load(c + '.npz')['z'].astype(np.float32), im.size, interpolation=cv2.INTER_NEAREST); a = np.asarray(im.convert('RGB'))[..., ::-1]; q = int(c[-4:]) / fps + 9
        return Image.fromarray(puff.add(puff.soot(a, z, j['loc'], j['rot'], j['lens']), z, j['loc'], j['rot'], j['lens'], q)[..., ::-1])
    for i, b in enumerate(B):
        im = smoke(bloom(b) if RAW else Image.open(b), b).convert('RGBA'); L = Image.new('RGBA', im.size); d = ImageDraw.Draw(L)
        for c in ('pump', 'tank', 'amb'):
            x, y, z = pos(c, min(n - 1.001, i / k) if MODE == 'arr' else i / k)
            if z > 0 and .11 < x < .86 and .06 < y < 1.0: pill(d, x * W, y * H + 6 + (1.25 * 31 / 36 * W * .85 / z if c == 'amb' else 0), NAME[c], (255, 106, 26) if c != 'amb' else (198, 224, 17))
        im = Image.alpha_composite(im, L).convert('RGB')
        if MODE == 'arr':      # 멈출 때 화면이 120px 따라가 맨 뒤 구급차가 평가표 판에 가리지 않는다(오른쪽 빈 띠는 판 뒤)
            q = min(1, max(0, (i / R - 8.4) / 2.8)); im = Image.fromarray(cv2.warpAffine(np.asarray(im), np.float32([[1, 0, -120 * q * q * (3 - 2 * q)], [0, 1, 0]]), im.size, borderMode=cv2.BORDER_REFLECT))
        write(im)
elif MODE == 'climb':
    for b in B:      # 밝은 곳이 은은하게 번지게
        a = cv2.imread(b).astype(np.float32); hi = np.clip(a - 190, 0, 65) * (a.max(2, keepdims=True) > 225); g = cv2.GaussianBlur(hi, (0, 0), 9) * 1.5 + cv2.GaussianBlur(hi, (0, 0), 26) * 1.6; write(Image.fromarray(np.clip(a + g, 0, 255).astype(np.uint8)[..., ::-1]))
else:
    # 한 바퀴: A 앞에서 시작해 시계 방향으로 B → C → D → A. 비행 길은 orbpath.py(그림을 뽑을 때와 같은 것)
    sys.path.insert(0, HERE); import orbpath; DEG = [orbpath.deg(q / R) for q in range(n)]
    def cam(q): return np.array(orbpath.cam(q / R)[0])
    def proj(q, p):
        c = cam(q); t = np.array([0, -.4, 5.0]); z = (t - c) / np.linalg.norm(t - c); x = np.cross(z, [0, 0, 1]); x /= np.linalg.norm(x); y = np.cross(x, z); v = np.array(p) - c; dz = v @ z; s = 28 / 36 * W / dz; return W / 2 + (v @ x) * s, H / 2 - (v @ y) * s
    FACE = dict(A=(1.1, -4.9, 6.2), B=(-5.6, 0, 6.2), C=(0, 4.9, 6.2), D=(5.6, 0, 6.2)); SUB = dict(A='주출입구 · 도로 쪽', B='왼쪽 옆면 · 골목', C='뒷면', D='오른쪽 옆면'); COL = dict(A=(255, 106, 26), B=(63, 160, 224), C=(178, 132, 240), D=(38, 178, 160)); K = 'ABCD'
    when = lambda g: next((q / R for q in range(n) if DEG[q] >= g), n / R); CH = [0] + [when(90 * j - 42) for j in range(1, 5)]      # 다음 방면으로 이름이 바뀌는 때(모서리를 막 돈 순간)
    def bar(i, a, dy):      # 자막 한 줄(방면 이름 + 설명) — 제목 바로 아래. 화면 아래에 두면 소방차 앞머리를 가린다
        c = K[i % 4]; tx = SUB[c] if i < 4 else 'A에서 시계 방향으로 B · C · D'; q_ = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(q_); y = 150 + dy; d.rounded_rectangle((60, y, 268 + F(40, 'Bold').getlength(tx) + 36, y + 108), 12, fill=(10, 17, 38, 232)); d.rounded_rectangle((60, y, 236, y + 108), 12, fill=COL[c] + (255,)); d.text((148, y + 54), c + '방면', font=F(46), fill=(255, 255, 255, 255), anchor='mm'); d.text((268, y + 54), tx, font=F(40, 'Bold'), fill=(255, 255, 255, 255), anchor='lm')
        if a < 1: q_.putalpha(q_.getchannel('A').point(lambda v: int(v * a)))
        return q_
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); gx, gy = np.meshgrid(np.arange(1440, dtype=np.float32), np.arange(810, dtype=np.float32)); path = lambda q: '%s/orb_%04d.jpg' % (D, q)
    import puff; CB = os.environ.get('CLEANDIR')      # 연기 없이 다시 그린 네모 + 깊이(town.py CLEAN=1 CROP=1)
    def raw(q):
        q = int(q); a = cv2.imread(path(q))
        if not CB: return a, None, None
        c = '%s/orb_%04d' % (CB, q); j = json.load(open(c + '.json')); return puff.merge(a, cv2.imread(c + '.jpg'), j['border']), np.load(c + '.npz')['z'].astype(np.float32), j
    VIC = cv2.imread(M + 'iso/fig-victim.png', -1).astype(np.float32); VIC[..., :3] *= np.linspace(.80, .96, VIC.shape[0])[:, None, None] * np.float32([.86, .90, 1.0]); VIC[..., :3] *= VIC[..., 3:] / 255
    OLDA = np.asarray(Image.open(M + 'firstin-s-victim.png').convert('RGBA'))[..., 3]
    def victim(a, z, q):
        """4층 창의 구조대상자(2026-12-27 사용자 지적 「끊어져 보인다」): 예전 조각은 손과 머리 위가 잘린 작은 그림이었다 → 온전한 고화질 인물을 창틀 앞(팔이 창 밖으로 나온 자리)에 세운다. 비스듬할수록 좁아지고, 팔을 흔든다"""
        P0 = np.array([-2.66, -4.98, 9.98]); c = cam(q); v = c[:2] - P0[:2]; fc = -v[1] / np.linalg.norm(v); al = ease((fc - .10) / .12)
        if al <= 0: return a
        x, y = proj(q, P0); t_ = np.array([0, -.4, 5.0]); zd = (t_ - c) / np.linalg.norm(t_ - c); dz = (P0 - c) @ zd; s_ = 28 / 36 * W / dz * 1.34 / VIC.shape[0]      # 1.3m = 창턱에서 손끝까지
        X, Y = int(round(x)), int(round(y - 14 * s_ * 20 / 20))
        if not (30 < X < W - 30 and 30 < Y < H - 5): return a
        if np.median(z[Y - 26:Y - 8, X - 8:X + 8]) < dz - .8: return a
        # 바탕에 함께 그려진 옛 조각은 창 안쪽 어둠으로 지운다(창틀 · 벽은 건드리지 않는다)
        w0, h0 = 1.25 * OLDA.shape[1] / OLDA.shape[0], 1.25; Q4 = np.float32([proj(q, (-2.5 + sx * w0 / 2, -4.66, 10.02 + sz * h0)) for sx, sz in ((-1, 1), (1, 1), (1, 0), (-1, 0))]); ow_, oh_ = OLDA.shape[1], OLDA.shape[0]
        mk = cv2.warpPerspective(OLDA, cv2.getPerspectiveTransform(np.float32([(0, 0), (ow_, 0), (ow_, oh_), (0, oh_)]), Q4), (W, H)); mk = cv2.dilate((mk > 12).astype(np.uint8), np.ones((5, 5)))
        def zone(x0, x1, z0=10.115, z1=11.46): m_ = np.zeros((H, W), np.uint8); cv2.fillPoly(m_, [np.int32([[v * 16 for v in proj(q, (xx, -4.9, zz))] for xx, zz in ((x0, z1), (x1, z1), (x1, z0), (x0, z0))])], 255, cv2.LINE_AA, 4); return m_.astype(np.float32)[..., None] / 255
        fx_, fy_ = (int(v) for v in proj(q, (-1.86, -4.9, 11.42))); fr = np.median(a[fy_ - 2:fy_ + 3, fx_ - 1:fx_ + 2].reshape(-1, 3), 0).astype(np.float32); near = cv2.GaussianBlur(cv2.dilate(mk, np.ones((3, 3))).astype(np.float32), (0, 0), .8)[..., None]
        for z_, col_ in ((zone(-1.957, -1.76, 10.05, 11.40), fr), (zone(-3.4, -3.045), np.float32([44, 31, 34])), (zone(-3.0, -1.966), np.float32([27, 40, 60]))): w1 = z_ * near; a = a * (1 - w1) + col_ * w1
        kx = .50 + .50 * fc; th = 2.2 * math.sin(q / R * 2 * math.pi * 1.1); V2 = cv2.GaussianBlur(VIC, (0, 0), .40 / s_); A_ = cv2.getRotationMatrix2D((250., 660.), th, 1.); A_ = np.vstack([A_, [0, 0, 1]]); B_ = np.array([[s_ * kx, 0, x - 250 * s_ * kx], [0, s_, y - 672 * s_]]); w_ = cv2.warpAffine(V2, B_ @ A_, (W, H), flags=cv2.INTER_LINEAR) * al; return (a * (1 - w_[..., 3:] / 255) + w_[..., :3]).clip(0, 255).astype(np.uint8)
    def frame(q):      # 느린 구간에서 건너뛴 장은 앞뒤 장의 움직임을 재서 한가운데 장면을 만든다. 연기는 그 뒤에 입체로 얹는다
        o_ = .5 if q % 1 else 1; r_ = lambda v: raw(int(round(v)))      # 반 칸(q.5) = 모서리처럼 빨리 도는 곳을 더 촘촘히(끌어 돌리기 · FINE)
        if q % 1 == 0 and os.path.exists(path(int(q))): a, z, j = r_(q)
        else:
            (u, zu, ju), (v, zv, jv) = r_(q - o_), r_(q + o_); g = [cv2.cvtColor(z, cv2.COLOR_BGR2GRAY) for z in (u, v)]; f0, f1 = dis.calc(g[0], g[1], None), dis.calc(g[1], g[0], None)
            a = cv2.addWeighted(cv2.remap(u, gx - f0[..., 0] / 2, gy - f0[..., 1] / 2, 1, borderMode=cv2.BORDER_REPLICATE), .5, cv2.remap(v, gx - f1[..., 0] / 2, gy - f1[..., 1] / 2, 1, borderMode=cv2.BORDER_REPLICATE), .5, 0)
            if CB:
                z = np.minimum(cv2.remap(zu, gx - f0[..., 0] / 2, gy - f0[..., 1] / 2, 0, borderMode=cv2.BORDER_REPLICATE), cv2.remap(zv, gx - f1[..., 0] / 2, gy - f1[..., 1] / 2, 0, borderMode=cv2.BORDER_REPLICATE)); Q_ = (np.array(ju['rot']) + np.array(jv['rot'])) / 2; Q_, _r = np.linalg.qr(Q_); Q_ = Q_ * np.sign(np.diag(_r)); j = dict(loc=(np.array(ju['loc']) + np.array(jv['loc'])) / 2, rot=Q_, lens=ju['lens'])
        a = cv2.resize(a, (W, H), interpolation=cv2.INTER_LANCZOS4); a = cv2.addWeighted(a, 1.45, cv2.GaussianBlur(a, (0, 0), 1.3), -.45, 0)
        if CB: z = cv2.resize(z, (W, H), interpolation=cv2.INTER_NEAREST); a = victim(a, z, q); a = puff.soot(a, z, j['loc'], j['rot'], j['lens']); a = a if os.environ.get('NOPUFF') else puff.add(a, z, j['loc'], j['rot'], j['lens'], q / R + 9)      # NOPUFF = 연기 없는 판(발표 화면이 연기를 그때그때 그린다 · 2026-12-28)
        return Image.fromarray(a[..., ::-1]).convert('RGBA')
    BARS = {i: bar(i, 1, 0) for i in range(5)}
    # 드론이 당겨 찍은 작은 화면(2026-12-26 사용자 요청: 골목 전기차 · 뒤쪽 LPG 용기). ZB · ZC = town.py zoomb · zoomc 로 뽑은 폴더
    INS = [(os.environ.get('ZB'), 'zoomb', 70, 116, (-9.6, 1, 1.6), 'B방면 · 골목 전기차', (63, 160, 224)), (os.environ.get('ZC'), 'zoomc', 158, 206, (1.55, 5.2, 1.6), 'C방면 · LPG 용기 3개', (178, 132, 240))]
    # 확대 화면은 크게(1632×1044) 뽑은 한 장을 천천히 당긴다(2026-12-27) — 작은 그림 100장보다 또렷하다
    def inset(im, q, g):
        for dr, nm, g0, g1, pt, cap, col in INS:
            if not dr or not g0 < g < g1: continue
            t0, t1 = when(g0) + .0, when(g1); t = q / R; a = ease((t - t0) / .45) * ease((t1 - t) / .4); fs = sorted(glob.glob('%s/%s_*.jpg' % (dr, nm))); w, h = 720, 460; u_ = 1 + .10 * (t - t0) / max(.1, t1 - t0); f = Image.open(fs[-1]).convert('RGB'); fw, fh = f.width / u_, f.height / u_; f = f.crop((int((f.width - fw) / 2), int((f.height - fh) / 2), int((f.width + fw) / 2), int((f.height + fh) / 2))); X0, Y0 = 60, H - 56 - h - 64
            f = Image.fromarray(np.clip(cv2.addWeighted(np.asarray(f.resize((w, h), Image.LANCZOS)), 1.25, cv2.GaussianBlur(np.asarray(f.resize((w, h), Image.LANCZOS)), (0, 0), 1.2), -.25, 0), 0, 255).astype(np.uint8)); L_ = Image.new('RGBA', im.size); e = ImageDraw.Draw(L_); x, y = proj(q, pt); u = ease((t - t0) / .45)
            e.line((X0 + w, Y0 + 60, x, y), fill=col + (235,), width=4); e.ellipse((x - 13, y - 13, x + 13, y + 13), fill=(255, 255, 255, 255)); e.ellipse((x - 8, y - 8, x + 8, y + 8), fill=col + (255,))
            e.rectangle((X0 - 5, Y0 - 5, X0 + w + 5, Y0 + h + 69), fill=(10, 17, 38, 240)); L_.paste(f, (X0, Y0)); e.rectangle((X0 - 5, Y0 - 5, X0 + w + 4, Y0 + h + 68), outline=col + (255,), width=5); e.rectangle((X0, Y0 + h, X0 + 12, Y0 + h + 63), fill=col + (255,)); e.text((X0 + 32, Y0 + h + 32), cap, font=F(36, 'Bold'), fill=(255, 255, 255, 255), anchor='lm')
            if a < 1: L_.putalpha(L_.getchannel('A').point(lambda v: int(v * a)))
            im = Image.alpha_composite(im, L_)
        return im
    # 끌어 돌려 보기용 장면 묶음(DRAG=1, 2026-12-27 사용자 요청): 2.5도마다 한 장, 확대 창 없이 · 네 방면을 모두 켠 나침반 → orbit_pack.py 가 한 파일로 묶는다
    DRAG = os.environ.get('DRAG'); QS = list(range(int(os.environ.get('FROM', 0)), min(n, int(os.environ.get('UPTO', n)))))
    if DRAG: k_, m_ = map(int, DRAG.split('/')); QS = [min(range(n), key=lambda q: abs(DEG[q] - 2.5 * v)) for v in range(144)][k_::m_]
    if DRAG and os.environ.get('FINE'):      # 0.5도 간격(2026-12-27 사용자 요청 「손으로 돌릴 때 더 매끄럽게」) → orbit_video.py 가 짧은 영상 묶음으로
        ok = lambda q: os.path.exists(path(q)); cd = [float(q) for q in range(n)] + [q + .5 for q in range(n - 1) if ok(q) and ok(q + 1)]; dg = lambda q: orbpath.deg(q / R); cd.sort(); av = np.array([dg(q) for q in cd]); QS = sorted({cd[int(np.abs(av - v / 2).argmin())] for v in range(720)})[k_::m_]
    for q in QS:
        q = int(q) if q % 1 == 0 else q; t = q / R; g0 = DEG[q] if q % 1 == 0 else orbpath.deg(t); im = frame(q); L = Image.new('RGBA', im.size); i = sum(t >= c for c in CH) - 1; cur = K[i % 4]; seen = K if DRAG else K[:min(4, i + 1)]
        for j in range(5):      # 방면 글자: 그 면에 붙어 함께 돌고, 비스듬해지면 옅어진다
            if (j == 4 if DRAG else t < CH[j] or (j == 0 and i > 1)): continue
            c = K[j % 4]; nrm = dict(A=(0, -1), B=(-1, 0), C=(0, 1), D=(1, 0))[c]; p = FACE[c]; v = cam(q)[:2] - np.array(p[:2]); fc = (v @ np.array(nrm)) / np.linalg.norm(v); a = ease((fc - .30) / .35) * ease((t - CH[j]) / .4 if j and not DRAG else 1)
            if a <= .02: continue
            x, y = proj(q, p); rr = 88 * (1 + .22 * (1 - ease((t - CH[j]) / .5 if j and not DRAG else 1))); q_ = Image.new('RGBA', im.size); e = ImageDraw.Draw(q_); al = int(255 * a)
            e.ellipse((x - rr - 9, y - rr - 9, x + rr + 9, y + rr + 9), outline=(255, 255, 255, int(al * .55)), width=4); e.ellipse((x - rr, y - rr, x + rr, y + rr), fill=COL[c] + (int(al * .93),)); e.text((x, y - 2), c, font=F(int(rr * 1.39)), fill=(255, 255, 255, al), anchor='mm'); L = Image.alpha_composite(L, q_)
        if 74 < g0 < 112 and not INS[0][0]:
            a = ease((g0 - 74) / 6) * ease((112 - g0) / 6); q_ = Image.new('RGBA', im.size); x, y = proj(q, (-9.6, 1, 1.6)); pill(ImageDraw.Draw(q_), x, y, '골목 전기차', (92, 184, 238), 32, 60); q_.putalpha(q_.getchannel('A').point(lambda v: int(v * a))); L = Image.alpha_composite(L, q_)
        u = ease((t - CH[i]) / .35) if i and not DRAG else 1; L = Image.alpha_composite(L, BARS[i % 4 if DRAG else i] if u >= 1 else bar(i, u, 22 * (1 - u)))
        d = ImageDraw.Draw(L)
        # 나침반: 위에서 본 건물 네 면과 드론 자리
        X, Y, S_ = 1706, 268, 74; d.ellipse((X - 178, Y - 178, X + 178, Y + 178), fill=(10, 17, 38, 226), outline=(255, 255, 255, 70), width=2); d.rectangle((X - S_, Y - S_ * .86, X + S_, Y + S_ * .86), fill=(58, 66, 90, 255), outline=(200, 206, 220, 255), width=2)
        for c, (ux, uy) in dict(A=(0, 1), B=(-1, 0), C=(0, -1), D=(1, 0)).items():
            on = c in seen; g = COL[c] if on else (96, 104, 126); hx, hy = X + ux * S_, Y + uy * S_ * .86
            d.line((hx - abs(uy) * S_, hy - abs(ux) * S_ * .86, hx + abs(uy) * S_, hy + abs(ux) * S_ * .86), fill=g + (255,), width=12 if c == cur else 8); d.text((X + ux * S_ * .55, Y + uy * S_ * .5), c, font=F(38 if c == cur else 32), fill=(255, 255, 255, 255) if on else (150, 158, 178, 255), anchor='mm')
        ph = math.radians(-90 - g0); dx, dy = X + 142 * math.cos(ph), Y - 142 * math.sin(ph); a0 = math.degrees(math.atan2(Y - dy, X - dx)); fan = Image.new('RGBA', im.size); ImageDraw.Draw(fan).pieslice((dx - 120, dy - 120, dx + 120, dy + 120), a0 - 27, a0 + 27, fill=(255, 196, 120, 90)); L = Image.alpha_composite(L, fan); d = ImageDraw.Draw(L)
        d.arc((X - 164, Y - 164, X + 164, Y + 164), 90, 90 + (359.9 if DRAG else max(.1, g0)), fill=(255, 164, 92, 255), width=6)
        d.ellipse((dx - 15, dy - 15, dx + 15, dy + 15), fill=(255, 255, 255, 255)); d.ellipse((dx - 9, dy - 9, dx + 9, dy + 9), fill=(255, 106, 26, 255)); d.text((X, Y - 206), '드론 위치', font=F(28, 'Bold'), fill=(255, 255, 255, 255), anchor='mm', stroke_width=3, stroke_fill=(10, 17, 38, 220))
        if DRAG and os.environ.get('FINE'): Image.alpha_composite(im, L).convert('RGB').resize((1600, 900), Image.LANCZOS).save('%s/d%07.2f.jpg' % (T, g0), quality=96, subsampling=0); continue
        if DRAG: Image.alpha_composite(im, L).convert('RGB').resize((1600, 900), Image.LANCZOS).save('%s/d%07.2f.webp' % (T, g0), quality=66, method=6); continue
        write(inset(Image.alpha_composite(im, L), q, g0))
    if 'UPTO' in os.environ or DRAG: sys.exit()
if os.environ.get("NOSAVE"): sys.exit()
o = M + 'firstin-v-%s' % OUTN; ff('-framerate', str(R), '-i', T + '/c%05d.jpg', '-c:v', 'libx264', '-preset', 'slow', *(('-crf', '13') if MODE == 'orb' else ('-crf', '24', '-maxrate', '2600k', '-bufsize', '5200k')), '-pix_fmt', 'yuv420p', '-movflags', '+faststart', o + '.mp4')
shutil.copy(T + '/c00000.jpg', o + '.jpg'); print(OUTN, out, os.path.getsize(o + '.mp4') // 1024, 'KB')
