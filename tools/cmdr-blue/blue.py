"""지휘관 헬멧을 모두 같은 파랑으로(2026-12-28 사용자 지시 — 사진 윗줄의 파란 헬멧 「위에 색상으로 통일」).
기준색 = 원래 지휘관 조각(firstin-s-cmdr-hd2-d.webp)의 헬멧: 색상 H 104 · 채도 201 · 밝기 201(OpenCV HSV).
모양 · 움직임 · 형광 조각 · 목 가리개는 그대로 두고 헬멧 껍데기 색만 바꾼다. 원본은 남기고 이름 끝에 -u 를 붙여 새로 넣는다.
boxes.json = {그림: [헬멧 상자…]}(눈으로 고른 자리, 영상 · 움직이는 그림은 장면마다 그 둘레에서 다시 찾음), map.json = {옛 이름: 새 이름}(두 생성기가 마지막에 읽어 바꾼다).
「다수사상자 현장 (미니어처)」 · 「레퍼런스 034」 · 「레퍼런스 035」 · 「긴급구조통제단 운영 실무」 · 「현장지휘관 교육과정」(2026-12-28 사용자 승인)은 생성기를 다시 돌리지 않고 교안 JSON 의 그림 주소만 map.json 대로 바꿨다 — 생성기(mci-mini/build.py · r034 · r035)를 다시 돌리면 청록으로 돌아간다.
  python3 tools/cmdr-blue/blue.py [이름 조각…]   (이미 있는 것은 건너뜀)"""
import json, os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
import cv2, numpy as np
from PIL import Image, ImageSequence
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, '../../taestep/media/')
def mask(h, box, pad=.45):
    """상자 둘레의 청록 덩어리(형광 조각으로 나뉜 것까지)"""
    H, S, V = h[..., 0], h[..., 1], h[..., 2]; x, y, w, hh = box[:4]; lo = box[4] if len(box) > 4 else 74; W, Hh = h.shape[1], h.shape[0]
    x0, x1 = max(0, int(x - w * pad - 1)), min(W, int(x + w * (1 + pad) + 2)); y0, y1 = max(0, int(y - hh * pad - 1)), min(Hh, int(y + hh * (1 + pad * .9) + 2))
    c = ((H > lo) & (H < 113) & (S > 72) & (V > 22))[y0:y1, x0:x1].astype(np.uint8)
    n, l, st, ce = cv2.connectedComponentsWithStats(c, connectivity=8)
    if n < 2: return None
    big = st[1:, 4].max(); k = np.zeros_like(c); cx, cy = x + w / 2 - x0, y + hh / 2 - y0
    for i in range(1, n):
        if st[i, 4] >= max(1, big * .012) and (((ce[i][0] - cx) / (w * .72)) ** 2 + ((ce[i][1] - cy) / (hh * .85)) ** 2 < 1): k[l == i] = 1
    return (x0, y0, x1, y1), k
def paint(a, box):
    """a = BGR 또는 BGRA(그 자리에서 고친다)"""
    h = cv2.cvtColor(a[..., :3], cv2.COLOR_BGR2HSV).astype(np.float32); r = mask(h, box); lo = box[4] if len(box) > 4 else 74      # 다섯째 숫자 = 작은 그림에서 형광 조각과 섞여 초록에 가까워진 헬멧의 색상 아래 끝
    if r is None: return 0
    (x0, y0, x1, y1), k = r; c = a[y0:y1, x0:x1, :3].astype(np.float32); q = h[y0:y1, x0:x1]; H, S, V = q[..., 0], q[..., 1], q[..., 2]
    if k.sum() < 3: return 0
    core = q[(k > 0) & (S > 100)]; core = core if len(core) else q[k > 0]; mh, ms, mv = np.median(core, 0)
    r_ = max(1, int(round(min(box[2:4]) * .04))); near = cv2.dilate(k, np.ones((2 * r_ + 1,) * 2, np.uint8)) > 0
    w = near * np.clip((S - 40) / 45, 0, 1) * np.clip((H - lo + 12) / 12, 0, 1) * np.clip((118 - H) / 5, 0, 1)
    w = np.maximum(w, k * np.clip((S - 60) / 30, 0, 1)).astype(np.float32)
    if min(box[2:4]) > 24: w = cv2.GaussianBlur(w, (0, 0), .5)
    gv = 1.3 if mv <= 156 else max(1., 203 / mv); gs = min(1.06, 203 / max(ms, 1)) if ms > 120 else 1.12
    v = V * (1 + (gv - 1) * np.clip((S - 60) / 70, 0, 1))      # 옅은 가장자리는 밝히지 않는다(테가 생기지 않게)
    t = np.stack([104 + (H - mh) * .25, np.clip(S * gs, 0, 226), np.where(v < 215, v, 215 + (v - 215) * .4)], -1)
    t[..., 0] = t[..., 0].clip(100, 108); t = cv2.cvtColor(t.clip(0, 255).astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32)
    a[y0:y1, x0:x1, :3] = (c * (1 - w[..., None]) + t * w[..., None]).round().clip(0, 255).astype(np.uint8); return int(k.sum())
