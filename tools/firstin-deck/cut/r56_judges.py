"""3쪽 평가관 모니터 영상 속 현장지휘관의 파란 헬멧 -> 청록 (2026-12-28 사용자 요청). 헬멧 둘레 안의 파랑만 바꾸고 나머지 화면은 그대로.
  python3 tools/firstin-deck/cut/r56_judges.py -> firstin-v-judges2.mp4 · .jpg (원본 firstin-v-judges 는 그대로)"""
import subprocess
import cv2
import numpy as np
M = 'taestep/media/firstin-v-judges'
X0, Y0, X1, Y1 = 1066, 92, 1118, 136
def teal(a):
    c = a[Y0:Y1, X0:X1]; h = cv2.cvtColor(c, cv2.COLOR_BGR2HSV).astype(np.float32); H, Sa, V = h[..., 0], h[..., 1], h[..., 2]
    core = ((H > 94) & (H < 116) & (Sa > 120) & (V > 60)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(core, connectivity=8)
    if n < 2: return 0
    big = (lab == 1 + st[1:, 4].argmax()).astype(np.uint8)
    near = cv2.dilate(big, np.ones((3, 3), np.uint8)) > 0
    w = np.where(near, np.clip((Sa - 70) / 50, 0, 1) * ((H > 88) & (H < 122)), 0).astype(np.float32)[..., None]
    t = np.stack([np.full_like(H, 91), np.minimum(Sa * .98, 215), V * .77], -1).clip(0, 255).astype(np.uint8)
    a[Y0:Y1, X0:X1] = (c * (1 - w) + cv2.cvtColor(t, cv2.COLOR_HSV2BGR) * w).round().astype(np.uint8)
    return int(big.sum())
if __name__ == '__main__':
    v = cv2.VideoCapture(M + '.mp4'); W, H, F = int(v.get(3)), int(v.get(4)), v.get(5)
    out = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(F), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '19',
                            '-maxrate', '2400k', '-bufsize', '4800k', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', M + '2.mp4'], stdin=subprocess.PIPE)
    N = []
    while True:
        ok, a = v.read()
        if not ok: break
        N.append(teal(a)); out.stdin.write(a.tobytes())
    out.stdin.close(); out.wait(); print(len(N), '장면, 헬멧 칸 수', min(N), max(N))
    a = cv2.imread(M + '.jpg'); print('멈춘 그림', teal(a)); cv2.imwrite(M + '2.jpg', a, [1, 91])
