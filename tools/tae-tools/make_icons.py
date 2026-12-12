# TAE 업무 도구 — 펼쳐지는 입체 단추 그림 두 개(파일 찾기 · 업무 달력)
#  남색 유리구슬(위 광택 · 아래 청록 반사광) 위에 입체 돋보기 / 입체 달력장.
#  달력장의 날짜 숫자는 프로그램이 그날그날 그린다(PAGE 비율을 Dock.cs 와 맞춤).
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__))
N = 512; S = N * 4

def rgba(arr):
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), 'RGBA')

def disc(n, inset=0.0):
    m = Image.new('L', (n, n), 0)
    ImageDraw.Draw(m).ellipse([inset, inset, n - 1 - inset, n - 1 - inset], fill=255)
    return m

def mask_layer(color, mask):
    return Image.merge('RGBA', [Image.new('L', mask.size, c) for c in color] + [mask])

def sphere():
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    nx, ny = (xx - S / 2) / (S / 2), (yy - S / 2) / (S / 2)
    r = np.sqrt(nx ** 2 + ny ** 2)
    # 빛이 왼쪽 위에서: 가운데-위는 밝은 남색, 가장자리는 깊은 남색
    lx, ly = nx + 0.35, ny + 0.45
    t = np.clip(np.sqrt(lx ** 2 + ly ** 2) / 1.6, 0, 1)
    c0, c1 = np.array([46, 92, 160]), np.array([6, 14, 38])
    col = c0 * (1 - t[..., None]) + c1 * t[..., None]
    # 가장자리 어둡게(구 느낌)
    edge = np.clip((r - 0.75) / 0.25, 0, 1) ** 2
    col = col * (1 - 0.45 * edge[..., None])
    # 아래쪽 청록 반사광
    rim = np.exp(-((ny - 0.86) ** 2) / 0.012) * np.exp(-(nx ** 2) / 0.30) * np.clip(r <= 1, 0, 1)
    col = col + rim[..., None] * np.array([60, 170, 210]) * 0.55
    a = np.where(r <= 1, 255, 0)
    img = rgba(np.dstack([col, a]))
    img.putalpha(ImageChops.multiply(img.getchannel('A'), disc(S, 2)))
    # 가는 바깥 테(위 밝게)
    ring = Image.new('L', (S, S), 0)
    ImageDraw.Draw(ring).ellipse([S * 0.008, S * 0.008, S * 0.992, S * 0.992], outline=255, width=int(S * 0.012))
    grad = np.clip(1 - (yy / S), 0.15, 1) * 150
    ring = ImageChops.multiply(ring, Image.fromarray(grad.astype(np.uint8), 'L'))
    img = Image.alpha_composite(img, mask_layer((200, 225, 255), ring))
    return img

def gloss(img):
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    ex, ey, ew, eh = S / 2, S * 0.27, S * 0.36, S * 0.22
    inside = ((xx - ex) / ew) ** 2 + ((yy - ey) / eh) ** 2 <= 1
    fade = np.clip(1 - (yy - (ey - eh)) / (2 * eh), 0, 1) ** 1.8
    gl = np.zeros((S, S), np.float32); gl[inside] = fade[inside] * 110
    m = Image.fromarray(gl.astype(np.uint8), 'L').filter(ImageFilter.GaussianBlur(S * 0.006))
    return Image.alpha_composite(img, mask_layer((255, 255, 255), m))

