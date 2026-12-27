"""25쪽 끌어 돌려 보기 — 촘촘한 판(2026-12-27 사용자 요청 「손으로 방향을 돌릴 때 더 매끄럽게」). 0.5도마다의 장면(post.py DRAG=k/m FINE=1)을 12장씩 끊은 H.264 로 눌러 한 파일로 묶는다.
    python3 orbit_video.py <나올 .obv.bin> <그림 폴더>…
[머리 길이 4바이트][머리 JSON {w,h,codec,gop,f:[[각도,바이트 수]…](각도 차례),o:[파일에 담긴 차례]}][장면들]
열쇠 장면(12장마다 하나)을 앞에 몰아 담아, 받는 도중에도 한 바퀴를 돌려 볼 수 있다. 앞 장면만 참고(B 없음)하므로 12장만 풀면 어느 방향으로든 바로 보인다."""
import sys, glob, json, struct, os, subprocess, tempfile
G = 12; F = sorted((float(os.path.basename(f)[1:-4]), f) for d in sys.argv[2:] for f in glob.glob(d + '/d*.jpg')); F = [x for i, x in enumerate(F) if not i or x[0] > F[i - 1][0]]; n = len(F); T = tempfile.mkdtemp()
for i, (_, f) in enumerate(F): os.symlink(os.path.abspath(f), '%s/%05d.jpg' % (T, i))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', T + '/%05d.jpg', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-profile:v', 'main', '-level', '4.0', '-crf', os.environ.get('CRF', '23'), '-x264-params', 'keyint=%d:min-keyint=%d:scenecut=0:bframes=0:ref=2:repeat-headers=1:aud=1' % (G, G), '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', T + '/a.h264'], check=True)
b = open(T + '/a.h264', 'rb').read(); P, i = [], 0      # AUD(00 00 00 01 09)마다 한 장
while (i := b.find(b'\0\0\0\1\x09', i)) >= 0: P.append(i); i += 5
A = [b[p:q] for p, q in zip(P, P[1:] + [len(b)])]; assert len(A) == n, (len(A), n)
key = list(range(0, n, G)); o, seen = [], set()
for st in (4, 2, 1): o += [k for k in key[::st] if k not in seen]; seen |= set(o)
for k in key: o += list(range(k + 1, min(n, k + G)))
H = json.dumps(dict(w=1600, h=900, codec='avc1.4D4028', gop=G, f=[[round(F[i][0], 2), len(A[i])] for i in range(n)], o=o), separators=(',', ':')).encode()
open(sys.argv[1], 'wb').write(struct.pack('<I', len(H)) + H + b''.join(A[i] for i in o)); print(n, '장', os.path.getsize(sys.argv[1]) // 1024, 'KB · 열쇠', sum(len(A[k]) for k in key) // 1024, 'KB · 가장 큰 틈', round(max(q[0] - p[0] for p, q in zip(F, F[1:])), 2))
