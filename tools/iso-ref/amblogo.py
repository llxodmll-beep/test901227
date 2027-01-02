"""54쪽 「추가 차량」 저녁 배경의 작은 판에 구급차 인천소방 로고를 옮겨 넣는다(정기 16회차, 2027-01-02). 선착대장 교안의 -in 판과 -in-am 판의 차이만 작은 판에 더한다.   python3 tools/iso-ref/amblogo.py"""
import os, cv2, numpy as np
from PIL import Image
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "taestep/media/"); o = "firstin-g-request3-nw-h-c9h-u-k-b8-in"
rd = lambda f: np.asarray(Image.open(M + f).convert("RGB")); t, a, b = rd("iso/t-%s.webp" % o), rd(o + ".webp"), rd(o + "-am.webp"); K, X, Y = .445, 1, 101      # 맞댄 자리(정합 0.92)
f = lambda q: cv2.resize(q, None, fx=K, fy=K, interpolation=cv2.INTER_AREA)[Y:Y + t.shape[0], X:X + t.shape[1]].astype(float); d = f(b) - f(a); d[np.abs(d).max(2) < 4] = 0
Image.fromarray(np.clip(t + d, 0, 255).astype(np.uint8)).save(M + "iso/t-%s-am.webp" % o, quality=92, method=6)
