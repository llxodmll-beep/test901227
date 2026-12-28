"""해설 여섯 쪽(22 · 25 · 40 · 44 · 47 · 52)의 화면을 채우는 큰 그림(2026-12-28 사용자 요청 「22, 25, 40, 44, 47, 52페이지도 이어서 보완해줘」).
gen.py 의 STAGE 가 쓴다. 장면은 r59_thumb.py 와 같은 3840×2160 캡처(SHOT)에서 자르고, 물건 · 사람은 흐린 현장 위에 조각 하나를 얹는다.
쓰는 법: SHOT=폴더 PATROL=patrol.png 폴더 SRC=firstin-s-rescarry-sheet.png 폴더 OUT=폴더/ python3 r72_six.py 시험.jpg [이름…]"""
import os, sys, numpy as np, cv2
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r59_thumb import crop, cut, M, BG
import r74_emblem as EM
V = 'a'; AR = dict(h=(2.1, 1100), i=(1.95, 1100), j=(1.28, 724), l=(.93, 520), k=(.58, 720), m=(.87, 1000), w=(3.1, 1600))
P, I = 'iso/fig-', 'iso/i50-%02d-a'
# 이름 → {칸 모양: (파일, x, y, 폭)} 또는 (조각, 배경 x, 배경 y, 높이 비율, 아래 여백 비율, 옆 이동)
J = {
 'fire': dict(j=('24_2.jpg', 792, 352, 230)), 'vic': dict(j=('24_2.jpg', 806, 246, 170)),
 'size': dict(j=('24_0.jpg', 850, 330, 560), k=('24_0.jpg', 850, 350, 420)),
 'sky2': dict(l=('24_0.jpg', 985, 150, 330)), 'dusk': dict(l=('21_2.jpg', 780, 300, 560)),
 'ctl': dict(l=('g-control3-nt-k.webp', 700, 940, 820), k=('g-control3-nt-k.webp', 700, 700, 560)),
 'tab': dict(l=('iso/i50-17-n', 850, 400, .62, .19), k=('iso/i50-17-n', 850, 400, .46, .27)),
 'pump': dict(j=('35_1.jpg', 790, 678, 300), i=('35_1.jpg', 790, 670, 380)), 'tank': dict(j=('35_1.jpg', 1035, 575, 300)), 'amb': dict(j=('24_2.jpg', 135, 790, 300)),
 'arr': dict(k=('24_2.jpg', 960, 600, 330)), 'gap': dict(k=('24_1.jpg', 905, 560, 330)),
 'say': dict(k=(P + 'cmdr-c-u', 1300, 350, 1.5, -.62), i=(P + 'cmdr-c-u', 1300, 350, 2.2, -1.28)),
 'do': dict(k=(P + 'cmdr-point-u', 500, 300, .84, .06), i=('s-key-do-u', 500, 300, 1.0, -.08)),
 'sayh': dict(h=(P + 'cmdr-c-u', 1300, 350, 2.2, -1.28)), 'who': dict(i=(P + 'cmdr-u', 850, 420, 2.2, -1.28)),
 'pin': dict(i=('26_3.jpg', 512, 672, 400), k=('26_3.jpg', 512, 620, 210)),
 'lead': dict(k=('37_1.jpg', 495, 762, 170)), 'come': dict(k=('41_0.jpg', 1290, 600, 330)),
 'pol': dict(k=('PATROL', 1000, 560, .4, .3)),
 'more': dict(k=('48_3.jpg', 1210, 600, 420)), 'cp': dict(k=('iso/ic-tent-n', 1040, 560, .5, .27)),
 'two': dict(j=('41_5.jpg', 640, 190, 260)), 'carry': dict(j=('g-ex-safety.jpg', 150 * 1.92, 515 * 1.92, 260 * 1.92)),
 'pcmdr': dict(j=(P + 'cmdr-c-u', 850, 400, 1.75, -.85)), 'pcrew': dict(j=(P + 'crew-c', 850, 400, 1.75, -.85), i=(P + 'crew-c', 850, 420, 2.2, -1.28), k=(P + 'crew-c', 850, 400, 1.5, -.62)), 'presc': dict(j=(P + 'rescue-c', 850, 400, 1.75, -.85)), 'pems': dict(j=(P + 'medic', 850, 400, 2.25, -1.34)),
 'lad': dict(k=('43_2.jpg', 960, 560, 190)), 'rit': dict(k=('RIT', 0, 0, 0)),
 'mcrew': dict(j=('iso/i50-26-b', 1500, 330, .92, -.02)), 'mresc': dict(j=('iso/i50-27-b', 900, 520, .92, -.02)), 'mems': dict(j=('iso/i50-28-b', 1240, 600, .92, -.02)),      # 22쪽 「함께 출동」 = 인물 · 직무 6종(2026-12-28 사용자 요청: 차 대신 대원)
 'stop': dict(m=('iso/i50-24-n', 1040, 560, .6, .18)), 'dead': dict(m=('tongje-n-radio-d', 1300, 350, .72, .14), w=('tongje-n-radio-d', 1300, 350, .92, .02)),
 'pass': dict(w=('iso/i50-hand-e', 960, 420, 1.0, -.1)), 'mon': dict(i=('46_1.jpg', 700, 655, 330)),      # 49쪽(무전기)
 'exam': dict(k=('g-evalroom3-nt-k.webp', 560, 600, 520)), 'ask': dict(k=('g-evalroom3-nt-k.webp', 560, 600, 520)), 'judge': dict(k=('g-evalroom3-nt-k.webp', 1330, 640, 520)),
}


