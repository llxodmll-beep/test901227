"""미니어처 레퍼런스 교안에 남은 파란 지휘관 헬멧 → 청록(2026-12-28 사용자 요청). 모양은 그대로 두고 헬멧 둘레 안의 파랑만 바꾼다. 원본은 남기고 새 이름으로 넣는다.
평가실 낮 · 저녁(53쪽), 넓은 지휘 장면(39쪽), 표지 영상(67쪽). 나머지 조각은 「실기평가표 해설」이 쓰는 청록 판을 그대로 싣는다(allpics.py).
쓰기: python3 tools/iso-ref/teal.py → allpics.py → whole.py(cmd-w-t · qa-t) → gen.py"""
import subprocess
import cv2, numpy as np
M = 'taestep/media/firstin-'
def teal(a, box):
    """a = BGR, box = 헬멧 둘레(x0, y0, x1, y1). 상자 안에서 가장 큰 파란 덩어리만 바꾼다"""
    x0, y0, x1, y1 = box; c = a[y0:y1, x0:x1]; h = cv2.cvtColor(c, cv2.COLOR_BGR2HSV).astype(np.float32); H, S, V = h[..., 0], h[..., 1], h[..., 2]
    n, lab, st, _ = cv2.connectedComponentsWithStats(((H > 90) & (H < 116) & (S > 120) & (V > 50)).astype(np.uint8), connectivity=8)
    if n < 2: return 0
    big = (lab == 1 + st[1:, 4].argmax()).astype(np.uint8); near = cv2.dilate(big, np.ones((5, 5), np.uint8)) > 0
    w = cv2.GaussianBlur((near * np.clip((S - 55) / 50, 0, 1) * ((H > 84) & (H < 122))).astype(np.float32), (0, 0), .5)[..., None]
    t = np.stack([np.full_like(H, 92), np.minimum(S * .98, 215), V * .8], -1).clip(0, 255).astype(np.uint8)
    a[y0:y1, x0:x1] = (c * (1 - w) + cv2.cvtColor(t, cv2.COLOR_HSV2BGR) * w).round().astype(np.uint8); return int(big.sum())
def video(src, dst, box, rate='2400k'):
    v = cv2.VideoCapture(M + src); W, H, F = int(v.get(3)), int(v.get(4)), v.get(5); N = []
    o = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(F), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-maxrate', rate, '-bufsize', '4800k',
                          '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', M + dst], stdin=subprocess.PIPE)
    while True:
        ok, a = v.read()
        if not ok: break
        N.append(teal(a, box)); o.stdin.write(a.tobytes())
    o.stdin.close(); o.wait(); print(dst, len(N), '장면, 헬멧 칸 수', min(N), max(N))
if __name__ == '__main__':
    for s, d, b in (('g-qa.jpg', 'g-qa-t.jpg', (996, 452, 1042, 496)), ('g-qa-d.jpg', 'g-qa-d-t.jpg', (996, 452, 1042, 496)), ('g-cmd-w.jpg', 'g-cmd-w-t.jpg', (1655, 1205, 1735, 1290))):
        a = cv2.imread(M + s)
        print(d, teal(a, b)); cv2.imwrite(M + d, a, [1, 93, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
    video('cover-f.mp4', 'cover-g.mp4', (838, 492, 892, 540))
