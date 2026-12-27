"""34쪽 후착대가 들어오는 옆길에서 차 앞을 가리는 것들(2026-12-27 사용자 지적 「나무 건물 뒤로 이런건 기본 · 건물 밟고 올라오는거 같이 하지말구」):
길 왼쪽 아래(보는 사람 쪽)의 집 · 담장 · 꽃나무 · 가로수 · 전봇대 두 개 · 전깃줄을 바탕에서 오려 차 위에 다시 덮는다 → firstin-s-late-fg3.png (바탕 2500×1410 의 네모 1130,60~1770,560 · 2배)"""
import os, cv2, numpy as np
from PIL import Image
M = os.path.dirname(os.path.abspath(__file__)) + '/../../../taestep/media/firstin-'; BX = (1130, 60, 1770, 560); Q = 2
b = np.asarray(Image.open(M + 'g-deploy-nw-h-c9h.jpg').convert('RGB'))[BX[1]:BX[3], BX[0]:BX[2]]; b = cv2.resize(b, None, fx=Q, fy=Q, interpolation=cv2.INTER_CUBIC); H, W = b.shape[:2]; f = b.astype(np.float32); yy, xx = np.mgrid[:H, :W]; X, Y = xx / Q + BX[0], yy / Q + BX[1]
def poly(p, m): cv2.fillPoly(m, [np.int32([((x - BX[0]) * Q * 8, (y - BX[1]) * Q * 8) for x, y in p])], 255, cv2.LINE_AA, 3); return m
m = np.zeros((H, W), np.uint8)
poly([(1130, 78), (1165, 74), (1200, 72), (1222, 80), (1240, 98), (1244, 125), (1238, 142), (1252, 143), (1312, 170), (1386, 202.5), (1386, 206), (1406, 226), (1406, 285), (1420, 290), (1442.5, 303), (1443.5, 353), (1452, 366), (1466, 384), (1470, 398), (1466, 418), (1440, 440), (1400, 445), (1130, 445)], m)      # 집 · 담장 · 가로수
g = (f[..., 1] > f[..., 2] + 14) & (f[..., 1] > f[..., 0] - 2) & (((X > 1225) & (X < 1256) & (Y > 80) & (Y < 150)) | ((X > 1440) & (X < 1482) & (Y > 340) & (Y < 440))); g = cv2.morphologyEx(cv2.morphologyEx(g.astype(np.uint8) * 255, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); m = np.maximum(m, g)
poly([(1416, 284), (1420, 276), (1428, 272), (1436, 267), (1443, 268), (1449, 275), (1452, 285), (1456, 291), (1457, 299), (1464, 304), (1470, 314), (1473, 324), (1472, 334), (1467, 343), (1462, 351), (1455, 354), (1444, 352), (1440, 303)], m)      # 담장 끝에 늘어진 덤불
for p in (((1405.6, 76), (1416.6, 76), (1417, 287), (1406, 287)), ((1398, 127), (1425, 127), (1425, 151), (1398, 151)), ((1539.5, 206), (1554.5, 206), (1554.5, 540), (1538.5, 540)), ((1529, 300), (1541, 300), (1541, 334), (1529, 334)), ((1553, 296), (1577.5, 293), (1577.5, 332), (1553, 335)), ((1522, 243), (1526, 256), (1580, 232), (1576, 220)), ((1522, 272), (1526, 285), (1576, 263), (1572, 252))): poly(p, m)
w = np.zeros((H, W), np.uint8)
for p in (((1524, 250), (1497, 268), (1465, 285), (1430, 297), (1380, 312)), ((1538, 252), (1500, 280), (1460, 300), (1438, 308)), ((1530, 279), (1500, 295), (1470, 309), (1440, 317))): cv2.polylines(w, [np.int32([((x - BX[0]) * Q, (y - BX[1]) * Q) for x, y in p])], False, 255, 16)
lum = f.mean(-1); thin = (cv2.medianBlur(lum.astype(np.uint8), 13).astype(np.float32) - lum > 15) & (w > 0); m = np.maximum(m, cv2.dilate(thin.astype(np.uint8) * 255, np.ones((2, 2), np.uint8)))
m = cv2.GaussianBlur(m, (0, 0), .8); o = np.dstack([b, m]); o[m < 3] = 0; Image.fromarray(o, 'RGBA').save(M + 's-late-fg3.png', optimize=True); print(o.shape, os.path.getsize(M + 's-late-fg3.png') // 1024, 'KB')
