"""48쪽 대면 인수인계 두 사람 → firstin-s-meet-l-a.webp(선착대장: 현장을 가리키며 설명) · -r-a.webp(지휘팀장: 듣는 뒷모습). 미니어처 원본을 밤 색으로 맞추고 발밑 그림자를 넣는다(그림판 = 사람 키 600px).
2026-12-28 사용자 지적 「물탱크차에서 펌프차로 수관이 끊어져 보인다」: 장면 중간에 배경을 바꾸며 펌프차가 옮겨 가 수관만 남았던 것 → 배경 · 펌프차 · 수관은 그대로 두고 두 사람만 넣는다"""
import os, cv2, numpy as np
from PIL import Image
M = os.path.dirname(os.path.abspath(__file__)) + '/../../../taestep/media/'
for n, f, fx in (('l', 'iso/fig-cmdr-point-u.webp', .30), ('r', 'iso/s-cmdr-back-c-h-u.png', .5)):
    a = Image.open(M + f).convert('RGBA'); a = a.crop(a.getbbox()); a = a.resize((round(a.width * 600 / a.height), 600), Image.LANCZOS); W, H = a.width + 80, 650; q = np.zeros((H, W), np.float32); cv2.ellipse(q, (int(40 + a.width * fx), 604), (120, 30), -6, 0, 360, .62, -1); q = cv2.GaussianBlur(q, (0, 0), 14)
    o = np.zeros((H, W, 4), np.float32); p = np.array(a).astype(np.float32); al = p[..., 3:] / 255; c = p[..., :3] * np.float32([.90, .85, .97]); o[..., :3] = np.float32([10, 10, 28]) * q[..., None]; o[..., 3] = q * 255; s = o[14:614, 40:40 + a.width]; s[..., :3] = s[..., :3] * (1 - al) + c * al; s[..., 3:] = s[..., 3:] * (1 - al) + 255 * al; o[..., :3] /= np.maximum(o[..., 3:] / 255, 1e-3); im = Image.fromarray(o.clip(0, 255).astype(np.uint8), 'RGBA').resize((W // 2 * 1, H // 2 * 1), Image.LANCZOS); im.save(M + 'firstin-s-meet-%s-a.webp' % n, quality=93); print(n, im.size)
