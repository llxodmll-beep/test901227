"""3쪽 「핵심」 두 칸 그림(2026-12-27 사용자 요청 "글을 대신할 수 있는 걸로"): 말 = 무전하는 지휘관, 행동 = 가리키는 지휘관. 미니어처 레퍼런스 조각의 윗몸을 잘라 아래를 풀어 준다."""
import numpy as np
from PIL import Image
M = 'taestep/media/'; W, H = 500, 400
for src, out, box in (('iso/fig-cmdr-c.png', 'key-say', (-42, -6, 283, 254)), ('iso/fig-cmdr-point-l.webp', 'key-do', (-10, -14, 925, 734))):
    a = Image.open(M + src).convert('RGBA'); q = Image.new('RGBA', (box[2] - box[0], box[3] - box[1])); q.paste(a, (-box[0], -box[1])); q = q.convert('RGBa').resize((W, H), Image.LANCZOS).convert('RGBA'); n = np.asarray(q).astype(np.float32); n[..., 3] *= np.clip((H - np.arange(H)) / 70, 0, 1)[:, None]
    Image.fromarray(n.round().astype(np.uint8)).save(M + 'firstin-s-%s.webp' % out, quality=90)
