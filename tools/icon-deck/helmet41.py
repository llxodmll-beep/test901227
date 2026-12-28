"""방화헬멧(41번) 아이콘의 새매를 소방 공식 상징(media/ref-logo/fire-symbol.png)으로 바꾼다(2026-12-28 사용자 요청).
입히는 방법은 tools/firstin-deck/cut/r74_emblem.py 의 put() 그대로. 쓰기: python3 tools/icon-deck/helmet41.py <흰 바탕 1254 그림> → icon-41-c.jpg"""
import sys, os
sys.path.insert(0, "tools/firstin-deck/cut")
import r74_emblem as E
from PIL import Image, ImageChops, ImageDraw, ImageFilter
m = Image.open(sys.argv[1]).convert("RGB"); o = E.put(m, 437, 592, 238, -24, 3, grow=1.08).convert("RGB")
# 왼쪽 반사판 옆에 남는 얼룩: 오른쪽 위의 깨끗한 빨간 면을 부드럽게 덮는다
k = Image.new("L", o.size, 0); ImageDraw.Draw(k).ellipse((310, 500, 348, 546), fill=255); o.paste(ImageChops.offset(o, -26, 34), (0, 0), k.filter(ImageFilter.GaussianBlur(3)))
if len(sys.argv) > 2: o.save(sys.argv[2])
o = o.point(lambda v: 255 if v >= 250 else v); o = o.crop(ImageChops.difference(o, Image.new("RGB", o.size, "white")).convert("L").point(lambda v: 255 * (v > 10)).getbbox())
k = min(430 / o.width, 430 / o.height); o = o.resize((round(o.width * k), round(o.height * k)), 3); q = Image.new("RGB", (512, 512), "white"); q.paste(o, ((512 - o.width) // 2, (512 - o.height) // 2)); q.save("taestep/media/ref-icon/icon-41-c.jpg", quality=93)
