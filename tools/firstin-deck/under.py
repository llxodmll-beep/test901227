"""전체 장면이 새 전체 장면에 다 덮이면 밑장을 내린다(2026-12-31 끊김 점검) — 보이는 모습은 같고, 가려진 장면의 불 · 경광등 · 큰 그림을 계속 그리지 않게 한다.
엔진의 퇴장 효과 `under`(exitHold 초 뒤에 내림)를 쓴다. 글은 건드리지 않는다."""


def full(e):
    return (e['type'] == 'image' and e['x'] <= 0 and e['y'] <= 0 and e['x'] + e['w'] >= 1920 and e['y'] + e['h'] >= 1080
            and (e.get('mask') or 'none') == 'none' and not e.get('hide') and e.get('op') in (None, 1) and not str(e.get('src')).endswith(('.svg', '.png')))


def apply(slides):
    log = []
    for no, s in enumerate(slides, 1):
        E = s['els']; last = max([e.get('step') or 0 for e in E] + [e.get('exit') or 0 for e in E])
        cov = [(i, e) for i, e in enumerate(E) if e.get('step') and full(e)]
        hold = lambda b: round((b.get('delay') or 0) + (b.get('dur') or .8) + .4, 2)
        good = []
        for i, b in reversed(cov):      # 끝까지 남거나, 물러나는 그 클릭에 다른 전체 장면이 위에 이어지는 것만
            nx = [c for j, c in good if j > i and c['step'] == b.get('exit')] if b.get('exit') else []
            if b.get('exit') and not nx: continue
            if nx: b['exitAnim'] = 'under'; b['exitHold'] = min(hold(c) for c in nx)
            good.append((i, b))
        n = 0
        for i, e in enumerate(E):
            if e.get('exit') or e['type'] != 'image' or not (e.get('fx') or e.get('idle') or e.get('vsrc') or e.get('walk') or e.get('kb') or e['w'] * e['h'] > 120000): continue
            k = [((b['step'], hold(b)) if b['step'] > (e.get('step') or 0) else (b['step'] + 1, .1)) for j, b in good if j > i and b['step'] >= (e.get('step') or 0)]
            k = [x for x in k if x[0] <= last]
            if k: e['exit'], e['exitHold'] = min(k); e['exitAnim'] = 'under'; n += 1
        if n: log.append((no, n))
    print('덮인 밑장 내리기(쪽, 개수)', log)
