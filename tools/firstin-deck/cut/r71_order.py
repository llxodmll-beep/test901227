"""41쪽 B 결과(56쪽) 보완 명령 화살표(7회차, 2026-12-28): 말로만 있던 「4층 사다리차로 구조 · 3층 두 번째 방수」가 어디로 향하는 명령인지 보여 준다.
사다리를 펴거나 물을 쏘는 장면은 그리지 않는다(전술을 새로 단정하지 않게). 결과: firstin-s-order-lad-a.svg(사다리차 → 4층 창, 반 바퀴 돌려 그려 두고 rot=180 으로 얹어 오른쪽에서부터 닦이게) · firstin-s-order-wat-a.svg(방수조 → 3층 창)"""
import math
M = 'taestep/media/firstin-s-order-'
def svg(n, W, H, p, c, turn=False):
    a, b = p[-2], p[-1]; t = math.atan2(b[1] - a[1], b[0] - a[0]); L = 34
    e = (b[0] - 22 * math.cos(t), b[1] - 22 * math.sin(t)); d = 'M%g %g C%g %g %g %g %.1f %.1f' % (*p[0], *p[1], *p[2], *e)
    h = ' '.join('%.1f,%.1f' % (b[0] + r * math.cos(t + q), b[1] + r * math.sin(t + q)) for r, q in ((0, 0), (-L, .5), (-L * .72, 0), (-L, -.5)))
    g = '<path d="%s" fill="none" stroke="#0B1121" stroke-opacity=".75" stroke-width="17" stroke-linecap="round"/><polygon points="%s" fill="#0B1121" stroke="#0B1121" stroke-width="9" stroke-linejoin="round"/><path d="%s" fill="none" stroke="%s" stroke-width="9" stroke-linecap="round" stroke-dasharray="24 17"/><polygon points="%s" fill="%s"/>' % (d, h, d, c, h, c)
    if turn: g = '<g transform="rotate(180 %g %g)">%s</g>' % (W / 2, H / 2, g)
    open(M + n + '-a.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">%s</svg>' % (W, H, W, H, g))
svg('lad', 700, 300, [(680, 280), (610, 60), (230, -10), (26, 112)], '#FF8A3D', True)      # 놓는 자리 (650, 190)
svg('wat', 160, 180, [(30, 165), (20, 110), (60, 70), (110, 18)], '#3CC4BC')      # 놓는 자리 (520, 465)
