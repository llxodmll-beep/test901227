"""장 표지 입체 영상의 재료 만들기(2026-12-31 · 한 번 쓴 기록). 결과는 src/s4 · src/s24 에 있다.
1) 빈 장면: Codex `$imagegen` 에 표지 사진을 붙여 사람(4장) · 손(24장)만 지운 그림을 받음 — 지시문 src/s*/p.txt.
2) plate.png: 원래 사진과 빈 장면이 다른 곳(사람 둘레)만 빈 장면으로 바꾸고 나머지는 원래 사진 그대로(아래 plate()).
3) 깊이: Depth Anything V2 Small(ONNX, huggingface.co/onnx-community/depth-anything-v2-small, Apache-2.0)을 924×518 로 돌림(아래 depth()).
   odepth = 원래 사진, pdepth = 빈 장면. 값이 클수록 가깝다.
쓰는 법: python3 prep.py <표지 사진> <Codex 그림> <사람 가림(rembg 등, 흰색 = 사람)> <나올 폴더> [onnx 파일]"""
import sys, os
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
def plate(photo, fill, person, th=70):
    o = np.asarray(photo, float); p = np.asarray(fill, float)
    a = (np.abs(o - p).sum(2) > th) | (np.asarray(person) > 60)
    a = ndimage.binary_closing(ndimage.binary_opening(a, iterations=2), iterations=6)
    lab, k = ndimage.label(a); sz = ndimage.sum(a, lab, range(1, k + 1)); a = ndimage.binary_fill_holes(np.isin(lab, [i + 1 for i, s in enumerate(sz) if s > 4000]))
    B = Image.fromarray((ndimage.binary_dilation(a, iterations=28) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10))
    return Image.composite(fill, photo, B)
def depth(img, model):
    import onnxruntime as ort
    s = ort.InferenceSession(model); i = s.get_inputs()[0]
    x = np.asarray(img.resize((924, 518), Image.BICUBIC), np.float32) / 255; x = (x - [.485, .456, .406]) / [.229, .224, .225]
    d = s.run(None, {i.name: x.transpose(2, 0, 1)[None].astype(np.float32)})[0]; return d.reshape(d.shape[-2], d.shape[-1])
if __name__ == '__main__':
    P, F, M, OUT = sys.argv[1:5]; os.makedirs(OUT, exist_ok=True)
    ph = Image.open(P).convert('RGB').resize((1920, 1080)); fi = Image.open(F).convert('RGB').resize((1920, 1080))
    pl = plate(ph, fi, Image.open(M).convert('L').resize((1920, 1080))); pl.save(os.path.join(OUT, 'plate.png'))
    if len(sys.argv) > 5:
        np.save(os.path.join(OUT, 'odepth.npy'), depth(ph, sys.argv[5]).astype(np.float16)); np.save(os.path.join(OUT, 'pdepth.npy'), depth(pl, sys.argv[5]).astype(np.float16))
    print('ok')
