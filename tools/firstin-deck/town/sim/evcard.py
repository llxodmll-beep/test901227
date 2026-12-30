"""전기차 확대 카드(s-dx-ev-ia · -ta)를 새 불로: 확대 장면을 두 배 크기로 한 장 그린 뒤 옛 카드의 구도를 찾아 오린다.  python3 evcard.py cut/evf cut/evb <나올 폴더>"""
import sys, os, numpy as np, cv2
from PIL import Image
import r91_evfire as R, refire
M = refire.M_; _, L, _ = R.one(20); big = L[..., ::-1].astype(np.uint8).copy(); print(big.shape)
old = np.asarray(Image.open(M + 's-lens-ev.webp').convert('RGB'))[..., ::-1].copy(); s = big.shape[1] / old.shape[1]
for n in ('s-dx-ev-ia', 's-dx-ev-ta'):
    a = np.asarray(Image.open(M + n + '.webp').convert('RGB'))[..., ::-1].copy(); A, c = refire.reg(a, old); print(n, c, A); r = cv2.warpAffine(big, A @ np.vstack([[1 / s, 0, 0], [0, 1 / s, 0], [0, 0, 1]]), a.shape[1::-1], flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); Image.fromarray(r[..., ::-1]).save(sys.argv[3] + '/firstin-' + n + '-w.webp', quality=88, method=6)
