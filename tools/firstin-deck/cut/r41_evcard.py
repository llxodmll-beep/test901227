"""9쪽 「돌발 상황」의 전기차(2026-12-27 사용자 요청 「중간에 불길이 끊겨 있어」): 현장용 조각(s-evfire)은 전봇대 자리를 비워 둔 것이라 끊겨 보였다 → 전봇대 없이 차 · 불길 · 연기를 한 장으로 다시 만든다. 3초 되풀이.
    python3 r41_evcard.py <판>   → firstin-s-evcard-<판>.webp · 날씬한 무전기 firstin-s-how-radio-<판>.webp"""
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from r20_ev import *
def one(i):
    t = i / N; o = np.zeros((H, W, 4), np.float32); g0 = cv2.GaussianBlur(sh, (0, 0), 9) * .5; o[..., 3] = g0      # 바닥 그늘
    smoke(o, t, False); fl = .85 + .15 * np.sin(6.283 * t * 5); g = np.clip((np.mgrid[0:H, 0:W][0] / K - OY - 120) / 330, 0, 1)[..., None] * fl
    c = car[..., :3] / 255; c = np.clip(c * np.float32([.80, .78, .92]) * (1 - .2 * g) + c * np.float32([1., .42, .10]) * g * .5, 0, 1) * 255; o[..., :3] = o[..., :3] * (1 - CA[..., None]) + c * CA[..., None]; o[..., 3] = o[..., 3] * (1 - CA) + CA
    smoke(o, t, True); fire(o, i); o = o[LC[1]:LC[3], LC[0]:LC[2]]; h, w = o.shape[:2]; y, x = np.mgrid[:h, :w].astype(np.float32); e = np.clip(np.minimum(np.minimum(x / 46, (w - 1 - x) / (30 + 150 * np.clip(1 - y / (h * .5), 0, 1))), np.minimum(y / 170, (h - 1 - y) / 26)), 0, 1); o = o * (e * e * (3 - 2 * e))[..., None]
    o = cv2.resize(o, (440, 370), interpolation=cv2.INTER_AREA); a = o[..., 3:]; return np.dstack([np.where(a > 1e-3, o[..., :3] / np.maximum(a, 1e-3), 0).clip(0, 255), a * 255]).clip(0, 255).astype(np.uint8)
if __name__ == '__main__':
    V = sys.argv[1]
    with ProcessPoolExecutor(3) as P: f = [Image.fromarray(q) for q in P.map(one, range(N))]
    f[0].save(M + 's-evcard-%s.webp' % V, save_all=True, append_images=f[1:], duration=50, loop=0, quality=56, method=4); print(f[0].size, os.path.getsize(M + 's-evcard-%s.webp' % V) // 1024, 'KB')
    r = Image.open(M + 's-how-radio.webp').convert('RGBA'); r = r.resize((round(r.width * .84), r.height), Image.LANCZOS); r = r.rotate(-72, Image.BICUBIC, expand=True); r = r.crop(r.getbbox()); r.save(M + 's-how-radio-%s.webp' % V, quality=92); print(r.size)
