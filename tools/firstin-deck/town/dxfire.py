"""21 · 22쪽 작은 칸의 불꽃 · 연기 · 구조대상자를 움직이는 고화질 장면으로(2026-12-28 사용자 요청 「AI 영상 효과처럼 움직이는 불꽃 연기」 · 「인명피해 화질 개선」).
town.py 를 SHOT=[자리, 보는 곳, 렌즈] · CLEAN=1 로 한 장 그린 폴더(arr_0374)를 바탕으로, arr_post.py 의 불 · 사람 · 연기를 얹어 반복 영상을 만든다.
쓰는 법: python3 dxfire.py <그림 폴더> <나올 폴더> <가운데 x> [시작 끝]   → e0000.jpg …(1200×938, 이음매 없이 120장 = 4초)"""
import sys, os, numpy as np, cv2; HERE_ = os.path.dirname(os.path.abspath(__file__)); D_, O_, CX = sys.argv[1], sys.argv[2], int(sys.argv[3]); R0, R1 = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 120); os.makedirs(O_, exist_ok=True)
sys.argv = ['arr_post.py', D_, O_ + '/_w%d' % R0, '0', '0']; __file__ = HERE_ + '/arr_post.py'; _s = open(__file__, encoding='utf8').read().split("if __name__ == '__main__'")[0]; assert '[.02, .16, .34]' in _s; 
def rep(a, b):
    global _s; assert _s.count(a) == 1, a; _s = _s.replace(a, b)
rep('[.02, .16, .34]', '[-.34, -.27, -.13]'); rep('W4, W3 = (-3.37, -1.80, 10.07, 11.35)', 'W4, W3 = (-3.42, -1.79, 9.975, 11.365)'); rep('(-2.62, -4.86, 10.10)', '(-2.62, -4.86, 9.885)')      # 창 구멍을 창틀에 맞추고, 몸이 뜨지 않게 창턱까지 내린다
rep("a = a * (1 - w_[..., 3:] / 255) + w_[..., :3]\n", "w_ = w_ * sill(j, X, s_); sf = area(quad(j, (-3.46, -3.38, 9.975, 11.365), -4.66)); a = a * (1 - sf) + np.float32([196, 190, 200]) * sf; a = a * (1 - w_[..., 3:] / 255) + w_[..., :3]\n")
def sill(j, X, s_):      # 창턱 아래로는 짚은 손만 보인다
    l, r_ = quad(j, W4)[3], quad(j, W4)[2]; x = np.arange(W, dtype=np.float32); y = l[1] + (r_[1] - l[1]) * (x - l[0]) / (r_[0] - l[0]); m = np.clip(y[None] - np.arange(H, dtype=np.float32)[:, None] + 1, 0, 1); return np.maximum(m, (x < X + HAND * s_)[None].astype(np.float32))[..., None]
HAND = -55
exec(_s)
LOOP, XF_ = 120, 30
def bloom(b):      # 가까운 그림에서는 불빛 번짐을 빼고, 노랗게 날아간 벽을 주황빛 불그림자로 눌러 준다
    a = np.asarray(Image.open(b).convert('RGB')).astype(np.float32) / 255; w = np.clip((a[..., 0] - .80) / .2, 0, 1) * np.clip((a[..., 1] - a[..., 2] + .06) / .16, 0, 1) * np.clip((a[..., 1] - .55) / .3, 0, 1); j = json.load(open(b[:-4] + '.json')); q = quad(j, (-5.05, 1.2, 4.2, 10.0)); m = area(q, 40)[..., 0]
    w = cv2.GaussianBlur(w * m, (0, 0), 3)[..., None]; g = a.mean(2, keepdims=True); return Image.fromarray((np.clip(a * (1 - w) + (g ** 1.9 * np.float32([1.02, .74, .60])) * w, 0, 1) * 255).astype(np.uint8))
W3 = (-4.12, -1.80, 7.0, 8.42); MF = lambda j: np.clip(area(quad(j, W3)) + area(quad(j, (-4.05, -1.84, 8.36, 9.0), -4.9), 2.2), 0, 1)      # 가까운 그림에서는 3층 창 전체가 탄다(왼쪽 유리칸까지)
# 가까이서 보면 연기가 옆으로 빨리 빠지며 끊겨 보인다 → 3층 창 윗변 오른쪽에서 나와 곧게 이어 오르게
puff.path = lambda a: ((-2.0 + 1.05 * (1 - math.exp(-a / .30)) + .55 * a, -4.80 - .35 * (1 - math.exp(-a / .45)) - .10 * a, 8.30 + 2.9 * a - .30 * (1 - math.exp(-a / .3))), .34 + .52 * a ** .8)
def shot(q):
    a, _ = frame(N + q, False); a = np.asarray(a); x0 = max(0, min(W - 1381, CX - 120 - 690)); return cv2.resize(a[:, x0:x0 + 1381], (1200, 938), interpolation=cv2.INTER_AREA)
for q in range(R0, R1):
    a = shot(q + XF_).astype(np.float32)
    if q >= LOOP - XF_: u = ease((q - LOOP + XF_ + 1) / (XF_ + 1)); a = a * (1 - u) + shot(q + XF_ - LOOP).astype(np.float32) * u      # 끝을 처음과 겹쳐 이음매 없이
    Image.fromarray(a.astype(np.uint8)).save('%s/e%04d.jpg' % (O_, q), quality=95)
