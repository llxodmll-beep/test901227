"""새 현장지휘관 아이콘(25)과 「지휘권 이양 — 무전기 건네기」 투명 조각(2026-12-28 사용자 요청 「우리가 지금 활용하는 현장지휘관 모습으로」 · 「무전기를 건네는 모습으로」). 원본 = Codex 그림 A · D(흰 바탕).
처음에는 지휘봉 그림의 봉만 무전기로 바꿨다가, 팔이 그대로라는 지적에 건네는 자세로 새로 그렸다. E = D 에서 무전기만 아이콘 50종 15번 모양으로 바꾼 판(2026-12-28). 헬멧 새매는 공식 도안(r74_emblem.py). 쓰는 법: SRC=폴더 python3 r73_cmdr.py [시험 그림]"""
import os, sys, cv2, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r74_emblem as EM
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/')


def cut(f):
    a = cv2.imread(f); h, w = a.shape[:2]; m = np.zeros((h + 2, w + 2), np.uint8); g = cv2.copyMakeBorder(a, 0, 0, 0, 0, cv2.BORDER_REPLICATE)
    for x in range(0, w, 40):
        for y in (0, h - 1):
            if not m[y + 1, x + 1]: cv2.floodFill(g, m, (x, y), 0, (7, 7, 7), (7, 7, 7), 4 | cv2.FLOODFILL_FIXED_RANGE | cv2.FLOODFILL_MASK_ONLY | (255 << 8))
    al = (m[1:-1, 1:-1] == 0).astype(np.uint8); k, lb, st, _ = cv2.connectedComponentsWithStats(al); al = np.isin(lb, [i for i in range(1, k) if st[i, 4] > 4000]).astype(np.uint8)
    al = cv2.morphologyEx(al, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); al = cv2.GaussianBlur(cv2.erode(al, np.ones((3, 3), np.uint8), iterations=2) * 255, (0, 0), 1.1); return np.dstack([a[..., ::-1], al])


def handover(f):      # 손바닥에 올려 건네고 옆을 쥐어 받는 그림(Codex, 헬멧 앞은 비워 받음)에 공식 새매 마크를 입힌다. at = 두 헬멧 앞의 자리(x, y, 폭)
    q = cut(f)
    for x, y, w, h in HOLE[os.path.basename(f)]:
        r = q[y:y + h, x:x + w]; m = cv2.dilate((r[..., :3].min(2) > 185).astype(np.uint8), np.ones((3, 3), np.uint8)); r[..., 3] = (r[..., 3] * (1 - cv2.GaussianBlur(m * 255, (0, 0), .7) / 255.)).astype(np.uint8)      # 무전기 밑 손가락 사이에 갇힌 흰 바탕
    B = Image.fromarray(q); (x1, y1, w1), (x2, y2, w2) = AT[os.path.basename(f)]; B = EM.put(B, x1, y1, w1, 27, 0, clean=False, grow=1.22); return EM.put(B, x2, y2, w2, -27, 0, clean=False, grow=1.22)


HOLE = {'D.png': [(800, 706, 44, 34)], 'E.png': [(800, 706, 44, 34), (715, 440, 60, 66)]}      # E: 안테나와 손잡이 사이
AT = {'D.png': ((506, 165, 96), (1001, 165, 96)), 'E.png': ((506, 165, 96), (1001, 165, 96))}      # 받는 사람은 왼팔 · 왼손(손등이 보이고 엄지가 위), 건네는 사람은 오른팔 · 오른손(손바닥이 위) — 2026-12-28 사용자 지적으로 손을 바로잡은 판


if __name__ == '__main__':
    A = EM.put(Image.fromarray(cut(os.environ['SRC'] + '/A.png')), 538, 188, 122, -27, 0, grow=1.22); w_ = Image.new('RGB', A.size, (255, 255, 255)); w_.paste(A, (0, 0), A); w_.save(os.environ['SRC'] + '/icon-25.png'); A = A.transpose(Image.FLIP_LEFT_RIGHT); A = A.crop(A.getbbox()); A.save(M + 'iso/i50-25-b.webp', quality=94, method=5); B = handover(os.environ['SRC'] + '/' + os.environ.get('GIVE', 'E.png')); B = B.crop(B.getbbox()); B.save(M + 'iso/i50-hand-e.webp', quality=94, method=5); print(A.size, B.size)
    if len(sys.argv) > 1:
        z = Image.new('RGB', (2200, 1700), (58, 76, 116)); z.paste((255, 0, 255), (0, 860, 2200, 1700))
        for y in (10, 865): a = A.resize((round(A.width * 830 / A.height), 830)); z.paste(a, (10, y), a); b = B.resize((1330, round(B.height * 1330 / B.width))); z.paste(b, (810, y), b)
        z.save(sys.argv[1], quality=93)
