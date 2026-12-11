#!/usr/bin/env python3
"""보고서 서식 모음집(hwpx) 만들기 — make_report.py 의 Doc 을 그대로 씀.
    python3 tools/report/style_book.py -o "documents/보고서 서식 모음집 v3.hwpx" [--register --ver v3 --note …]
"""
import argparse, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_report as R
from make_report import Doc, TEXT_W, MM, F_HEAD, F_BODY, F_GOTHIC, NAVY, BLUE, RED, GRAY

LBLUE, LGRAY, MGRAY, LINE = '#dbe5f1', '#f2f2f2', '#d9d9d9', '#8ea9c8'
WHITE = '#ffffff'


def build():
    d = Doc()
    out = []
    NB = lambda: d.border('NONE', 'NONE', 'NONE', 'NONE')

    def P(t, size=12, font=F_GOTHIC, align='LEFT', color='#000000', bold=False, left=0, indent=0, prev=0, nxt=0, ls=150, keep=False):
        return d.text_p(t, size, font, d.para(align, left=left, indent=indent, prev=prev, nxt=nxt, ls=ls, keep=keep), color=color, bold=bold)

    def add(x, brk=False):
        if brk:
            x = x.replace('pageBreak="0"', 'pageBreak="1"', 1)
        out.append(x)

    def gap(h=6):
        add(P('', h, F_BODY, ls=100))

    def label(no, name, use):          # 견본 이름표
        add(P(f'{no}  **{name}**  ·  {use}', 10.5, F_GOTHIC, color=GRAY, prev=900, nxt=150, keep=True))

    def part(title, first=False):      # 모음집 자체의 장 제목
        cells = [d.cell(P(title, 16, F_HEAD, color=WHITE, ls=120), 0, 0, TEXT_W, 2300, d.border('NONE', 'NONE', 'NONE', 'NONE', fill=NAVY), margin=(900, 900, 200, 200))]
        add(d.table(cells, 1, 1, TEXT_W, 2300, NB(), repeat=0), brk=not first)

    def grid(rows, widths, heights, bfs=None, valign='CENTER', margin=(510, 510, 200, 200), align='LEFT', tbf=None):
        """rows[r][c] = paras xml. bfs[r][c] = borderFill id."""
        ws = [round(TEXT_W * w / sum(widths)) for w in widths]
        ws[-1] += TEXT_W - sum(ws)
        trs = []
        for ri, r in enumerate(rows):
            trs.append(''.join(d.cell(px, ci, ri, ws[ci], heights[ri] if isinstance(heights, list) else heights,
                                      bfs[ri][ci] if bfs else d.border(), header=False, valign=valign, margin=margin)
                               for ci, px in enumerate(r)))
        H = sum(heights) if isinstance(heights, list) else heights * len(rows)
        return d.table(trs, len(rows), len(widths), TEXT_W, H, tbf or NB(), align, repeat=0)

    # ===================== 표지 =====================
    for _ in range(3):
        gap(20)
    add(P('REPORT  STYLE  BOOK', 12, F_GOTHIC, color=GRAY, bold=True, left=200))
    NB0 = d.border('NONE', 'NONE', 'NONE', 'NONE')
    navyf = d.border('NONE', 'NONE', 'NONE', 'NONE', fill=NAVY)
    stripe = d.bf.get(('NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', 'SOLID', '1.5 mm', '#8ea9c8', '#2e4a7d'))
    cw = [round(TEXT_W * 0.06), 0]; cw[1] = TEXT_W - cw[0]
    t1 = (P('보고서', 34, F_HEAD, color=WHITE, ls=115) + P('서식 모음집', 34, F_HEAD, color=WHITE, ls=115)
          + P('', 10, ls=100) + P('읽는 사람이 3초 안에 결론을 찾는 문서', 15, F_GOTHIC, color='#dbe5f1', ls=140)
          + P('제목 · 목차 · 강조 상자 · 표 · 도표 그림 · 한 장 보고서', 11.5, F_GOTHIC, color='#8ea9c8', ls=140, prev=200))
    rows = [d.cell(P('', 8), 0, 0, cw[0], 21000, d.border('NONE', 'NONE', 'NONE', 'NONE', fill='#8ea9c8'))
            + d.cell(t1, 1, 0, cw[1], 21000, navyf, valign='BOTTOM', margin=(2400, 1500, 1500, 2400)),
            d.cell(P('', 8), 0, 1, cw[0], 1500, d.border('NONE', 'NONE', 'NONE', 'NONE', fill='#1f6f78'))
            + d.cell(P('v3', 11, F_GOTHIC, 'RIGHT', color=WHITE, bold=True, ls=110), 1, 1, cw[1], 1500, stripe, margin=(2400, 1500, 200, 200))]
    add(d.table(rows, 2, 2, TEXT_W, 22500, NB0, repeat=0))
    for _ in range(4):
        gap(20)
    lbar0 = d.bf.get(('SOLID', '2 mm', NAVY, 'NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', None))
    add(d.one_cell(P('지휘역량강화센터 지휘역량팀', 15, F_HEAD, ls=130) + P('2026. 12.', 12, F_GOTHIC, color=GRAY, ls=130, prev=100),
                   lbar0, width=round(TEXT_W * 0.6), height=2600, margin=(900, 400, 200, 200)))

    # ===================== 쓰는 법 =====================
    part('쓰는 법 · 색 규칙')
    add(P('○ 필요한 견본을 **표째 선택해 복사(Ctrl + C)** → 쓰는 문서에 붙여넣고(Ctrl + V) 글만 바꿈', 13, F_BODY, left=500, indent=-1900, prev=800))
    add(P('- 표 전체 선택: 표 안을 클릭하고 **F5 를 세 번** 누름', 12, F_BODY, left=2500, indent=-900, prev=200))
    add(P('○ 자주 쓰는 견본은 **상용구(Alt + I)** 로 등록하면 이름만 쳐서 불러올 수 있음', 13, F_BODY, left=500, indent=-1900, prev=500))
    add(P('○ 한 문서 안에서는 **같은 계열 하나만** 씀(제목 상자 · 표 스타일을 섞지 않음)', 13, F_BODY, left=500, indent=-1900, prev=500))
    add(P('〈 색 규칙 〉', 13, F_HEAD, left=600, prev=900, nxt=100))
    rows = [[P('색', 11, bold=True, align='CENTER'), P('쓰는 곳', 11, bold=True, align='CENTER'), P('색 값', 11, bold=True, align='CENTER')],
            [P('남색', 11, align='CENTER', color=WHITE, bold=True), P('제목 상자 · 표 머리 · 강조 상자 머리', 11), P('#1F3864', 11, align='CENTER')],
            [P('연파랑', 11, align='CENTER'), P('기본 제목 상자 바탕 · 표 머리(기본형)', 11), P('#DBE5F1', 11, align='CENTER')],
            [P('회색', 11, align='CENTER'), P('상자 바탕 · 합계 줄 · 이름표', 11), P('#F2F2F2 / #7F7F7F', 11, align='CENTER')],
            [P('빨강 ▲ · 파랑 ▼', 11, align='CENTER'), P('증감 표시에만 · 결과 · 판정은 파랑 글자', 11), P('#C00000 / #0000FF', 11, align='CENTER')]]
    hb = d.border(fill=LGRAY)
    bfs = [[hb] * 3, [d.border(fill=NAVY), d.border(), d.border()], [d.border(fill=LBLUE), d.border(), d.border()],
           [d.border(fill=LGRAY), d.border(), d.border()], [d.border(), d.border(), d.border()]]
    add(grid(rows, [2, 5, 3], 1700, bfs))
    add(P('※ 노란 바탕 빨간 글씨(**확인 필요**)는 채워야 할 빈칸 표시로만 씀', 11, F_GOTHIC, left=2600, indent=-1650, prev=300))

    # ===================== 1. 제목 상자 =====================
    part('1. 제목 상자')
    label('①', '기본형', '학교장 보고서 양식 그대로 · 모든 보고서')
    hb = d.border(); pc = d.para('CENTER', ls=130)
    head = d.table([d.cell(d.text_p(t, 10, F_GOTHIC, pc, bold=(i == 0)), 0, i, 16500, 1400, hb) for i, t in enumerate(['○○센터 ○○팀', '2026. 12. 11.(금)'])], 2, 1, 16500, 2800, hb, repeat=0)
    add(head)
    add(d.one_cell(P('- 부제목: 이 보고가 노리는 효과 -', 15, F_HEAD, 'CENTER', ls=130) + P('○○○ 추진계획(안) 보고', 22, F_HEAD, 'CENTER', ls=130),
                   d.border('NONE', 'NONE', 'SOLID', 'SOLID', fill=LBLUE, wt='0.4 mm', wb='0.7 mm'), height=4400, margin=(300, 300, 350, 350)))

    label('②', '남색 띠형', '결과 보고 · 회의 결과 · 짧은 업무보고')
    add(d.one_cell(P('○○ 회의 결과 보고', 22, F_HEAD, 'CENTER', color=WHITE, ls=130),
                   d.border('NONE', 'NONE', 'NONE', 'NONE', fill=NAVY), height=3000, margin=(300, 300, 300, 300)))
    add(P('2026. 12. 11.(금)  |  ○○센터 ○○팀', 11, F_GOTHIC, 'RIGHT', color=GRAY, prev=150))

    label('③', '왼쪽 굵은 선형', '검토 보고 · 내부 공유 문서')
    add(d.one_cell(P('○○ 방안 검토(안)', 21, F_HEAD, ls=130) + P('검토 배경 · 대안 비교 · 건의 사항', 12, F_GOTHIC, color=GRAY, ls=130, prev=100),
                   d.bf.get(('SOLID', '3 mm', NAVY, 'NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', LGRAY)),
                   height=3600, margin=(1200, 600, 400, 400)))

    label('④', '위아래 두 줄형', '계획서 · 표지 · 대외 문서')
    add(d.one_cell(P('2027년 ○○ 운영계획', 24, F_HEAD, 'CENTER', ls=130),
                   d.bf.get(('NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', 'SOLID', '1.5 mm', NAVY, 'SOLID', '0.4 mm', GRAY, None)),
                   height=3300, margin=(300, 300, 400, 400)))

    label('⑤', '결재란', '내부 결재 문서 오른쪽 위(필요할 때만)')
    w = [1, 2, 2, 2, 2]
    ws = [round(26000 * x / sum(w)) for x in w]; ws[-1] += 26000 - sum(ws)
    b0 = d.border(fill=LGRAY); b1 = d.border()
    r0 = d.cell(P('결', 10, align='CENTER') + P('재', 10, align='CENTER'), 0, 0, ws[0], 3800, b0, rowspan=2)
    names = ['담당', '팀장', '센터장', '학교장']
    trs = [r0 + ''.join(d.cell(P(n, 10, align='CENTER', bold=True), i + 1, 0, ws[i + 1], 1100, b0) for i, n in enumerate(names)),
           ''.join(d.cell(P('', 10, align='CENTER'), i + 1, 1, ws[i + 1], 2700, b1) for i in range(4))]
    add(d.table(trs, 2, 5, 26000, 3800, b1, 'RIGHT', repeat=0))
    add(P('※ 결재 칸 이름은 문서마다 실제 결재선에 맞춰 바꿈', 11, F_GOTHIC, left=2600, indent=-1650, prev=300))

    # ===================== 2. 목차 =====================
    part('2. 목차')
    label('①', '줄 목차', '본문 10쪽 이상 보고서')
    add(P('목    차', 20, F_HEAD, 'CENTER', prev=300, nxt=500))
    items = ['관련근거', '배경 및 중요성', '추진목표', '주요현황', '추진경과', '추진계획', '기대효과', '향후계획']
    dot = d.bf.get(('NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', 'DOT', '0.12 mm', GRAY, None))
    rows = [[P(R.ROMAN[i] + '.', 13, F_HEAD, 'CENTER', color=NAVY), P(t, 13, F_HEAD), P('○', 12, F_GOTHIC, 'RIGHT', color=GRAY)] for i, t in enumerate(items)]
    rows.append([P('', 12), P('붙임  1. ○○ 산출 내역  2. 현장 사진', 12, F_GOTHIC, color=GRAY), P('○', 12, F_GOTHIC, 'RIGHT', color=GRAY)])
    add(grid(rows, [1, 8, 1.2], 1650, [[dot] * 3 for _ in rows]))
    add(P('※ 오른쪽 ○ 자리에 쪽 번호를 적음 · 쪽 번호는 마지막에 한 번에 확인', 11, F_GOTHIC, left=2600, indent=-1650, prev=300))

    label('②', '상자 목차', '5~10쪽 보고서 · 발표 자료 첫 장')
    nav = d.border(fill=NAVY); lb = d.border(fill=LGRAY, color=MGRAY)
    rows, bfs = [], []
    for i in range(0, 8, 2):
        r, b = [], []
        for k in (i, i + 1):
            r += [P(R.ROMAN[k], 15, F_HEAD, 'CENTER', color=WHITE), P(items[k], 13, F_HEAD)]
            b += [nav, lb]
        rows.append(r); bfs.append(b)
    add(grid(rows, [1, 4, 1, 4], 1900, bfs, margin=(600, 600, 200, 200)))

    # ===================== 3. 큰 제목 · 소제목 =====================
    part('3. 큰 제목 · 소제목')
    label('①', '기본형', '학교장 보고서 양식')
    add(P('Ⅰ. 관련근거', 17, F_HEAD, prev=300, nxt=200))
    add(P('□ 추진 방향', 15, F_HEAD, left=600, prev=300))

    label('②', '번호 상자형', '계획서 · 공유 문서')
    rows = [[P('Ⅱ', 16, F_HEAD, 'CENTER', color=WHITE), P('', 8), P('배경 및 중요성', 17, F_HEAD)]]
    bline = d.bf.get(('NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', 'SOLID', '0.5 mm', NAVY, None))
    add(grid(rows, [1.1, 0.3, 10], 1900, [[nav, NB(), bline]]))

    label('③', '밑줄형', '짧은 보고 · 결과 보고')
    add(d.one_cell(P('Ⅲ. 추진목표', 17, F_HEAD, color=NAVY, ls=120), bline, height=1800, margin=(200, 200, 200, 100)))

    label('④', '소제목 띠형', '□ 대신 쓰는 소제목')
    lbar = d.bf.get(('SOLID', '2 mm', NAVY, 'NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', LGRAY))
    add(d.one_cell(P('추진 일정', 14, F_HEAD, ls=120), lbar, width=TEXT_W - 1200, height=1500, margin=(700, 400, 150, 150)))

    label('⑤', '본문 기호 단계', '학교장 보고서 양식 기준')
    for mark, size, font, left, ind, prev in R.BULLETS[:6]:
        ex = {'○': '○ (기간) 2027. 3. ~ 11. 연 8회 운영함',
              '-': '- 회차별 20명 이내 · 2인 1조 실습 운영',
              '↳': '↳ 교육생 만족도 4.5점(5점 만점) 이상을 목표로 함',
              '▪': '▪ 세부 항목이 더 있을 때 씀',
              '※': '※ 기준일 2026. 12. 11. · 출처: ○○과 자료',
              '*': '* 각주: 용어 풀이 · 산출 근거'}[mark]
        add(d.text_p(ex, size, font, d.para(left=left, indent=ind, prev=prev)))
    add(P('○ 강조는 아껴 씀: **굵게** · __결론 밑줄__ · ==핵심 하나 형광== · {{결과 · 판정 파랑}}', 15, F_BODY, left=500, indent=-2050, prev=700))

    # ===================== 4. 강조 상자 =====================
    part('4. 강조 상자')
    label('①', '핵심 요약', '첫 쪽 맨 위 · 한 장 보고서')
    rows = [[P('핵심 요약', 12, F_GOTHIC, color=WHITE, bold=True)],
            [P('○ **결론:** 한 줄로 적음', 12, ls=160) + P('○ **근거:** 숫자 1~2개', 12, ls=160) + P('○ **요청:** 결정 · 협조가 필요한 사항', 12, ls=160)]]
    add(grid(rows, [1], [1300, 3600], [[nav], [d.border(fill=LBLUE, color=NAVY)]], valign='TOP', margin=(800, 800, 250, 250)))

    label('②', '결정 요청', '결재권자가 판단할 것을 따로 보여 줄 때')
    add(d.one_cell(P('결정 요청 사항', 12, color=NAVY, bold=True, ls=150) + P('1. ○○ 추진 여부', 12, ls=160, left=400) + P('2. 소요 예산 ○○천원 편성 여부', 12, ls=160, left=400),
                   d.bf.get(('SOLID', '3 mm', NAVY, 'SOLID', '0.12 mm', MGRAY, 'SOLID', '0.12 mm', MGRAY, 'SOLID', '0.12 mm', MGRAY, None)),
                   valign='TOP', margin=(1200, 700, 400, 400)))

    label('③', '문제점 상자', '배경 및 중요성 · 현황 분석')
    add(d.one_cell(P('< 주요 문제점 >', 12, color=NAVY, bold=True, ls=150) + P('☑ 문제점 1 — 원인과 영향을 한 줄로', 12, ls=160, left=200) + P('- 뒷받침하는 사실', 11, ls=150, left=1700, indent=-800) + P('☑ 문제점 2', 12, ls=160, left=200),
                   d.border(fill=LGRAY, color=GRAY), valign='TOP', margin=(700, 700, 450, 450)))

    label('④', '검토 의견', '담당자 의견 · 대안 비교 뒤')
    add(d.one_cell(P('검토 의견', 12, color=NAVY, bold=True, ls=150) + P('○ ○○안이 예산 · 일정 면에서 현실적임', 12, ls=160) + P('○ 다만 ○○ 협의가 먼저 필요함', 12, ls=160),
                   d.border('DASH', 'DASH', 'DASH', 'DASH', color=NAVY, w='0.3 mm'), valign='TOP', margin=(800, 800, 400, 400)))

    label('⑤', '참고 · 유의', '본문 중간의 짧은 안내')
    add(d.one_cell(P('※ 참고  관련 지침은 2026. 12. 11. 기준이며, 개정 시 다시 확인함', 11, ls=150),
                   d.border('NONE', 'NONE', 'SOLID', 'SOLID', fill=LGRAY, color=GRAY), height=1300, margin=(700, 700, 200, 200)))

    label('⑥', '숫자 강조 카드', '핵심 숫자 3~4개를 나란히')
    card = d.border(color=MGRAY)
    nums = [('교육 인원', '1,200', '명'), ('운영 횟수', '48', '회'), ('만족도', '4.6', '점'), ('예산', '확인 필요', '')]
    rows = [[P(k, 11, align='CENTER', color=GRAY) + P(v + (f' {u}' if u else ''), 18, F_HEAD, 'CENTER', color=NAVY, prev=100) for k, v, u in nums]]
    add(grid(rows, [1, 1, 1, 1], 2600, [[card] * 4]))
    add(P('※ 숫자는 견본임 · 실제 자료로 바꿔 씀', 11, F_GOTHIC, left=2600, indent=-1650, prev=300))

    # ===================== 5. 표 =====================
    part('5. 표')
    def table_sample(style):
        hdr = ['구분', '2025년', '2026년', '증감', '비고']
        data = [['교육 인원(명)', '1,080', '1,200', '▲ 120', ''], ['운영 횟수(회)', '50', '48', '▼ 2', '시설 보수'], ['만족도(점)', '4.5', '4.6', '▲ 0.1', '5점 만점']]
        total = ['계', '-', '-', '-', '']
        col = lambda t: RED if t.startswith('▲') else BLUE if t.startswith('▼') else '#000000'
        rows, bfs = [], []
        if style == 'basic':
            hb, cb = d.border(fill=R.FILL_HEAD), d.border()
            rows.append([P(h, 11, align='CENTER', bold=True) for h in hdr]); bfs.append([hb] * 5)
            for r in data:
                rows.append([P(c, 11, align='CENTER' if j else 'LEFT', color=col(c)) for j, c in enumerate(r)]); bfs.append([cb] * 5)
        elif style == 'navy':
            hb = d.bf.get(('NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', 'SOLID', '0.5 mm', NAVY, 'SOLID', '0.12 mm', NAVY, NAVY))
            cb = d.bf.get(('NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', 'SOLID', '0.12 mm', MGRAY, 'SOLID', '0.12 mm', MGRAY, None))
            tb = d.bf.get(('NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', 'SOLID', '0.12 mm', GRAY, 'SOLID', '0.5 mm', NAVY, LGRAY))
            rows.append([P(h, 11, align='CENTER', bold=True, color=WHITE) for h in hdr]); bfs.append([hb] * 5)
            for r in data:
                rows.append([P(c, 11, align='CENTER' if j else 'LEFT', color=col(c)) for j, c in enumerate(r)]); bfs.append([cb] * 5)
            rows.append([P(c, 11, align='CENTER' if j else 'LEFT', bold=True) for j, c in enumerate(total)]); bfs.append([tb] * 5)
        elif style == 'stripe':
            hb = d.border(fill=LGRAY, color=GRAY, wt='0.4 mm')
            for _ in range(1):
                rows.append([P(h, 11, align='CENTER', bold=True, color=NAVY) for h in hdr]); bfs.append([hb] * 5)
            for k, r in enumerate(data + [['교육 시간(시간)', '96', '120', '▲ 24', '']]):
                b = d.border(fill='#f7f9fc' if k % 2 else None, color=MGRAY)
                rows.append([P(c, 11, align='CENTER' if j else 'LEFT', color=col(c)) for j, c in enumerate(r)]); bfs.append([b] * 5)
        return grid(rows, [3, 2, 2, 2, 2.5], 1650, bfs)

    label('①', '기본형', '학교장 보고서 양식 · 모든 표')
    add(P('〈 연도별 교육 운영 현황 〉', 13, F_HEAD, left=600, prev=100, keep=True))
    add(P('(단위: 명, 회, 점)', 10, F_GOTHIC, 'RIGHT', keep=True))
    add(table_sample('basic'))
    label('②', '남색 머리 · 가로선형', '현황 · 실적 표 · 합계 줄 강조')
    add(table_sample('navy'))
    label('③', '줄무늬형', '줄이 많은 표(5줄 이상)')
    add(table_sample('stripe'))
    add(P('※ 증가 ▲(빨강) · 감소 ▼(파랑) · 같으면 - · 출처와 기준일은 표 아래 ※ 로 적음', 11, F_GOTHIC, left=2600, indent=-1650, prev=300))

    label('④', '현재 → 개선 비교표', '추진계획 · 개선안 보고')
    rows = [[P('현재 (As-Is)', 12, align='CENTER', bold=True, color=WHITE), P('', 10), P('개선 (To-Be)', 12, align='CENTER', bold=True, color=WHITE)]]
    pairs = [('교육 일정을 부서마다 따로 관리', '연간 일정을 한 표로 통합 관리'), ('장비 점검 기록 종이 보관', '점검 기록 전산 입력 · 공유')]
    for a, b in pairs:
        rows.append([P('○ ' + a, 11, ls=150), P('⇨', 16, F_HEAD, 'CENTER', color=NAVY), P('○ ' + b, 11, ls=150)])
    g = d.border(fill=GRAY); gb = d.border(fill=LGRAY, color=MGRAY); nb = d.border(fill=LBLUE, color=LINE)
    add(grid(rows, [10, 1.4, 10], [1400, 1900, 1900], [[g, NB(), nav]] + [[gb, NB(), nb]] * 2))

    # ===================== 6. 흐름도 · 체계도 · 일정 =====================
    part('6. 흐름도 · 체계도 · 일정표')
    label('①', '절차 흐름도', '처리 절차 · 단계 설명')
    steps = ['신청 접수', '서류 검토', '현장 확인', '결과 통보']
    r, b = [], []
    for k, s in enumerate(steps):
        r.append(P(f'{k + 1}단계', 10, align='CENTER', color=GRAY) + P(s, 13, F_HEAD, 'CENTER', color=NAVY, prev=100))
        b.append(d.border(color=NAVY, w='0.3 mm', fill=LBLUE if k == len(steps) - 1 else None))
        if k < len(steps) - 1:
            r.append(P('⇨', 16, F_HEAD, 'CENTER', color=GRAY)); b.append(NB())
    add(grid([r], [4, 1, 4, 1, 4, 1, 4], 2600, [b]))

    label('②', '목표 체계도', '추진목표(비전 → 목표 → 과제)')
    rows = [[P('비전', 11, align='CENTER', color=WHITE, bold=True), P('현장에서 바로 통하는 지휘역량', 15, F_HEAD, 'CENTER', color=WHITE)],
            [P('목표', 11, align='CENTER', bold=True, color=NAVY), P('2027년까지 ○○ 과정 운영 체계 완성', 13, F_HEAD, 'CENTER', color=NAVY)]]
    add(grid(rows, [1.2, 8.8], 1900, [[nav, nav], [d.border(fill=LBLUE, color=NAVY), d.border(fill=LBLUE, color=NAVY)]]))
    gap(4)
    tasks = [('과제 1', '교육과정 정비'), ('과제 2', '교관 · 장비 확보'), ('과제 3', '평가 · 환류')]
    rows = [[P(k, 10, align='CENTER', color=GRAY) + P(v, 12, F_HEAD, 'CENTER', prev=80) for k, v in tasks]]
    add(grid(rows, [1, 1, 1], 2100, [[d.border(color=NAVY)] * 3]))

    label('③', '일정표(간트)', '추진 일정 · 월 단위')
    months = [f'{m}월' for m in range(1, 13)]
    plan = [('계획 수립', 1, 2), ('교관 교육', 3, 4), ('과정 운영', 5, 10), ('평가 · 환류', 11, 12)]
    rows = [[P('추진 과제', 10, align='CENTER', bold=True)] + [P(m, 9, align='CENTER', bold=True) for m in months]]
    hb = d.border(fill=LGRAY, color=MGRAY); cb = d.border(color=MGRAY); on = d.border(fill=NAVY, color=MGRAY)
    bfs = [[hb] * 13]
    for name, s, e in plan:
        rows.append([P(name, 10)] + [P('', 9) for _ in months])
        bfs.append([cb] + [on if s <= m <= e else cb for m in range(1, 13)])
    add(grid(rows, [3.2] + [1] * 12, 1300, bfs, margin=(200, 200, 100, 100)))

    # ===================== 7. 붙임 · 사진 =====================
    part('7. 붙임 · 사진 자리')
    label('①', '붙임 머리', '붙임 쪽 맨 위')
    c1 = d.cell(P('붙임 1', 16, F_HEAD, 'CENTER', color=WHITE, ls=130), 0, 0, 6800, 2600, nav)
    c0 = d.cell(P('', 8), 1, 0, 500, 2600, NB())
    c2 = d.cell(P('○○ 산출 내역', 16, F_HEAD, ls=130), 2, 0, TEXT_W - 7300, 2600, d.border())
    add(d.table([c1 + c0 + c2], 1, 3, TEXT_W, 2600, NB(), repeat=0))

    label('②', '사진 2장 비교', '조치 전 · 후 · 현장 확인')
    fig = d.border('DASH', 'DASH', 'DASH', 'DASH', fill=R.FILL_FIG, color=GRAY)
    rows = [[P('〔 사진 자리 〕', 11, align='CENTER', color=GRAY, bold=True) + P('조치 전', 10, align='CENTER', color=GRAY)] * 2,
            [P('조치 전 · ○○ 상태(2026. 12. ○.)', 10.5, align='CENTER'), P('조치 후 · ○○ 개선(2026. 12. ○.)', 10.5, align='CENTER')]]
    rows[0][1] = P('〔 사진 자리 〕', 11, align='CENTER', color=GRAY, bold=True) + P('조치 후', 10, align='CENTER', color=GRAY)
    add(grid(rows, [1, 1], [round(55 * MM), 1200], [[fig, fig], [NB(), NB()]]))

    label('③', '그림 · 도표 자리', '사진이 아직 없을 때 자리만')
    add(d.one_cell(P('〔 그림 자리 〕', 12, align='CENTER', color=GRAY, bold=True) + P('위치도 · 배치도 · 추이 그래프 등 무엇을 넣을지 한 줄로', 11, align='CENTER', color=GRAY),
                   fig, height=round(40 * MM)))
    # ===================== 8. 도표 그림 =====================
    def sgrid(cells, widths, heights, tbf=None, margin=(400, 400, 150, 150)):
        """cells = [(row, col, rowspan, colspan, paras, bf, valign)] — 칸 병합되는 표."""
        ws = [round(TEXT_W * w / sum(widths)) for w in widths]
        ws[-1] += TEXT_W - sum(ws)
        occ = set()
        for (r, c, rs, cs, *_ ) in cells:
            occ |= {(rr, cc) for rr in range(r, r + rs) for cc in range(c, c + cs)}
        cells = list(cells) + [(r, c, 1, 1, P('', 6), NB(), 'CENTER') for r in range(len(heights)) for c in range(len(widths)) if (r, c) not in occ]
        cells.sort(key=lambda x: (x[0], x[1]))
        rows = {}
        for (r, c, rs, cs, px, bf, va) in cells:
            w = sum(ws[c:c + cs]); h = sum(heights[r:r + rs])
            rows.setdefault(r, []).append(d.cell(px, c, r, w, h, bf, colspan=cs, rowspan=rs, valign=va, margin=margin))
        trs = [''.join(rows.get(r, [])) for r in range(len(heights))]
        return d.table(trs, len(heights), len(widths), TEXT_W, sum(heights), tbf or NB(), repeat=0)

    TEAL, LTEAL = '#1f6f78', '#e3f1f2'
    nav = d.border(fill=NAVY, color=NAVY)
    box = d.border(color=NAVY, w='0.25 mm')
    lbox = d.border(fill=LBLUE, color=NAVY, w='0.25 mm')
    gbox = d.border(fill=LGRAY, color=MGRAY)
    dash = d.border('DASH', 'DASH', 'DASH', 'DASH', color=GRAY)
    def H(t, c=WHITE, s=12): return P(t, s, F_HEAD, 'CENTER', color=c, ls=120)
    def B(*ts, s=10.5): return ''.join(P('• ' + t, s, ls=140, left=200) for t in ts)
    def A(t, s=15, c=GRAY): return P(t, s, F_HEAD, 'CENTER', color=c, ls=100)
    T, C = 'TOP', 'CENTER'

    part('8. 도표 그림')
    add(P('※ 모두 한글 표로 그려서 칸 · 글을 바로 고칠 수 있음 · 같은 모양의 그림 파일(PNG)은 따로 드림', 11, F_GOTHIC, left=2600, indent=-1650, prev=400))

    label('①', '추진체계도', '추진계획 · 사업계획(누가 무엇을 맡는지)')
    hh = [1250, 2700, 900, 1250, 1700]
    cells = [
        (0, 0, 1, 1, H('협조 부서', NAVY), lbox, C), (0, 2, 1, 1, H('주관', WHITE, 13), nav, C), (0, 4, 1, 1, H('참여 · 운영', NAVY), lbox, C),
        (1, 0, 1, 1, P('○○과 · ○○과', 11, bold=True, align='CENTER') + B('시설 · 예산 협조', '안전관리 지원'), box, T),
        (1, 1, 1, 1, A('⇦') + P('협조', 9, align='CENTER', color=GRAY), NB(), C),
        (1, 2, 1, 1, P('○○센터 ○○팀', 12, bold=True, align='CENTER', color=NAVY) + B('계획 수립 · 총괄', '일정 · 예산 관리', '결과 보고'), box, T),
        (1, 3, 1, 1, A('⇨') + P('운영', 9, align='CENTER', color=GRAY), NB(), C),
        (1, 4, 1, 1, P('교관 · 운영인력', 11, bold=True, align='CENTER') + B('교육 · 실습 진행', '장비 점검'), box, T),
        (2, 2, 1, 1, A('⇧  자문 · 검토', 11), NB(), C),
        (3, 1, 1, 3, H('자문위원회 (내부 · 외부 ○명)', NAVY, 12), d.border(fill=LGRAY, color=GRAY, w='0.25 mm'), C),
        (4, 1, 1, 3, P('과정 설계 검토 · 평가 기준 자문 · 개선 의견', 11, align='CENTER'), d.border(color=GRAY, w='0.25 mm'), C),
    ]
    add(sgrid(cells, [4, 1.2, 4.6, 1.2, 4], hh))

    label('②', '연차별 로드맵', '중장기 계획 · 단계별 추진')
    yrs = [('1단계 (\'27)', '기반 구축', '#8ea9c8'), ('2단계 (\'28)', '시범 운영', '#4a6fa5'), ('3단계 (\'29)', '확산 · 정착', NAVY)]
    cells = [(0, 0, 1, 1, P('', 8), NB(), C)]
    for k, (y, s, col) in enumerate(yrs):
        cells.append((0, k + 1, 1, 1, H(y, WHITE, 12) + P(s, 10, align='CENTER', color=WHITE), d.border(fill=col, color=WHITE), C))
    tasks = [('과제 1', '교육과정', [('과정 설계', '표준 교안 · 평가표'), ('시범 과정', '2회 운영 · 보완'), ('정규 과정', '연 ○회 운영')]),
             ('과제 2', '인력 · 장비', [('교관 양성', '내부 ○명'), ('장비 확보', '종별 ○대'), ('자체 운영', '교관 ○명 · 장비 ○대')]),
             ('과제 3', '평가 · 환류', [('평가 기준', '지표 확정'), ('만족도 조사', '회차별'), ('성과 분석', '다음 계획 반영')])]
    for r, (no, nm, cs_) in enumerate(tasks, 1):
        cells.append((r, 0, 1, 1, P(no, 10, align='CENTER', color=GRAY) + H(nm, NAVY, 12), lbox, C))
        for k, (t, sub) in enumerate(cs_):
            bf = d.border(color=NAVY, w='0.4 mm', fill='#f7f9fc') if k == 2 else d.border(color=MGRAY)
            cells.append((r, k + 1, 1, 1, P(t, 12, F_HEAD, color=NAVY, ls=130) + B(sub), bf, T))
    add(sgrid(cells, [2.2, 4, 4, 4], [1700, 2000, 2000, 2000], margin=(450, 450, 200, 200)))
    add(P('※ 진한 칸 = 마지막 단계에 도달할 모습 · ○ 자리는 실제 수치로 바꿈', 11, F_GOTHIC, left=2600, indent=-1650, prev=300))

    label('③', '비전 체계도', '추진목표 · 중장기 계획 첫 장')
    nums = [('교육 인원', '1,200', '명', '\'26 1,080명'), ('만족도', '4.6', '점', '5점 만점'), ('자격 취득', '○○', '%', '확인 필요')]
    cells = [(0, 0, 1, 1, H('비전', WHITE, 11), nav, C), (0, 1, 1, 3, H('현장에서 바로 통하는 지휘역량', WHITE, 15), nav, C)]
    cells.append((1, 0, 1, 1, H('목표', NAVY, 11), lbox, C))
    for k, (n, v, u, s) in enumerate(nums):
        cells.append((1, k + 1, 1, 1, P(n, 10, align='CENTER', color=GRAY) + P(f'{v} {u}', 18, F_HEAD, 'CENTER', color=NAVY, ls=120) + P(s, 9.5, align='CENTER', color=GRAY), d.border(color=MGRAY), C))
    cells.append((2, 0, 1, 1, H('추진 전략', NAVY, 11), lbox, C))
    st = [('전략 1 · 과정', ['교안 표준화', '실습 비중 확대']), ('전략 2 · 사람', ['교관 양성', '운영인력 확보']), ('전략 3 · 운영', ['안전관리 체계', '평가 · 환류'])]
    for k, (t, bs) in enumerate(st):
        cells.append((2, k + 1, 1, 1, P(t, 12, F_HEAD, 'CENTER', color=NAVY, ls=130) + B(*bs), d.border(color=NAVY, w='0.25 mm'), T))
    cells.append((3, 0, 1, 1, H('기반', '#404040', 11), gbox, C))
    cells.append((3, 1, 1, 3, P('예산 확보   ·   시설 · 장비   ·   부서 간 협업   ·   규정 정비', 11, align='CENTER', bold=True, color='#404040'), gbox, C))
    add(sgrid(cells, [2, 4, 4, 4], [1700, 2500, 2500, 1300], margin=(450, 450, 200, 200)))
    add(P('※ 숫자는 견본임 · 목표 숫자는 근거 자료가 있는 것만 넣음', 11, F_GOTHIC, left=2600, indent=-1650, prev=300))

    out.append(P('', 6, F_BODY, ls=100).replace('pageBreak="0"', 'pageBreak="1"', 1))
    label('④', '문제 → 원인 → 개선 흐름', '배경 및 중요성 · 개선 보고')
    flow = [('현황', gbox, '#404040', ['○○ 교육 수요가 3년 사이 늘어남', '실습 시간은 그대로 유지됨']),
            ('문제', d.border(fill='#eef1f6', color=MGRAY), NAVY, ['교육생 1인당 실습 시간이 줄어듦']),
            ('원인', nav, WHITE, ['교관 · 장비가 수요에 못 미침', '운영 일정이 부서마다 따로 잡힘']),
            ('개선 방향', lbox, NAVY, ['교관 ○명 추가 양성 · 장비 ○대 확보', '연간 일정 통합 관리']),
            ('기대 효과', d.border(fill='#f7f9fc', color=NAVY, w='0.4 mm'), NAVY, ['1인당 실습 시간 회복 · 교육 품질 유지'])]
    cells, hs = [], []
    for k, (nm, bf, col, bs) in enumerate(flow):
        r = len(hs)
        cells.append((r, 0, 1, 1, H(nm, col, 12), bf, C))
        cells.append((r, 1, 1, 1, B(*bs, s=11), d.border(color=MGRAY) if nm != '원인' else d.border(color=NAVY, w='0.4 mm'), C))
        hs.append(1300 if len(bs) == 1 else 1900)
        if k < len(flow) - 1:
            cells.append((r + 1, 0, 1, 1, A('⇩', 11), NB(), C)); cells.append((r + 1, 1, 1, 1, P('', 6), NB(), C)); hs.append(650)
    add(sgrid(cells, [2.6, 11], hs, margin=(600, 600, 120, 120)))

    label('⑤', '추진 조직도', 'TF · 추진단 구성')
    cells = [(0, 1, 1, 3, H('단장 · ○○학교장', WHITE, 13), nav, C),
             (1, 2, 1, 1, A('⇩', 12), NB(), C),
             (2, 1, 1, 3, H('총괄 · ○○센터장', NAVY, 12) + P('간사 · ○○팀 ○○○', 10, align='CENTER', color=GRAY), lbox, C)]
    teams = [('기획반', ['계획 · 예산', '보고 · 협의']), ('교육반', ['교안 · 과정', '교관 운영']), ('시설반', ['교육장 · 장비', '안전관리']), ('평가반', ['평가 기준', '결과 분석'])]
    tw = []
    cells2 = []
    for k, (t, bs) in enumerate(teams):
        cells2.append((0, k, 1, 1, A('⇩', 12), NB(), C))
        cells2.append((1, k, 1, 1, H(t, NAVY, 12), d.border(color=NAVY, w='0.3 mm', fill='#f7f9fc'), C))
        cells2.append((2, k, 1, 1, B(*bs), d.border(color=MGRAY), T))
    add(sgrid(cells, [2, 2, 3, 2, 2], [1500, 600, 1900]))
    add(sgrid(cells2, [1, 1, 1, 1], [600, 1300, 1700], margin=(500, 400, 150, 150)))
    add(P('※ 반 이름 · 인원은 실제 구성에 맞춰 바꿈 · 직위만 적고 개인 이름은 공개 문서에 넣지 않음', 11, F_GOTHIC, left=2600, indent=-1650, prev=300))

    # ===================== 9. 도표 그림 ② =====================
    N2, N3, N4 = '#2e5597', '#4a6fa5', '#8ea9c8'
    PALE = '#f7f9fc'
    def pill(t, fill, col=WHITE, s=10.5):
        return P(t, s, F_GOTHIC, 'CENTER', color=col, bold=True, ls=110), d.border(fill=fill, color=fill)

    part('9. 도표 그림 ② — 판단 · 분석')
    label('①', '대안 비교표(추천안 강조)', '검토 보고 · 결재권자가 고를 때')
    crit = [('비용', ['●', '◐', '○']), ('기간', ['◐', '●', '◐']), ('현장 효과', ['◐', '●', '●']), ('추진 부담', ['●', '◐', '○'])]
    cells = [(0, 0, 1, 1, P('', 6), NB(), C)]
    opts = [('1안', '현행 유지 · 보완'), ('2안  ★ 추천', '단계적 확대'), ('3안', '전면 신설')]
    for k, (o, sub) in enumerate(opts):
        rec = k == 1
        cells.append((0, k + 1, 1, 1, H(o, WHITE if rec else NAVY, 13) + P(sub, 10, align='CENTER', color=WHITE if rec else GRAY),
                       d.border(fill=NAVY if rec else LBLUE, color=NAVY, w='0.4 mm' if rec else '0.12 mm'), C))
    for r, (cn, vs) in enumerate(crit, 1):
        cells.append((r, 0, 1, 1, H(cn, NAVY, 11.5), gbox, C))
        for k, v in enumerate(vs):
            cells.append((r, k + 1, 1, 1, P(v, 16, F_GOTHIC, 'CENTER', color=NAVY if v != '○' else GRAY, ls=110),
                           d.border(fill=PALE if k == 1 else None, color=NAVY if k == 1 else MGRAY, w='0.4 mm' if k == 1 else '0.12 mm'), C))
    r = len(crit) + 1
    cells.append((r, 0, 1, 1, H('종합', WHITE, 11.5), nav, C))
    for k, t in enumerate(['보완 효과 제한적', '예산 · 효과 균형', '효과 크나 부담 큼']):
        cells.append((r, k + 1, 1, 1, P(t, 11, align='CENTER', bold=(k == 1), color=NAVY if k == 1 else '#404040'),
                       d.border(fill=PALE if k == 1 else LGRAY, color=NAVY if k == 1 else MGRAY, w='0.4 mm' if k == 1 else '0.12 mm'), C))
    add(sgrid(cells, [2.4, 4, 4, 4], [1900] + [1150] * len(crit) + [1300]))
    add(P('※ ● 좋음  ◐ 보통  ○ 낮음 · 판단 근거는 표 아래나 붙임에 적음', 11, F_GOTHIC, left=2600, indent=-1650, prev=300))

    label('②', 'SWOT 분석', '배경 · 여건 분석')
    sw = [('S', '강점', ['XVR 등 훈련 시스템 보유', '현장 경력 교관']), ('W', '약점', ['전담 인력 부족', '실기 교육장 협소']),
          ('O', '기회', ['드론 활용 수요 증가', '전문교육기관 지정 제도']), ('T', '위협', ['타 기관 과정 신설', '예산 변동'])]
    cells = []
    for k, (L, nm, bs) in enumerate(sw):
        rr, cc = divmod(k, 2)
        dark = L in 'SO'
        cells.append((rr, cc * 2, 1, 1, P(L, 26, F_HEAD, 'CENTER', color=WHITE if dark else NAVY, ls=100) + P(nm, 10.5, align='CENTER', color=WHITE if dark else NAVY, bold=True),
                       d.border(fill=NAVY if dark else LBLUE, color=NAVY), C))
        cells.append((rr, cc * 2 + 1, 1, 1, B(*bs, s=11), d.border(color=NAVY), C))
    add(sgrid(cells, [1.6, 5.4, 1.6, 5.4], [2700, 2700], margin=(450, 400, 150, 150)))
    add(P('※ 보기 내용은 견본임 · 우리 기관 실제 여건으로 바꿔 씀', 11, F_GOTHIC, left=2600, indent=-1650, prev=300))

    label('③', '우선순위 매트릭스', '과제가 많을 때 무엇부터 할지')
    cells = [(0, 0, 2, 1, P('중', 11, align='CENTER', bold=True, color=NAVY) + P('요', 11, align='CENTER', bold=True, color=NAVY) + P('도', 11, align='CENTER', bold=True, color=NAVY) + P('↑', 14, align='CENTER', color=NAVY), NB(), C),
             (0, 1, 1, 1, P('계획해서 추진', 13, F_HEAD, color=NAVY) + B('교안 전면 개편', '교관 양성 체계'), d.border(fill=LBLUE, color=NAVY), T),
             (0, 2, 1, 1, P('① 바로 추진', 13, F_HEAD, color=WHITE) + ''.join(P('• ' + t, 11, color=WHITE, left=200, ls=140) for t in ['안전관리 계획 확정', '교육장 확보']), d.border(fill=NAVY, color=NAVY), T),
             (1, 1, 1, 1, P('보류 · 재검토', 13, F_HEAD, color=GRAY) + B('홍보물 제작'), d.border(fill=LGRAY, color=MGRAY), T),
             (1, 2, 1, 1, P('위임 · 간소화', 13, F_HEAD, color=NAVY) + B('장비 점검표 정리', '자료 양식 통일'), d.border(fill=PALE, color=NAVY), T),
             (2, 1, 1, 2, P('시급성  →', 11, align='RIGHT', bold=True, color=NAVY), NB(), C)]
    add(sgrid(cells, [0.9, 7, 7], [3100, 3100, 800], margin=(600, 500, 300, 200)))

    label('④', '위험도 매트릭스', '안전관리 계획 · 위험성 평가')
    heat = {0: '#eef1f6', 1: '#c9d6ea', 2: N4, 3: N3, 4: NAVY}
    cells = [(0, 0, 1, 1, P('영향 ＼ 가능성', 10, align='CENTER', bold=True, color=GRAY), NB(), C)]
    for k, t in enumerate(['낮음', '보통', '높음']):
        cells.append((0, k + 1, 1, 1, P(t, 11, align='CENTER', bold=True, color=NAVY), gbox, C))
    items = {(1, 3): '드론 추락 · 인명 접촉', (1, 2): '배터리 화재', (2, 3): '공역 무단 진입', (2, 2): '기상 급변', (3, 1): '장비 분실', (2, 1): '교육생 부상(경미)'}
    for i, imp in enumerate(['큼', '중간', '작음'], 1):
        cells.append((i, 0, 1, 1, P(imp, 11, align='CENTER', bold=True, color=NAVY), gbox, C))
        for j in range(1, 4):
            lv = (3 - i) + (j - 1)
            t = items.get((i, j), '')
            cells.append((i, j, 1, 1, P(t, 10.5, align='CENTER', bold=bool(t), color=WHITE if lv >= 3 else '#1f1f1f', ls=130), d.border(fill=heat[lv], color=WHITE, w='0.5 mm'), C))
    add(sgrid(cells, [2.4, 4, 4, 4], [900, 1700, 1700, 1700]))
    add(P('※ 색이 진할수록 먼저 대책을 세움 · 칸 안 항목은 견본임', 11, F_GOTHIC, left=2600, indent=-1650, prev=300))

    part('9. 도표 그림 ② — 구조 · 흐름')
    label('⑤', '피라미드', '역량 체계 · 단계별 목표')
    pyr = [('지휘 역량', '상황 판단 · 결심 · 지시', NAVY, 3.2), ('전술 역량', '자원 배치 · 대응 전술', N3, 2.0), ('기본 역량', '장비 · 안전 · 통신 기본기', N4, 0.8)]
    for t, sub, col, side in pyr:
        add(sgrid([(0, 1, 1, 1, H(t, WHITE, 13) + P(sub, 10, align='CENTER', color=WHITE), d.border(fill=col, color=WHITE, w='0.5 mm'), C)],
                  [side, 14 - 2 * side, side], [1700]))
    add(P('※ 위로 갈수록 좁고 깊은 역량 · 층 이름은 과정에 맞춰 바꿈', 11, F_GOTHIC, left=2600, indent=-1650, prev=300))

    label('⑥', '순환도(PDCA)', '운영 개선 · 환류 체계')
    cy = lambda t, sub, bf, col: H(t, col, 13) + P(sub, 10, align='CENTER', color=col if col != WHITE else '#dbe5f1')
    cells = [(0, 0, 1, 1, cy('① 계획 Plan', '연간 계획 · 목표 설정', nav, WHITE), nav, C), (0, 1, 1, 1, A('⇨', 16), NB(), C),
             (0, 2, 1, 1, cy('② 실행 Do', '과정 운영 · 실습', lbox, NAVY), lbox, C),
             (1, 0, 1, 1, A('⇧', 16), NB(), C), (1, 1, 1, 1, P('지속 개선', 12, F_HEAD, 'CENTER', color=NAVY), d.border('DASH', 'DASH', 'DASH', 'DASH', color=NAVY, fill=PALE), C),
             (1, 2, 1, 1, A('⇩', 16), NB(), C),
             (2, 0, 1, 1, cy('④ 개선 Act', '교안 · 운영 보완', lbox, NAVY), lbox, C), (2, 1, 1, 1, A('⇦', 16), NB(), C),
             (2, 2, 1, 1, cy('③ 점검 Check', '만족도 · 성취도 분석', lbox, NAVY), lbox, C)]
    add(sgrid(cells, [5, 3, 5], [2000, 1200, 2000]))

    label('⑦', '마일스톤 타임라인', '주요 일정 · 추진경과')
    ms = [('\'27. 1.', '계획 확정', '학교장 결재'), ('3.', '교관 교육', '내부 ○명'), ('5.', '시범 운영', '2회'), ('9.', '정규 운영', '연 ○회'), ('12.', '성과 보고', '다음 해 반영')]
    cells = []
    line_bf = d.bf.get(('NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', 'SOLID', '1 mm', NAVY, None))
    for k, (dt, t, sub) in enumerate(ms):
        now = k == 2
        cells.append((0, k, 1, 1, P(dt, 13, F_HEAD, 'CENTER', color=NAVY if not now else WHITE, ls=110), d.border(fill=NAVY if now else None, color=NAVY if now else WHITE), C))
        cells.append((1, k, 1, 1, P('', 4, ls=100), line_bf, C))
        tick = d.bf.get(('SOLID', '0.4 mm', NAVY if now else N4, 'NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', PALE if now else None))
        cells.append((2, k, 1, 1, P(t, 12, F_HEAD, color=NAVY, ls=130) + P(sub, 10.5, color=GRAY, ls=130), tick, T))
    add(sgrid(cells, [1] * 5, [1100, 350, 2000], margin=(450, 300, 200, 150)))
    add(P('※ 진한 칸 = 현재 단계(보고 시점) · 날짜는 실제 일정으로 바꿈', 11, F_GOTHIC, left=2600, indent=-1650, prev=300))

    out.append(P('', 6, F_BODY, ls=100).replace('pageBreak="0"', 'pageBreak="1"', 1))
    label('⑧', '추진 현황 대시보드', '진행 점검 · 주간 · 월간 보고')
    stt = {'완료': (NAVY, WHITE), '진행': (LBLUE, NAVY), '지연': ('#f8d7d7', RED), '예정': (LGRAY, GRAY)}
    rows_ = [('교육과정 설계', '○○팀', 100, '완료'), ('교관 양성', '○○팀', 60, '진행'), ('교육장 확보', '○○과', 30, '지연'), ('평가 체계', '○○팀', 0, '예정')]
    hb = d.border(fill=NAVY, color=NAVY)
    cells = [(0, 0, 1, 1, P('과제', 11, align='CENTER', bold=True, color=WHITE), hb, C), (0, 1, 1, 1, P('담당', 11, align='CENTER', bold=True, color=WHITE), hb, C),
             (0, 2, 1, 10, P('진행률', 11, align='CENTER', bold=True, color=WHITE), hb, C), (0, 12, 1, 1, P('%', 11, align='CENTER', bold=True, color=WHITE), hb, C),
             (0, 13, 1, 1, P('상태', 11, align='CENTER', bold=True, color=WHITE), hb, C)]
    row_b = d.bf.get(('NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', 'SOLID', '0.12 mm', MGRAY, None))
    for r, (t, who, pc, st) in enumerate(rows_, 1):
        cells.append((r, 0, 1, 1, P(t, 11, bold=True), row_b, C)); cells.append((r, 1, 1, 1, P(who, 10.5, align='CENTER', color=GRAY), row_b, C))
        for j in range(10):
            on = j < pc // 10
            col = RED if st == '지연' else NAVY
            cells.append((r, 2 + j, 1, 1, P('', 4), d.border(fill=col if on else '#e7ebf2', color=WHITE, w='0.4 mm'), C))
        cells.append((r, 12, 1, 1, P(str(pc), 11, align='CENTER', bold=True, color=RED if st == '지연' else NAVY), row_b, C))
        f, c = stt[st]
        cells.append((r, 13, 1, 1, P(st, 10.5, align='CENTER', bold=True, color=c), d.border(fill=f, color=WHITE, w='0.8 mm'), C))
    add(sgrid(cells, [5, 2.2] + [0.6] * 10 + [1.4, 2], [1000] + [1050] * len(rows_), margin=(250, 250, 100, 100)))
    add(P('※ 상태 색: 완료(남색) · 진행(연파랑) · 지연(빨강) · 예정(회색) · 진행률 막대는 칸 색으로 채움', 11, F_GOTHIC, left=2600, indent=-1650, prev=300))

    gap(10)
    label('⑨', '깔때기(단계별 인원)', '모집 → 선발 → 수료 → 자격 취득')
    fun = [('지원', '○○○명', NAVY, 0), ('선발', '○○명', N2, 1.0), ('수료', '○○명', N3, 2.0), ('자격 취득', '○○명', N4, 3.0)]
    for t, v, col, side in fun:
        add(sgrid([(0, 1, 1, 1, P(f'{t}   {v}', 13, F_HEAD, 'CENTER', color=WHITE, ls=110), d.border(fill=col, color=WHITE, w='0.6 mm'), C)],
                  [side + 0.01, 14 - 2 * side, side + 0.01], [1150]))
    add(P('※ 단계 사이 줄어든 비율(수료율 · 취득률)을 표 아래 ※ 로 적으면 설득력이 커짐', 11, F_GOTHIC, left=2600, indent=-1650, prev=300))

    # ===================== 10. 한 장 보고서 완성 견본 =====================
    gap(20); gap(20)
    add(d.one_cell(P('10. 한 장 보고서 완성 견본  →  다음 쪽', 14, F_HEAD, color=WHITE, ls=130)
                   + P('위 서식을 한 장에 모은 보기 · 쪽을 통째로 복사해 내용만 바꿔 씀', 11, F_GOTHIC, color='#dbe5f1', ls=140, prev=100),
                   d.border('NONE', 'NONE', 'NONE', 'NONE', fill=NAVY), height=2900, margin=(900, 700, 300, 300)).replace('pageBreak="0"', 'pageBreak="0"', 1))
    add(P('', 6, F_BODY, ls=100).replace('pageBreak="0"', 'pageBreak="1"', 1))
    topline = d.bf.get(('NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', 'SOLID', '2 mm', NAVY, 'SOLID', '0.12 mm', MGRAY, None))
    hdr = [(0, 0, 1, 1, P('지휘역량강화센터 지휘역량팀', 10.5, F_GOTHIC, color=GRAY, bold=True), topline, C),
           (0, 1, 1, 1, P('2026. 12. 11.(금)  |  학교장 보고', 10, F_GOTHIC, 'RIGHT', color=GRAY), topline, C)]
    add(sgrid(hdr, [1, 1], [900], margin=(100, 100, 100, 100)))
    add(P('드론 활용 현장지휘 과정 신설 계획(안)', 22, F_HEAD, color=NAVY, prev=500, ls=130))
    add(P('현장지휘관의 두 번째 눈 — 2027년 시범 운영 후 정규화', 12.5, F_GOTHIC, color=GRAY, prev=100, nxt=300))
    lb2 = d.bf.get(('SOLID', '3 mm', NAVY, 'NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', 'NONE', '0.1 mm', '#000000', PALE))
    add(d.one_cell(P('핵심 요약', 11, color=NAVY, bold=True, ls=140)
                   + P('○ **(결론)** 2027년 상반기 시범 2회 → 하반기 정규 과정 전환을 건의함', 12, F_BODY, ls=160)
                   + P('○ **(근거)** 현장 드론 활용 수요 증가 · 교관 · 기체 일부 확보', 12, F_BODY, ls=160)
                   + P('○ **(요청)** ==시범 운영 예산 ○○천원 편성 및 교육장 사용 협조==', 12, F_BODY, ls=160),
                   lb2, valign='TOP', margin=(1100, 700, 350, 350)))
    gap(8)
    card = d.border(color=MGRAY)
    kp = [('시범 운영', '2', '회'), ('교육 인원', '○○', '명'), ('확보 교관', '○', '명'), ('소요 예산', '○○', '천원')]
    add(sgrid([(0, k, 1, 1, P(a, 10, align='CENTER', color=GRAY) + P(f'{b} {c}', 18, F_HEAD, 'CENTER', color=NAVY, ls=120), card, C) for k, (a, b, c) in enumerate(kp)], [1] * 4, [2100]))
    add(P('Ⅰ. 추진 일정', 14, F_HEAD, color=NAVY, prev=600, nxt=200))
    chev = [('1~2월', '계획 · 교안'), ('3~4월', '교관 교육'), ('5~6월', '시범 2회'), ('7월~', '정규 전환')]
    cells = []
    for k, (a, b) in enumerate(chev):
        dk = k == len(chev) - 1
        cells.append((0, k * 2, 1, 1, P(a, 10, align='CENTER', color=WHITE if dk else GRAY) + P(b, 12, F_HEAD, 'CENTER', color=WHITE if dk else NAVY, ls=120), d.border(fill=NAVY if dk else LBLUE, color=NAVY), C))
        if k < len(chev) - 1:
            cells.append((0, k * 2 + 1, 1, 1, A('▶', 11, N4), NB(), C))
    add(sgrid(cells, [4, 0.8, 4, 0.8, 4, 0.8, 4], [1700]))
    add(P('Ⅱ. 확보 여건과 남은 과제', 14, F_HEAD, color=NAVY, prev=600, nxt=200))
    hb = d.border(fill=NAVY, color=NAVY)
    cells = [(0, 0, 1, 1, P('구분', 11, align='CENTER', bold=True, color=WHITE), hb, C), (0, 1, 1, 1, P('확보', 11, align='CENTER', bold=True, color=WHITE), hb, C),
             (0, 2, 1, 1, P('남은 과제', 11, align='CENTER', bold=True, color=WHITE), hb, C), (0, 3, 1, 1, P('상태', 11, align='CENTER', bold=True, color=WHITE), hb, C)]
    rws = [('교관', '내부 ○명', '추가 양성 ○명', '진행'), ('기체', '○종 ○대', '종별 보강', '진행'), ('교육장', '후보지 검토', '사용 협의', '확인 필요')]
    for r, (a, b, c, st) in enumerate(rws, 1):
        cells += [(r, 0, 1, 1, P(a, 11, align='CENTER', bold=True), row_b, C), (r, 1, 1, 1, P(b, 11, align='CENTER'), row_b, C), (r, 2, 1, 1, P(c, 11, align='CENTER'), row_b, C)]
        f, col = (LBLUE, NAVY) if st == '진행' else ('#ffff00', RED)
        cells.append((r, 3, 1, 1, P(st, 10.5, align='CENTER', bold=True, color=col), d.border(fill=f, color=WHITE, w='0.8 mm'), C))
    add(sgrid(cells, [2, 3, 3, 2], [950, 1000, 1000, 1000], margin=(250, 250, 100, 100)))
    add(P('Ⅲ. 결정 요청', 14, F_HEAD, color=NAVY, prev=600, nxt=200))
    add(d.one_cell(P('1. 2027년 시범 운영 추진 여부', 12, F_BODY, ls=160) + P('2. 시범 운영 예산 ○○천원 편성 · 교육장 사용 협조', 12, F_BODY, ls=160),
                   d.bf.get(('SOLID', '3 mm', NAVY, 'SOLID', '0.12 mm', MGRAY, 'SOLID', '0.12 mm', MGRAY, 'SOLID', '0.12 mm', MGRAY, None)), valign='TOP', margin=(1100, 700, 300, 300)))
    add(P('※ 견본 내용임 · 숫자 · 일정은 실제 자료로 바꿈', 10.5, F_GOTHIC, color=GRAY, prev=300))

    return d, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('-o', '--out', required=True)
    ap.add_argument('--register', action='store_true')
    ap.add_argument('--note')
    ap.add_argument('--ver')
    a = ap.parse_args()
    d, out = build()
    out = [x for x in out if x]
    # 구역 정보는 make_report.build 와 같은 방식으로 첫 문단에 넣음
    _, sec_src, _ = R.build('@제목 x\n○ x')
    lead = re.search(r'<hp:run charPrIDRef="0"><hp:secPr.*?</hp:run>', sec_src, re.S).group(0)
    lead = lead.replace('hideFirstPageNum="0"', 'hideFirstPageNum="1"').replace('</hp:run>', '<hp:ctrl><hp:pageHiding hideHeader="0" hideFooter="0" hideMasterPage="0" hideBorder="0" hideFill="0" hidePageNum="1"/></hp:ctrl></hp:run>', 1) if 'pageHiding' not in lead else lead
    out[0] = re.sub(r'(<hp:p [^>]*>)', lambda m: m.group(1) + lead, out[0], count=1)
    section = R.XML_HEAD + f'<hs:sec {R.NS}>' + ''.join(out) + '</hs:sec>'
    meta = {'제목': '보고서 서식 모음집'}
    preview = R.write_hwpx(a.out, d, section, meta)
    if a.register:
        R.register(a.out, preview, a.ver, a.note)
    print(a.out, os.path.getsize(a.out))


if __name__ == '__main__':
    main()
