"""아이콘 두 개를 고친 새 판: 25(챙 없는 헬멧, iso/ic-cmdr-n.png 를 흰 바탕에) · 44(옆 칸 조각을 지움). 원본 icon-25/44.jpg 는 그대로 둔다."""
from PIL import Image
P = "taestep/media/ref-icon/"
m = Image.open("taestep/media/iso/ic-cmdr-n.png").convert("RGBA"); m = m.crop(m.getchannel("A").getbbox())
k = min(414 / m.width, 410 / m.height); m = m.resize((round(m.width * k), round(m.height * k)), Image.LANCZOS)
b = Image.new("RGBA", (512, 512), "white"); b.alpha_composite(m, ((512 - m.width) // 2, 450 - m.height)); b.convert("RGB").save(P + "icon-25-b.jpg", quality=93)
t = Image.open(P + "icon-44.jpg").convert("RGB")
t.paste("white", (0, 0, 73, 512)); t.paste("white", (476, 0, 512, 512)); t.save(P + "icon-44-b.jpg", quality=95)
