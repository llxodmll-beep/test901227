"""지휘관 조각의 파란 헬멧 → 청록(2026-12-28 밤 업그레이드). 18쪽 「청록 헬멧 = 현장지휘관(나)」 · 레퍼런스 교안의 기준과 맞춘다.
모양 · 움직임 · 장면 시간은 그대로 두고 헬멧 껍데기 색만 바꾼다. 34쪽 확대 그림은 테 둘린 옛 헬멧이라 같은 지휘관의 헬멧 · 목 가리개를 얹는다. 원본은 남긴다.
  python3 tools/firstin-deck/cut/r52_teal.py"""
import cv2, numpy as np
from PIL import Image, ImageSequence
M = 'taestep/media/firstin-s-'
def teal(a, y1, x0=0):
    """a = RGBA, y1 = 헬멧 아래 끝(그 밑은 건드리지 않는다)"""
    h = cv2.cvtColor(a[..., :3], cv2.COLOR_RGB2HSV).astype(np.float32); hu, sa, va = h[..., 0], h[..., 1], h[..., 2]
    k = np.clip((sa - 55) / 45, 0, 1) * ((hu > 92) & (hu < 118)); k[y1:] = 0; k[:, :x0] = 0
    n, l, st, _ = cv2.connectedComponentsWithStats((k > .5).astype(np.uint8)); b = 1 + int(np.argmax(st[1:, 4]))
    near = cv2.dilate((l == b).astype(np.uint8), np.ones((5, 5))); k = cv2.GaussianBlur(k * near, (0, 0), .6)[..., None]
    q = h.copy(); q[..., 0] = 93; q[..., 1] = np.clip(sa * .98, 0, 215); q[..., 2] = va * .77
    c = cv2.cvtColor(q.clip(0, 255).astype(np.uint8), cv2.COLOR_HSV2RGB).astype(np.float32)
    o = a.copy(); o[..., :3] = (a[..., :3] * (1 - k) + c * k).clip(0, 255).astype(np.uint8); return o
def frames(n):
    im = Image.open(M + n); F = [(np.asarray(f.convert('RGBA')).copy(), f.info.get('duration')) for f in ImageSequence.Iterator(im)]; return F, im.info.get('loop', 0)
def save(F, loop, n, q=90):
    P = [Image.fromarray(f) for f, _ in F]
    if len(P) == 1: P[0].save(M + n, quality=93, method=6)
    else: P[0].save(M + n, save_all=True, append_images=P[1:], duration=[d for _, d in F], loop=loop, quality=q, method=4, minimize_size=False, background=(0, 0, 0, 0))
def main():
    for s, d, y1 in (('cmdr-hd2-d.webp', 'cmdr-hd3-d.webp', 105), ('cmdr-act2-d.webp', 'cmdr-act3-d.webp', 135), ('cmdr-listen3.webp', 'cmdr-listen4.webp', 135)):
        F, lp = frames(s); save([(teal(f, y1, 90), t) for f, t in F], lp, d)
    # 34쪽 확대 그림: 새 헬멧 + 목 가리개
    hd = teal(frames('cmdr-hd2-d.webp')[0][0][0], 105, 90); P = [(112, 100), (109, 62), (113, 30), (135, 2), (190, 0), (226, 40), (228, 126), (190, 130), (140, 126), (139, 96), (126, 92)]
    m = np.zeros(hd.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(P)], 255, cv2.LINE_AA); hd = hd.copy(); hd[..., 3] = np.minimum(hd[..., 3], m); hd = hd[0:134, 100:232].astype(np.float32)
    F, lp = frames('lens-atk-v.webp'); out = []; b = F[0][0][380:520, 70:230, :3]; h = cv2.cvtColor(b, cv2.COLOR_RGB2HSV)
    k = cv2.dilate(((h[..., 0] > 94) & (h[..., 0] < 112) & (h[..., 1] > 120)).astype(np.uint8), np.ones((9, 9))); k[112:] = 0; fill = cv2.inpaint(b.copy(), k, 5, cv2.INPAINT_TELEA)      # 옛 헬멧 자리를 바닥으로 — 모든 컷에 같은 바닥이라 떨리지 않는다
    for f, t in F: r = f[380:520, 70:230, :3]; r[k > 0] = fill[k > 0]; out.append((lens(f, hd), t))
    save(out, lp, 'lens-atk-w.webp', 92)
S_, DX, DY = 1.2, 75, 393
def lens(f, hd):
    w, h = int(hd.shape[1] * S_), int(hd.shape[0] * S_); a = hd.copy(); a[..., :3] *= a[..., 3:] / 255; a = cv2.resize(a, (w, h), interpolation=cv2.INTER_CUBIC).clip(0, 255); a = cv2.GaussianBlur(a, (0, 0), .7)
    o = f.astype(np.float32); r = o[DY:DY + h, DX:DX + w]; a = a[:r.shape[0], :r.shape[1]]; r[..., :3] = r[..., :3] * (1 - a[..., 3:] / 255) + a[..., :3]; return o.clip(0, 255).astype(np.uint8)
if __name__ == '__main__': main()
