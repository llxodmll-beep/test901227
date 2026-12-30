#!/usr/bin/env python3
"""공기호흡기 V5 — V4 를 복사해 분석 결과대로 다듬는다(2026-12-30 사용자 지시 「V5 복사본으로 진행」).
V4 는 고치지 않는다. V5 가 이미 있으면 멈춘다(웹에서 고친 V5 를 덮어쓰지 않게). 쓰기: python3 tools/scba-deck/v5_make.py

고치는 것
  1) 발표자 노트에서 제작 메모(예전 판 꾸밈 기록 · 시간 조정 경위 · 옮긴 경위 · 그림 파일 경로 · 장면 설명)를 빼서
     docs/공기호흡기-교안-제작메모.md 로 옮긴다. 말할 것 · 진행 · 출처 · 확인 필요 · 그림 출처는 남긴다.
  2) 휴대폰 세로 읽기 보기
     - 13장: 계산 도구의 글이 읽기 목록에 나오지 않음 → 화면에는 안 보이고(글자색 투명) 읽기 목록에만 나오는 글을 둔다.
     - 16장: 「55」와 「bar」가 따로 읽힘 → 장에 pv 1920(그림 폭 그대로)을 줘 숫자와 단위를 한 낱말로 잇게 한다.
"""
import json, os, re, sys, datetime
D = 'taestep/decks/'
N4 = '공기호흡기 착용 이론 · 실습 (소방안전관리자 120분) V4'
N5 = '공기호흡기 착용 이론 · 실습 (소방안전관리자 120분) V5'
MEMO = 'docs/공기호흡기-교안-제작메모.md'

# 제작 메모로 보는 노트 꼬리표(줄 머리)
CUT = re.compile(r'^\s*\[(V\d[^\]]*|시간 조정[^\]]*|옮김|사진|장면)\]')


def split_notes(n):
    keep, cut = [], []
    for l in (n or '').split('\n'):
        (cut if CUT.match(l) else keep).append(l)
    while keep and not keep[-1].strip():
        keep.pop()
    txt = re.sub(r'\n{3,}', '\n\n', '\n'.join(keep))
    return txt, cut


def main():
    if os.path.exists(D + N5 + '.json') and '--force' not in sys.argv:
        sys.exit('V5 가 이미 있습니다 — 덮어쓰지 않습니다(웹에서 고친 내용이 사라짐).')
    d = json.load(open(D + N4 + '.json', encoding='utf-8'))
    d['id'] = d['title'] = N5
    now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
    d['created'] = d['modified'] = now

    # 1) 노트 정리
    memo = ['# 공기호흡기 교안 제작 메모', '',
            'V5 를 만들 때(2026-12-30) 발표자 노트에서 옮겨 온 제작 기록이다. 강의 때 말할 내용은 없다.',
            '원래 자리: `taestep/decks/' + N4 + '.json` 의 같은 장 노트(V4 에는 그대로 남아 있음).', '']
    moved = 0
    for i, s in enumerate(d['slides'], 1):
        txt, cut = split_notes(s.get('notes'))
        if cut:
            s['notes'] = txt
            moved += len(cut)
            memo += [f'## {i}장 ({s.get("id")})', ''] + ['- ' + l.strip() for l in cut] + ['']

    # 2-1) 13장 — 읽기 목록에만 나오는 계산 글
    s13 = d['slides'][12]
    assert s13['id'] == 'time'
    if not any(e['id'] == 'v5-rd13' for e in s13['els']):
        at = next(k for k, e in enumerate(s13['els']) if e['id'] == 's0329')
        s13['els'].insert(at, {
            'id': 'v5-rd13', 'type': 'text', 'x': '128', 'y': '150', 'w': '1300', 'h': '40',
            'html': '교재 예시: 6.8 L 용기를 300 bar 로 채우면 약 2,040 L'
                    '<br>가만히 앉아 숨 쉴 때(1분에 40 L) — 약 51분'
                    '<br>긴장하고 계단을 오를 때(1분에 80 L) — 약 25분'
                    '<br>제품에 적힌 시간은 가만히 숨 쉴 때 기준 — 실제로는 훨씬 짧아집니다',
            'fs': '30', 'color': 'transparent', 'weight': '500', 'align': 'left', 'lh': '1.4', 'anim': 'none'})
        s13['notes'] += '\n[휴대폰 세로] 계산 도구의 글은 읽기 목록에 나오지 않아, 화면에는 안 보이는 글(v5-rd13 · 글자색 투명)로 같은 내용을 넣음(2026-12-30). 계산 도구 숫자를 바꾸면 이 글도 함께 고침.'

    # 2-2) 16장 — 숫자와 단위를 한 낱말로
    s16 = d['slides'][15]
    assert s16['id'] == 'alarm'
    s16['pv'] = 1920

    open(D + N5 + '.json', 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')

    p = D + 'index.json'
    raw = open(p, encoding='utf-8').read()
    ix = json.loads(raw)
    ind = 1 if raw.startswith('{\n "') else 2 if raw.startswith('{\n  "') else None
    ix['items'] = [i for i in ix['items'] if i['id'] != N5]
    k = next(n for n, i in enumerate(ix['items']) if i['id'] == N4)
    e = dict(ix['items'][k]); e.update(id=N5, title=N5, modified=now, slides=len(d['slides']))
    ix['items'].insert(k + 1, e)
    open(p, 'w', encoding='utf-8').write(json.dumps(ix, ensure_ascii=False, indent=ind) + ('\n' if raw.endswith('\n') else ''))

    open(MEMO, 'w', encoding='utf-8').write('\n'.join(memo).rstrip() + '\n')
    print('V5', len(d['slides']), '장 · 노트에서 옮긴 줄', moved)


main()
