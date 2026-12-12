# 지휘역량강화센터 패치(taestep/media/ref-logo/cmd-center-patch.jpg)로 입체 아이콘 · 단추 그림 만들기
#  - 금속 테두리(위는 밝고 아래는 어두운 경사) + 안쪽 그림자 + 위쪽 유리 광택 + 아래 그림자
#  - 큰 크기(32 이상) = 패치 전체, 작은 크기(16 · 20 · 24) = 가운데 소방관 그림만
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np, sys, os
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../taestep/media/ref-logo/cmd-center-patch.jpg')
src = Image.open(SRC).convert('RGB')
CX, CY, R = 500, 490, 474

def disc(n, inset=0):
    m = Image.new('L', (n, n), 0)
    ImageDraw.Draw(m).ellipse([inset, inset, n - 1 - inset, n - 1 - inset], fill=255)
    return m

def badge(N, crop_r=R, bezel=0.055):
    """N 크기의 입체 배지(투명 바탕). 4배로 그린 뒤 줄임."""
    S = N * 4
    out = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    nx, ny = (xx - S / 2) / (S / 2), (yy - S / 2) / (S / 2)
    # 1) 금속 테두리: 위-왼쪽 밝게, 아래-오른쪽 어둡게 + 가는 빛줄
    t = np.clip((nx * 0.45 + ny * 0.9 + 1) / 2, 0, 1)
    light, dark = np.array([236, 240, 246]), np.array([70, 78, 92])
    col = light * (1 - t[..., None]) + dark * t[..., None]
    shine = np.exp(-((np.arctan2(ny, nx) + 2.2) ** 2) / 0.12) * 60     # 왼쪽 위 반짝임
    col = np.clip(col + shine[..., None], 0, 255)
    ring = Image.fromarray(np.dstack([col, np.full((S, S), 255)]).astype(np.uint8), 'RGBA')
    out.paste(ring, (0, 0), disc(S))
    # 테두리 안쪽 경계(어두운 홈)
    b = int(S * bezel)
    groove = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(groove).ellipse([b - S * 0.012, b - S * 0.012, S - 1 - b + S * 0.012, S - 1 - b + S * 0.012], fill=(20, 24, 32, 255))
    out = Image.alpha_composite(out, groove)
    # 2) 패치
    inner = S - 2 * b
    box = (CX - crop_r, CY - crop_r, CX + crop_r, CY + crop_r)
    patch = src.crop(box).resize((inner, inner), Image.LANCZOS).convert('RGBA')
    patch.putalpha(disc(inner))
    out.paste(patch, (b, b), patch)
    # 3) 안쪽 그림자(테두리 밑으로 패치가 살짝 들어간 느낌) — 위쪽이 더 진함
    sh = Image.new('L', (S, S), 0)
    d = ImageDraw.Draw(sh)
    d.ellipse([b, b, S - 1 - b, S - 1 - b], fill=150)
    d.ellipse([b + S * 0.02, b + S * 0.035, S - 1 - b - S * 0.02, S - 1 - b + S * 0.005], fill=0)
    sh = sh.filter(ImageFilter.GaussianBlur(S * 0.018))
    sh = ImageChops.multiply(sh, disc(S, b))
    out = Image.alpha_composite(out, Image.merge('RGBA', [Image.new('L', (S, S), 0)] * 3 + [sh]))
    # 4) 위쪽 유리 광택(위에서 아래로 옅어짐)
    gl = np.zeros((S, S), np.float32)
    ex, ey, ew, eh = S / 2, S * 0.30, S * 0.40, S * 0.27
    inside = ((xx - ex) / ew) ** 2 + ((yy - ey) / eh) ** 2 <= 1
    fade = np.clip(1 - (yy - (ey - eh)) / (2 * eh), 0, 1) ** 1.6
    gl[inside] = (fade[inside] * 95)
    glm = Image.fromarray(gl.astype(np.uint8), 'L').filter(ImageFilter.GaussianBlur(S * 0.006))
    glm = ImageChops.multiply(glm, disc(S, b))
    out = Image.alpha_composite(out, Image.merge('RGBA', [Image.new('L', (S, S), 255)] * 3 + [glm]))
    # 5) 아래쪽 은은한 반사광(바닥에서 올라오는 빛)
    rl = np.zeros((S, S), np.float32)
    ins2 = ((xx - S / 2) / (S * 0.30)) ** 2 + ((yy - S * 0.90) / (S * 0.07)) ** 2 <= 1
    rl[ins2] = 40
    rlm = Image.fromarray(rl.astype(np.uint8), 'L').filter(ImageFilter.GaussianBlur(S * 0.02))
    rlm = ImageChops.multiply(rlm, disc(S, b))
    out = Image.alpha_composite(out, Image.merge('RGBA', [Image.new('L', (S, S), 255)] * 3 + [rlm]))
    # 바깥 가장자리 매끈하게
    a = ImageChops.multiply(out.getchannel('A'), disc(S, 1))
    out.putalpha(a)
    return out.resize((N, N), Image.LANCZOS)

def with_shadow(img, N):
    """아이콘용: 아래로 떨어지는 부드러운 그림자를 깔고 배지를 조금 작게"""
    S = N * 4
    canvas = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    k = 0.90
    bs = int(S * k)
    big = img.resize((bs, bs), Image.LANCZOS)
    off = (S - bs) // 2
    shadow = Image.new('L', (S, S), 0)
    ImageDraw.Draw(shadow).ellipse([off + S * 0.02, off + S * 0.05, off + bs - S * 0.02, off + bs + S * 0.03], fill=120)
    shadow = shadow.filter(ImageFilter.GaussianBlur(S * 0.025))
    canvas = Image.alpha_composite(canvas, Image.merge('RGBA', [Image.new('L', (S, S), 0)] * 3 + [shadow]))
    canvas.paste(big, (off, off - int(S * 0.012)), big)
    return canvas.resize((N, N), Image.LANCZOS)

full = badge(512)
full.save('src/logo.png')                                   # 단추 · 검색창 머리 (그림자는 프로그램이 그림)
small = badge(256, crop_r=int(R * 0.62), bezel=0.07)
icon_full = with_shadow(badge(512), 256)
imgs = [icon_full.resize((s, s), Image.LANCZOS) for s in (256, 128, 64, 48, 40, 32)] + \
       [small.resize((s, s), Image.LANCZOS) for s in (24, 20, 16)]
imgs[0].save('src/app.ico', format='ICO', sizes=[(i.width, i.height) for i in imgs], append_images=imgs[1:])
if len(sys.argv) > 1:
    out = sys.argv[1]
    bg = Image.new('RGBA', (1100, 300), (235, 238, 243, 255))
    x = 20
    for im2, sc in [(imgs[0], 1), (full.resize((200, 200), Image.LANCZOS), 1), (imgs[3], 4), (imgs[5], 4), (imgs[8], 6)]:
        b2 = im2.resize((im2.width * sc, im2.height * sc), Image.NEAREST)
        bg.paste(b2, (x, 20), b2); x += b2.width + 20
    dark = Image.new('RGBA', (300, 300), (12, 20, 40, 255))
    d2 = full.resize((120, 120), Image.LANCZOS); dark.paste(d2, (90, 90), d2)
    bg.save(os.path.join(out, 'logo3d.png')); dark.save(os.path.join(out, 'logo3d-dark.png'))
