"""47쪽 「우선순위보고」의 달리는 신호(2026-12-28 사용자 요청 「지금은 아무런 모션이 없어」): 6초마다 되풀이되는 움직이는 SVG 두 장.
일반 무전이 먼저 나서다가 멈춰 기다리고 → 긴급 보고가 앞질러 지휘관에게 닿은 뒤 → 일반 무전이 이어진다. python3 r77_signal.py"""
import os; M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/'); T = 6
def an(a, v, k, sp=1): return '<animate attributeName="%s" dur="%ds" repeatCount="indefinite" values="%s" keyTimes="%s"%s/>' % (a, T, ';'.join('%g' % x for x in v), ';'.join('%g' % (x / T) for x in k), ' calcMode="spline" keySplines="%s"' % ';'.join(['.45 0 .4 1'] * (len(v) - 1)) if sp else '')
def make(n, W, H, x0, x1, ye, yn, re, rn):
    q = x0 + (x1 - x0) * .32; s = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">' % (W, H, W, H)
    ke, xe = (0, 1.3, 2.3, 5.5, T), (x0, x0, x1, x1, x1); kn, xn = (0, .3, 1.2, 2.9, 4.7, T), (x0, x0, q, q, x1, x1)
    for y, r, c, ks, xs, on in ((yn, rn, '#C3CDE0', kn, xn, (.1, 5.5)), (ye, re, '#FFB067', ke, xe, (1.0, 5.5))):
        op = an('opacity', (0, 0, 1, 1, 0), (0, on[0], on[0] + .2, on[1], T), 0); end = ks[2] if r == re else ks[4]
        s += '<g opacity="0">%s<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-width="%g" stroke-linecap="round">%s</line><circle cx="%g" cy="%g" r="%g" fill="#F7F9FC" stroke="%s" stroke-width="%g">%s</circle></g>' % (op, x0, y, x0, y, c, r * .62, an('x2', xs, ks), x0, y, r, c, r * .32, an('cx', xs, ks))
        s += '<circle cx="%g" cy="%g" r="%g" fill="none" stroke="%s" stroke-width="%g" opacity="0">%s%s</circle>' % (x1, y, r, c, r * .28, an('r', (r, r, r * 2.1, r * 2.1), (0, end, end + .7, T), 0), an('opacity', (0, 0, .95, 0, 0), (0, end - .02, end, end + .7, T), 0))
    open(M + 'firstin-s-signal-%s-a.svg' % n, 'w').write(s + '</svg>')
make('big', 500, 400, 50, 408, 50, 350, 19, 16)      # 큰 화면: 긴급 위, 일반 아래
make('sum', 660, 130, 34, 584, 100, 30, 15, 13)      # 요약: 일반 위, 긴급 아래
