"""9회차(2026-12-28): ① 9쪽 「혼자 지휘하는 20분」 그림에 지휘관이 없던 것 → 35쪽 첫 장면에서 지휘관이 한가운데 오게 자름(g-alone-a.webp).
② 16쪽 3번 점선이 「1 본 것을 말한다」 이름표 뒤로 지나가 1번에 이어진 듯 보이던 것 → 이름표 위로 돌아가는 선(s-link15-3b.svg).
SHOT = r58_exscene.mjs 로 뽑은 폴더(sc-deploy 클릭 1)"""
import os, re, glob
from PIL import Image
M = 'taestep/media/firstin-'
a = Image.open(glob.glob(os.environ['SHOT'] + '/sc-deploy-1*')[0]).convert('RGB'); k = a.width / 1920
a.crop([round(v * k) for v in (70, 632, 1070, 632 + 1000 * 186 / 1124)]).resize((2248, 372), Image.LANCZOS).save(M + 'g-alone-a.webp', quality=86, method=6)
s = open(M + 's-link15-3.svg').read(); d = re.findall(r'\sd="([^"]+)"', s); p = re.match(r'M\s*([\d.]+)[ ,]+([\d.]+)', d[0]); x, y = p.groups()
n = 'M%s %s C1000 %s 1080 652 1210 652 L1440 652 C1530 652 1500 734 1680 734' % (x, y, y)
for q in set(d): s = s.replace('"%s"' % q, '"%s"' % n)
open(M + 's-link15-3b.svg', 'w').write(s)
