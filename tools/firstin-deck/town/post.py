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
for k, i in enumerate(seq if not RE else []): os.symlink(os.path.abspath('%s/%s_%04d.jpg' % (D, MODE, i)), '%s/a%04d.jpg' % (T, k))
UP = 60 if MODE == 'orb' else R
if not RE: ff('-framerate', str(fps), '-i', T + '/a%04d.jpg', '-vf', 'minterpolate=fps=%d:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,scale=%d:%d:flags=lanczos,unsharp=5:5:.55' % (UP, W, H), '-q:v', '2', T + '/b%05d.jpg')
B = sorted(glob.glob(T + '/b*.jpg')); k = UP / fps; B = B[int(PAD * k):int((PAD + n) * k)] if MODE in ('loop', 'orb') else B; print('이은 장', len(B))
NAME = dict(pump='펌프차', tank='물탱크차', amb='구급차')
def pill(d, x, y, t, col=(255, 164, 92), fs=30, stem=34):
    f = F(fs, 'Bold'); w = d.textlength(t, font=f) + 40; h = fs + 24; x0 = max(12, min(W - w - 12, x - w / 2)); y0 = y - stem - h
    if y0 < 4: return
    d.line((x, y - stem, x, y - 6), fill=(255, 255, 255, 235), width=3); d.ellipse((x - 6, y - 8, x + 6, y + 4), fill=col + (255,), outline=(255, 255, 255, 255), width=2)
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 8, fill=(10, 17, 38, 225)); d.rectangle((x0, y0 + 6, x0 + 6, y0 + h - 6), fill=col + (255,)); d.text((x0 + 22, y0 + h / 2), t, font=f, fill=(255, 255, 255, 255), anchor='lm')
def pos(key, q):
    p = J['pos']; i = int(math.floor(q)); a, b = p[str(i % n)][key], p[str((i + 1) % n if MODE == 'loop' else min(n - 1, i + 1))][key]; u = q - i; return [a[j] + (b[j] - a[j]) * u for j in range(3)]
out = 0
def write(im): global out; im.convert('RGB').save(T + '/c%05d.jpg' % out, quality=95); out += 1
if MODE in ('loop', 'arr'):
    for i, b in enumerate(B):
        im = Image.open(b).convert('RGBA'); L = Image.new('RGBA', im.size); d = ImageDraw.Draw(L)
        for c in ('pump', 'tank', 'amb'):
            x, y, z = pos(c, min(n - 1.001, i / k) if MODE == 'arr' else i / k)
            if z > 0 and .11 < x < .86 and .06 < y < 1.0: pill(d, x * W, y * H + 6 + (1.25 * 31 / 36 * W * .85 / z if c == 'amb' else 0), NAME[c], (255, 106, 26) if c != 'amb' else (198, 224, 17))
        im = Image.alpha_composite(im, L).convert('RGB')
        if MODE == 'arr':      # 멈출 때 화면이 120px 따라가 맨 뒤 구급차가 평가표 판에 가리지 않는다(오른쪽 빈 띠는 판 뒤)
            q = min(1, max(0, (i / R - 8.4) / 2.8)); im = Image.fromarray(cv2.warpAffine(np.asarray(im), np.float32([[1, 0, -120 * q * q * (3 - 2 * q)], [0, 1, 0]]), im.size, borderMode=cv2.BORDER_REPLICATE))
        write(im)
elif MODE == 'climb':
    for b in B:      # 밝은 곳이 은은하게 번지게
        a = cv2.imread(b).astype(np.float32); hi = np.clip(a - 190, 0, 65) * (a.max(2, keepdims=True) > 225); g = cv2.GaussianBlur(hi, (0, 0), 9) * 1.5 + cv2.GaussianBlur(hi, (0, 0), 26) * 1.6; write(Image.fromarray(np.clip(a + g, 0, 255).astype(np.uint8)[..., ::-1]))