def soft_shadow(shape_mask, dx, dy, blur, alpha):
    sh = Image.new('L', (S, S), 0)
    sh.paste(shape_mask.point(lambda v: v * alpha // 255), (int(dx), int(dy)))
    return mask_layer((0, 0, 0), sh.filter(ImageFilter.GaussianBlur(blur)))

def vgrad(box, top, bottom):
    x0, y0, x1, y1 = [int(v) for v in box]
    h = max(1, y1 - y0)
    arr = np.zeros((S, S, 4), np.float32)
    t = np.clip((np.arange(S)[:, None] - y0) / h, 0, 1)
    for i in range(3): arr[..., i] = top[i] * (1 - t) + bottom[i] * t
    arr[..., 3] = 255
    return rgba(arr)

def search_glyph():
    lay = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    cx, cy, R = S * 0.44, S * 0.43, S * 0.20
    w = S * 0.065
    # 손잡이(주황, 둥근 끝)
    hm = Image.new('L', (S, S), 0)
    d = ImageDraw.Draw(hm)
    a = (cx + R * 0.80, cy + R * 0.80); b = (S * 0.70, S * 0.69)
    d.line([a, b], fill=255, width=int(S * 0.085))
    d.ellipse([b[0] - S * 0.0425, b[1] - S * 0.0425, b[0] + S * 0.0425, b[1] + S * 0.0425], fill=255)
    # 렌즈 + 테 모양
    ring = Image.new('L', (S, S), 0)
    ImageDraw.Draw(ring).ellipse([cx - R - w, cy - R - w, cx + R + w, cy + R + w], fill=255)
    lens = Image.new('L', (S, S), 0)
    ImageDraw.Draw(lens).ellipse([cx - R, cy - R, cx + R, cy + R], fill=255)
    ring = ImageChops.subtract(ring, lens)
    allm = ImageChops.lighter(ImageChops.lighter(ring, lens), hm)
    lay = Image.alpha_composite(lay, soft_shadow(allm, S * 0.012, S * 0.03, S * 0.02, 150))
    # 손잡이 색
    hcol = vgrad((0, a[1] - S * 0.05, 0, b[1] + S * 0.05), (255, 170, 100), (210, 88, 22))
    lay.paste(hcol, (0, 0), hm)
    hl = Image.new('L', (S, S), 0)
    ImageDraw.Draw(hl).line([(a[0] + S * 0.005, a[1] - S * 0.015), (b[0] - S * 0.01, b[1] - S * 0.03)], fill=110, width=int(S * 0.018))
    lay = Image.alpha_composite(lay, mask_layer((255, 255, 255), ImageChops.multiply(hl.filter(ImageFilter.GaussianBlur(S * 0.004)), hm)))
    # 렌즈: 옅은 청록 유리
    lcol = vgrad((0, cy - R, 0, cy + R), (150, 225, 255), (40, 110, 170))
    lay.paste(Image.blend(lay, lcol, 1.0), (0, 0), lens.point(lambda v: v * 120 // 255))
    # 렌즈 반사(왼쪽 위 초승달)
    cres = Image.new('L', (S, S), 0)
    dd = ImageDraw.Draw(cres)
    dd.ellipse([cx - R * 0.80, cy - R * 0.82, cx + R * 0.55, cy + R * 0.40], fill=200)
    dd.ellipse([cx - R * 0.62, cy - R * 0.55, cx + R * 0.75, cy + R * 0.65], fill=0)
    cres = ImageChops.multiply(cres.filter(ImageFilter.GaussianBlur(S * 0.006)), lens)
    lay = Image.alpha_composite(lay, mask_layer((255, 255, 255), cres))
    # 테: 크롬(위 밝게 · 아래 어둡게)
    rcol = vgrad((0, cy - R - w, 0, cy + R + w), (250, 252, 255), (120, 135, 160))
    lay.paste(rcol, (0, 0), ring)
    inner = Image.new('L', (S, S), 0)
    ImageDraw.Draw(inner).ellipse([cx - R - w * 0.55, cy - R - w * 0.55, cx + R + w * 0.55, cy + R + w * 0.55], outline=90, width=int(S * 0.006))
    lay = Image.alpha_composite(lay, mask_layer((255, 255, 255), inner))
    return lay

# 달력장 위치(구슬 크기에 대한 비율) — Dock.cs 의 PAGE 와 같게
PAGE = (0.25, 0.27, 0.75, 0.75)
HEAD = 0.30
def cal_glyph():
    lay = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    x0, y0, x1, y1 = [v * S for v in PAGE]
    r = S * 0.06
    m = Image.new('L', (S, S), 0)
    ImageDraw.Draw(m).rounded_rectangle([x0, y0, x1, y1], r, fill=255)
    lay = Image.alpha_composite(lay, soft_shadow(m, S * 0.012, S * 0.03, S * 0.02, 160))
    body = vgrad((0, y0, 0, y1), (255, 255, 255), (205, 218, 240))
    lay.paste(body, (0, 0), m)
    hy = y0 + (y1 - y0) * HEAD
    hm = m.copy(); ImageDraw.Draw(hm).rectangle([0, hy, S, S], fill=0)
    lay.paste(vgrad((0, y0, 0, hy), (255, 162, 95), (226, 98, 28)), (0, 0), hm)
    # 머리 아래 그림자 줄
    sl = Image.new('L', (S, S), 0)
    ImageDraw.Draw(sl).rectangle([x0, hy, x1, hy + S * 0.012], fill=70)
    lay = Image.alpha_composite(lay, mask_layer((0, 0, 0), ImageChops.multiply(sl.filter(ImageFilter.GaussianBlur(S * 0.004)), m)))
    # 위 광택 띠
    gm = m.copy(); ImageDraw.Draw(gm).rectangle([0, y0 + (hy - y0) * 0.45, S, S], fill=0)
    lay = Image.alpha_composite(lay, mask_layer((255, 255, 255), gm.point(lambda v: v * 60 // 255)))
    # 고리(크롬)
    for fx in (0.36, 0.64):
        cx = S * fx
        rm = Image.new('L', (S, S), 0)
        ImageDraw.Draw(rm).rounded_rectangle([cx - S * 0.022, y0 - S * 0.045, cx + S * 0.022, y0 + S * 0.05], S * 0.02, fill=255)
        lay = Image.alpha_composite(lay, soft_shadow(rm, S * 0.004, S * 0.01, S * 0.006, 140))
        lay.paste(vgrad((0, y0 - S * 0.045, 0, y0 + S * 0.05), (245, 248, 255), (110, 125, 150)), (0, 0), rm)
    # 테두리
    ol = Image.new('L', (S, S), 0)
    ImageDraw.Draw(ol).rounded_rectangle([x0, y0, x1, y1], r, outline=120, width=int(S * 0.005))
    lay = Image.alpha_composite(lay, mask_layer((10, 20, 50), ol))
    return lay


def snip_glyph():
    """문구 모음: 흰 말풍선 + 주황 · 남색 글 줄"""
    lay = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    x0, y0, x1, y1 = S * 0.24, S * 0.27, S * 0.76, S * 0.64
    m = Image.new('L', (S, S), 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle([x0, y0, x1, y1], S * 0.08, fill=255)
    d.polygon([(S * 0.36, y1 - S * 0.02), (S * 0.33, S * 0.75), (S * 0.47, y1 - S * 0.02)], fill=255)
    lay = Image.alpha_composite(lay, soft_shadow(m, S * 0.012, S * 0.03, S * 0.02, 160))
    lay.paste(vgrad((0, y0, 0, S * 0.75), (255, 255, 255), (200, 214, 238)), (0, 0), m)
    gm = m.copy(); ImageDraw.Draw(gm).rectangle([0, y0 + (y1 - y0) * 0.38, S, S], fill=0)
    lay = Image.alpha_composite(lay, mask_layer((255, 255, 255), gm.point(lambda v: v * 70 // 255)))
    lines = Image.new('L', (S, S), 0); ld = ImageDraw.Draw(lines)
    acc = Image.new('L', (S, S), 0); ad = ImageDraw.Draw(acc)
    lw = S * 0.045
    ad.rounded_rectangle([x0 + S * 0.07, y0 + S * 0.075, x0 + S * 0.30, y0 + S * 0.075 + lw], lw / 2, fill=255)
    ld.rounded_rectangle([x0 + S * 0.07, y0 + S * 0.16, x1 - S * 0.07, y0 + S * 0.16 + lw], lw / 2, fill=255)
    ld.rounded_rectangle([x0 + S * 0.07, y0 + S * 0.245, x1 - S * 0.16, y0 + S * 0.245 + lw], lw / 2, fill=255)
    lay.paste(vgrad((0, y0, 0, y1), (255, 165, 95), (226, 98, 28)), (0, 0), acc)
    lay.paste(vgrad((0, y0, 0, y1), (60, 90, 150), (20, 40, 90)), (0, 0), lines)
    ol = Image.new('L', (S, S), 0)
    od = ImageDraw.Draw(ol); od.rounded_rectangle([x0, y0, x1, y1], S * 0.08, outline=110, width=int(S * 0.005))
    lay = Image.alpha_composite(lay, mask_layer((10, 20, 50), ImageChops.multiply(ol, m)))
    return lay

def check_glyph():
    """결재 전 점검: 흰 문서(접힌 귀) + 청록 체크 배지"""
    lay = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    x0, y0, x1, y1 = S * 0.29, S * 0.23, S * 0.66, S * 0.74
    f = S * 0.10
    m = Image.new('L', (S, S), 0)
    ImageDraw.Draw(m).polygon([(x0, y0), (x1 - f, y0), (x1, y0 + f), (x1, y1), (x0, y1)], fill=255)
    lay = Image.alpha_composite(lay, soft_shadow(m, S * 0.012, S * 0.03, S * 0.02, 160))
    lay.paste(vgrad((0, y0, 0, y1), (255, 255, 255), (205, 218, 240)), (0, 0), m)
    ear = Image.new('L', (S, S), 0)
    ImageDraw.Draw(ear).polygon([(x1 - f, y0), (x1 - f, y0 + f), (x1, y0 + f)], fill=255)
    lay.paste(vgrad((0, y0, 0, y0 + f), (170, 185, 210), (230, 236, 248)), (0, 0), ear)
    lines = Image.new('L', (S, S), 0); ld = ImageDraw.Draw(lines)
    lw = S * 0.032
    for i, (a, b) in enumerate([(0.06, 0.20), (0.06, 0.29), (0.06, 0.26), (0.06, 0.18)]):
        yy = y0 + S * 0.10 + i * S * 0.075
        ld.rounded_rectangle([x0 + S * a, yy, x0 + S * b + (S * 0.06 if i == 1 else 0), yy + lw], lw / 2, fill=255)
    lay.paste(vgrad((0, y0, 0, y1), (110, 130, 170), (70, 90, 130)), (0, 0), lines)
    # 체크 배지
    cx, cy, R = S * 0.64, S * 0.66, S * 0.135
    bm = Image.new('L', (S, S), 0); ImageDraw.Draw(bm).ellipse([cx - R, cy - R, cx + R, cy + R], fill=255)
    lay = Image.alpha_composite(lay, soft_shadow(bm, S * 0.008, S * 0.02, S * 0.014, 170))
    lay.paste(vgrad((0, cy - R, 0, cy + R), (120, 230, 255), (20, 140, 200)), (0, 0), bm)
    hl = Image.new('L', (S, S), 0); ImageDraw.Draw(hl).ellipse([cx - R * 0.8, cy - R * 0.92, cx + R * 0.8, cy + R * 0.05], fill=90)
    lay = Image.alpha_composite(lay, mask_layer((255, 255, 255), ImageChops.multiply(hl.filter(ImageFilter.GaussianBlur(S * 0.006)), bm)))
    ck = Image.new('L', (S, S), 0)
    ImageDraw.Draw(ck).line([(cx - R * 0.50, cy + R * 0.02), (cx - R * 0.12, cy + R * 0.40), (cx + R * 0.55, cy - R * 0.38)], fill=255, width=int(S * 0.04), joint='curve')
    lay = Image.alpha_composite(lay, mask_layer((255, 255, 255), ck))
    ring = Image.new('L', (S, S), 0); ImageDraw.Draw(ring).ellipse([cx - R, cy - R, cx + R, cy + R], outline=200, width=int(S * 0.008))
    lay = Image.alpha_composite(lay, mask_layer((235, 248, 255), ring))
    return lay

def due_glyph():
    """기한 계산: 크롬 받침 모래시계 + 주황 모래"""
    lay = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    cx = S * 0.5
    top, bot = S * 0.25, S * 0.75
    capH, capW = S * 0.055, S * 0.40
    gw, neck = S * 0.15, S * 0.025
    g0, g1 = top + capH, bot - capH
    mid = (g0 + g1) / 2
    glass = Image.new('L', (S, S), 0)
    ImageDraw.Draw(glass).polygon([(cx - gw, g0), (cx + gw, g0), (cx + neck, mid), (cx + gw, g1), (cx - gw, g1), (cx - neck, mid)], fill=255)
    glass = glass.filter(ImageFilter.GaussianBlur(S * 0.004))
    caps = Image.new('L', (S, S), 0); cd = ImageDraw.Draw(caps)
    cd.rounded_rectangle([cx - capW / 2, top, cx + capW / 2, top + capH], capH / 2.2, fill=255)
    cd.rounded_rectangle([cx - capW / 2, bot - capH, cx + capW / 2, bot], capH / 2.2, fill=255)
    posts = Image.new('L', (S, S), 0); pd = ImageDraw.Draw(posts)
    for sx in (-1, 1):
        px = cx + sx * (capW / 2 - S * 0.035)
        pd.rounded_rectangle([px - S * 0.014, top + capH * 0.5, px + S * 0.014, bot - capH * 0.5], S * 0.01, fill=255)
    allm = ImageChops.lighter(ImageChops.lighter(glass, caps), posts)
    lay = Image.alpha_composite(lay, soft_shadow(allm, S * 0.012, S * 0.03, S * 0.02, 160))
    # 유리(옅은 청록)
    lay.paste(vgrad((0, g0, 0, g1), (190, 235, 255), (90, 160, 210)), (0, 0), glass.point(lambda v: v * 150 // 255))
    # 모래: 위는 조금, 아래 쌓임
    sand = Image.new('L', (S, S), 0); sd = ImageDraw.Draw(sand)
    st = g0 + (mid - g0) * 0.50
    wt = gw * (1 - (st - g0) / (mid - g0)) + neck * ((st - g0) / (mid - g0))
    sd.polygon([(cx - wt, st), (cx + wt, st), (cx + neck * 0.8, mid), (cx - neck * 0.8, mid)], fill=255)
    sd.polygon([(cx - gw * 0.92, g1 - S * 0.005), (cx + gw * 0.92, g1 - S * 0.005), (cx, g1 - S * 0.11)], fill=255)
    sd.line([(cx, mid), (cx, g1 - S * 0.09)], fill=255, width=int(S * 0.008))
    sand = ImageChops.multiply(sand, glass)
    lay.paste(vgrad((0, g0, 0, g1), (255, 180, 100), (226, 98, 28)), (0, 0), sand)
    # 유리 반사
    hl = Image.new('L', (S, S), 0); hd = ImageDraw.Draw(hl)
    hd.line([(cx - gw * 0.62, g0 + S * 0.03), (cx - neck * 1.6, mid - S * 0.03)], fill=150, width=int(S * 0.014))
    hd.line([(cx - neck * 1.6, mid + S * 0.03), (cx - gw * 0.62, g1 - S * 0.03)], fill=90, width=int(S * 0.012))
    lay = Image.alpha_composite(lay, mask_layer((255, 255, 255), ImageChops.multiply(hl.filter(ImageFilter.GaussianBlur(S * 0.004)), glass)))
    # 크롬 받침 · 기둥
    lay.paste(vgrad((0, top, 0, top + capH), (250, 252, 255), (120, 135, 160)), (0, 0), caps.crop((0, 0, S, int(top + capH + 2))).resize((S, int(top + capH + 2))) if False else caps)
    lay.paste(vgrad((0, top, 0, bot), (235, 240, 250), (130, 145, 170)), (0, 0), posts)
    return lay

def make(glyph):
    img = sphere()
    img = Image.alpha_composite(img, glyph)
    img = gloss(img)
    return img.resize((N, N), Image.LANCZOS)

if __name__ == '__main__':
    out = os.path.join(HERE, 'src')
    a = make(search_glyph()); a.save(os.path.join(out, 'dock-search.png'))
    b = make(cal_glyph()); b.save(os.path.join(out, 'dock-cal.png'))
    c = make(snip_glyph()); c.save(os.path.join(out, 'dock-snip.png'))
    d2 = make(check_glyph()); d2.save(os.path.join(out, 'dock-check.png'))
    e = make(due_glyph()); e.save(os.path.join(out, 'dock-due.png'))
    if len(sys.argv) > 1:
        bg = Image.new('RGBA', (1320, 300), (12, 20, 40, 255))
        for i, im in enumerate([a, b, c, d2, e]):
            s2 = im.resize((240, 240), Image.LANCZOS); bg.paste(s2, (20 + i * 260, 30), s2)
        for i, im in enumerate([a, b, c, d2, e]):
            s3 = im.resize((56, 56), Image.LANCZOS); bg.paste(s3, (20 + i * 70, 230), s3)
        bg.save(os.path.join(sys.argv[1], 'dockicons.png'))
