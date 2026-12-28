"""교안 전체에서 큰 파일 줄이기(2026-12-28 사용자 요청 「다른 쪽도 용량 큰 것 줄여줘」). r56_lite.py 의 뒤를 잇는다: 새 이름 …-k, 옛 파일은 그대로, 바꿔 끼우는 표 = lite.json.
  python3 tools/firstin-deck/cut/r57_lite2.py <나올 폴더> anim|still|video|orbit
움직이는 그림은 장수 · 속도 그대로. 정지 그림은 화면에 나오는 크기의 두 배보다 클 때만 줄인다. 영상은 길이 · 크기 · 소리 그대로 초당 2.6Mbps 까지. 끌어 돌리는 묶음(orbit)은 각도 수 그대로 다시 누른다."""
import os, sys, json, re, struct, subprocess, tempfile
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'); M = os.path.join(R, 'taestep', 'media', '')
SKIP = ('floor3d', 'floor-screens')      # 4쪽은 입체 장치의 자료라 손대지 않는다


def used():
    D = json.load(open(os.path.join(R, 'taestep', 'decks', '실기평가표 해설 (선착대장).json'))); U = {}
    for s in D['slides']:
        for e in s['els']:
            for q in set(re.findall(r'"media/([\w./\-]+\.\w+)"', json.dumps(e))): U.setdefault(q, []).append((e.get('w') or 1920) * max(1, float(e.get('zoom') or 1)) * (1 if e.get('fit') != 'cover' else 1.4))
        for q in set(re.findall(r'"media/([\w./\-]+\.\w+)"', json.dumps({k: v for k, v in s.items() if k not in ('els', 'notes')}))): U.setdefault(q, []).append(1920)
    return {q: max(v) for q, v in U.items() if os.path.exists(M + q) and '-k.' not in q and not any(z in q for z in SKIP)}


def psnr(a, b):
    bg = Image.new('RGBA', a.size, (58, 55, 83, 255)); b = b if b.size == a.size else b.resize(a.size, Image.LANCZOS)
    x, y = [np.asarray(Image.alpha_composite(bg, z.convert('RGBA')).convert('RGB')).astype(float) for z in (a, b)]; return round(10 * np.log10(65025 / max(.01, ((x - y) ** 2).mean())), 1)


def frames(f, w=None):
    im = Image.open(f); F, d = [], []
    for i in range(getattr(im, 'n_frames', 1)): im.seek(i); z = im.convert('RGBA'); d.append(im.info.get('duration', 0)); F.append(z if not w or z.width <= w else z.resize((w, round(z.height * w / z.width)), Image.LANCZOS))
    return F, d, im.info.get('loop', 0)


