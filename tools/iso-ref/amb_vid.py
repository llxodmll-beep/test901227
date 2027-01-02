"""영상 속 구급차 · 펌프차 · 물탱크차 · 사다리차 앞문에 인천소방 로고를 얹는다(2027-01-02 사용자 요청: 구급차 → 이어서 소방차와 선착대장 교안의 원본 영상까지). 자리는 amb_vid_pos.py(입체 동네의 카메라 · 구급차 자리 · 가려짐)가 장마다 구한 것을 쓰고, 지금 영상의 불 · 연기 · 이름표는 그대로 둔다.
  python3 tools/iso-ref/amb_vid.py <자리 json> <임시 폴더> [follow|arr|arrloop|orbit|feed …]   → media/firstin-v-<이름>-i.mp4(선착대장 교안, 원래 크기) + iso/t-firstin-v-<이름>-i2.mp4 · -i2-p.jpg(미니어처 교안 칸)
  python3 tools/iso-ref/amb_vid.py <자리 json> stills   → 정지 그림 · 표지 그림
  python3 tools/iso-ref/amb_vid.py <자리 json> pack     → 끌어 돌려 보기 묶음 firstin-orbit-g2.bin(그림) · -i2.bin(12장씩 끊은 영상). 그림은 로고가 들어가는 장만, 영상은 형식이 섞이지 않게 모두 새로 누른다
원본은 지우지 않는다"""
import os, sys, json, subprocess, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import inclogo as L
M = os.path.join(L.ISO, "..") + "/"; W, H = 1920, 1080; S = 6
V = {"arrloop": ("arr", "firstin-v-arrloop-sim", 1), "follow": ("loop", "firstin-v-follow-e", 1), "arr": ("arr", "firstin-v-follow-arr-sim", 11), "orbit": ("orb", "firstin-v-orbit-sim", .2), "feed": ("feed", "firstin-v-view360-e", 11)}
INC = L.INC.astype(np.float32); INC = np.dstack([INC[..., :3] * INC[..., 3:] / 255, INC[..., 3]]); _h, _w = INC.shape[:2]
def shift(mode, f):
    """도착 영상은 멈출 때 화면이 왼쪽으로 120px 밀린다(post.py 와 같은 식)"""
    if mode != "arr": return 0
    q = min(1, max(0, (f / 30 - 8.4) / 2.8)); return -120 * q * q * (3 - 2 * q)
