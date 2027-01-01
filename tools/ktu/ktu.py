"""「지휘역량강화센터 로고 + KTU 서명」 묶음을 실기평가표 해설 두 교안의 표지와 마지막 장에 넣는다(2027-01-02 사용자 요청).
원본 = ktu-mark-*.svg(획을 직접 그린 서명 · pro.py + pro2.py, 글꼴 아님). 어두운 바탕 = dark, 밝은 바탕 = light. 크기는 사용자가 대 · 중 · 소 가운데 「작은 크기」로 정함(표지 폭 208 · 마지막 장 190).
두 생성기(firstin-deck/gen.py · command-deck/deck.py)가 맨 끝에 부른다. 이미 들어 있으면 그대로 둔다.
직접 실행: python3 tools/ktu/ktu.py <교안 JSON> [들여쓰기 칸]"""
MARK, RT = 'media/ktu-mark-dark.webp', 330 / 930
ALT = '인천소방학교 지휘역량강화센터 로고에서 Ktu 서명을 나란히 둔 제작자 표시'


def im(i, x, y, w, **k): return dict(dict(id=i, type='image', x=x, y=y, w=w, h=round(w * RT), src=MARK, fit='contain', px=50, py=50, zoom=1, mask='none', radius=0, anim='wipe', dur=1.3, alt=ALT, rd=0), **k)


def apply(slides):
    by = {s['id']: s for s in slides}
    c = by['cover']; E = c['els']
    if not any(e['id'] == 'ktu' for e in E):
        cmd = 'command-cover' in str([e.get('src') for e in E])      # 지휘대장 표지는 제목 아래 글이 있어 위쪽을 조금 올린다
        E[:] = [e for e in E if 'icc-patch' not in str(e.get('src'))]      # 로고는 아래 묶음으로 옮김(한 화면에 두 번 나오지 않게)
        for e in E:
            h = e.get('html') or ''
            if h == '지휘역량강화센터' or h.startswith('INCIDENT COMMAND'): e['x'] = 96 if h[0] == '지' else 99
            if cmd and e['type'] == 'text' and 280 <= e['y'] < 830: e['y'] -= 62
            if h.startswith('교수요원'): e['html'] = '제작 · ' + h; e['w'] += 60; dl = e.get('delay') or 1; last = e
        E.insert(E.index(last), im('ktu', 95, 826, 208, delay=max(.6, dl - .2)))
    k = by['keep3']; E = k['els']
    if not any(e['id'] == 'ktu' for e in E):
        st = max([e.get('step') or 0 for e in E]) if any('오늘 가져갈' in (e.get('html') or '') and e.get('step') for e in E) else 0
        o = dict(step=st) if st else {}
        t = dict([x for x in E if x['type'] == 'text' and x.get('html')][0])
        def tx(i, y, h, html, fs, color, d): return {**{q: v for q, v in t.items() if q not in ('step', 'exit', 'exitAnim', 'exitHold', 'dur', 'ease', 'rdx', 'emph', 'idle')}, 'id': i, 'x': 1074, 'y': y, 'w': 540, 'h': h, 'html': html, 'fs': fs, 'color': color, 'align': 'right', 'anim': 'fade', 'delay': d, 'rd': 0, **o}
        E += [im('ktu', 1636, 74, 190, delay=.5, **o),
              tx('ktu1', 62, 50, '제작 &nbsp;<b style="color:#FFFFFF;font-weight:800">김태의</b>', 34, '#C3CBDC', .9),
              tx('ktu2', 114, 40, '인천소방학교 지휘역량강화센터', 26, '#C3CBDC', 1.0)]
    return slides


if __name__ == '__main__':
    import json, sys
    d = json.load(open(sys.argv[1], encoding='utf-8')); apply(d['slides'])
    json.dump(d, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, **(dict(indent=int(sys.argv[2])) if len(sys.argv) > 2 else dict(separators=(',', ':'))))
