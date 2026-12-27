"""무거운 움직이는 그림을 가볍게 다시 굽는다(2026-12-27 사용자 요청 「렉 걸리지 않게」).
화면에 놓이는 크기의 1.5배 남짓까지만 줄이고(1920 화면에서 차이가 안 보이는 선), 장마다의 시간은 그대로 둔다.
원본은 그대로 두고 새 이름(…-l.webp)으로 쓴다. 실행: python3 r57_light.py [이름 …]"""
import os, sys
from PIL import Image
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/firstin-s-')
JOBS = {  # 이름: (새 너비, 화질)
    'rit-ladder-f': (696, 62), 'orbit6': (910, 60), 'litter': (800, 66), 'rescue-in2-h-f': (1500, 66), 
    'evfire': (340, 60), 'evcard-a': (300, 70), 'mon-d': (220, 72), 'monl-d': (240, 72), 'roomfire': (460, 66), 'retalk3-h-f': (611, 66),
    'winfire2f': (460, 68), 'winfire2': (440, 68), 'cmdr-listen4': (419, 66)}


def light(n, w, q):
    a = Image.open(M + n + '.webp'); k = getattr(a, 'n_frames', 1); fr, du = [], []
    h = round(a.height * w / a.width)
    for i in range(k):
        a.seek(i); a.load(); du.append(a.info.get('duration') or 40)
        f = a.convert('RGBA')
        if (w, h) != f.size:   # 가장자리에 검은 테가 안 생기게 알파를 곱해 줄인다
            f = f.convert('RGBa').resize((w, h), Image.LANCZOS).convert('RGBA')
        fr.append(f)
    o = M + n + '-l.webp'
    fr[0].save(o, save_all=True, append_images=fr[1:], duration=du, loop=a.info.get('loop', 0), quality=q, alpha_quality=80, method=4, minimize_size=False, allow_mixed=False)
    b = Image.open(o)
    print(n, k, b.n_frames, '%.2f → %.2f MB' % (os.path.getsize(M + n + '.webp') / 1e6, os.path.getsize(o) / 1e6), 'loop', a.info.get('loop'), b.info.get('loop'), sum(du), flush=True)


for n in sys.argv[1:] or JOBS: light(n, *JOBS[n])
