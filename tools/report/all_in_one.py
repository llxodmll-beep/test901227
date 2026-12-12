#!/usr/bin/env python3
"""보고서 · 요약본 서식 통합본(hwpx) — 보고서 서식 모음집(v3) + 한 장 요약본 서식 모음을 한 파일로.
    python3 tools/report/all_in_one.py -o "documents/보고서 · 요약본 서식 통합본.hwpx" [--register --note …]
"""
import argparse, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_report as R
from make_report import Doc
import style_book, summary_book


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('-o', '--out', required=True); ap.add_argument('--register', action='store_true')
    ap.add_argument('--note'); ap.add_argument('--ver')
    a = ap.parse_args()
    d = Doc()
    _, out1 = style_book.build(d, combined=True)
    _, out2 = summary_book.build(d)
    out1 = [x for x in out1 if x]; out2 = [x for x in out2 if x]
    out2[0] = out2[0].replace('pageBreak="0"', 'pageBreak="1"', 1)   # 요약본은 새 쪽에서 시작
    out = out1 + out2
    _, sec_src, _ = R.build('@제목 x\n○ x')
    lead = re.search(r'<hp:run charPrIDRef="0"><hp:secPr.*?</hp:run>', sec_src, re.S).group(0)
    lead = lead.replace('hideFirstPageNum="0"', 'hideFirstPageNum="1"')
    out[0] = re.sub(r'(<hp:p [^>]*>)', lambda m: m.group(1) + lead, out[0], count=1)
    section = R.XML_HEAD + f'<hs:sec {R.NS}>' + ''.join(out) + '</hs:sec>'
    preview = R.write_hwpx(a.out, d, section, {'제목': '보고서 · 요약본 서식 통합본'})
    if a.register:
        R.register(a.out, preview, a.ver, a.note)
    print(a.out, os.path.getsize(a.out))


if __name__ == '__main__':
    main()
