#!/usr/bin/env python3
"""한 장 요약본 서식 모음(hwpx) — 사진 3장이 들어가는 요약본 4종.
    python3 tools/report/summary_book.py -o "documents/한 장 요약본 서식 모음.hwpx" [--register --note …]
사진 칸은 자리만 둔다(한글에서 셀 배경 그림으로 넣으면 칸 크기에 딱 맞음).
"""
import argparse, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_report as R
from make_report import Doc, TEXT_W, MM, F_HEAD, F_BODY, F_GOTHIC, NAVY, BLUE, RED, GRAY

N2, N3, N4, LBLUE, LGRAY, MGRAY, PALE, WHITE = '#2e5597', '#4a6fa5', '#8ea9c8', '#dbe5f1', '#f2f2f2', '#d9d9d9', '#f4f6f9', '#ffffff'
PHOTO = '#e6eaf0'


def build():
    d = Doc(); out = []
    NB = lambda: d.border('NONE', 'NONE', 'NONE', 'NONE')
    def side(l=None, r=None, t=None, b=None, fill=None):
        f = lambda x: ('SOLID', x[0], x[1]) if x else ('NONE', '0.1 mm', '#000000')
        return d.bf.get(f(l) + f(r) + f(t) + f(b) + (fill,))
    def P(t, size=10.5, font=F_GOTHIC, align='LEFT', color='#1d1f23', bold=False, left=0, indent=0, prev=0, nxt=0, ls=150):
        return d.text_p(t, size, font, d.para(align, left=left, indent=indent, prev=prev, nxt=nxt, ls=ls), color=color, bold=bold)
    def add(x, brk=False):
        out.append(x.replace('pageBreak="0"', 'pageBreak="1"', 1) if brk else x)
    def brk():
        add(P('', 4, ls=100), True)
    def gap(h=6):
        add(P('', h, ls=100))
    def sgrid(cells, widths, heights, margin=(300, 300, 120, 120), width=TEXT_W):
        ws = [round(width * w / sum(widths)) for w in widths]; ws[-1] += width - sum(ws)
        occ = set()
        for (r, c, rs, cs, *_) in cells:
            occ |= {(rr, cc) for rr in range(r, r + rs) for cc in range(c, c + cs)}
        cells = list(cells) + [(r, c, 1, 1, P('', 4, ls=100), NB(), 'CENTER') for r in range(len(heights)) for c in range(len(widths)) if (r, c) not in occ]
        cells.sort(key=lambda x: (x[0], x[1]))
        rows = {}
        for (r, c, rs, cs, px, bf, va) in cells:
            rows.setdefault(r, []).append(d.cell(px, c, r, sum(ws[c:c + cs]), sum(heights[r:r + rs]), bf, colspan=cs, rowspan=rs, valign=va, margin=margin))
        return d.table([''.join(rows[r]) for r in range(len(heights))], len(heights), len(widths), width, sum(heights), NB(), repeat=0)
    def photo(n, what):
        return (P(f'사진 {n}', 13, F_HEAD, 'CENTER', color='#8a94a6', ls=120) + P(what, 9.5, align='CENTER', color='#8a94a6', ls=130)
                + P('칸 클릭 → F5 → L → 배경 → 그림', 8.5, align='CENTER', color='#a4adbb', ls=130, prev=100))
    phbf = d.border(fill=PHOTO, color=WHITE, w='0.5 mm')
    nav = d.border(fill=NAVY, color=NAVY)
    C, T, Bm = 'CENTER', 'TOP', 'BOTTOM'
    note = lambda: add(P('※ 견본 · 글과 숫자는 보기이며 실제 자료로 바꿔 씀', 8.5, color='#9aa0a6', prev=300))

    # ============ 0. 안내 ============
    add(P('ONE  PAGE  SUMMARY', 10, color=GRAY, bold=True))
    add(P('한 장 요약본 서식 모음', 26, F_HEAD, color=NAVY, ls=130, prev=200))
    add(P('긴 문서를 한 장으로 · 대표 사진 3장과 함께', 12.5, color=GRAY, prev=100, nxt=400))
    hb = d.border(fill=NAVY, color=NAVY); row_b = side(b=('0.12 mm', MGRAY))
    kinds = [('A', '신문형', '공유 · 홍보 · 소식지', '큰 제목 + 큰 사진 1 · 작은 사진 2 + 세 칸 요약'),
             ('B', '사진 띠형', '행사 · 훈련 결과', '맨 위 사진 3장 띠 + 큰 숫자 4개 + 핵심 3가지'),
             ('C', '사이드바형', '학교장 보고 · 결재', '왼쪽 남색 칸에 숫자 · 일정, 오른쪽에 사진 3장과 번호 설명'),
             ('D', '타임라인형', '단계별 추진 결과', '사진 3장이 1 → 2 → 3 단계 + 성과 지표 표')]
    cells = [(0, 0, 1, 1, P('종류', 10, align='CENTER', bold=True, color=WHITE), hb, C), (0, 1, 1, 1, P('이럴 때', 10, align='CENTER', bold=True, color=WHITE), hb, C),
             (0, 2, 1, 1, P('짜임', 10, align='CENTER', bold=True, color=WHITE), hb, C)]
    for r, (k, nm, use, how) in enumerate(kinds, 1):
        cells += [(r, 0, 1, 1, P(f'{k}  {nm}', 11.5, F_HEAD, color=NAVY), row_b, C), (r, 1, 1, 1, P(use, 10.5), row_b, C), (r, 2, 1, 1, P(how, 10.5, color='#3a3d42'), row_b, C)]
    add(sgrid(cells, [2.3, 2.6, 6.5], [850] + [1150] * 4))
    def sec(t):
        add(P(t, 13, F_HEAD, color=NAVY, prev=700, nxt=200))
    sec('사진 넣는 법 (칸 크기에 딱 맞게)')
    for i, t in enumerate(['사진 칸 안을 클릭하고 **F5** 를 누름(칸이 색칠됨)', '**L** 을 누름 → 「셀 테두리/배경」 창이 열림', '**배경** 탭 → **그림** 에 체크 → 폴더 단추로 사진 고름',
                           '채우기 유형 **「크기에 맞추어」** · **「문서에 포함」** 체크 → 설정', '칸 안의 「사진 1 …」 글은 지움(글이 사진 위에 겹쳐 보임)'], 1):
        add(P(f'{i}.  {t}', 11, F_BODY, left=600, prev=80, ls=160))
    add(P('※ 사진이 찌그러지면 칸 비율에 맞게 미리 잘라서 넣음(가로 칸 = 가로 사진)', 9.5, color=GRAY, left=600, prev=150))
    sec('대표 사진 3장 고르는 법')
    for t in ['**전경 1장** — 어디서 무엇을 했는지 한눈에(장소 · 규모)', '**사람 · 행동 1장** — 실습 · 훈련하는 손과 장비가 보이게', '**결과 · 디테일 1장** — 화면 · 장비 · 결과물처럼 성과가 보이는 장면',
              '세 장의 **밝기 · 색감을 비슷하게** · 어둡거나 흔들린 사진은 빼기', '얼굴이 크게 나온 사진은 **본인 동의** 후 사용 · 사진 속 글자(이름표 · 차량 번호) 확인']:
        add(P('○ ' + t, 11, F_BODY, left=600, indent=-1300, prev=80, ls=160))
    sec('AI 티 나지 않게 쓰는 요령')
    for t in ['제목은 **결론형**으로: 「○○ 결과 보고」보다 「○○, 3회로 정규화 기반 확보」', '숫자는 **기준일 · 출처**와 함께 · 근거 없는 숫자는 넣지 않음',
              '같은 말 반복 · 「혁신적 · 획기적」 같은 꾸밈말 · 이모지 · 그라데이션 쓰지 않음', '**실제 현장 사진**을 씀(생성 그림은 설명도에만)', '한 장에 강조 색은 **남색 하나**, 빨강은 지연 · 위험에만']:
        add(P('○ ' + t, 11, F_BODY, left=600, indent=-1300, prev=80, ls=160))

    # ============ A. 신문형 ============
    brk()
    add(sgrid([(0, 0, 1, 1, P('지휘역량 브리핑', 17, F_BODY, color=NAVY, bold=True, ls=120), side(b=('1.2 mm', NAVY)), Bm),
               (0, 1, 1, 1, P('2026. 12. 11.(금) · 제○호', 9, align='RIGHT', color=GRAY, ls=130) + P('지휘역량강화센터 지휘역량팀', 9, align='RIGHT', color=GRAY, ls=130), side(b=('1.2 mm', NAVY)), Bm)],
              [1, 1], [1500], margin=(0, 0, 100, 150)))
    add(P('교육 운영 결과 · 한 장 요약', 9.5, color=N3, bold=True, prev=500))
    add(P('드론 활용 현장지휘 교육,', 23, F_BODY, color='#111111', bold=True, ls=125, prev=100))
    add(P('시범 3회로 정규 과정의 기반을 확보함', 23, F_BODY, color='#111111', bold=True, ls=125))
    add(d.one_cell(P('이착륙장 운용부터 지휘 판단까지 한 흐름으로 묶어 운영함. 만족도와 실습 시간이 함께 늘었고, 교육장 · 교관 확보가 다음 과제로 남음.', 10.5, color='#3a3d42', ls=160),
                   side(l=('0.8 mm', MGRAY)), height=2100, margin=(700, 200, 100, 100)))
    gap(6)
    cap = lambda n, t: P(f'**사진 {n}** · {t}', 8.5, color=GRAY, ls=120)
    cells = [(0, 0, 3, 1, photo(1, '대표 장면 · 가로 · 크게'), phbf, C), (0, 2, 1, 1, photo(2, '사람 · 행동'), phbf, C),
             (1, 2, 1, 1, cap(2, '영상 기반 지휘 판단'), NB(), C), (2, 2, 1, 1, photo(3, '결과 · 디테일'), phbf, C),
             (3, 0, 1, 1, cap(1, '이착륙장 운용 실습 (11. 20.)'), NB(), C), (3, 2, 1, 1, cap(3, 'XVR 연계 도상훈련'), NB(), C)]
    add(sgrid(cells, [16.5, 0.6, 10], [14000, 800, 14000, 800], margin=(100, 100, 60, 60)))
    gap(8)
    col = [('무엇을 했나', '3회 · 48명', ['이론 2 · 실습 4 · 판단 2시간', '소방령 · 소방경 대상']), ('무엇이 달라졌나', '4.6 / 5점', ['만족도 4.1점 → 4.6점', '1인 실습 25분 → 40분']), ('다음은', '\'27. 3.', ['정규 과정 전환 · 연 ○회', '교관 ○명 추가 양성'])]
    cells = []
    for k, (h, n, bs) in enumerate(col):
        bf = side(l=('0.12 mm', MGRAY) if k else None, t=('0.12 mm', MGRAY))
        cells.append((0, k, 1, 1, P(h, 9.5, color=N3, bold=True, ls=130) + P(n, 20, F_HEAD, color=NAVY, ls=130, prev=100) + ''.join(P(b, 11, ls=160, prev=60) for b in bs), bf, T))
    add(sgrid(cells, [1, 1, 1], [7000], margin=(500, 400, 400, 100)))
    gap(8)
    add(sgrid([(0, 0, 1, 1, P('결론', 10.5, align='CENTER', bold=True, color=WHITE), d.border(fill=NAVY, color=NAVY), C),
               (0, 1, 1, 1, P('**2027년 3월 정규 과정 전환**을 건의함. 이를 위해 **교육장 사용 협조와 예산 ○○천원**이 필요함.', 11, ls=150), side(t=('1 mm', NAVY)), C)],
              [1.3, 12], [1700], margin=(300, 300, 150, 150)))
    note()

    # ============ B. 사진 띠형 ============
    brk()
    add(sgrid([(0, 0, 1, 1, photo(1, '전경 · 가로'), phbf, C), (0, 1, 1, 1, photo(2, '행동'), phbf, C), (0, 2, 1, 1, photo(3, '결과'), phbf, C),
               (1, 0, 1, 1, cap(1, '이착륙장 운용 실습'), NB(), C), (1, 1, 1, 1, cap(2, '옥상 비행 · 영상 공유'), NB(), C), (1, 2, 1, 1, cap(3, 'XVR 연계 도상훈련'), NB(), C)],
              [1.4, 1, 1], [24000, 800], margin=(100, 100, 60, 60)))
    add(d.one_cell(P('', 2, ls=100), d.border('NONE', 'NONE', 'NONE', 'NONE', fill=NAVY), width=round(16 * MM), height=420, margin=(0, 0, 0, 0)).replace('pageBreak="0"', 'pageBreak="0"'))
    add(P('드론 활용 현장지휘 교육', 22, F_HEAD, color='#111111', ls=125, prev=250))
    add(P('운영 결과 요약', 22, F_HEAD, color='#111111', ls=125))
    add(P('2026. 9. ~ 11. · 시범 3회 · 지휘역량강화센터 지휘역량팀', 10, color=GRAY, prev=150))
    gap(6)
    nums = [('3', '회', '시범 운영'), ('48', '명', '수료 인원'), ('4.6', '점', '만족도(5점)'), ('+15', '분', '1인 실습 시간')]
    cells = [(0, k, 1, 1, P(f'{a}  {b}', 26, F_GOTHIC, color=NAVY, ls=120) + P(c, 10.5, color=GRAY, ls=130),
              side(l=('0.12 mm', MGRAY) if k else None, t=('0.4 mm', '#111111'), b=('0.12 mm', MGRAY)), C) for k, (a, b, c) in enumerate(nums)]
    add(sgrid(cells, [1] * 4, [3800], margin=(500, 300, 150, 150)))
    gap(8)
    cells = [(0, 0, 1, 2, P('핵심 3가지', 9.5, color=N3, bold=True), NB(), Bm), (0, 3, 1, 1, P('향후 계획', 9.5, color=N3, bold=True), NB(), Bm)]
    pts = [('01', '실습 중심으로 재구성', '이론 2 · 실습 4 · 지휘 판단 2시간'), ('02', '영상 → 판단 → 지시 훈련', '드론 영상을 보고 바로 지시'), ('03', '교육장 · 교관이 병목', '회차당 정원 16명이 한계')]
    for r, (n, h, s) in enumerate(pts, 1):
        bf = side(t=('0.12 mm', MGRAY))
        cells += [(r, 0, 1, 1, P(n, 16, F_GOTHIC, color=N3, ls=110), bf, T), (r, 1, 1, 1, P(h, 13, F_HEAD, ls=150) + P(s, 11, color='#3a3d42', ls=150, prev=60), bf, T)]
    cells.append((1, 3, 2, 1, P('**\'27. 1.**  교안 확정 · 교관 교육', 10.5, ls=170) + P('**\'27. 3.**  정규 과정 전환', 10.5, ls=170) + P('**\'27. 하반기**  지정 신청 검토', 10.5, ls=170), side(l=('0.6 mm', NAVY)), T))
    cells.append((3, 3, 1, 1, P('요청', 10.5, bold=True, color=NAVY) + P('교육장 사용 협조 · 시범 예산 ○○천원', 10.5, ls=150), side(t=('1 mm', NAVY), fill=PALE), T))
    add(sgrid(cells, [1.2, 6.5, 0.8, 5.5], [800, 3400, 3400, 3400], margin=(300, 300, 200, 100)))
    note()

    # ============ C. 사이드바형 ============
    brk()
    sd = (P('ONE PAGE BRIEF', 8.5, color='#a9bbd6', bold=True, ls=130) + P('', 20, ls=100)
          + ''.join(P(a, 30, F_GOTHIC, color=WHITE, ls=110, prev=3000) + P(b, 10, color='#c7d3e6', ls=130)
                    for a, b in [('3 회', '시범 운영 (9~11월)'), ('48 명', '수료 인원'), ('4.6 점', '만족도 · 5점 만점'), ('40 분', '1인 실습 시간(전 25분)')])
          + P('', 30, ls=100) + P('', 30, ls=100) + P('', 30, ls=100) + P('NEXT', 10, color=WHITE, bold=True, ls=130, prev=1500) + P('\'27. 1. 교안 확정', 9, color='#dbe4f1', ls=150)
          + P('\'27. 3. 정규 과정 전환', 9, color='#dbe4f1', ls=150) + P('\'27. 하반기 지정 신청 검토', 9, color='#dbe4f1', ls=150))
    mk = lambda n, h, t: P(f'**{n}**   **{h}** — {t}', 11.5, ls=150)
    top = (P('2026. 12. 11.(금) · 지휘역량강화센터 지휘역량팀 · 학교장 보고', 8.5, color=GRAY, ls=130)
           + P('드론 활용 현장지휘 교육', 19, F_BODY, color='#111111', bold=True, ls=125, prev=250)
           + P('운영 결과 및 정규화 건의', 19, F_BODY, color='#111111', bold=True, ls=125)
           + P('시범 3회로 실습 중심 과정의 효과를 확인함. 교육장 · 교관을 확보하면 2027년 3월 정규 과정으로 전환할 수 있음.', 10, color='#3a3d42', ls=160, prev=200))
    rb = side(t=('0.12 mm', MGRAY))
    cells = [(0, 0, 7, 1, sd, d.border(fill=NAVY, color=NAVY), T),
             (0, 2, 1, 2, top, NB(), T),
             (1, 2, 1, 2, photo(1, '대표 장면 · 가로 · 크게'), phbf, C),
             (2, 2, 1, 1, photo(2, '행동'), phbf, C), (2, 3, 1, 1, photo(3, '결과'), phbf, C),
             (3, 2, 1, 2, mk(1, '영상 기반 지휘 판단', '드론 영상을 보고 30초 안에 지시'), rb, C),
             (4, 2, 1, 2, mk(2, '이착륙장 운용', '통제선 · 신호 · 비상 착륙 절차'), rb, C),
             (5, 2, 1, 2, mk(3, 'XVR 연계', '가상재난에 드론 시점을 더한 도상훈련'), rb, C),
             (6, 2, 1, 2, P('**결정 요청** · 정규 과정 전환(\'27. 3.) · 교육장 사용 협조 · 예산 ○○천원', 10.5, ls=150), side(l=('1.2 mm', NAVY), fill=PALE), C)]
    add(sgrid(cells, [4.2, 0.5, 5.2, 5.2], [9000, 25000, 15000, 2300, 2300, 2300, 3000], margin=(400, 300, 120, 120)))
    note()

    # ============ D. 타임라인형 ============
    brk()
    add(sgrid([(0, 0, 1, 1, P('RESULT REPORT', 8.5, color=N3, bold=True, ls=130) + P('드론 활용 현장지휘 교육 결과', 20, F_BODY, color='#111111', bold=True, ls=130), NB(), Bm),
               (0, 1, 1, 1, P('2026. 12. 11.(금)', 9, align='RIGHT', color=GRAY, ls=140) + P('지휘역량강화센터 지휘역량팀', 9, align='RIGHT', color=GRAY, ls=140), NB(), Bm)],
              [2.2, 1], [2000], margin=(0, 0, 100, 100)))
    gap(8)
    stp = [('01', '9월 · 준비', '교안 · 도상훈련 설계', 'XVR 가상재난에 드론 시점을 더한 도상훈련 교안', '→ 교안 1종 · 시나리오 4종'),
           ('02', '10월 · 시범 운영', '이착륙장 운용 실습', '통제선 · 신호 · 비상 착륙까지 2인 1조로 반복', '→ 1인 실습 25분 → 40분'),
           ('03', '11월 · 종합 훈련', '지휘 판단 종합 훈련', '드론 영상을 보고 자원 배치를 지시하는 상황 훈련', '→ 만족도 4.6점 / 5점')]
    cells = []
    for k, (n, when, h, desc, res) in enumerate(stp):
        last = k == 2
        cells.append((0, k * 2, 1, 1, P(f'{n}   {when}', 10.5, bold=True, color=WHITE if last else NAVY, ls=120), d.border(fill=NAVY if last else None, color=NAVY, w='0.3 mm'), C))
        cells.append((1, k * 2, 1, 1, P('', 3, ls=100), side(t=('0.8 mm', NAVY)), C))
        if k < 2:
            cells.append((1, k * 2 + 1, 1, 1, P('', 3, ls=100), side(t=('0.8 mm', NAVY)), C))
        cells.append((2, k * 2, 1, 1, photo(k + 1, ['준비 장면', '실습 장면', '훈련 장면'][k]), phbf, C))
        cells.append((3, k * 2, 1, 1, P(h, 14, F_HEAD, ls=130, prev=200) + P(desc, 11, color='#3a3d42', ls=160, prev=100), NB(), T))
        cells.append((4, k * 2, 1, 1, P(res, 10, bold=True, color=NAVY, ls=130), side(t=('0.12 mm', MGRAY)), C))
    add(sgrid(cells, [10, 0.7, 10, 0.7, 10], [1100, 300, 21000, 4300, 1200], margin=(250, 250, 80, 80)))
    gap(10)
    hb = d.border(fill=NAVY, color=NAVY)
    cells = [(0, 0, 1, 1, P('성과 지표', 10, align='CENTER', bold=True, color=WHITE), hb, C), (0, 1, 1, 1, P('목표', 10, align='CENTER', bold=True, color=WHITE), hb, C),
             (0, 2, 1, 1, P('결과', 10, align='CENTER', bold=True, color=WHITE), hb, C), (0, 3, 1, 10, P('달성', 10, align='CENTER', bold=True, color=WHITE), hb, C)]
    kp = [('시범 운영', '3회', '3회', 10), ('수료 인원', '45명', '48명', 10), ('교육 만족도', '4.5점', '4.6점', 10), ('전담 교관 확보', '4명', '2명', 5)]
    for r, (a, b, c, pc) in enumerate(kp, 1):
        cells += [(r, 0, 1, 1, P(a, 10.5, bold=True), row_b, C), (r, 1, 1, 1, P(b, 10.5, align='CENTER'), row_b, C), (r, 2, 1, 1, P(c, 10.5, align='CENTER', bold=True, color=NAVY), row_b, C)]
        for j in range(10):
            cells.append((r, 3 + j, 1, 1, P('', 3, ls=100), d.border(fill=(RED if pc < 10 else NAVY) if j < pc else '#e7ebf2', color=WHITE, w='0.6 mm'), C))
    add(sgrid(cells, [3.2, 1.6, 1.6] + [0.42] * 10, [1300] + [1500] * 4, margin=(250, 250, 60, 60)))
    gap(10)
    add(sgrid([(0, 0, 1, 1, P('향후 계획', 9.5, color=N3, bold=True) + P('○ \'27. 1. 교안 확정 · 교관 교육', 10.5, ls=160, prev=80) + P('○ \'27. 3. 정규 과정 전환(연 ○회)', 10.5, ls=160)
                + P('○ \'27. 하반기 지정 신청 검토', 10.5, ls=160), NB(), T),
               (0, 2, 1, 1, P('결정 요청', 9.5, color=N3, bold=True) + P('1. 정규 과정 전환 추진', 10.5, ls=160, prev=80) + P('2. 교육장 사용 협조 · 예산 ○○천원', 10.5, ls=160), side(t=('1 mm', NAVY), fill=PALE), T)],
              [10, 0.8, 10], [5000], margin=(300, 300, 200, 100)))
    note()
    return d, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('-o', '--out', required=True); ap.add_argument('--register', action='store_true'); ap.add_argument('--note'); ap.add_argument('--ver')
    a = ap.parse_args()
    d, out = build()
    _, sec_src, _ = R.build('@제목 x\n○ x')
    lead = re.search(r'<hp:run charPrIDRef="0"><hp:secPr.*?</hp:run>', sec_src, re.S).group(0)
    lead = lead.replace('</hp:run>', '<hp:ctrl><hp:pageHiding hideHeader="1" hideFooter="1" hideMasterPage="0" hideBorder="0" hideFill="0" hidePageNum="1"/></hp:ctrl></hp:run>', 1)
    out[0] = re.sub(r'(<hp:p [^>]*>)', lambda m: m.group(1) + lead, out[0], count=1)
    section = R.XML_HEAD + f'<hs:sec {R.NS}>' + ''.join(out) + '</hs:sec>'
    preview = R.write_hwpx(a.out, d, section, {'제목': '한 장 요약본 서식 모음'})
    if a.register:
        R.register(a.out, preview, a.ver, a.note)
    print(a.out, os.path.getsize(a.out))


if __name__ == '__main__':
    main()
