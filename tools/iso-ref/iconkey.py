"""구멍 난 아이콘 셋(펌프차 · 확성기 · 구급지휘반)을 새로 그린 그림(초록 바탕, Codex $imagegen, 2026-12-28 사용자 요청) → 투명 조각.
초록이 두드러진 곳만 지우므로 흰 면은 뚫리지 않는다. 지운 뒤 안쪽 빈 곳을 세어 보여 준다(펌프차의 빈 곳은 지붕 사다리 틈). 쓰는 법(저장소 맨 위에서): python3 tools/iso-ref/iconkey.py <받은 그림 폴더> [pump horn amb cmdr]"""
import sys, cv2, numpy as np
from PIL import Image
for k in sys.argv[2:] or ("pump", "horn", "amb"):
    a = np.array(Image.open("%s/%s.png" % (sys.argv[1], k)).convert("RGB")).astype(np.float32)
    ex = a[..., 1] - np.maximum(a[..., 0], a[..., 2])                       # 초록이 남는 만큼
    lo = 70 if k == "cmdr" else 20; al = 1 - np.clip((ex - lo) / (210 - lo), 0, 1)      # 현장지휘관은 헬멧의 형광 연두 띠를 살린다
    core = (al > .95).astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(core); core = np.isin(l, [i for i in range(1, n) if st[i, 4] > 150])
    near = cv2.dilate(core.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0; al = np.where(near, al, 0)
    c = a.copy(); edge = cv2.dilate((al < .98).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0; g = np.minimum(c[..., 1], np.maximum(c[..., 0], c[..., 2])); c[..., 1] = np.where(edge, g, c[..., 1]) if k == "cmdr" else g      # 가장자리 초록 물 빼기
    im = Image.fromarray(np.dstack([c, al * 255]).clip(0, 255).astype(np.uint8), "RGBA"); im = im.crop(im.getchannel("A").point(lambda v: 255 * (v > 12)).getbbox()); im.thumbnail((640, 640), Image.LANCZOS)
    im.save("taestep/media/iso/ic-%s-n.png" % k, optimize=True)
    h = np.array(im)[..., 3]; inv = (h < 250).astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(cv2.copyMakeBorder(inv, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=1)); print(k, im.size, "안쪽 빈 곳", sorted((int(st[i, 4]) for i in range(2, n)), reverse=True)[:8])
