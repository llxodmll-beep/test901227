# 40쪽 드론 영상송출 새 판(2026-12-26 사용자 요청 "디테일 올릴수있어? 펌프차가 움직이는거 같구, 의료소랑 대기하는 대원들 지휘관이 영상보는 모습도 보이게"):
#   입체 동네(town/town.py feed)에서 뽑은 장면에 방면 이름 · 도는 자리 표시를 얹어 묶는다. 도는 때는 예전 r3_view360.py · orbit2.py 와 같다.
#   python3 r31_feed.py <feed_*.jpg 폴더> → firstin-s-view360-b.webp(한 번) · firstin-s-mon-c.webp(모니터, 한 번) · firstin-s-monl-c.webp(모니터, 되풀이)  ·  끝에 test <파일> 을 주면 견본만
import sys, os, glob
SRC = sys.argv[1]; TST = sys.argv[3] if len(sys.argv) > 3 else ''; OUTM = sys.argv[2:3]; A_ = sys.argv; sys.argv = ['x']; _s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r3_view360.py'), encoding='utf-8').read(); exec(compile(_s[:_s.index("if __name__ == '__main__':")], 'r3', 'exec'))
import json; sys.path.insert(0, 'tools/firstin-deck/town'); import puff
FP = 15; F_ = sorted(glob.glob(SRC + '/feed_*.jpg'))
def one(p):
    t = int(p[-8:-4]) / FP; b = cv2.imread(p)
    if os.path.exists(p[:-4] + '.npz') and 'out' not in OUTM:      # 연기 없이 그린 장(CLEAN=1)에는 25쪽과 같은 입체 연기 · 그을음을 얹는다
        j = json.load(open(p[:-4] + '.json')); z = np.load(p[:-4] + '.npz')['z'].astype(np.float32); b = puff.add(puff.soot(b, z, j['loc'], j['rot'], j['lens']), z, j['loc'], j['rot'], j['lens'], t + 9)
    h = b.shape[0]; k = min(b.shape[1] / W, h / H); cw, ch = int(W * k), int(H * k); x, y = (b.shape[1] - cw) // 2, (h - ch) // 2; b = cv2.resize(b[y:y + ch, x:x + cw], (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)
    g = cv2.GaussianBlur(b, (0, 0), 1.1); b = (b + (b - g) * .55).clip(0, 255); b = 255 * (b / 255) ** .90      # 작은 화면에서도 또렷하게
    return hud(b, t, cam(t)[2])
if __name__ == '__main__':
    cv2.setNumThreads(1)
    if TST:
        L = [one(p) for p in F_]; n = min(3, len(L)); o = Image.new('RGB', (W * n, H * ((len(L) + n - 1) // n) + 400)); [o.paste(x, (i % n * W, i // n * H)) for i, x in enumerate(L)]; m = onmon(L[len(L) // 2], *monitor()); o.paste(m, (0, o.height - 400), m); o.save(TST, quality=90); raise SystemExit
    if 'out' in OUTM:      # 불이 꺼진 뒤(45 · 47쪽): A방면 앞을 천천히 오가는 되풀이 — town.py feed 를 FEEDOUT=1 로 122~147장
        L = [one(p) for p in F_]; mo = monitor(); ms = [onmon(x, *mo) for x in L + L[-2:0:-1]]; ms[0].save(M + 's-monl3-d.webp', save_all=True, append_images=ms[1:], duration=130, loop=0, quality=70, method=4); print('monl3-d', len(ms)); raise SystemExit
    assert len(F_) >= 188, len(F_)
    with mp.Pool(3) as po: L = po.map(one, F_, 8)
    sv = lambda n, L, loop, q: (L[0].save(M + 's-%s.webp' % n, save_all=True, append_images=L[1:], duration=round(1000 / FP), loop=loop, quality=q, method=4), print(n, len(L), L[0].size, os.path.getsize(M + 's-%s.webp' % n) // 1024, 'KB'))
    mo = monitor(); sv('view360-c', L, 1, 68); ms = [onmon(x, *mo) for x in L]; sv('mon-d', ms, 1, 66); sv('monl-d', ms[int(T1 * FP):], 0, 62)
