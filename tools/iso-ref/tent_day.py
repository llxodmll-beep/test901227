"""해설집(실기평가표 해설)의 3D 임시의료소를 낮 색 · 큰 판으로 다시 뽑는다(2026-12-26 사용자 요청 「의료소 업그레이드 · 해설집 교안이랑 안 맞아」).
모양 · 글자 · 물건은 tools/firstin-deck/town/tent3d.py 그대로, 바꾸는 것은 빛(저녁 → 낮) · 받침 · 크기뿐.
  <bpy 있는 python> tools/iso-ref/tent_day.py <나올 PNG> [표본 수]  → 사람 · 배경은 tent_comp.py 가 얹는다"""
import sys, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../firstin-deck/town/'); s = open(D + 'tent3d.py', encoding='utf8').read()
def r(a, b):
    global s; assert a in s, a; s = s.replace(a, b)
r('(.60, .56, .86, 1)', '(.86, .90, 1, 1)'); r('default_value = .62', 'default_value = .62'); r('1.7, (.93, .88, 1.)', '1.55, (1, .96, .90)'); r('.6, (.75, .72, 1.)', '.35, (.90, .94, 1.)'); r('l.energy = 62; l.color = (1, .82, .58)', 'l.energy = 30; l.color = (1, .95, .88)')
r('WPX, HPX, K = 420, 420, 3', 'WPX, HPX, K = 470, 420, 4'); r("threads = 3", "threads = 2")
r("box(0, 0, .02, L + .1, W + .1, .04, M['mat_'], .01)", "M['base'] = mat('base', 'BDB4AB', .9); M['floor'] = mat('floor', '85868C', .95); box(0, 0, -.09, L + 1.0, W + 1.0, .16, M['base'], .07); box(0, 0, -.005, L + .84, W + .84, .012, M['floor'], .004); box(0, 0, .02, L + .1, W + .1, .04, M['mat_'], .01)")
g = dict(__name__='tent', __file__=D + 'tent3d.py'); exec(compile(s, 'tent3d', 'exec'), g)