def back(x, y, W, H, blur=9, dim=.42):
    a = crop(BG, x, y, 700 if W > H else 460, W / H).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur)); return Image.blend(a, Image.new('RGBA', a.size, (16, 24, 48, 255)), dim)


def rit(W, H):      # 신속동료구조팀 — 면체를 쓰고 출입구 앞에 대기하는 두 명(r64_who.py 와 같은 두 사람, 세로 판)
    a = Image.open(M + 'firstin-g-ex-safety.jpg').convert('RGBA'); w = 520; h = round(w * H / W); a = a.crop((740, 60, 740 + w, 60 + h)).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(7)); a = Image.blend(a, Image.new('RGBA', a.size, (16, 24, 48, 255)), .4)
    s = Image.open(os.environ['SRC'] + '/firstin-s-rescarry-sheet.png').convert('RGBA').crop((0, 0, 768, 768)); s = EM.put(EM.put(s, 181, 171, 30, -40, 6, s=4), 562 * 4, 92 * 4, 28 * 4, -40, 6); q = np.array(s)
    def part(pts): m = np.zeros(q.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(pts) * 4], 255, cv2.LINE_AA); z = q.copy(); z[..., 3] = (z[..., 3] * (cv2.GaussianBlur(m, (0, 0), .7) / 255.)).astype(np.uint8); z = Image.fromarray(z); return z.crop(z.getbbox())
    A = part([(110, 120), (330, 120), (330, 300), (308, 312), (306, 430), (110, 430)]); B = part([(516, 50), (700, 50), (700, 330), (588, 330), (588, 206), (548, 204), (516, 232)])
    k = 3.05 / 4; A, B = (c.resize((round(c.width * k), round(c.height * k)), Image.LANCZOS) for c in (A, B))
    for c, x, y in ((B, W - B.width + 130, H - B.height + 4), (A, -110, H - A.height + 4)): z = Image.new('RGBA', (W, H)); z.paste(c, (x, y)); a.alpha_composite(z)
    return a


def one(n, f):
    ar, W = AR[f]; H = round(W / ar); q = J[n][f]; s = q[0]
    if '.' in s:
        a = crop(*q, ar).resize((W, H), Image.LANCZOS)
        if n == 'gap': a = Image.blend(ImageEnhance.Color(a.convert('RGB')).enhance(.12).convert('RGBA'), Image.new('RGBA', a.size, (52, 14, 20, 255)), .34)
        if n == 'ask': a = Image.blend(ImageEnhance.Color(a.convert('RGB')).enhance(.15).convert('RGBA'), Image.new('RGBA', a.size, (16, 24, 48, 255)), .5)
    elif s == 'RIT': a = rit(W, H)
    else:
        a = back(q[1], q[2], W, H); c = Image.open(os.environ['PATROL'] + '/patrol.png').convert('RGBA') if s == 'PATROL' else EM.person({'cmdr-point-u': 'iso/fig-cmdr-point-u.webp', 's-key-do-u': 'firstin-s-key-do-u.webp'}.get(s.split('fig-')[-1], s + '.png')) if s.startswith(P) or s == 's-key-do-u' else cut(s); c = c.crop(c.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox())
        k = min(H * q[3] / c.height, 9 if q[4] < 0 and s.startswith(P) else W * .9 / c.width); c = c.resize((round(c.width * k), round(c.height * k)), Image.LANCZOS)
        hd = np.array(c)[:int(c.height * .12), :, 3]; cx = np.nonzero(hd.max(0) > 100)[0].mean() if s.startswith(P) else c.width / 2
        x, y = round(W / 2 - cx), H - c.height - round(H * q[4])
        sh = Image.new('L', (W, H)); sh.paste(c.getchannel('A'), (x + 6, y + 14)); sh = sh.filter(ImageFilter.GaussianBlur(16)).point(lambda p: int(p * .5)); z = Image.new('RGBA', (W, H), (6, 10, 24, 0)); z.putalpha(sh); a.alpha_composite(z); z = Image.new('RGBA', (W, H)); z.paste(c, (x, y)); a.alpha_composite(z)
        if n == 'dead':
            r = 118; g = Image.new('RGBA', (W * 2, H * 2)); d = ImageDraw.Draw(g); u, v = (W // 2 + 200) * 2, round(H * .66) * 2; d.ellipse((u - r * 2, v - r * 2, u + r * 2, v + r * 2), fill=(217, 52, 43, 255), outline=(255, 255, 255, 255), width=14)
            for sx in (-1, 1): d.line((u - 86, v - 86 * sx, u + 86, v + 86 * sx), fill=(255, 255, 255, 255), width=44)
            a.alpha_composite(g.resize((W, H), Image.LANCZOS))
    return ImageEnhance.Color(a.convert('RGB')).enhance(1.08)


if __name__ == '__main__':
    L = [(n, f) for n in (sys.argv[2:] or J) for f in J[n]]; z = Image.new('RGB', (9 * 215, (len(L) + 8) // 9 * 330), (20, 20, 24)); g = ImageDraw.Draw(z)
    for i, (n, f) in enumerate(L):
        a = one(n, f); a.save(os.environ['OUT'] + 'firstin-s-dx-%s-%s%s.webp' % (n, f + 'b' if f in 'ijk' else f, 'n' if n in ('tab', 'stop', 'dead', 'cp', 'pass') else V), quality=84, method=6); a.thumbnail((211, 320)); z.paste(a, (i % 9 * 215, i // 9 * 330)); g.text((i % 9 * 215 + 4, i // 9 * 330 + 4), n + f, fill='yellow')
    z.save(sys.argv[1], quality=92)
