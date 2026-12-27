"""25쪽 끌어 돌려 보기 묶음(2026-12-27 사용자 요청 「드레그 했을때 화면 깨지고 · 내가 댕기는 방향대로」): 각도마다 뽑은 그림(post.py DRAG=k/m)을 한 파일로.
    python3 orbit_pack.py <나올 .bin> <그림 폴더>…
[머리 길이 4바이트][머리 JSON {w,h,f:[[각도,바이트 수]…]}][그림들] — 성긴 각도부터 담아, 받는 도중에도 한 바퀴를 다 돌려 볼 수 있다"""
import sys, glob, json, struct, os
from PIL import Image
F = sorted((float(os.path.basename(f)[1:-5]), f) for d in sys.argv[2:] for f in glob.glob(d + '/d*.webp')); n = len(F); order, seen = [], set()
for st in (8, 4, 2, 1): order += [i for i in range(0, n, st) if i not in seen]; seen |= set(order)
B = [open(F[i][1], 'rb').read() for i in order]; w, h = Image.open(F[0][1]).size; H = json.dumps(dict(w=w, h=h, f=[[round(F[i][0], 2), len(b)] for i, b in zip(order, B)]), separators=(',', ':')).encode()
open(sys.argv[1], 'wb').write(struct.pack('<I', len(H)) + H + b''.join(B)); print(n, '장', os.path.getsize(sys.argv[1]) // 1024, 'KB', '가장 큰 틈', max(b[0] - a[0] for a, b in zip(F, F[1:])))
