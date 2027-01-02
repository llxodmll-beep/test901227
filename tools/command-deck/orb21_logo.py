"""지휘대장 교안 22쪽 「드론 한 바퀴」와 3쪽 훈련실 화면 속 차량 앞문에 인천소방 로고를 얹는다(2027-01-02 사용자 요청). 지금 영상의 불 · 연기 · 이름표는 그대로 두고 문 둘레만 바꾼다. 원본은 지우지 않는다.
  python3 tools/command-deck/orb21_logo.py <자리 json> video|poster|pics|fine <몇째/몇 갈래> <임시 폴더>|join <임시 폴더>      자리 = orb21_logo_pos.py
  python3 tools/command-deck/orb21_logo.py <드론 영상 자리 json> screens [임시 폴더]      자리 = ../iso-ref/amb_vid_pos.py(훈련실 화면은 선착대장 드론 영상을 줄인 것이라 카메라가 같다)
지휘대장 교안 규칙: 운전석 쪽 앞문 한 자리, 로고 자리의 노란 칸은 차 색으로 비운다(지휘차의 흰 띠는 그대로)"""
import os, sys, json, struct, io, subprocess, cv2, numpy as np; from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, HERE + "/../iso-ref"]; import orb21_path as OP; M = HERE + "/../../taestep/media/"; F = np.float32; S = 8
LG = cv2.imread(M + "ref-logo/incheon-119.png", -1).astype(F); _h, _w = LG.shape[:2]; yy, xx = np.mgrid[:_h, :_w]; AL = np.clip(.49 * min(_h, _w) - np.hypot(xx - _w / 2 + .5, yy - _h / 2 + .5), 0, 1)[..., None]; LG = np.dstack([LG[..., :3] * AL, AL * 255]).astype(F); LG = cv2.resize(LG, (256, 256), interpolation=3)
BT = "out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv"; C7 = ["-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709"]
rd = lambda f: (lambda b: (lambda h: (json.loads(b[4:4 + h]), b[4 + h:]))(struct.unpack("<I", b[:4])[0]))(open(M + f, "rb").read())
def view(g, W, H):
    l, t = map(np.array, OP.cam_deg(g)); b = (l - t) / np.linalg.norm(l - t); r = np.cross([0, 0, 1], b); r /= np.linalg.norm(r); R = np.stack([r, np.cross(b, r), b], 1); f = OP.LENS / 36 * W
    def pj(p): v = (np.asarray(p, float) - l) @ R; return np.stack([v[..., 0] / -v[..., 2] * f + W / 2 - .5, -v[..., 1] / -v[..., 2] * f + H / 2 - .5], -1)
    return l, pj
