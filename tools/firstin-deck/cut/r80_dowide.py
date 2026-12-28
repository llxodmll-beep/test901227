"""36쪽(sc-assign) 클릭 1 오른쪽 판: 납작한 칸(388×132)에서 지휘관 헬멧 위가 잘리던 그림을, 칸 비율로 미리 오린 판(머리끝 ~ 가슴).
결과: firstin-s-dx-do-wa.webp (원본 do-iba 는 그대로)"""
from PIL import Image
M = 'taestep/media/firstin-s-dx-'
a = Image.open(M + 'do-iba.webp').convert('RGB')
h = round(a.width * 132 / 388)
a.crop((0, 14, a.width, 14 + h)).resize((970, 330), Image.LANCZOS).save(M + 'do-wa.webp', quality=88, method=6)
