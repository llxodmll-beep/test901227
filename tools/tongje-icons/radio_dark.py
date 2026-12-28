"""검은 무전기를 어두운 바탕에서도 보이게: 어두운 곳을 조금 밝히고 옅은 테두리를 두른 판 media/tongje-n-radio-d.png (tongje-n-radio.png 에서)."""
import cv2, numpy as np
from PIL import Image
m = Image.open("taestep/media/tongje-n-radio.png").convert("RGBA"); W = Image.new("RGBA", (m.width + 16, m.height + 16)); W.paste(m, (8, 8)); a = np.array(W).astype(np.float32)
al = a[..., 3] / 255; solid = np.where(al > .8, al, 0); c = 255 * (a[..., :3] / 255) ** .72      # 그림자는 뗀다
rim = cv2.GaussianBlur(cv2.dilate(solid, np.ones((7, 7), np.uint8)), (0, 0), 1.0) * .9; A = solid + (1 - solid) * rim
col = (c * solid[..., None] + np.float32([196, 208, 230]) * ((1 - solid) * rim)[..., None]) / np.maximum(A, 1e-3)[..., None]
o = Image.fromarray(np.dstack([col, A * 255]).clip(0, 255).astype(np.uint8), "RGBA"); o.crop(o.getchannel("A").point(lambda v: 255 * (v > 10)).getbbox()).save("taestep/media/tongje-n-radio-d.png", optimize=True)
