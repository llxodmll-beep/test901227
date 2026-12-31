"""움직이는 그림(webp 여러 컷)의 비스듬한 뒷모습 헬멧을 검정으로(2026-12-31). helm_black 의 자리 찾기 · 색 비율을 모든 컷에 똑같이 쓴다.
python3 tools/iso-ref/helm_black_anim.py → firstin-s-lens-pump-b8.webp(실기평가표 해설 34쪽) · iso/t-s-lens-pump-h-b8.webp(레퍼런스)"""
import os, sys, numpy as np
from PIL import Image
sys.argv = sys.argv[:1] + ['-']; import helm_black as H
def run(a, b, th=.5):
    im = Image.open(H.M + 'media/' + a); F = []; D = []
    for i in range(im.n_frames): im.seek(i); D.append(im.info.get('duration', 60)); F.append(np.dstack([np.asarray(im.convert('RGB'))[..., ::-1], np.full(im.size[::-1], 255, np.uint8)]))
    K = [c for c in H.fine(F[0], th)][:1]; print(a, im.size, len(F), D[0], K); O = []
    for f in F:
        for c in K: f = H.paint(f, c)
        O.append(Image.fromarray(f[..., [2, 1, 0]]))
    O[0].save(H.M + 'media/' + b, save_all=True, append_images=O[1:], duration=D[0] or 60, loop=0, quality=88, method=4); return O[0]
if __name__ == '__main__': run('iso/s-lens-pump-h.webp', 'firstin-s-lens-pump-b8.webp'); run('iso/t-s-lens-pump-h.webp', 'iso/t-s-lens-pump-h-b8.webp')
