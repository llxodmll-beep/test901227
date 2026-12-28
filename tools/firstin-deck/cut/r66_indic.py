"""17쪽 7점 지표 다섯 개의 작은 미니어처(2026-12-28 사용자 요청 「대표적인 미니어처 이모티콘으로」). 화면 230×86 칸의 두 배(460×172).
info = 차량 단말기(출동 지도) + 달리는 펌프차 + 전파 · water = 소화전 → 물탱크차 · risk = 드론 + 영상 모니터 · radio = 무전기 두 대 + 전파 · hand = 상급지휘관 대면보고
쓰는 법: python3 r66_indic.py <indic3d.py 로 뽑은 폴더> [시험 그림]"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/'); R3 = sys.argv[1] + '/'; W, H, Q = 460, 172, 4
def cut(p, box=None): a = Image.open(p).convert('RGBA'); a = a.crop(box) if box else a; return a.crop(a.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox())
def cut2(a): return a.crop(a.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox())
def fit(a, h=None, w=None): k = h / a.height if h else w / a.width; return a.resize((round(a.width * k), round(a.height * k)), Image.LANCZOS)
def put(z, a, x, y, edge=True):
    """어두운 판에서 검은 장비가 묻히지 않게 옅은 밝은 테두리"""
    if edge:
        g = Image.new('RGBA', (a.width + 12, a.height + 12)); al = Image.new('L', g.size); al.paste(a.getchannel('A'), (6, 6)); al = al.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.0)).point(lambda v: int(v * .5)); g = Image.merge('RGBA', [Image.new('L', g.size, c) for c in (190, 206, 230)] + [al]); z.alpha_composite(g, (max(0, x - 6), max(0, y - 6)), (max(0, 6 - x), max(0, 6 - y)))
    z.alpha_composite(a, (x, y))
def waves(z, cx, cy, a0, a1, rs=(20, 36, 52), w=7, c=(255, 138, 52)):
    l = Image.new('RGBA', (W * Q, H * Q)); d = ImageDraw.Draw(l)
    for k, r in enumerate(rs): d.arc([(cx - r) * Q, (cy - r) * Q, (cx + r) * Q, (cy + r) * Q], a0, a1, fill=c + (255 - 45 * k,), width=w * Q)
    z.alpha_composite(l.resize((W, H), Image.LANCZOS))
def info():
    z = new(); t = fit(cut(R3 + 'term.png'), h=168); put(z, t, 0, 2); p = fit(cut(M + 'firstin-s-side-pump-a.webp'), w=212); put(z, p, 196, H - p.height - 4, False); waves(z, 372, 62, -140, -40, (18, 33, 48)); return z
def water():
    z = new(); t = fit(cut(M + 'firstin-s-side-tank-a.webp'), w=338); x = W - 338; put(z, t, x, H - t.height - 6, False); h = fit(cut(R3 + 'hyd.png'), w=134); put(z, h, x - 134 + 9, H - 8 - h.height, False); return z
def risk():
    z = new(); m = cut(M + 'firstin-s-monl2.webp'); m = fit(m.crop((0, 0, m.width, round(m.width * .655))), h=166); put(z, m, W - m.width, 3); d = fit(cut(M + 'iso/s-drone2-e.png'), w=196); put(z, d, 0, 20); waves(z, 168, 128, -38, 38, (14, 28), 6); return z
def radio():
    z = new(); a = fit(cut(R3 + 'radio.png'), h=170); b = fit(cut2(cut(R3 + 'radio.png').rotate(18, Image.BICUBIC, True)), h=170); put(z, a, 132, 1); put(z, b, 262, 1); waves(z, 214, 40, -40, 40, (8, 20, 32), 6); return z
def hand():
    z = new(); a = fit(cut(M + 'iso/fig-cmdr-point-u.webp'), h=170); put(z, a, 146, 1, False); b = fit(cut(M + 'iso/fig-senior-listen.webp'), h=170); put(z, b, 254, 1, False); return z
new = lambda: Image.new('RGBA', (W, H))
if __name__ == '__main__':
    t = Image.new('RGB', (980, 1000), (17, 24, 42)); 
    for i, f in enumerate((info, water, risk, radio, hand)):
        z = f(); z.save(M + 'firstin-s-ind-%s-a.webp' % f.__name__, quality=92, method=6); t.paste(z, (10, 10 + i * 190), z); s = z.resize((230, 86), Image.LANCZOS); t.paste(s, (560, 50 + i * 190), s)
    if len(sys.argv) > 2: t.save(sys.argv[2], quality=93)
