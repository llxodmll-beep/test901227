"""지표 그림(firstin-s-ind-*)의 단색 남색 상자 → 은은하게 비치는 바탕(2026-12-29 사용자 요청 「숫자와 표도 다듬기」). 사람 · 장비는 그대로, 새 이름 *-q.webp
바탕색과 이어진 곳만 빼고(그늘은 검은 반투명으로), 가장자리 한두 점은 안쪽 색으로 되돌려 남색 테가 남지 않게 한다."""
import glob, json, os, re
import cv2, numpy as np
from PIL import Image

R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')); M = os.path.join(R, 'taestep/media')
BG = np.array([58, 77, 116], np.float32); BASE = .085      # 새 바탕 = 흰색 8.5%


def run(f):
    LO = .8 if "claim" in f else .5      # 확성기 손잡이는 바탕과 같은 남색 계열이라 그늘로 잡히지 않게
    im = np.array(Image.open(f).convert('RGBA')).astype(np.float32); c, a0 = im[..., :3], im[..., 3] / 255
    k = (c @ BG) / (BG @ BG); res = np.abs(c - k[..., None] * BG).max(2)
    like = ((res < 9) & (k > LO) & (k < 1.06)) | (a0 < .5)
    _, lb = cv2.connectedComponents(like.astype(np.uint8), connectivity=4)
    edge = set(np.unique(np.concatenate([lb[0], lb[-1], lb[:, 0], lb[:, -1]]))) - {0}
    pure = (np.abs(c - BG).max(2) < 5)
    for q in range(1, lb.max() + 1):      # 팔 사이처럼 갇힌 바탕
        m = lb == q
        if q not in edge and m.sum() > 25 and (pure[m].mean() > .3 or (k[m].min() > .8 and k[m].mean() > .88)): edge.add(q)
    bg = np.isin(lb, list(edge)); fg = ~bg
    # 가장자리: 안쪽 색을 끌어와 섞인 정도를 잰다
    inner = cv2.erode(fg.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=2) > 0
    _, ix = cv2.distanceTransformWithLabels((~inner).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    lut = np.zeros((ix.max() + 1, 3), np.float32); lut[ix[inner]] = c[inner]; F = lut[ix]
    band = fg & ~inner; v = F - BG; al = np.clip(((c - BG) * v).sum(2) / np.maximum((v * v).sum(2), 1), 0, 1); al = np.where((v * v).sum(2) < 900, 1, al)
    A = np.where(bg, 0, np.where(band, np.maximum(al, .0), 1)); C = np.where(band[..., None] & (al < .92)[..., None], F, c)
    sh = np.where(bg & (a0 > .5), np.clip(1 - k, 0, 1), 0); sh[sh < .03] = 0
    # 밑에서부터: 흰 바탕(BASE) → 그늘(검정) → 그림
    al1 = BASE * a0; al2 = sh + al1 * (1 - sh); rgb2 = 255 * al1 * (1 - sh)      # 앞곱
    aO = A + al2 * (1 - A); rgbO = C * A[..., None] + (rgb2 * (1 - A))[..., None]
    out = np.dstack([rgbO / np.maximum(aO, 1e-4)[..., None], aO * 255 * (a0 > 0)])
    o = re.sub(r'-[a-z]+\.webp$', '-q.webp', f); Image.fromarray(np.clip(out + .5, 0, 255).astype(np.uint8), 'RGBA').save(o, quality=92, method=6, exact=False); return o


if __name__ == '__main__':
    t = open(os.path.join(R, 'taestep/decks/실기평가표 해설 (선착대장).json'), encoding='utf-8').read()
    for n in sorted(set(re.findall(r'firstin-s-ind-[a-z]+-(?!q\b)[a-z]+\.webp', t))): print(os.path.basename(run(os.path.join(M, n))))