HUD = {"orb": [("o", 1706 / 1920, 268 / 1080, 184 / 1920), ("r", 0, .12, .46, .25)], "feed": [("o", .885, .831, .145), ("r", 0, 0, .28, .20)]}      # 영상 위에 얹힌 나침반(가운데 · 반지름, 너비 비율) · 이름표 네모 — 로고가 그 위로 올라오지 않게
def put(I, r, G, dx=0, dy=0, look=None, hud=()):
    """한 장에 로고를 얹는다. 밝기는 바로 밑 문의 밝기를 따른다"""
    for a in r or []:
        if not a or a["fc"] < .12: continue
        Q = np.float32(a["q"]) * (I.shape[1], I.shape[0]) + (dx, dy); x0, y0 = np.floor(Q.min(0)).astype(int) - 3; x1, y1 = np.ceil(Q.max(0)).astype(int) + 3; X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(I.shape[1], x1), min(I.shape[0], y1)
        if X1 - X0 < 4 or Y1 - Y0 < 4: continue
        w, h = x1 - x0, y1 - y0; q = (Q - (x0, y0)) * S; dst = lambda im, sw, sh, fl: cv2.warpPerspective(im, cv2.getPerspectiveTransform(np.float32([(0, 0), (sw, 0), (sw, sh), (0, sh)]), np.float32(q)), (w * S, h * S), flags=fl)
        k = max(1., _w / (np.linalg.norm(q[1] - q[0]) + 1) / 2); lg = dst(cv2.GaussianBlur(INC, (0, 0), k * .5) if k > 1.2 else INC, _w, _h, 1)
        v = np.array(list(a["vis"]), np.float32).reshape(G, G); m = dst(np.pad(v, 0), G, G, 1)[..., None]; lg = cv2.GaussianBlur(cv2.resize(lg * m, (w, h), interpolation=cv2.INTER_AREA), (0, 0), .35)[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
        if hud:
            yy, xx = np.mgrid[Y0:Y1, X0:X1].astype(np.float32); iw, ih = I.shape[1], I.shape[0]; ok_ = np.ones(xx.shape, np.float32)
            for h_ in hud: ok_ *= 1 - ((np.hypot(xx - h_[1] * iw, yy - h_[2] * ih) < h_[3] * iw) if h_[0] == "o" else ((xx >= h_[1] * iw) & (xx <= h_[3] * iw) & (yy >= h_[2] * ih) & (yy <= h_[4] * ih)))
            lg = lg * ok_[..., None]
        B = I[Y0:Y1, X0:X1].astype(np.float32); nv = (np.abs(B - (38, 17, 10)).max(2) < 15).astype(np.uint8)      # 차 이름표(남색 판)가 문을 덮은 자리는 비운다
        if a.get("c") != "amb" and nv.mean() > .12: nv = cv2.morphologyEx(nv, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); lg = lg * (1 - cv2.GaussianBlur(nv.astype(np.float32), (0, 0), .7))[..., None]
        al = lg[..., 3:] / 255; c = al[..., 0] > .5
        if c.sum() < 6: continue
        t = min(1, max(.42, float(np.median(B.max(2)[c])) / 232)); tint = np.float32([1.04, .97, .99]) * min(1, t * 1.12); a_ = min(1, (a["fc"] - .12) / .06); F_ = np.median(B[c], 0); amb = a.get("c") == "amb"; inset = I.shape[1] == 1920 and "c" in a and a.get("box") and Q[:, 0].min() < 800 and Q[:, 1].max() > 480
        # 확대 창 · 짙은 연기가 차를 덮으면 차 색이 안 보인다 → 로고도 그만큼 옅게
        if inset: a_ *= float(np.clip(((F_[1] if amb else F_[2]) - F_[0] - 25) / 20, 0, 1))
        elif not amb: a_ *= float(np.clip((F_[2] - F_[0]) / 12, 0, 1))
        if a_ < .02: continue
        I[Y0:Y1, X0:X1] = np.clip(B * (1 - al * a_) + lg[..., :3] * tint * a_, 0, 255); look is not None and look.append((Q, t))
    return I
def spots(P, x):
    """x 번째 장(소수 가능)의 자리 — 앞뒤 장 사이를 잇는다"""
    i = min(int(x), P["n"] - 1); u = x - i; A = P["f"].get(str(i), []); B = {(a["c"], a["s"], k): a for k, a in enumerate(P["f"].get(str(min(i + 1, P["n"] - 1)), []))} if u > .01 else {}; r = []
    for a in A:
        b = min((b for (c, s_, _), b in B.items() if (c, s_) == (a["c"], a["s"])), key=lambda b: np.abs(np.float32(b["q"]) - a["q"]).max(), default=None)
        if b is not None and np.abs(np.float32(b["q"]) - a["q"]).max() < .06: a = dict(a, q=(np.float64(a["q"]) * (1 - u) + np.float64(b["q"]) * u).tolist(), fc=a["fc"] * (1 - u) + b["fc"] * u, vis=a["vis"] if u < .5 else b["vis"])
        r.append(a)
    return r
def look(k, n, P):      # 영상 k 의 n 번째 장 → (자리, 옆으로 민 값, 가리는 것)
    md = V[k][0]; n_ = 10 ** 6 if k == "arrloop" else n; return [dict(a, box=k == "orbit") for a in P["f"].get(str(min(n_, P["n"] - 1))) or []], shift(md, n_), list(HUD.get(md, ())) + [("r", 0, .8, .45, 1)] * (md == "feed" and n > 148)
def which(src, k):
    v = cv2.VideoCapture(M + V[k][1] + ".mp4"); g = None; b = (1e9, 0); n = 0
    from PIL import Image
    I = np.array(Image.open(src).convert("RGB"))[..., ::-1].copy(); g = cv2.resize(I, (320, 180), interpolation=3).astype(np.float32)
    while True:
        ok, F = v.read()
        if not ok: return I, b[1], b[0]
        b = min(b, (float(np.abs(cv2.resize(F, (320, 180), interpolation=3) - g).mean()), n)); n += 1
def stills(J):
    """그 영상에서 뽑은 정지 그림 · 표지 그림도 같은 자리에. 몇 번째 장인지는 영상과 견줘 찾는다"""
    from PIL import Image
    for src, k, big in (("firstin-v-follow-e.jpg", "follow", 0), ("firstin-v-follow-e-k.webp", "follow", 1), ("firstin-v-follow-arr-sim.webp", "arr", 2), ("firstin-v-orbit-sim.webp", "orbit", 2), ("firstin-v-arrloop-sim.jpg", "arrloop", 2), ("firstin-g-arrend-c.jpg", "arr", 0)):      # big: 0 = 미니어처 칸만 · 1 = 선착대장 표지만 · 2 = 둘 다
        I, n, d = which(M + src, k); r, dx, hud = look(k, n, J[V[k][0]]); lk = []; put(I, r, J[V[k][0]]["G"], dx, look=lk, hud=hud); im = Image.fromarray(I[..., ::-1]); W_, H_ = im.size; print(src, "장", n, "차이 %.2f" % d, "로고", len(lk))
        if big: im.save(M + src.rsplit(".", 1)[0] + "-i.webp", quality=88, method=6)
        if big == 1: continue
        old = np.float32(Image.open(M + "iso/t-" + src).convert("RGB")); h, w = old.shape[:2]; z = max(w / W_, h / H_); cw, ch = w / z, h / z      # 칸용 작은 판: 지금 쓰는 작은 판과 같은 자리로 자른다
        cut = lambda x: im.resize((w, h), Image.LANCZOS, box=(x, (H_ - ch) / 2, x + cw, (H_ - ch) / 2 + ch)); x = min(((W_ - cw) * u / 20 for u in range(21)), key=lambda x: np.abs(np.float32(cut(x)) - old).mean()); cut(x).save(M + "iso/t-" + src.rsplit(".", 1)[0] + "-i2.webp", quality=88, method=6); print("   자른 자리", round(x), (w, h), "차이 %.2f" % np.abs(np.float32(cut(x)) - old).mean())
def pack(J):
    import struct, io, tempfile; from PIL import Image
    sys.path.insert(0, os.path.join(HERE, "..", "firstin-deck", "town")); import orbpath
    P = J["orb"]; D = np.maximum.accumulate([orbpath.deg(n / 30) for n in range(P["n"])]); fr = lambda g: float(np.interp(g, D, np.arange(P["n"])))
    def rd(f): b = open(M + f, "rb").read(); h = struct.unpack("<I", b[:4])[0]; return json.loads(b[4:4 + h]), b[4 + h:]
    def add(I, g): lk = []; return put(I, spots(P, fr(g)), P["G"], look=lk, hud=HUD["orb"]), len(lk)
    H_, b = rd("firstin-orbit-g.bin"); o = []; p = c = 0; f2 = []
    for g, L in H_["f"]:
        x = b[p:p + L]; p += L; I, k = add(np.array(Image.open(io.BytesIO(x)).convert("RGB"))[..., ::-1].copy(), g)
        if k: q = io.BytesIO(); Image.fromarray(I[..., ::-1]).save(q, "WEBP", quality=72, method=6); x = q.getvalue(); c += 1
        o.append(x); f2.append([g, len(x)])
    H_["f"] = f2; h = json.dumps(H_, separators=(",", ":")).encode(); open(M + "firstin-orbit-g2.bin", "wb").write(struct.pack("<I", len(h)) + h + b"".join(o)); print("그림 묶음", len(o), "새로", c, os.path.getsize(M + "firstin-orbit-g2.bin") // 1024, "KB")
    H_, b = rd("firstin-orbit-i.bin"); n = len(H_["f"]); A = [None] * n; p = 0; G = H_["gop"]; c = 0
    for i in H_["o"]: L = H_["f"][i][1]; A[i] = b[p:p + L]; p += L
    T = tempfile.mkdtemp()
    for s0 in range(0, n, G):
        ids = list(range(s0, min(n, s0 + G))); open(T + "/a.h264", "wb").write(b"".join(A[i] for i in ids)); raw = subprocess.run(["ffmpeg", "-v", "error", "-i", T + "/a.h264", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout; F = np.frombuffer(raw, np.uint8).reshape(-1, 900, 1600, 3).copy(); assert len(F) == len(ids); k = 0
        for j, i in enumerate(ids): F[j], q = add(F[j], H_["f"][i][0]); k += q
        e = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1600x900", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv", "-c:v", "libx264", "-preset", "slow", "-profile:v", "main", "-level", "4.0", "-crf", "23", "-x264-params", "keyint=%d:min-keyint=%d:scenecut=0:bframes=0:ref=2:repeat-headers=1:aud=1" % (G, G), "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", T + "/b.h264"], input=F.tobytes(), check=True)
        x = open(T + "/b.h264", "rb").read(); Q = []; i = 0
        while (i := x.find(b"\0\0\0\1\x09", i)) >= 0: Q.append(i); i += 5
        assert len(Q) == len(ids)
        for i, a, z in zip(ids, Q, Q[1:] + [len(x)]): A[i] = x[a:z]
        c += 1
    H_["f"] = [[g, len(a)] for (g, _), a in zip(H_["f"], A)]; h = json.dumps(H_, separators=(",", ":")).encode(); open(M + "firstin-orbit-i2.bin", "wb").write(struct.pack("<I", len(h)) + h + b"".join(A[i] for i in H_["o"])); print("영상 묶음", n, "새로", c, "/", -(-n // G), os.path.getsize(M + "firstin-orbit-i2.bin") // 1024, "KB")
CV_ = ["-pix_fmt", "yuv420p", "-c:v", "libx264", "-preset", "slow", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart"]; BT = "out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv"
if __name__ == "__main__":
    J = json.load(open(sys.argv[1]))
    if sys.argv[2] in ("stills", "pack"): globals()[sys.argv[2]](J); sys.exit()
    T = sys.argv[2]; os.makedirs(T, exist_ok=True)
    for k in sys.argv[3:] or V:
        md, src, at = V[k]; P = J[md]; v = cv2.VideoCapture(M + src + ".mp4"); o = M + "iso/t-%s-i2" % src; n = d = 0; fw, fh, fps = int(v.get(3)), int(v.get(4)), subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", M + src + ".mp4"], capture_output=True, text=True).stdout.strip()
        small = [] if k == "arrloop" else ["-vf", "scale=960:-2:flags=lanczos:" + BT, "-r", "24", "-crf", "30"] + CV_ + [o + ".mp4"]
        e = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "%dx%d" % (fw, fh), "-r", fps, "-i", "-", "-an", "-vf", "scale=" + BT, "-crf", "21", "-maxrate", "3000k", "-bufsize", "6000k"] + CV_ + [M + src + "-i.mp4"] + small, stdin=subprocess.PIPE)
        while True:
            ok, I = v.read()
            if not ok: break
            r, dx, hud = look(k, n, P); lk = []; I = put(I, r, P["G"], dx, look=lk, hud=hud); d += bool(lk)
            if n % 15 == 0: cv2.imwrite("%s/%s_%04d.png" % (T, k, n), I); json.dump([q.tolist() for q, _ in lk], open("%s/%s_%04d.json" % (T, k, n), "w"))
            e.stdin.write(I.tobytes()); n += 1
        e.stdin.close(); assert e.wait() == 0; print(k, n, "장 · 로고", d, "장", os.path.getsize(M + src + ".mp4") // 1024, "→", os.path.getsize(M + src + "-i.mp4") // 1024, "KB")
        if small: subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(at), "-i", o + ".mp4", "-frames:v", "1", "-q:v", "3", o + "-p.jpg"], check=True)
