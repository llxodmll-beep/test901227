"""실기평가표 해설 교안 그림 속 지휘관 맨손을 검은 장갑으로(2026-12-31 사용자 요청 — 레퍼런스 교안과 똑같이). 손 자리는 gloves2 의 동작 그림에서, 배율 · 원점은 템플릿 맞춤으로 잰 값.
원본은 두고 -gl 판을 만든다.   python3 tools/iso-ref/gloves_deck.py"""
import cv2, numpy as np, gloves2 as G
from PIL import Image
F = G.M + '../'
A = {'firstin-g-assign-nw-h-c10h-u-k': ('act2-assign-u-k.webp', .184, 607.4, 769.9), 'firstin-s-dx-lead-ia': ('act2-assign-u-k.webp', .509, 203.6, -99.4), 'firstin-s-dx-lead-kba': ('act2-assign-u-k.webp', .668, -95.8, 127.8), 'firstin-s-dx-lead-ta': ('act2-assign-u-k.webp', .252, 118.7, -54.2),
     'firstin-g-after-f-eh-u-k': ('act2-check-u.jpg', .215, 1372.6, 727.9), 'firstin-g-arrive2-n-h-c7h-u-k': ('act2-sizeup-u.jpg', .252, 1315.8, 802.5)}
B = {'firstin-g-arrive2-n-h-c7h-u-k': [[(1165, 970), (1170, 974), (1172, 979), (1171, 984), (1167, 986), (1162, 982), (1160, 976)], [(1385, 945), (1390, 949), (1391, 955), (1388, 959), (1383, 958), (1381, 952)]]}      # 하차한 진압대원 두 명의 맨손
if __name__ == '__main__':
    for n, (s, z, x, y) in A.items():
        i = Image.open(F + n + '.webp'); f = np.asarray(i.convert('RGB')).astype(np.float32); k = .8 if z > .4 else .5
        for q in G.P[s]: f = G.glove(f, G.mask(f.shape, q, (z, x, y)), k)
        for q in B.get(n, []): f = G.glove(f, G.mask(f.shape, q), .5)
        Image.fromarray(f.clip(0, 255).round().astype(np.uint8)).save(F + n + '-gl.webp', quality=93, method=6)
