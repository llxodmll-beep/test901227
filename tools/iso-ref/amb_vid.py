"""영상 속 구급차 문에 인천소방 로고를 얹는다(2027-01-02 사용자 요청). 자리는 amb_vid_pos.py(입체 동네의 카메라 · 구급차 자리 · 가려짐)가 장마다 구한 것을 쓰고, 지금 영상의 불 · 연기 · 이름표는 그대로 둔다.
  python3 tools/iso-ref/amb_vid.py <자리 json> <임시 폴더> [follow|arr|orbit|feed …]   → iso/t-firstin-v-<이름>-i.mp4 · -i-p.jpg. 원본 영상은 그대로"""
import os, sys, json, subprocess, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import inclogo as L
M = os.path.join(L.ISO, "..") + "/"; W, H = 1920, 1080; S = 6
V = {"follow": ("loop", "firstin-v-follow-e", 1), "arr": ("arr", "firstin-v-follow-arr-sim", 11), "orbit": ("orb", "firstin-v-orbit-sim", .2), "feed": ("feed", "firstin-v-view360-e", 11)}
INC = L.INC.astype(np.float32); INC = np.dstack([INC[..., :3] * INC[..., 3:] / 255, INC[..., 3]]); _h, _w = INC.shape[:2]
def shift(mode, f):
    """도착 영상은 멈출 때 화면이 왼쪽으로 120px 밀린다(post.py 와 같은 식)"""
    if mode != "arr": return 0
    q = min(1, max(0, (f / 30 - 8.4) / 2.8)); return -120 * q * q * (3 - 2 * q)
HUD = {"feed": [("o", .885, .831, .145), ("r", 0, 0, .28, .20)]}      # 영상 위에 얹힌 나침반(가운데 · 반지름, 너비 비율) · 이름표 네모 — 로고가 그 위로 올라오지 않게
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
        al = lg[..., 3:] / 255; B = I[Y0:Y1, X0:X1].astype(np.float32); c = al[..., 0] > .5
        if c.sum() < 6: continue
        t = min(1, max(.42, float(np.median(B.max(2)[c])) / 232)); tint = np.float32([1.04, .97, .99]) * min(1, t * 1.12); a_ = min(1, (a["fc"] - .12) / .06)
        I[Y0:Y1, X0:X1] = np.clip(B * (1 - al * a_) + lg[..., :3] * tint * a_, 0, 255); look is not None and look.append((Q, t))
    return I
def stills(J):
    """그 영상에서 뽑은 정지 그림 다섯 장도 같은 자리에. 몇 번째 장인지는 영상과 견줘 찾는다(도착 뒤 되풀이 그림은 도착 영상의 마지막 자리)"""
    from PIL import Image
    for src, k in (("firstin-v-follow-e.jpg", "follow"), ("firstin-v-follow-arr-sim.webp", "arr"), ("firstin-v-orbit-sim.webp", "orbit"), ("firstin-v-arrloop-sim.jpg", "arr"), ("firstin-g-arrend-c.jpg", "arr")):
        md, vs, _ = V[k]; I = np.array(Image.open(M + src).convert("RGB"))[..., ::-1].copy(); g = cv2.resize(I, (320, 180), interpolation=3).astype(np.float32); v = cv2.VideoCapture(M + vs + ".mp4"); b = (1e9, 0); n = 0
        while True:
            ok, F = v.read()
            if not ok: break
            d = float(np.abs(cv2.resize(F, (320, 180), interpolation=3) - g).mean()); b = min(b, (d, n)); n += 1
        f = min(b[1], J[md]["n"] - 1); put(I, J[md]["f"][str(f)], J[md]["G"], shift(md, b[1]), look=[]); o = M + "iso/" + src.rsplit(".", 1)[0] + "-i.webp"; Image.fromarray(I[..., ::-1]).save(o, quality=90, method=6); print(src, "장", b[1], "차이 %.2f" % b[0])
        # 칸용 작은 판: 지금 쓰는 작은 판과 같은 자리로 자른다
        t_ = next(p for p in (M + "iso/t-" + src, ) if os.path.exists(p)); w, h = Image.open(t_).size; old = np.float32(Image.open(t_).convert("RGB")); im = Image.fromarray(I[..., ::-1]); z = max(w / W, h / H); cw, ch = w / z, h / z
        cut = lambda x: im.resize((w, h), Image.LANCZOS, box=(x, (H - ch) / 2, x + cw, (H - ch) / 2 + ch)); xs = sorted({(W - cw) * u / 20 for u in range(21)}); x = min(xs, key=lambda x: np.abs(np.float32(cut(x)) - old).mean()); os.remove(o)
        cut(x).save(M + "iso/t-" + src.rsplit(".", 1)[0] + "-i.webp", quality=88, method=6); print("   자른 자리", round(x), (w, h), "차이 %.2f" % np.abs(np.float32(cut(x)) - old).mean())
if __name__ == "__main__":
    J = json.load(open(sys.argv[1])); T = sys.argv[2]; os.makedirs(T, exist_ok=True)
    for k in sys.argv[3:] or V:
        md, src, at = V[k]; P = J[md]; v = cv2.VideoCapture(M + src + ".mp4"); o = M + "iso/t-%s-i" % src; n = d = 0; fw, fh, fps = int(v.get(3)), int(v.get(4)), subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", M + src + ".mp4"], capture_output=True, text=True).stdout.strip()
        e = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "%dx%d" % (fw, fh), "-r", fps, "-i", "-", "-an", "-vf", "scale=960:-2:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p", "-r", "24", "-c:v", "libx264", "-preset", "slow", "-crf", "30", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", o + ".mp4"], stdin=subprocess.PIPE)
        while True:
            ok, I = v.read()
            if not ok: break
            f = min(n, P["n"] - 1); lk = []; I = put(I, P["f"].get(str(f)), P["G"], shift(md, n), look=lk, hud=list(HUD.get(md, ())) + [("r", 0, .8, .45, 1)] * (md == "feed" and n > 148)); d += bool(lk)
            if n % 15 == 0: cv2.imwrite("%s/%s_%04d.png" % (T, k, n), I); json.dump([q.tolist() for q, _ in lk], open("%s/%s_%04d.json" % (T, k, n), "w"))
            e.stdin.write(I.tobytes()); n += 1
        e.stdin.close(); assert e.wait() == 0
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(at), "-i", o + ".mp4", "-frames:v", "1", "-q:v", "3", o + "-p.jpg"], check=True); print(k, n, "장 · 로고", d, "장", os.path.getsize(o + ".mp4") // 1024, "KB")
    if not sys.argv[3:]: stills(J)
