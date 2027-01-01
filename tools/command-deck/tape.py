"""파이어라인 무늬(2027-01-01 사용자가 준 실물 사진 기준): 노란 띠에 검은 새매 표식 · 출입금지 · FIRE LINE. 실물의 「화재조사중」은 불을 끄는 중인 장면과 맞지 않아 뺐다."""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
Fd = '/home/user/test901227/.claude/skills/bookforge/assets/fonts/'; EM = '/home/user/test901227/taestep/media/ref-logo/fire-symbol.png'
def emblem(h):      # 한 색(검정)으로 찍힌 새매: 밝은 곳은 바탕이 비친다
    a = np.array(Image.open(EM).convert('RGBA')).astype(np.float32); al = a[..., 3] / 255; L = a[..., :3].mean(2); al = al * (1 if al.min() < .5 else (L < 244)); y, x = np.where(al > .3); s = np.s_[y.min():y.max() + 1, x.min():x.max() + 1]; al, L = al[s], L[s]; ink = al * np.clip(1.15 - (L - np.percentile(L[al > .5], 20)) / 260, .35, 1); k = h / ink.shape[0]; return cv2.resize(ink, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
def tex(h=120):
    f = ImageFont.truetype(Fd + 'Pretendard-Bold.ttf', int(h * .70)); gap = int(h * .62); P = []
    for s in ('출입금지', 'FIRE LINE'):
        im = Image.new('L', (int(f.getlength(s)) + 8, h)); ImageDraw.Draw(im).text((4, h / 2), s, font=f, fill=255, anchor='lm', stroke_width=1, stroke_fill=255); P.append(np.array(im.resize((int(im.width * .80), h), 3)).astype(np.float32) / 255)
    e = emblem(int(h * .66)); E_ = np.zeros((h, e.shape[1]), np.float32); y = (h - e.shape[0]) // 2; E_[y:y + e.shape[0]] = e; z = np.zeros((h, gap), np.float32); m = np.hstack([z, E_, z, P[0], z, P[1]])[..., None]; return np.float32([22, 190, 250]) * (1 - m * .94) + np.float32([22, 22, 24]) * m * .94
if __name__ == '__main__': t = tex(); print(t.shape); cv2.imwrite('/tmp/claude-0/s/181949613437/scratchpad/out/k.png', np.hstack([t, t]))