def one(a):
    k, w, out, kind = a; new = k.rsplit('.', 1)[0] + ('-k.mp4' if kind == 'video' else '-k.webp'); os.makedirs(os.path.dirname(out + new) or '.', exist_ok=True); p = None
    if kind == 'video':
        g = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'packet=flags', '-of', 'csv=p=0', M + k], capture_output=True, text=True).stdout.split('\n'); n = len(g) - 1; key = max(1, sum('K' in x for x in g))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-threads', '2', '-i', M + k, '-map', '0:v:0', '-map', '0:a?', '-c:a', 'copy', '-c:v', 'libx264', '-preset', 'slow', '-crf', '26', '-maxrate', '2600k', '-bufsize', '5200k', '-g', str(max(12, min(250, round(n / key)))), '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out + new], check=True)
        t = subprocess.run(['ffmpeg', '-i', out + new, '-i', M + k, '-lavfi', 'psnr', '-f', 'null', '-'], capture_output=True, text=True).stderr; p = float(re.search(r'average:([\d.]+|inf)', t)[1])
    elif kind == 'anim':
        o = re.sub(r'-l(-u)?\.webp$', r'\1.webp', k); n = Image.open(M + k); src = o if os.path.exists(M + o) and Image.open(M + o).n_frames == n.n_frames else k
        F, d, lp = frames(M + src, min(n.width, max(200, round(w * (1.3 if w > 300 else 1.9))))); F[0].save(out + new, save_all=True, append_images=F[1:], duration=d, loop=lp, quality=52, alpha_quality=72, method=4, minimize_size=False)
        A, B = frames(M + k)[0], frames(out + new)[0]; assert len(A) == len(B); p = min(psnr(A[i], B[i]) for i in (0, len(A) // 3, len(A) * 2 // 3, len(A) - 1))
    else:
        im = Image.open(M + k); al = im.mode in ('RGBA', 'LA', 'P'); a_ = im.convert('RGBA' if al else 'RGB'); W = round(w * 2.2); b_ = a_ if a_.width <= W else a_.resize((W, round(a_.height * W / a_.width)), Image.LANCZOS)
        b_.save(out + new, quality=90 if al else 86, method=6); p = psnr(b_, Image.open(out + new))
    return k, new, os.path.getsize(M + k) // 1024, os.path.getsize(out + new) // 1024, p


def orbit(out):
    f = open(M + 'firstin-orbit-h.bin', 'rb').read(); L = struct.unpack('<I', f[:4])[0]; H = json.loads(f[4:4 + L]); p = 4 + L; A = [b''] * len(H['f'])
    for i in H['o']: A[i] = f[p:p + H['f'][i][1]]; p += H['f'][i][1]
    T = tempfile.mkdtemp(); open(T + '/a.h264', 'wb').write(b''.join(A)); G = H['gop']
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-r', '30', '-i', T + '/a.h264', '-c:v', 'libx264', '-preset', 'slow', '-profile:v', 'main', '-level', '4.0', '-crf', '27', '-x264-params', 'keyint=%d:min-keyint=%d:scenecut=0:bframes=0:ref=2:repeat-headers=1:aud=1' % (G, G), '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-fps_mode', 'passthrough', T + '/b.h264'], check=True)
    b = open(T + '/b.h264', 'rb').read(); P, i = [], 0
    while (i := b.find(b'\0\0\0\1\x09', i)) >= 0: P.append(i); i += 5
    B = [b[x:y] for x, y in zip(P, P[1:] + [len(b)])]; assert len(B) == len(A), (len(B), len(A)); H['f'] = [[a[0], len(x)] for a, x in zip(H['f'], B)]; h = json.dumps(H, separators=(',', ':')).encode()
    open(out + 'firstin-orbit-h-k.bin', 'wb').write(struct.pack('<I', len(h)) + h + b''.join(B[i] for i in H['o']))
    t = subprocess.run(['ffmpeg', '-r', '30', '-i', T + '/b.h264', '-r', '30', '-i', T + '/a.h264', '-lavfi', 'psnr', '-f', 'null', '-'], capture_output=True, text=True).stderr
    print('orbit-h', len(A), '장', len(f) // 1024, '→', os.path.getsize(out + 'firstin-orbit-h-k.bin') // 1024, 'KB', re.search(r'average:([\d.]+)', t)[1], flush=True)


if __name__ == '__main__':
    out, kind = os.path.join(sys.argv[1], ''), sys.argv[2]; os.makedirs(out, exist_ok=True)
    if kind == 'orbit': orbit(out); sys.exit()
    U = used(); L = []
    for q, w in U.items():
        z = os.path.getsize(M + q); x = q.rsplit('.', 1)[1]
        if x == 'mp4': kd = 'video' if z > 600e3 else ''
        elif x in ('webp', 'png', 'jpg'):
            an = getattr(Image.open(M + q), 'n_frames', 1) > 1; kd = ('anim' if z > 250e3 else '') if an else ('still' if x != 'webp' and z > 100e3 else '')
        else: kd = ''
        if kd == kind: L.append((q, w, out, kd))
    L.sort(key=lambda a: -os.path.getsize(M + a[0])); res = []
    with ProcessPoolExecutor(2 if kind == 'video' else 4) as e:
        for r in e.map(one, L):
            ok = r[3] < r[2] * .86
            if not ok: os.remove(out + r[1])
            res.append([*r, ok]); print(*r, '' if ok else '— 그대로 둠', flush=True)
    json.dump({r[0]: r[1] for r in res if r[5]}, open(out + kind + '.json', 'w'), indent=1); print(kind, sum(r[2] for r in res if r[5]), '→', sum(r[3] for r in res if r[5]), 'KB')