def put(I, g, P, n_=0):
    H, W = I.shape[:2]; l, pj = view(g, W, H); n = 0; G = P["G"]
    for c in P["cars"]:
        o, u, v = (np.array(c[k]) for k in "ouv"); a = (g % 360) * 2; i = int(a); k = a - i; A, B = c["vis"][i % 720], c["vis"][(i + 1) % 720]
        if not (A or B): continue
        A, B = (np.array(list(x), F) if x else np.zeros(G * G, F) for x in (A, B)); vis = (A * (1 - k) + B * k).reshape(G, G); d = l - o; nr = np.cross(u, v); fc = abs(d @ nr) / np.linalg.norm(d) / np.linalg.norm(nr); al = float(np.clip((fc - .10) / .08, 0, 1))
        if al <= 0 or vis.max() < .05: continue
        Q = lambda e, h: pj([o - u * e + v * h, o + u * e + v * h, o + u * e - v * h, o - u * e - v * h]); q = Q(1.28, 1.28); x0, y0 = np.floor(q.min(0)).astype(int) - 2; x1, y1 = np.ceil(q.max(0)).astype(int) + 3
        if x0 < 1 or y0 < 1 or x1 > W - 1 or y1 > H - 1: continue
        w, h = x1 - x0, y1 - y0; B0 = I[y0:y1, x0:x1].astype(F)
        def wp(im, q): s = im.shape[0]; return cv2.resize(cv2.warpPerspective(im, cv2.getPerspectiveTransform(F([(0, 0), (s, 0), (s, s), (0, s)]), F((q - (x0, y0) + .5) * S)), (w * S, h * S), flags=1), (w, h), interpolation=cv2.INTER_AREA)
        s = pj([o + u * a_ + v * b_ for a_, b_ in ((-.9, -1.15), (0, -1.2), (.9, -1.15))]).round().astype(int); col = np.median([I[y, x] for x, y in s.clip(0, (W - 1, H - 1))], 0).astype(F)      # 띠 바로 아래의 차 색
        al *= float(np.clip((col[2] - col[0] - 12) / 25, 0, 1))      # 연기 · 창이 차를 덮으면 차 색이 안 보인다 → 그만큼 옅게
        if n_ > 553 and q[:, 0].min() < 790 and q[:, 1].min() < 780: al *= max(0., 1 - (n_ - 553) / 10)      # 마지막 A방면의 확대 창이 이 차를 덮으며 나타난다
        if al < .03: continue
        vm = wp(np.pad(vis.repeat(8, 0).repeat(8, 1), 0), Q(1.0, 1.0))[..., None]; vb = wp(np.pad(vis, 2, mode="edge").repeat(8, 0).repeat(8, 1), Q(1.33, 1.33))[..., None]
        if c["c"] != "cmd":
            m = np.zeros((128, 128), F); m[30:98, 3:125] = 1; m = wp(m, Q(1.25, 1.25))[..., None] * vb * al; B0 = B0 * (1 - m) + col * m
        L = wp(LG, Q(1, 1)) * vm; br = float(np.clip(col.max() / 205, .5, 1)); warm = F([.96, .98, 1.0]) * br
        I[y0:y1, x0:x1] = np.clip(B0 * (1 - L[..., 3:] / 255 * al) + L[..., :3] * warm * al, 0, 255); n += 1
    return n
