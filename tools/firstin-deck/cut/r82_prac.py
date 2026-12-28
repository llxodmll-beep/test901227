"""47쪽 「짝과 함께, 무전으로 말해 본다」의 두 그림(2026-12-29 사용자 지적 「저건 선착대장이 아니잖아」 · 「출동대 모습도 더 보완해줘」).
선착대장 = i50-25-b(방화복 · 파란 헬멧 · 무전기) 윗몸. 출동대 = 무전으로 응답하는 진압대원(i50-25-b 를 좌우로 뒤집어 헬멧은 검정 · 반사띠는 형광으로) + 뒤에 진압(i50-26-b) · 구조(i50-27-b).
쓰는 법(저장소 맨 위에서): python3 tools/firstin-deck/cut/r82_prac.py [시험.png]"""
import sys, numpy as np, cv2
from PIL import Image, ImageFilter, ImageOps
M = 'taestep/media/'; I = M + 'iso/i50-%s-b.webp'
BAND = ([(55, 709), (62, 705), (80, 706), (100, 710), (133, 724), (167, 740), (200, 758), (233, 779), (256, 798), (246, 832), (230, 870), (200, 887), (167, 863), (133, 848), (100, 834), (67, 825), (33, 822), (20, 833), (12, 818), (42, 740)],
        [(701, 710), (720, 721), (740, 725), (760, 721), (780, 713), (813, 696), (840, 672), (851, 650), (854, 619), (872, 638), (902, 690), (912, 718), (906, 741), (887, 768), (857, 793), (820, 812), (793, 821), (763, 821), (733, 783), (706, 733)],
        [(318, 799), (405, 798), (480, 798), (600, 796), (661, 790), (672, 828), (560, 836), (400, 838), (312, 839)])      # i50-25-b 좌표


def crew():
    a = np.array(Image.open(I % 25).convert('RGBA')); h, s, v = [c.astype(np.float32) for c in cv2.split(cv2.cvtColor(a[..., :3], cv2.COLOR_RGB2HSV))]; H, W = h.shape; Y, X = np.mgrid[:H, :W]
    soft = lambda m, r=1.0: cv2.GaussianBlur(m.astype(np.float32), (0, 0), r)[..., None]
    o = a[..., :3].astype(np.float32)
    # 헬멧: 파랑 → 검정(밝기 결은 남긴다)
    m = soft((h > 88) & (h < 128) & (s > 28) & (Y < 420)); g = np.clip((v - 60) / 195., 0, 1) ** 2.6; w = np.clip((150 - s) / 110., 0, 1); k = np.stack([20 + 40 * g + 120 * w, 20 + 40 * g + 122 * w, 23 + 42 * g + 126 * w], -1); o = o * (1 - m) + k * m
    # 반사띠: 주황 → 형광 노랑. 띠 자리를 직접 따고, 그 안의 은색(채도 낮음)은 그대로 둔다. 손전등은 자리 밖이라 주황 그대로.
    r = np.zeros((H * 4, W * 4), np.uint8)
    for q in BAND: cv2.fillPoly(r, [np.int32(cv2.approxPolyDP(np.float32(q), 0, True).reshape(-1, 2) * 4)], 255)
    r = cv2.resize(r, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; r = np.maximum(r, cv2.dilate(r, np.ones((9, 9), np.uint8)) * ((h < 16) & (s > 200))); m = cv2.GaussianBlur(r * np.clip((s - 60) / 90., 0, 1), (0, 0), .6)[..., None]
    L = np.clip(v / 255., 0, 1); w = np.clip((235 - s) / 235., 0, 1) * .6; k = np.stack([(206 + 40 * w) * L, (236 + 14 * w) * L, (30 + 170 * w) * L], -1); o = o * (1 - m) + k * m
    a[..., :3] = np.clip(o, 0, 255).astype(np.uint8); return ImageOps.mirror(Image.fromarray(a))


def top(im, f): im = im.crop(im.getchannel('A').point(lambda q: 255 if q > 20 else 0).getbbox()); return im.crop((0, 0, im.width, round(im.height * f)))
def fit(im, h): return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)


def team():
    c = Image.new('RGBA', (1184, 740)); put = lambda im, cx: c.alpha_composite(im, (round(cx - im.width / 2), c.height - im.height))
    put(fit(top(Image.open(I % 26).convert('RGBA'), .80), 590), 205); put(fit(top(Image.open(I % 27).convert('RGBA'), .74), 600), 960)
    f = fit(top(crew(), .76), 672); sh = Image.new('RGBA', c.size); q = Image.new('RGBA', f.size, (6, 10, 22, 255)); q.putalpha(f.getchannel('A').point(lambda t: t * .55)); sh.alpha_composite(q, (round(545 - f.width / 2), c.height - f.height)); c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12))); put(f, 545)
    e = np.array(c); x = np.arange(c.width); e[..., 3] = (e[..., 3] * np.clip(np.minimum(x, c.width - 1 - x) / 70., 0, 1)[None]).astype(np.uint8); return Image.fromarray(e)      # 양 끝은 부드럽게


if __name__ == '__main__':
    b = Image.new('RGBA', (900, 740)); f = fit(top(Image.open(I % 25).convert('RGBA'), .76), 724); b.alpha_composite(f, ((900 - f.width) // 2, 16)); t = team()
    b.save(M + 'firstin-s-prac-cmdr-a.webp', quality=90, method=6); t.save(M + 'firstin-s-prac-crew-a.webp', quality=90, method=6)
    if len(sys.argv) > 1: z = Image.new('RGB', (2080, 760), (12, 19, 38)); z.paste(b, (0, 10), b); z.paste(t, (910, 10), t); z.save(sys.argv[1])
