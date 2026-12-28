"""교안이 지금 쓰는 아이콘 50종으로 모음 그림 두 장을 짠다: sheet-b.jpg(3쪽 · 번호 있음) · sheet-cover-b.jpg(표지 · 번호 없음).
아이콘을 바꾸면 새 이름으로 다시 만들고 교안의 주소를 바꾼다. 쓰기: python3 tools/icon-deck/sheet50.py <번호 글꼴 ttf>"""
import glob, re, sys
from PIL import Image, ImageDraw, ImageFont
s = open(glob.glob("taestep/decks/소방 아이콘 레퍼런스*.json")[0], encoding="utf-8").read(); R = "taestep/media/ref-icon/"
src = {int(m[1]): m[0] for m in re.finditer(r'icon-(\d\d)[-a-z]*\.jpg(?=")', s)}; assert sorted(src) == list(range(1, 51)), sorted(src)


def icon(no, w, h):      # 흰 여백을 잘라 칸에 맞춘다
    m = Image.open(R + src[no]).convert("RGB"); b = m.convert("L").point(lambda v: 255 if v < 246 else 0).getbbox(); m = m.crop(b); z = min(w / m.width, h / m.height); return m.resize((round(m.width * z), round(m.height * z)), 3)


def sheet(W, H, rows, num, out):
    S = Image.new("RGB", (W, H), "white"); D = ImageDraw.Draw(S); ch = H / len(rows); cw = W / max(rows); no = 1; F = ImageFont.truetype(sys.argv[1], 52) if num else None; top = 58 if num else 0
    for r, n in enumerate(rows):
        for c in range(n):
            x, y = (W - n * cw) / 2 + c * cw, r * ch; m = icon(no, cw * (.8 if num else .86), (ch - top) * .88); S.paste(m, (round(x + (cw - m.width) / 2), round(y + top + (ch - top - m.height) / 2)))
            if num: D.text((x + cw / 2, y + 32), "%02d" % no, font=F, fill="#0B1B33", anchor="mm")
            no += 1
    S.save(R + out, quality=92)


sheet(2680, 1456, [10] * 5, True, "sheet-b.jpg"); sheet(1760, 1200, [8, 8, 9, 9, 8, 8], False, "sheet-cover-b.jpg")
