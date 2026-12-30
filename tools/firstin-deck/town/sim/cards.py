"""불이 화면을 채우는 작은 카드(급격한 연소 확대 · 연소 형태 급변)와 전기차 확대 카드(2026-12-30). 바탕 = 28쪽 거실(v-door10-l0), 불 = 계산한 거실 불.
  python3 cards.py <room 계산> <나올 폴더>"""
import sys, os, glob, numpy as np, cv2, firecut
from PIL import Image
F = np.float32; c_ = lambda a: np.clip(a, 0, 1); M_ = os.environ.get('MEDIA', '../wt/taestep/media/') + 'firstin-'; firecut.L_ = sorted(glob.glob(sys.argv[1] + '/f*.npz')); C = dict(firecut.SC['room'], w=1700); q_ = firecut.out(firecut.draw('room', C, 104), C).astype(F) / 255
base = np.asarray(Image.open(M_ + 'v-door10-l0.webp').convert('RGB'))[..., ::-1].astype(F) / 255
hs = cv2.cvtColor((base * 255).astype(np.uint8), 40); m = ((hs[..., 0] < 32) & (hs[..., 1] > 170) & (hs[..., 2] > 170)).astype(np.uint8); m[:590] = 0; m[748:] = 0; m[:, 385:] = 0; m[:, :170] = 0; m[620:700, 195:250] = 0; clean = cv2.inpaint((base * 255).astype(np.uint8), cv2.dilate(m, np.ones((11, 11), np.uint8)), 7, cv2.INPAINT_TELEA).astype(F) / 255
def card(n, W, H, x0, y0, w, big, bt=880):
    b = (x0, y0); z = W / w * 1.; h = H / z; im = cv2.warpAffine(clean if big else base, F([[z, 0, -x0 * z], [0, z, -y0 * z]]), (W, H), flags=cv2.INTER_CUBIC); v, u = np.mgrid[0:H, 0:W].astype(F); u, v = u / z + x0, v / z + y0
    if big:      # 거실 불을 방 너비에 맞춰 크게
        im = im + np.exp(-((u - 320) / 320) ** 2 - ((v - 800) / 200) ** 2)[..., None] * F([.01, .10, .26]) * (.35 + im); al = q_[..., 3:]; k = 930 / q_.shape[1] * z
        r = cv2.warpAffine(np.dstack([q_[..., :3] * al, al]), F([[k, 0, (-30 - x0) * z], [0, k, (bt - y0) * z - k * q_.shape[0]]]), (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); im = im * (1 - r[..., 3:]) + r[..., :3]
    Image.fromarray((c_(im) * 255).round().astype(np.uint8)[..., ::-1]).save('%s/firstin-s-dx-%s-w.webp' % (sys.argv[2], n), quality=88, method=6)
card('ball-ga', 724, 510, 30, 430, 586, 1); card('ball-ia', 1100, 564, 30, 500, 586, 1, 868); card('ball-ta', 598, 260, 30, 545, 586, 1, 862); card('hot-ga', 724, 510, 90, 480, 440, 0); card('hot-ta', 598, 260, 90, 545, 440, 0)
s = Image.open(M_ + 's-dx-smoke-ta.webp'); s = s.convert('RGB').crop((200, 0, 600, 400)).resize((420, 420), 3); s.save(sys.argv[2] + '/firstin-s-dx-fire-sb-w.webp', quality=88)
