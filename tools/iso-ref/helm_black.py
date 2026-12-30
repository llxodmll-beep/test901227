"""비스듬한 뒷모습 진압대원 헬멧(acts2 의 본 B · 검정)을 정뒷모습처럼 완전한 검정으로(2026-12-31 사용자 요청 「비스듬한 헬멧도 후로 변경」).
본의 옛 색 → 새 색 비율을 그림 속 그 자리에 곱한다 — 저녁 그림의 어둠 · 빛은 그대로 남는다. 원본은 두고 -b8 판을 만든다.
  다시 만들기: python3 tools/iso-ref/helm_black.py apply tools/iso-ref/helm_black.json <폴더>   (자리 찾기: find · try · small · spots)"""
import os, sys, json
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import cv2, numpy as np
from PIL import Image
import acts2
cv2.setNumThreads(1); M = os.path.join(D, '..', '..', 'taestep', '')
strip, black = acts2.strip, acts2.jet
_o, CX, CY, HW = acts2.piece('B', 'black_old'); BOX = (120, 14, 204, 86)      # 껍데기 안쪽(찾기용)
def frames(p):
    i = Image.open(p)
    for k in range(getattr(i, 'n_frames', 1)): i.seek(k); yield np.asarray(i.convert('RGBA'))[..., [2, 1, 0, 3]]
