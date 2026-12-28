"""41쪽 용량 줄이기(2026-12-28 사용자 요청): 움직이는 그림은 원본에서 장수 · 속도 그대로 다시 압축(투명 가장자리 값도 함께 줄임), png 는 webp 로.
새 이름 …-k 로 넣고 옛 파일은 둔다. 교안에서 바꿔 끼우는 표는 lite.json, 끼우는 곳은 gen.py 끝.
  python3 tools/firstin-deck/cut/r56_lite.py <나올 폴더>"""
import os, sys, json
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'taestep', 'media', '')
# 지금 쓰는 것: (원본, 너비, 색 품질, 투명 품질)
A = {'firstin-s-orbit6-l.webp': ('firstin-s-orbit6.webp', 910, 46, 55), 'firstin-s-evfire-l.webp': ('firstin-s-evfire.webp', 310, 44, 72), 'firstin-s-mon-d-l.webp': ('firstin-s-mon-d.webp', 200, 50, 50),
     'firstin-s-plume.webp': ('firstin-s-plume.webp', 600, 55, 75), 'firstin-s-winfire2-l.webp': ('firstin-s-winfire2.webp', 440, 48, 60),
     'firstin-s-debris.webp': ('firstin-s-debris.webp', 420, 52, 78), 'firstin-s-hover.webp': ('firstin-s-hover.webp', 240, 55, 50)}
P = ['firstin-s-late-fg3', 'firstin-s-amb3-dl', 'firstin-s-keytank3', 'firstin-s-aerial-e', 'firstin-s-roofman2', 'firstin-s-lz5-d', 'firstin-s-late-pump-f', 'iso/s-crew-back-cd-h']


def one(a):
    k, out = a; new = k.rsplit('.', 1)[0] + '-k.webp'; os.makedirs(os.path.dirname(out + new) or '.', exist_ok=True)
    if k in A:
        src, w, q, aq = A[k]; im = Image.open(M + src); now = Image.open(M + k); f, d = [], []
        for i in range(im.n_frames):
            im.seek(i); z = im.convert('RGBA'); d.append(im.info['duration']); f.append(z if z.width == w else z.resize((w, round(z.height * w / z.width)), Image.LANCZOS))
        assert im.n_frames == now.n_frames, (k, im.n_frames, now.n_frames)
        f[0].save(out + new, save_all=True, append_images=f[1:], duration=d, loop=im.info.get('loop', 0), quality=q, alpha_quality=aq, method=4, minimize_size=False, allow_mixed=False)
    elif k.endswith('.jpg'): Image.open(M + k).convert('RGB').save(out + new, quality=86, method=6)
    else: Image.open(M + k).convert('RGBA').save(out + new, quality=90, alpha_quality=100, method=6)
    return k, new, os.path.getsize(M + k), os.path.getsize(out + new)


if __name__ == '__main__':
    out = os.path.join(sys.argv[1], ''); L = list(A) + [p + '.png' for p in P] + ['firstin-g-entry-nw-h-c9h.jpg']
    with ProcessPoolExecutor(4) as e:
        for r in e.map(one, [(k, out) for k in L]): print('%-34s %5d → %5d KB' % (r[0], r[2] // 1024, r[3] // 1024), flush=True)
