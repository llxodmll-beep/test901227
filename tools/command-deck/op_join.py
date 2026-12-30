"""낱장 → 두 토막. 되풀이 이음매는 끝 0.5초를 되돌아갈 자리 바로 앞 장면과 겹쳐 녹인다.  python join.py <폴더> <처음> <끝> <되돌이 초(전체 시각)> <나갈 폴더>"""
import sys, os, cv2, shutil
from concurrent.futures import ThreadPoolExecutor
f, a, b, l, o = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), round(float(sys.argv[4]) * 24), sys.argv[5]; os.makedirs(o, exist_ok=True); [os.remove(o + '/' + x) for x in os.listdir(o)]; n = 12
def one(i):
    j = b - i
    if j <= n: k = 1 - (j - 1) / n * 1.; k = k * k * (3 - 2 * k); cv2.imwrite(f'{o}/{i - a:04d}.png', cv2.addWeighted(cv2.imread(f'{f}/{i:04d}.png'), 1 - k, cv2.imread(f'{f}/{l - j:04d}.png'), k, 0))
    else: os.symlink(os.path.abspath(f'{f}/{i:04d}.png'), f'{o}/{i - a:04d}.png')
with ThreadPoolExecutor(4) as e: list(e.map(one, range(a, b)))
