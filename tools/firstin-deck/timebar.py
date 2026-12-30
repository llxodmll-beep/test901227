# -*- coding: utf-8 -*-
"""「오늘의 진행 순서」 시간 띠(2026-12-30 사용자 요청 — 선착대장 · 지휘대장 교안이 함께 쓴다).
같은 폭의 카드에서 실제 길이의 칸으로 색 띠가 이어진다: 카드 = 무엇을, 아래 자 = 얼마나.
참고: 시간에 비례한 폭 · 칸 안에 이름 직접 쓰기 · 1분 눈금(5분마다 길게) · 쉬는 시간은 빗금.
bar(S, T, I, name, media, seg, cards, ...) → 요소 목록. seg = [(이름, 분, 색, 카드 번호 또는 None, 본론인가)]"""
import os


def _w(media, f, w, h, body): open(os.path.join(media, f), 'w', encoding='utf-8').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %g %g" width="%g" height="%g" preserveAspectRatio="none">%s</svg>\n' % (w, h, w, h, body)); return f


def bar(S, T, I, name, media, seg, x0=96, W=1728, cx=lambda k: 96 + 290 * k, cw=278, yc=706, yb=772, h=66, t0=2.3, dur=2.4, fs=30, fl=28):
    tot = float(sum(s[1] for s in seg)); o, acc = [], 0; px = lambda m: x0 + W * m / tot; tm = lambda m: round(t0 + dur * m / tot, 2); rule = []; ver = 'a'; names = []
    for i, (a, n, col, card, main) in enumerate(seg):
        s, e = px(acc), px(acc + n) - (4 if i < len(seg) - 1 else 0); d = tm(acc)
        if card is not None:      # 카드 → 칸 띠
            l, r = min(cx(card), s), max(cx(card) + cw, e); H = yb - yc; f = lambda v: round(v - l, 1)
            p = 'M%g 0H%gC%g %g %g %g %g %gH%gC%g %g %g %g %g 0Z' % (f(cx(card)), f(cx(card) + cw), f(cx(card) + cw), H * .55, f(e), H * .45, f(e), H, f(s), f(s), H * .45, f(cx(card)), H * .55, f(cx(card)))
            g = _w(media, '%s-rib%d-%s.svg' % (name, card, ver), round(r - l, 1), H, '<path d="%s" fill="%s" fill-opacity="%s"/>' % (p, col, .62 if main else .42)); o.append(I(round(l, 1), yc, round(r - l, 1), H, g, fit='fill', anim='fade', dur=.5, delay=d, rd=0))
        o.append(S(round(s, 1), yb, round(e - s, 1), h, col, shape='rect', radius=0, anim='wipe', ease='linear', dur=round(dur * n / tot + .05, 2), delay=d, rd=0)); names.append(T(round((s + e) / 2 - max(e - s, 90) / 2, 1), yb, round(max(e - s, 90), 1), h - 10, a, fs, '#FFFFFF', 800, 'center', anim='fade', delay=round(d + .15, 2), rd=0, ls=-.03, lh=round((h - 10) / fs, 3)))
        if a == '쉼': rule.append('<g clip-path="url(#c)">' + ''.join('<path d="M%g %gl%g %g" stroke="#0B1121" stroke-opacity=".28" stroke-width="7"/>' % (s - x0 - h + 20 * j, h, h, -h) for j in range(int((e - s + h) / 20) + 1)) + '</g><clipPath id="c"><rect x="%g" y="0" width="%g" height="%g"/></clipPath>' % (s - x0, e - s, h))
        if main: o += [S(round(s, 1), yb + h + 6, round(e - s, 1), 5, col, shape='rect', radius=0, anim='wipe', dur=.5, delay=round(d + .3, 2), rd=0), T(round((s + e) / 2 - 90, 1), yb + h + 16, 180, 42, '본론 %d분' % n, fl, '#FFB98A', 800, 'center', anim='fade', delay=round(d + .4, 2), rd=0, lh=1.4)]
        acc += n
    k = W / tot; rule.append('<path d="%s" stroke="#fff" stroke-opacity=".5" stroke-width="1.6"/>' % ''.join('M%g %gv-%g' % (round(m * k, 1), h, 15 if m % 5 == 0 else 8) for m in range(1, int(tot))))
    o.append(I(x0, yb, W, h, _w(media, '%s-rule-%s.svg' % (name, ver), W, h, ''.join(rule)), fit='fill', anim='wipe', ease='linear', dur=dur, delay=t0, rd=0)); o += names; acc = 0
    for i, m in enumerate([0] + [sum(s[1] for s in seg[:j + 1]) for j in range(len(seg))]):
        end = m == tot; o.append(T(round(px(m) - (0 if not m else 160 if end else 80), 1), yb + h + 16, 160, 42, '%d%s' % (m, '분' if not m or end and seg[-1][1] > 8 else ''), fl, '#D3DCEC', 700, 'left' if not m else 'right' if end else 'center', anim='fade', delay=tm(m), rd=0, lh=1.4))
    return o
