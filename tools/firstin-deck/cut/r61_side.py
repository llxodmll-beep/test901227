"""옆모습 차 · 무전기 · 가스 용기 · 변압기(2026-12-28 사용자 요청 「차가 진짜 운행하듯이」 「무전기 눕히지 말고」 「아이콘들 퀄리티」): Codex $imagegen 으로 받은 그림의 단색 바탕을 떼어 투명 조각으로 만든다.
    python3 r61_side.py <받은 그림 폴더>"""
import sys, os, numpy as np, cv2
from PIL import Image
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/'); D = sys.argv[1]
def cut(n, tol=11, hole=6, low=1, mn=40):      # low = 안쪽 구멍을 찾을 높이(그림 위에서부터의 비율), mn = 구멍의 가장 작은 넓이
    a = np.asarray(Image.open(f'{D}/{n}.png').convert('RGB')).astype(np.float32); H, W = a.shape[:2]; y, x = np.mgrid[0:H, 0:W].astype(np.float32); x = x / W - .5; y = y / H - .5
    B = np.stack([np.ones_like(x), x, y, x * x, y * y, x * y], -1); m = np.zeros((H, W), bool); m[:12] = m[:, :12] = m[:, -12:] = True; m[-12:] = True
    for _ in range(4):      # 바탕 = 완만한 색 면으로 맞춘다(물체에 걸린 테두리는 되풀이하며 뺀다)
        c = np.linalg.lstsq(B[m], a[m], rcond=None)[0]; bg = B @ c; d = np.abs(a - bg).max(-1); m = d < 9
    g = cv2.GaussianBlur(d, (0, 0), .7); k, L, st, _ = cv2.connectedComponentsWithStats((g < tol).astype(np.uint8), connectivity=4); out = np.zeros((H, W), bool)
    edge = set(L[0]) | set(L[:, 0]) | set(L[:, -1]) | set(L[-1])
    for i in range(1, k):
        if st[i, 4] < 40: continue
        q = L == i
        if i in edge or (st[i, 4] >= mn and st[i, 1] + st[i, 3] < H * low and np.median(d[q]) < hole and a[q].std(0).max() < 4.5): out |= q
    return a, bg, d, out
def save(n, o, w, shadow=None, tol=11, **k):
    a, bg, d, out = cut(n, tol, **k)
    if shadow: out |= shadow(a, bg)
    al = 1 - cv2.GaussianBlur(cv2.dilate(out.astype(np.float32), np.ones((3, 3))), (0, 0), .8); al = np.clip((al - .1) / .8, 0, 1)
    k, L, st, _ = cv2.connectedComponentsWithStats((al > .3).astype(np.uint8)); big = st[1:, 4].max(); al *= np.isin(L, [i for i in range(1, k) if st[i, 4] > big * .002])
    c = np.clip((a - bg * (1 - al[..., None])) / np.maximum(al[..., None], .25), 0, 255); im = Image.fromarray(np.dstack([c, al * 255]).round().astype(np.uint8), 'RGBA'); b = im.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox(); im = im.crop((max(0, b[0] - 4), max(0, b[1] - 4), b[2] + 4, b[3] + 4))
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(M + o, quality=90, method=6); print(o, im.size, os.path.getsize(M + o) // 1024, 'KB')
def gray(a, bg):      # 벽 · 바닥에 번진 그늘: 바탕에서 이어지는, 색이 없고 매끈한 곳(붙임쇠 아래 · 용기 밑동 둘레만)
    g = a.mean(-1); s = cv2.GaussianBlur(np.abs(cv2.Laplacian(cv2.GaussianBlur(g, (0, 0), 1), cv2.CV_32F)), (0, 0), 1.2); r = a / bg; m = (s < 1.6) & (r.max(-1) - r.min(-1) < .035) & (r.mean(-1) > .42); H, W = g.shape; z = np.zeros((H, W), bool)
    z[int(H * .44):int(H * .64), :int(W * .345)] = z[int(H * .44):int(H * .64), int(W * .655):] = True; z[int(H * .78):] = True; m &= z; m |= np.abs(a - bg).max(-1) < 11; k, L = cv2.connectedComponents(m.astype(np.uint8), connectivity=4); return cv2.morphologyEx((L == L[2, 2]).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)) > 0
if __name__ == '__main__':
    for n, w in (('pump', 900), ('tank', 940), ('amb', 860)): save('side-' + n, f'firstin-s-side-{n}-a.webp', w, low=.3 if n != 'amb' else 0)
    save('prop-radio', 'firstin-s-radio-b.webp', 620, low=0); save('prop-gas', 'firstin-s-prop-gas-b.webp', 800, gray, low=.3); save('prop-elec', 'firstin-s-prop-elec-b.webp', 1000, mn=700)