def flat(f): a = f[..., 3:] / 255.; return (f[..., :3] * a + 128 * (1 - a)).astype(np.uint8)
def look(f):
    g = flat(f); H, W = g.shape[:2]; C = []; x0, y0, x1, y1 = BOX; t0 = _o[y0:y1, x0:x1, :3].astype(np.uint8)
    for fl in (0, 1):
        t = t0[:, ::-1] if fl else t0
        for w in np.geomspace(9, 190, 34):
            s = w / HW; q = cv2.resize(t, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC); d = max(1, int(w / 30)); G = g
            if d > 1: G = cv2.resize(g, (W // d, H // d), interpolation=cv2.INTER_AREA); q = cv2.resize(t, None, fx=s / d, fy=s / d, interpolation=cv2.INTER_AREA)
            if q.shape[0] < 5 or q.shape[0] >= G.shape[0] or q.shape[1] >= G.shape[1]: continue
            r = cv2.matchTemplate(G, q, cv2.TM_CCOEFF_NORMED)
            for _ in range(12):
                _, v, _, (x, y) = cv2.minMaxLoc(r)
                if v < .72: break
                C.append((round(float(v), 3), fl, round(float(w), 1), x * d + q.shape[1] * d / 2, y * d + q.shape[0] * d / 2)); r[max(0, y - 4):y + 5, max(0, x - 4):x + 5] = -1
    C.sort(reverse=True); K = []
    for c in C:
        if all(np.hypot(c[3] - k[3], c[4] - k[4]) > .5 * max(c[2], k[2]) for k in K): K.append(c)
    return K
def job(n):
    try: return n, look(next(frames(M + n)))
    except Exception as e: return n, str(e)
if __name__ == '__main__' and sys.argv[1] == 'find':
    from concurrent.futures import ProcessPoolExecutor
    L = [l.strip().split('/taestep/')[-1] for l in open(sys.argv[2]) if l.strip() and not l.strip().endswith(('.mp4', '.svg'))]
    with ProcessPoolExecutor(os.cpu_count()) as ex: R = {n: r for n, r in ex.map(job, L, chunksize=4) if r}
    json.dump(R, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0); print(len(L), len(R))
_n = black(_o); _s = np.clip(cv2.GaussianBlur(((_o[..., 3] > 200) & (np.mgrid[:_o.shape[0], :_o.shape[1]][0] < 98)).astype(np.float32), (0, 0), .7), 0, 1)
_R = 1 + ((_n[..., :3] + 4) / (_o[..., :3].astype(np.float32) + 4) - 1).clip(-.9, .15) * _s[..., None]      # 옛 색 → 새 색 비율(껍데기 밖 = 1)
def kind(g, c):      # 그 자리가 검정 헬멧인가: 껍데기 채도가 낮고 형광 조각이 있다
    v, fl, w, x, y = c; s = w / HW; a, b = max(0, int(y - 34 * s)), max(0, int(x - 40 * s)); q = g[a:int(y + 34 * s) + 1, b:int(x + 40 * s) + 1]
    if q.size == 0: return False
    h = cv2.cvtColor(q, cv2.COLOR_BGR2HSV).astype(int); f = (h[..., 0] > 22) & (h[..., 0] < 48) & (h[..., 1] > 110) & (h[..., 2] > 70); z = q[~f].astype(float); z = z[z.mean(1) < 170]
    if len(z) < 8: return False
    m = np.median(z, 0); return .06 < f.mean() < .5 and m[0] - m[2] < 46 and 14 < m.mean() < 125 and (h[..., 1][~f] > 130).mean() < .4
def fine(f, th):      # 작은 헬멧까지: 전체를 훑고 색으로 거른 뒤 크기를 다시 맞춘다
    g = flat(f); H, W = g.shape[:2]; x0, y0, x1, y1 = BOX; t0 = _o[y0:y1, x0:x1, :3].astype(np.uint8); C = []
    hv = cv2.cvtColor(g, cv2.COLOR_BGR2HSV); L = ((hv[..., 0] > 22) & (hv[..., 0] < 48) & (hv[..., 1] > 110) & (hv[..., 2] > 70)).astype(np.float32)
    for fl in (0, 1):
        t = t0[:, ::-1] if fl else t0
        for w in np.geomspace(9, 150, 40):
            s = w / HW; q = cv2.resize(t, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC); d = max(1, int(w / 26)); G = g
            if d > 1: G = cv2.resize(g, (W // d, H // d), interpolation=cv2.INTER_AREA); q = cv2.resize(t, None, fx=s / d, fy=s / d, interpolation=cv2.INTER_AREA)
            if min(q.shape[:2]) < 5 or q.shape[0] >= G.shape[0] or q.shape[1] >= G.shape[1]: continue
            r = cv2.matchTemplate(G, q, cv2.TM_CCOEFF_NORMED)
            for _ in range(25):
                _, v, _, (x, y) = cv2.minMaxLoc(r)
                if v < th: break
                c = (float(v), fl, float(w), x * d + q.shape[1] * d / 2, y * d + q.shape[0] * d / 2); r[max(0, y - 3):y + 4, max(0, x - 3):x + 4] = -1
                if kind(g, c): C.append(c)
    C.sort(reverse=True); K = []
    for c in C:
        if all(np.hypot(c[3] - k[3], c[4] - k[4]) > .5 * max(c[2], k[2]) for k in K): K.append(c)
    o = []
    for v, fl, w, x, y in K:
        t = t0[:, ::-1] if fl else t0; r = int(w); a, b = max(0, int(y) - r), max(0, int(x) - r); G = cv2.resize(g[a:int(y) + r, b:int(x) + r], None, fx=2 if w < 60 else 1, fy=2 if w < 60 else 1, interpolation=cv2.INTER_CUBIC); u = 2 if w < 60 else 1; B = (-1,)
        for z in np.linspace(.93, 1.07, 9):
            q = cv2.resize(t, None, fx=w * z / HW * u, fy=w * z / HW * u, interpolation=cv2.INTER_AREA if w * u < HW else cv2.INTER_CUBIC)
            if q.shape[0] >= G.shape[0] or q.shape[1] >= G.shape[1]: continue
            _, vv, _, (X, Y) = cv2.minMaxLoc(cv2.matchTemplate(G, q, cv2.TM_CCOEFF_NORMED)); B = max(B, (float(vv), fl, w * z, b + (X + q.shape[1] / 2) / u, a + (Y + q.shape[0] / 2) / u))
        o.append(B if B[0] > 0 else (v, fl, w, x, y))
    return o
def paint(f, c):
    v, fl, w, x, y = c; s = w / HW; R = _R[:, ::-1] if fl else _R; mx = (BOX[0] + BOX[2]) / 2; mx = _R.shape[1] - mx if fl else mx; my = (BOX[1] + BOX[3]) / 2
    if s < 1: R = cv2.GaussianBlur(R, (0, 0), max(.3, .38 / s))
    A = np.float32([[s, 0, x - .5 - (mx - .5) * s], [0, s, y - .5 - (my - .5) * s]]); r = cv2.warpAffine(R.astype(np.float32), A, (f.shape[1], f.shape[0]), flags=cv2.INTER_LINEAR, borderValue=(1, 1, 1))
    o = f.copy(); o[..., :3] = (f[..., :3] * r).clip(0, 255).round().astype(np.uint8); return o
def do(a):
    n, th, out = a; p = M + n; i = Image.open(p)
    if getattr(i, 'n_frames', 1) > 1: return n, 'anim'
    f = next(frames(p)); K = fine(f, th)
    if not K: return n, []
    for c in K: f = paint(f, c)
    b, e = n.rsplit('.', 1); q = Image.fromarray(f[..., [2, 1, 0, 3]]) if i.mode in ('RGBA', 'LA', 'P') or 'transparency' in i.info else Image.fromarray(f[..., [2, 1, 0]]); d = os.path.join(out, b + '-b8.' + e); os.makedirs(os.path.dirname(d), exist_ok=True)
    q.save(d, **({'quality': 93, 'subsampling': 0} if e == 'jpg' else {'quality': 92, 'method': 6} if e == 'webp' else {})); return n, K
if __name__ == '__main__' and sys.argv[1] == 'try':      # try <목록> <폴더> <문턱> <결과.json>
    from concurrent.futures import ProcessPoolExecutor
    L = [l.strip().split('/taestep/')[-1] for l in open(sys.argv[2]) if l.strip()]
    with ProcessPoolExecutor(os.cpu_count()) as ex: R = dict(ex.map(do, [(n, float(sys.argv[4]), sys.argv[3]) for n in L]))
    json.dump(R, open(sys.argv[5], 'w'), ensure_ascii=False, indent=0); [print(n[10:], r if isinstance(r, str) else [(round(c[0], 2), c[1], round(c[2], 1), round(c[3]), round(c[4])) for c in r]) for n, r in R.items() if r]
def small(a):      # 배경 작은 판: 원본에 옛 본 · 새 본을 각각 얹어 본 두 장의 비율을 지금 판에 곱한다(자리가 정확히 같다)
    import re, helm_bg; n, P, out = a; b = os.path.basename(n); src = re.sub(r'^t-|(-hm2?|-u|-k)*\.\w+$', '', b); J = {re.sub(r'(-u|-k)*\.\w+$', '', os.path.basename(p[0])): p for p in P}
    p = J.get(src); raw = src
    if p is None: return n, '칸 정보 없음 ' + src
    if not re.search(r'c\d+$|-e$|-d$|-n$|-w2?$|-f$|-nw$|-wr$', raw) or not os.path.exists(M + 'media/%s.jpg' % raw): raw = re.sub(r'(?<=c\d)[a-z]$|(?<=c\d\d)[a-z]$|(?<=-e)h$', '', raw)
    raw = {'firstin-g-arrive2-n-h-c7': 'firstin-g-arrive2-n-h-c6', 'firstin-g-assign-nw-h-c10': 'firstin-g-assign-nw-h-c9', 'firstin-g-handover2-n-i-c14': 'firstin-g-handover2-n-i-c9'}.get(raw, raw)      # 자리는 같은 앞 판에서 잰다
    if not os.path.exists(M + 'media/%s.jpg' % raw): return n, '원본 없음 ' + raw
    im = cv2.imread(M + 'media/%s.jpg' % raw); T = []; q = _o.copy(); nb = _n.copy()
    for z in (q, nb): acts2._c[('B', 'black')] = (z, CX, CY, HW); T.append(helm_bg.helm(im, raw[len('firstin-g-'):]))
    acts2._c[('B', 'black')] = (_o, CX, CY, HW); c = T[0][1]; R = (T[1][0].astype(np.float32) + 4) / (T[0][0].astype(np.float32) + 4)
    if abs(R - 1).max() < .05: return n, 0
    _, w, h, fx, fy, *zm = p; H, W = im.shape[:2]; k = max(w / W, h / H); cw, ch = w / k, h / k; x, y = (W - cw) * fx, (H - ch) * fy
    if zm: cw, ch = cw / zm[0], ch / zm[0]; x, y = min(max(W * fx - cw / 2, 0), W - cw), min(max(H * fy - ch / 2, 0), H - ch)
    N = [np.asarray(Image.fromarray(t[0][..., ::-1]).resize((w, h), Image.LANCZOS, box=(x, y, x + cw, y + ch))).astype(np.float32)[..., ::-1] for t in T]
    i = Image.open(M + n); f = np.asarray(i.convert('RGB'))[..., ::-1].astype(np.float32)
    if f.shape[:2] != (h, w): return n, '크기 다름 %s %s' % (f.shape, (w, h))
    r = (N[1] + 4) / (N[0] + 4); m = np.abs(N[1] - N[0]).max(2) > 3; same = float(np.abs(N[0] - f)[m].mean()) if m.any() else 0
    g = (f * np.where(m[..., None], r, 1)).clip(0, 255).round().astype(np.uint8)[..., ::-1]; s, e = n.rsplit('.', 1); d = os.path.join(out, s + '-b8.' + e); os.makedirs(os.path.dirname(d), exist_ok=True)
    Image.fromarray(g).save(d, **({'quality': 93, 'subsampling': 0} if e == 'jpg' else {'quality': 92, 'method': 6})); return n, [c, round(same, 1), int(m.sum())]
if __name__ == '__main__' and sys.argv[1] == 'small':      # small <목록> <폴더>
    from concurrent.futures import ProcessPoolExecutor
    os.chdir(M + '..'); import allpics as A; s = open(D + '/allpics.py', encoding='utf-8').read().split('if __name__ == "__main__":')[1].split('    with ProcessPool')[0]; e = dict(vars(A)); exec('if 1:' + s, e); P = [p for p in e['J'] if 'firstin-g-' in p[0]]
    L = [l.strip().split('/taestep/')[-1] for l in open(sys.argv[2]) if l.strip()]
    with ProcessPoolExecutor(os.cpu_count()) as ex:
        for n, r in ex.map(small, [(n, P, sys.argv[3]) for n in L]): print(n[10:], r, flush=True)

def snug(f, x, y, w0):      # 작은 헬멧 하나: 네 배로 키워 위치 · 크기를 다시 맞춘다
    x0, y0, x1, y1 = BOX; t0 = _o[y0:y1, x0:x1, :3].astype(np.uint8); u = 4; r = int(w0 * 1.3) + 3; a, b = max(0, int(y) - r), max(0, int(x) - r); G = cv2.resize(flat(f)[a:int(y) + r, b:int(x) + r], None, fx=u, fy=u, interpolation=cv2.INTER_CUBIC); B = (-1,)
    for fl in (0, 1):
        t = t0[:, ::-1] if fl else t0
        for w in w0 * np.linspace(.72, 1.35, 26):
            q = cv2.resize(cv2.GaussianBlur(t, (0, 0), max(.3, .42 * HW / w)), None, fx=w * u / HW, fy=w * u / HW, interpolation=cv2.INTER_AREA if w * u < HW else cv2.INTER_CUBIC)
            if q.shape[0] >= G.shape[0] or q.shape[1] >= G.shape[1]: continue
            R = cv2.matchTemplate(G, q, cv2.TM_CCOEFF_NORMED); yy, xx = np.mgrid[:R.shape[0], :R.shape[1]]; R -= .02 * np.hypot(b + (xx + q.shape[1] / 2) / u - x, a + (yy + q.shape[0] / 2) / u - y); _, v, _, (X, Y) = cv2.minMaxLoc(R)
            B = max(B, (float(v), fl, float(w), b + (X + q.shape[1] / 2) / u, a + (Y + q.shape[0] / 2) / u))
    return B
def save(f, i, d):
    e = d.rsplit('.', 1)[1]; q = Image.fromarray(f[..., [2, 1, 0, 3]]) if i.mode in ('RGBA', 'LA', 'P') or 'transparency' in i.info else Image.fromarray(f[..., [2, 1, 0]]); os.makedirs(os.path.dirname(d), exist_ok=True)
    q.save(d, **({'quality': 93, 'subsampling': 0} if e == 'jpg' else {'quality': 94, 'method': 6} if e == 'webp' else {}))
if __name__ == '__main__' and sys.argv[1] == 'spots':      # spots <자리.json {파일: [[x, y, 너비]…]}> <폴더>
    for n, L in json.load(open(sys.argv[2])).items():
        i = Image.open(M + n); f = next(frames(M + n)); K = [snug(f, *c) for c in L]
        for c in K: f = paint(f, c)
        save(f, i, os.path.join(sys.argv[3], n.rsplit('.', 1)[0] + '-b8.' + n.rsplit('.', 1)[1])); print(n[22:], [(round(c[0], 2), c[1], round(c[2], 1), round(c[3], 1), round(c[4], 1)) for c in K])
if __name__ == '__main__' and sys.argv[1] == 'apply':      # apply <자리.json {파일: [[뒤집기, 너비, x, y]…]}> <폴더>
    for n, L in json.load(open(sys.argv[2])).items():
        i = Image.open(M + n); f = next(frames(M + n)); [f := paint(f, (1, *c)) for c in L]; save(f, i, os.path.join(sys.argv[3], n.rsplit('.', 1)[0] + '-b8.' + n.rsplit('.', 1)[1]))
