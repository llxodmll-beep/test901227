"""29쪽 바탕 넓히기(2027-01-02 사용자 요청 「29쪽에 시설 넣기」): 두 통제선 사이 마당만 세로로 늘리고 전체를 조금 물러서 본다. 공장과 제1통제선 사이 거리는 그대로 비례한다."""
import numpy as np, cv2
SW, SH, ADD, A, B, XA, XB = 1448, 1086, 170, 720., 940., 90., 1358.; SC = SH / (SH + ADD); MG = (SW - SW * SC) / 2
fy = lambda y: np.where(y < A, y, np.where(y < B, A + (y - A) * (B - A + ADD) / (B - A), y + ADD)) * SC
def fx(x): x = np.asarray(x, float); L = MG + XA * SC; R = MG + XB * SC; return np.where(x < XA, x / XA * L, np.where(x > XB, R + (x - XB) / (SW - XB) * (SW - R), MG + x * SC))
mp = lambda p: (float(fx(p[0])), float(fy(np.float64(p[1]))))
def widen(I):
    xs, ys = np.linspace(-20, SW + 20, 6000), np.linspace(-20, SH + 20, 5000); X = np.interp(np.arange(SW), fx(xs), xs); Y = np.interp(np.arange(SH), fy(ys), ys); mx, my = np.meshgrid(np.float32(X), np.float32(Y)); return cv2.remap(I, mx, my, cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