def find(a, near=None, amin=30):
    """장면 속 지휘관 헬멧: 청록 덩어리 + 바로 아래 방화복. near = 앞 장면의 상자(그 가까이를 먼저)"""
    h = cv2.cvtColor(a[..., :3], cv2.COLOR_BGR2HSV); H, S, V = h[..., 0], h[..., 1], h[..., 2]; al = a[..., 3] > 120 if a.shape[2] == 4 else True
    b = ((H > 77) & (H < 103) & (S > 105) & (V > 45) & al).astype(np.uint8); b = cv2.morphologyEx(b, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)); t = (H > 5) & (H < 27) & (S > 45) & (V > 45); R = []
    for x, y, w, hh, ar in cv2.connectedComponentsWithStats(b)[2][1:]:
        if ar < amin or not .5 < w / hh < 2.6: continue
        z = t[y + hh:y + int(hh * 2.4), max(0, x - w // 4):x + w + w // 4]
        if z.size and z.mean() > .25: R.append((ar, (int(x), int(y), int(w), int(hh))))
    if near is not None and R: R = [r for r in R if abs(r[1][0] - near[0]) < near[2] * 1.5 and abs(r[1][1] - near[1]) < near[3] * 1.5] or R
    return max(R)[1] if R else None
def follow(fr, box, n):
    """4쪽 평면도 영상: 벽 화면 속 8픽셀 헬멧. 멈춰 있는 쪽(c3 은 끝, c4 는 처음)에서부터 장면마다 따라가고, 작아져 안 보이면 멈춘다"""
    ix = range(len(fr)); ix = reversed(ix) if '-c3' in n else ix; T = [None] * len(fr); last = box; miss = 0; vx = vy = 0
    for i in ix:
        x, y, w, h = last; x += vx; y += vy; last = (x, y, w, h)      # 카메라가 빨라져도 앞 장면의 움직임만큼 미리 옮겨 찾는다
        if x < 0 or y < 0: break
        b = find(fr[i][max(0, y - 14):y + h + 26, max(0, x - 16):x + w + 16], None, 5)
        if b is None:
            miss += 1
            if miss > 4: break
            continue
        miss = 0; q = (b[0] + max(0, x - 16), b[1] + max(0, y - 14), b[2], b[3])
        if T.count(None) < len(T): vx += q[0] - x; vy += q[1] - y
        last = q; T[i] = q
    return T
def new(n): b, e = n.rsplit('.', 1); return b + '-u.' + e
def job(a):
    n, bx = a; src, dst = M + n, M + new(n)
    if os.path.exists(dst): return n, '있음'
    if n.endswith('.mp4'):
        v = cv2.VideoCapture(src); W, Hh, F = int(v.get(3)), int(v.get(4)), v.get(5); fr = []
        while True:
            ok, f = v.read()
            if not ok: break
            fr.append(f)
        fx = bx if 'cover' in n or 'judges' in n else None; N = []; am = 60 if fx is None else 4; last = None
        br = int(float(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=bit_rate', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip().strip(',') or 2e6) / 1000)
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, Hh), '-r', str(F), '-i', '-', '-i', src, '-map', '0:v', '-map', '1:a?', '-c:a', 'copy', '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-maxrate', '%dk' % min(3000, max(400, int(br * 1.5))), '-bufsize', '%dk' % (br * 3), '-pix_fmt', 'yuv420p', '-movflags', '+faststart', dst], stdin=subprocess.PIPE)
        if 'floor' in n: trk = follow(fr, bx[0], n)
        for i, f in enumerate(fr):
            if 'floor' in n: N.append(paint(f, trk[i]) if trk[i] else 0)
            elif fx is not None: N.append(sum(paint(f, b) for b in fx))
            else:
                b = find(f, last, am); last = b or last; N.append(paint(f, b) if b else 0)
            p.stdin.write(f.tobytes())
        p.stdin.close(); p.wait(); z = [i for i, c in enumerate(N) if not c]; return n, '%d장면 칠 %d~%d 못 찾음 %s' % (len(N), min(N), max(N), z[:3] + z[-3:] if z else '-')
    im = Image.open(src)
    if getattr(im, 'n_frames', 1) > 1:
        fr = []; du = []; N = []; last = bx[0]
        for f in ImageSequence.Iterator(im):
            q = np.array(f.convert('RGBA'))[..., [2, 1, 0, 3]].copy(); du.append(f.info.get('duration', 60)); b = find(q, last) or last; last = b; N.append(paint(q, b)); fr.append(Image.fromarray(q[..., [2, 1, 0, 3]]))
        fr[0].save(dst, save_all=True, append_images=fr[1:], duration=du, loop=im.info.get('loop', 0), quality=86, method=4, minimize_size=False, background=(0, 0, 0, 0)); return n, '%d컷 칠 %d~%d' % (len(N), min(N), max(N))
    al = im.mode in ('RGBA', 'P', 'LA'); q = np.array(im.convert('RGBA' if al else 'RGB')); q = (q[..., [2, 1, 0, 3]] if al else q[..., ::-1]).copy(); N = [paint(q, b) for b in bx]; o = Image.fromarray(q[..., [2, 1, 0, 3]] if al else q[..., ::-1])
    if n.endswith('.jpg'): o.save(dst, quality=92, subsampling=0, optimize=True, progressive=True)
    elif n.endswith('.png'): o.save(dst, optimize=True)
    else: o.save(dst, quality=93, method=6)
    return n, N
def apply(slides, note=False):
    """생성기가 마지막에 부른다: 그림 · 영상 주소를 파란 헬멧 판으로. note = 바뀐 옛 이름을 노트에 적는다"""
    K = {'media/' + a: 'media/' + b for a, b in json.load(open(D + '/map.json', encoding='utf-8')).items()}
    def go(o, old):
        if isinstance(o, dict):
            for k, v in o.items():
                if isinstance(v, str) and k != 'notes':
                    if v in K: old.append(v); o[k] = K[v]
                    elif 'media/' in v and '<' in v:
                        for a in K:
                            if a in v: old.append(a); o[k] = o[k].replace(a, K[a])
                else: go(v, old)
        elif isinstance(o, list):
            for i, v in enumerate(o):
                if isinstance(v, str) and v in K: old.append(v); o[i] = K[v]
                else: go(v, old)
    for q in slides:
        old = []; go(q, old)
        if note and old: q['notes'] = (q.get('notes') or '') + '\n[헬멧 색] 2026-12-28 지휘관 헬멧을 파랑으로 통일(tools/cmdr-blue). 청록이던 지난 판: ' + ' · '.join(sorted({a[6:] for a in old})) + '.'
if __name__ == '__main__':
    B = json.load(open(D + '/boxes.json')); J = [(n, b) for n, b in sorted(B.items()) if not sys.argv[1:] or any(a in n for a in sys.argv[1:])]
    with ProcessPoolExecutor(6) as ex:
        for n, r in ex.map(job, J): print(n, r)
    X = {'firstin-v-judges2.mp4': 'firstin-v-judges.mp4', 'firstin-v-judges2.jpg': 'firstin-v-judges.jpg', 'iso/t-firstin-v-judges2.mp4': 'iso/t-firstin-v-judges.mp4', 'iso/t-firstin-v-judges2-p.jpg': 'iso/t-firstin-v-judges-p.jpg', 'iso/t-qa-d-t.jpg': 'iso/t-qa-d.jpg'}      # 처음부터 같은 파랑이던 판
    json.dump({**{n: new(n) for n in sorted(B)}, **X}, open(D + '/map.json', 'w'), ensure_ascii=False, indent=0)
