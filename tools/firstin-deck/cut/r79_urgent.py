"""46쪽 클릭 3 「우선순위보고」 판 그림(2026-12-28 사용자 요청 「46쪽 그림 바꾸기」): 4층 구조대상자 그림이 떠 있던 것 → 연기 찬 방 안에서 무전하는 구조대원.
ROOM = 29쪽 첫 화면 캡처(1920×1080). 대원 = s-retalk3-h(은색 용기 · 반사 조각 헬멧, 헬멧 뒤에 로고 없음) 왼쪽 한 명의 윗몸. 결과 s-dx-urgent-wa.webp(3.1:1)"""
import os
from PIL import Image, ImageFilter, ImageEnhance
M = 'taestep/media/firstin-s-'; W, H = 1240, 400
r = Image.open(os.environ['ROOM']).convert('RGB').crop((180, 300, 800, 300 + round(620 * H / W))).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(3.5)); r = ImageEnhance.Color(r).enhance(.12).point(lambda v: min(v, 150) * .72 + 14); r = Image.blend(r, Image.new('RGB', r.size, (74, 80, 98)), .28)      # 불은 43쪽에서 꺼졌다 — 불빛 없는 그을린 연기 방
a = Image.open(M + 'retalk3-h.webp'); a.seek(0); a = a.convert('RGBA'); a = a.crop((0, 0, a.width // 2, a.height)); al = a.getchannel('A')
cols = [x for x in range(a.width) if al.crop((x, 0, x + 1, a.height)).getextrema()[1] > 20]; e = next((p for p, q in zip(cols, cols[1:]) if q > p + 1), cols[-1])      # 첫 사람만
a = a.crop((cols[0], 0, e + 1, a.height)); a = a.crop(a.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox())
k = 2.5; a = a.resize((round(a.width * k), round(a.height * k)), Image.LANCZOS); r.paste(a, (W // 2 - round(a.width * .5), 16), a)
r.save(M + 'dx-urgent-wa.webp', quality=88, method=6); print(a.size)