def enc(W, H, fps, out, crf, rate, pre="slow"): return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "%dx%d" % (W, H), "-r", str(fps), "-i", "-", "-an", "-vf", "scale=" + BT, "-c:v", "libx264", "-preset", pre, "-crf", crf, "-maxrate", rate, "-bufsize", str(int(rate[:-1]) * 2) + "k", "-movflags", "+faststart"] + C7 + [out], stdin=subprocess.PIPE)
if __name__ == "__main__":
    P = json.load(open(sys.argv[1])); md = sys.argv[2]; T = sys.argv[-1]
    if md == "video":
        os.makedirs(T, exist_ok=True); v = cv2.VideoCapture(M + "command-v-orb21-b.mp4"); e = enc(1920, 1080, 30, M + "command-v-orb21-c.mp4", "22", "3000k"); n = d = 0
        while 1:
            ok, I = v.read()
            if not ok: break
            d += put(I, OP.deg(n / 30), P, n) > 0; e.stdin.write(I.tobytes()); n += 1
            if n % 22 == 1: cv2.imwrite(T + "/v%04d.png" % (n - 1), I)
        e.stdin.close(); assert e.wait() == 0; print("영상", n, "로고", d)
    if md == "poster":
        I = np.array(Image.open(M + "command-v-orb21-p-b.webp").convert("RGB"))[..., ::-1].copy(); print("표지", I.shape, put(I, 0., P)); Image.fromarray(I[..., ::-1]).save(M + "command-v-orb21-p-c.webp", quality=88, method=6)
    if md == "pics":
        H_, b = rd("command-orbit21-b.bin"); o = []; p = c = 0; f2 = []
        for g, L in H_["f"]:
            x = b[p:p + L]; p += L; I = np.array(Image.open(io.BytesIO(x)).convert("RGB"))[..., ::-1].copy()
            if put(I, g, P): q = io.BytesIO(); Image.fromarray(I[..., ::-1]).save(q, "WEBP", quality=74, method=5); x = q.getvalue(); c += 1
            o.append(x); f2.append([g, len(x)])
        H_["f"] = f2; h = json.dumps(H_, separators=(",", ":")).encode(); open(M + "command-orbit21-c.bin", "wb").write(struct.pack("<I", len(h)) + h + b"".join(o)); print("그림 묶음", len(o), "새로", c)
    if md == "fine":
        k, K = map(int, sys.argv[3].split("/")); os.makedirs(T, exist_ok=True); H_, b = rd("command-orbit21-fine-b.bin"); n = len(H_["f"]); A = [None] * n; p = 0; G = H_["gop"]
        for i in H_["o"]: L = H_["f"][i][1]; A[i] = b[p:p + L]; p += L
        for s0 in list(range(0, n, G))[k::K]:
            ids = list(range(s0, min(n, s0 + G))); t = T + "/%d" % s0; open(t + "a", "wb").write(b"".join(A[i] for i in ids)); R = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "h264", "-i", t + "a", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 900, 1600, 3).copy(); assert len(R) == len(ids)
            for j, i in enumerate(ids): put(R[j], H_["f"][i][0], P)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1600x900", "-r", "30", "-i", "-", "-vf", "scale=" + BT, "-c:v", "libx264", "-preset", "slow", "-profile:v", "main", "-level", "4.0", "-crf", "23", "-x264-params", "keyint=%d:min-keyint=%d:scenecut=0:bframes=0:ref=2:repeat-headers=1:aud=1" % (G, G)] + C7 + ["-f", "h264", t + "b"], input=R.tobytes(), check=True); os.remove(t + "a")
    if md == "join":
        H_, b = rd("command-orbit21-fine-b.bin"); n = len(H_["f"]); G = H_["gop"]; A = [None] * n
        for s0 in range(0, n, G):
            x = open(T + "/%db" % s0, "rb").read(); Q = []; i = 0
            while (i := x.find(b"\0\0\0\1\x09", i)) >= 0: Q.append(i); i += 5
            ids = range(s0, min(n, s0 + G)); assert len(Q) == len(ids)
            for i, a, z in zip(ids, Q, Q[1:] + [len(x)]): A[i] = x[a:z]
        H_["f"] = [[g, len(a)] for (g, _), a in zip(H_["f"], A)]; h = json.dumps(H_, separators=(",", ":")).encode(); open(M + "command-orbit21-fine-c.bin", "wb").write(struct.pack("<I", len(h)) + h + b"".join(A[i] for i in H_["o"])); print("영상 묶음", n)
    if md == "screens":
        import amb_vid as V; P = P["orb"]; v = cv2.VideoCapture(M + "firstin-v-floor-screens-a.mp4"); e = enc(1600, 1352, 15, M + "firstin-v-floor-screens-b.mp4", "21", "3000k"); n = 0; os.makedirs(T, exist_ok=True)
        X = (0, 4, 8, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48, 52, 56, 60, 64, 68, 72, 76, 80, 84, 88, 92, 96, 100, 104, 108); Y = (-91, -90, -88, -87, -85, -83, -81, -78, -76, -72, -68, -63, -54, -20, 21, 27, 31, 34, 36, 39, 41, 43, 44, 46, 48, 49, 50, 52)      # 화면 영상의 장 → 드론 영상의 장(그림 특징으로 맞춰 본 값)
        def lay(I, x, y, w, h, f, sx, tx, ty):
            r = [dict(a, q=((np.array(a["q"]) * (960, 540) * sx + (tx, ty)) / (w, h)).tolist()) for a in V.spots(P, f)]; J = I[y:y + h, x:x + w].copy(); k = []; V.put(J, r, P["G"], look=k); I[y:y + h, x:x + w] = J; return len(k)
        while 1:
            ok, I = v.read()
            if not ok: break
            f = float(np.interp(n, X, Y)) % 584; a = lay(I, 0, 0, 1600, 903, min(f, 583), 1.6738, 0, 0); b = lay(I, 805, 906, 795, 446, 455 + 13 * n / 107, .9467, -29.2, -64.1)
            if n % 12 == 0: cv2.imwrite(T + "/s%03d.png" % n, I); print(n, a, b)
            e.stdin.write(I.tobytes()); n += 1
        e.stdin.close(); assert e.wait() == 0
