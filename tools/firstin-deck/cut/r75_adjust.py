"""37쪽 「유효성 평가 및 조정」 칸 그림(2026-12-28 사용자 지적 「좌측꺼는 너무 물만 보인다」).
예전: 세로로 긴 그림(both-ba)을 납작한 가로 칸에 넣어 대원 · 불이 잘리고 물줄기만 남았다 → 칸 비율(388×174)에 맞춘 전용 그림: 왼쪽 = 불에 방수(효과 확인), 오른쪽 = 직상층 구조(임무 조정).
쓰는 법: SHOT=<장면 캡처 폴더> python3 r75_adjust.py <나올 webp> [미리보기]"""
import os, sys; from PIL import Image, ImageDraw, ImageFilter
A = Image.open(os.environ['SHOT'] + '/43_1.jpg').convert('RGB'); K = A.width / 1920; Q = 2; W, H = 1164, 522
def cut(cx, cy, w, W_): h = w * H / W_; return A.crop([round(v * K) for v in (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)]).resize((W_ * Q, H * Q), Image.LANCZOS).filter(ImageFilter.UnsharpMask(3, 60, 2))
T, B, L, L2 = 690, 590, 700, 640      # 가르는 선의 위 · 아래 x, 왼쪽 · 오른쪽 그림 너비
z = Image.new('RGB', (W * Q, H * Q)); z.paste(cut(*[float(v) for v in os.environ.get('LC', '717,388,322').split(',')], L), (0, 0)); r = Image.new('RGB', z.size); r.paste(cut(*[float(v) for v in os.environ.get('RC', '643,178,232').split(',')], L2), ((W - L2) * Q, 0))
m = Image.new('L', z.size); ImageDraw.Draw(m).polygon([(T * Q, 0), (W * Q, 0), (W * Q, H * Q), (B * Q, H * Q)], fill=255); z.paste(r, (0, 0), m); d = ImageDraw.Draw(z); d.line((T * Q, -4, B * Q, H * Q + 4), fill=(255, 255, 255), width=8 * Q)
y = H * .83 * Q; x, R = (T + (B - T) * .83) * Q, 42 * Q; d.ellipse((x - R, y - R, x + R, y + R), fill=(226, 92, 14), outline=(255, 255, 255), width=6 * Q); s = R * .42; d.line((x - s, y, x + s * .8, y), fill=(255, 255, 255), width=9 * Q); d.line((x + s * .1, y - s * .85, x + s, y, x + s * .1, y + s * .85), fill=(255, 255, 255), width=9 * Q, joint='curve')
z = z.resize((W, H), Image.LANCZOS); z.save(sys.argv[1], quality=88, method=6)
if len(sys.argv) > 2: z.save(sys.argv[2], quality=94)
