#!/usr/bin/env python3
"""보고서 서식 모음집(hwpx) 만들기 — make_report.py 의 Doc 을 그대로 씀.
    python3 tools/report/style_book.py -o "documents/보고서 서식 모음집.hwpx" [--register]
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
    for _ in range(6):
        gap(20)
    cover = (P('- 남색 · 회색, 꾸밈은 최소로 -', 16, F_HEAD, 'CENTER', ls=130)
             + P('보고서 서식 모음집', 28, F_HEAD, 'CENTER', ls=130))
    add(d.one_cell(cover, d.border('NONE', 'NONE', 'SOLID', 'SOLID', color=NAVY, w='1.5 mm'), height=5200, margin=(300, 300, 400, 400)))
    gap(20)
    add(P('제목 상자 · 목차 · 큰 제목 · 강조 상자 · 표 · 흐름도 · 붙임', 13, F_GOTHIC, 'CENTER', color=GRAY))
    for _ in range(8):
        gap(20)
    add(P('지휘역량강화센터 지휘역량팀', 15, F_HEAD, 'CENTER'))
    add(P('2026. 12.', 14, F_BODY, 'CENTER', prev=300))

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
    return d, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('-o', '--out', required=True)
    ap.add_argument('--register', action='store_true')
    ap.add_argument('--note')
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
        R.register(a.out, preview, None, a.note)
    print(a.out, os.path.getsize(a.out))


if __name__ == '__main__':
    main()