else:
    # 한 바퀴: A 앞에서 시작해 시계 방향으로 B → C → D → A. 방면마다 느려졌다가(멈추지 않음) 다음으로 넘어간다
    P0 = dict(A=n * 162 / 360, B=n * 252 / 360, C=n * 342 / 360, D=n * 432 / 360, E=n * 522 / 360); K = 'ABCDE'; DW, MV, DR = 1.7, 1.75, 3.2 * n / 360      # 머무는 초 · 넘어가는 초 · 머무는 동안 흐르는 폭(장)
    def cam(f):
        ph = math.radians(90 - 18) - 2 * math.pi * f / n; return np.array([29 * math.cos(ph) + .5, 29 * math.sin(ph), 22.5])
    def proj(f, p):
        c = cam(f); t = np.array([0, -.4, 5.6]); z = (t - c) / np.linalg.norm(t - c); x = np.cross(z, [0, 0, 1]); x /= np.linalg.norm(x); y = np.cross(x, z); v = np.array(p) - c; dz = v @ z; s = 28 / 36 * W / dz; return W / 2 + (v @ x) * s, H / 2 - (v @ y) * s
    FACE = dict(A=(1.1, -4.9, 6.2), B=(-5.6, 0, 6.2), C=(0, 4.9, 6.2), D=(5.6, 0, 6.2)); SUB = dict(A='주출입구 · 도로 쪽', B='왼쪽 옆면 · 골목', C='뒷면', D='오른쪽 옆면'); COL = dict(A=(255, 106, 26), B=(63, 160, 224), C=(178, 132, 240), D=(38, 178, 160))
    TT = 4 * (DW + MV) + 2.4; N = int(TT * R)
    def at(t):
        i = int(t // (DW + MV)); r = t - i * (DW + MV)
        if i >= 4: i, r = 4, t - 4 * (DW + MV); return P0['E'] - DR + 2 * DR * min(1, r / 2.4) * .5, 4, 1
        c = P0[K[i]]
        if r < DW: return c - (DR if i else 0) + (2 * DR if i else DR) * r / DW, i, 1
        u = (r - DW) / MV; nx = P0[K[i + 1]] - DR; a = c + DR; sl = 2 * DR / DW * MV; h = u * u * (3 - 2 * u); lin = a + (nx - a) * h + sl * (u * (1 - u) * (1 - 2 * u)); return lin, i, 0
    lab = [-9.] * 4
    for q in range(N):
        t = q / R; f, i, st = at(t); im = Image.open(B[int(round(f * k)) % len(B)]).convert('RGBA'); L = Image.new('RGBA', im.size); d = ImageDraw.Draw(L); cur = K[i] if i < 4 else 'A'; seen = K[:min(4, i + 1)]
        # 방면 글자: 그 면에 붙어 함께 돈다
        for c in seen if i < 4 else 'A':
            nrm = dict(A=(0, -1), B=(-1, 0), C=(0, 1), D=(1, 0))[c]; p = FACE[c]; cc = cam(f); v = cc[:2] - np.array(p[:2]); fc = (v @ np.array(nrm)) / np.linalg.norm(v); a = ease((fc - .30) / .35); t0 = K.index(c) * (DW + MV) - .35 if i < 4 else -9; a *= ease((t - t0) / .35)
            if a <= .02: continue
            x, y = proj(f, p); g = 1 + .25 * (1 - ease((t - t0) / .45)); rr = 92 * g; q_ = Image.new('RGBA', im.size); e = ImageDraw.Draw(q_); al = int(255 * a)
            e.ellipse((x - rr - 9, y - rr - 9, x + rr + 9, y + rr + 9), outline=(255, 255, 255, int(al * .55)), width=4); e.ellipse((x - rr, y - rr, x + rr, y + rr), fill=COL[c] + (int(al * .93),)); e.text((x, y - 2), c, font=F(int(128 * g)), fill=(255, 255, 255, al), anchor='mm')
            L = Image.alpha_composite(L, q_)
        d = ImageDraw.Draw(L)
        if i == 1 and st: x, y = proj(f, (-9.6, 1, 1.6)); pill(d, x, y, '골목 전기차', (92, 184, 238), 32, 60)
        # 아래 자막: 지금 방면
        c = cur; st_ = SUB[c] if i < 4 else 'A에서 시계 방향으로 B · C · D'; d.rounded_rectangle((60, 912, 268 + F(40, 'Bold').getlength(st_) + 36, 1020), 12, fill=(10, 17, 38, 232)); d.rounded_rectangle((60, 912, 236, 1020), 12, fill=COL[c] + (255,)); d.text((148, 966), c + '방면', font=F(46), fill=(255, 255, 255, 255), anchor='mm'); d.text((268, 966), st_, font=F(40, 'Bold'), fill=(255, 255, 255, 255), anchor='lm')
        # 나침반: 위에서 본 건물 네 면과 드론 자리
        X, Y, S_ = 1706, 858, 74; d.ellipse((X - 178, Y - 178, X + 178, Y + 178), fill=(10, 17, 38, 226), outline=(255, 255, 255, 70), width=2); d.rectangle((X - S_, Y - S_ * .86, X + S_, Y + S_ * .86), fill=(58, 66, 90, 255), outline=(200, 206, 220, 255), width=2)
        for c, (ux, uy) in dict(A=(0, 1), B=(-1, 0), C=(0, -1), D=(1, 0)).items():
            on = c in seen; g = COL[c] if on else (96, 104, 126); hx, hy = X + ux * S_, Y + uy * S_ * .86
            d.line((hx - abs(uy) * S_, hy - abs(ux) * S_ * .86, hx + abs(uy) * S_, hy + abs(ux) * S_ * .86), fill=g + (255,), width=12 if c == cur and st else 8); d.text((X + ux * S_ * .55, Y + uy * S_ * .5), c, font=F(38 if c == cur else 32), fill=(255, 255, 255, 255) if on else (150, 158, 178, 255), anchor='mm')
        ph = math.radians(72) - 2 * math.pi * f / n; dx, dy = X + 142 * math.cos(ph), Y - 142 * math.sin(ph); a0 = math.degrees(math.atan2(Y - dy, X - dx)); fan = Image.new('RGBA', im.size); ImageDraw.Draw(fan).pieslice((dx - 120, dy - 120, dx + 120, dy + 120), a0 - 27, a0 + 27, fill=(255, 196, 120, 90)); L = Image.alpha_composite(L, fan); d = ImageDraw.Draw(L)
        pr = math.degrees(-math.radians(72) + 2 * math.pi * f / n); st0 = 90; d.arc((X - 164, Y - 164, X + 164, Y + 164), st0, st0 + max(.1, (f - P0['A']) / n * 360), fill=(255, 164, 92, 255), width=6)
        d.ellipse((dx - 15, dy - 15, dx + 15, dy + 15), fill=(255, 255, 255, 255)); d.ellipse((dx - 9, dy - 9, dx + 9, dy + 9), fill=(255, 106, 26, 255)); d.text((X, Y - 206), '드론 위치', font=F(28, 'Bold'), fill=(255, 255, 255, 255), anchor='mm', stroke_width=3, stroke_fill=(10, 17, 38, 220))
        write(Image.alpha_composite(im, L))
o = M + 'firstin-v-%s' % OUTN; ff('-framerate', str(R), '-i', T + '/c%05d.jpg', '-c:v', 'libx264', '-preset', 'slow', '-crf', '24', '-maxrate', '2600k', '-bufsize', '5200k', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', o + '.mp4')
shutil.copy(T + '/c00000.jpg', o + '.jpg'); print(OUTN, out, os.path.getsize(o + '.mp4') // 1024, 'KB')
