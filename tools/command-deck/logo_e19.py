"""19쪽 새 그림의 인천소방 로고: 운전석 쪽 앞문 한 자리(지휘차 · 물탱크차). 그리고 교안용 크기로 줄인다"""
import sys, cv2, numpy as np
sys.path.insert(0, '/home/user/wt-cmd/tools/command-deck'); from logo_door import door
SP = '/tmp/claude-0/s/181949613437/scratchpad/'; U = 4
def run(src, out, c, r, skew, wipe=None):
    I = cv2.imread(SP + src); I = cv2.resize(I, None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC)
    if wipe: x, y, w, h = [int(v * U) for v in wipe]; m = np.zeros(I.shape[:2], np.uint8); m[y:y + h, x:x + w] = 255; R = np.s_[y - 60:y + h + 60, x - 60:x + w + 60]; I[R] = cv2.inpaint(I[R], m[R], 9, cv2.INPAINT_TELEA)
    q = np.tan(np.radians(skew)); I = door(I, None, None, (c[0] * U, c[1] * U), (r * U * .95, r * U * .95 * q), (0, r * U * 1.03), blur=.4); cv2.imwrite(SP + out, cv2.resize(I, None, fx=1 / U, fy=1 / U, interpolation=cv2.INTER_AREA))
run('e19/hero/out.png', 'e19/hero_logo.png', (788, 1002), 7.6, -8, (795, 995, 14, 8)); run('e19/water/out.png', 'e19/water_logo.png', (426, 638), 23, -2)
