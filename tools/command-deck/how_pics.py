"""10쪽 「가상 재난 현장에서, 무전으로 평가받는다」 왼쪽 칸 그림(2026-12-30 사용자 요청, 선착대장 11쪽 짜임).
room = 평가장(선착대장 그림의 화면만 공장으로) · factory = 공장 미니어처 · risk = 붕괴 조짐. 작업 폴더에서 실행"""
import numpy as np, cv2
from PIL import Image
M = '/home/user/wt-fix/taestep/media/'
a = np.array(Image.open(M + 'firstin-s-how-room-a.webp').convert('RGBA')); h, w = a.shape[:2]      # 테두리 투명은 원래 그림 것
g = cv2.resize(cv2.imread('hw/room/out.png'), (w, h), interpolation=cv2.INTER_AREA)[..., ::-1]
Gx = lambda i: cv2.GaussianBlur(cv2.cvtColor(i, cv2.COLOR_RGB2GRAY), (0, 0), 1.5); b = a[..., :3].copy(); b[a[..., 3] < 128] = 255
cc, T = cv2.findTransformECC(Gx(b), Gx(g.copy()), np.eye(2, 3, dtype=np.float32), cv2.MOTION_AFFINE, (3, 200, 1e-6), None, 5); print('room', round(cc, 3))
g = cv2.warpAffine(g, T, (w, h), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
Image.fromarray(np.dstack([g, cv2.erode(a[..., 3], np.ones((3, 3)))])).save('med/command-s-how-room-a.webp', quality=92, method=6)
i = np.array(Image.open('hw/icon/out.png').convert('RGB')).astype(np.float32); k = np.minimum(i[..., 0], i[..., 2]) - i[..., 1]
al = np.clip(1 - (k - 40) / 120, 0, 1); al = cv2.erode(al, np.ones((3, 3))); ex = np.clip(k, 0, 255) * (al > 0); i[..., 0] -= ex * .9; i[..., 2] -= ex * .9 * (k > 25)      # 자홍 물 빼기
i = np.where((k > 25)[..., None], i, np.array(Image.open('hw/icon/out.png').convert('RGB')).astype(np.float32)); o = Image.fromarray(np.dstack([np.clip(i, 0, 255), al * 255]).astype(np.uint8)); o = o.crop(o.getbbox()); o.thumbnail((760, 760), 1); o.save('med/command-s-how-factory-a.webp', quality=92, method=6); print('factory', o.size)
r = Image.open('hw/risk/out.png').convert('RGB').crop((560, 60, 1664, 806)); r = r.resize((888, 600), 1); r.save('med/command-s-how-risk-a.webp', quality=90, method=6)
