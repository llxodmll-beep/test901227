"""표지 드론 조종 대원(방화복 상의 · 활동복 하의 · 구조대원 헬멧)과 이륙장을 바꿔 앉힌다(2027-01-02 사용자 요청). cv/base0.png + cv/p3/out.png, 이륙장은 드론 교안 54 · 55쪽 구성(주황 원형 패드 · 떨어진 고깔 · 탁자) → cv/base.png"""
import cv2, numpy as np, os
os.chdir('/tmp/claude-0/s/181949613437/scratchpad/cv'); J = np.float32(cv2.imread('base0.png')); P = np.float32(cv2.resize(cv2.imread('p3/out.png'), (490, 490), interpolation=cv2.INTER_AREA)); x0, y0 = 510, 425
m = np.zeros((490, 490), np.float32); m[24:466, 26:170] = 1; m[112:452, 26:466] = 1; m = np.minimum(cv2.GaussianBlur(m, (0, 0), 7), 1)[..., None]
A = J[y0:y0 + 490, x0:x0 + 490].copy(); d = A - P; w = np.float32((np.abs(d).max(2) < 26) & (A.max(2) < 75))[..., None]; w[20:200, 60:180] = 0; g = lambda q: cv2.GaussianBlur(q, (0, 0), 16); P = P + g(d * w) / (g(w)[..., None] + .02)      # 바탕 밝기를 둘레에 맞춘다
J[y0:y0 + 490, x0:x0 + 490] = A * (1 - m) + P * m; cv2.imwrite('base.png', np.uint8(np.clip(J, 0, 255)))
