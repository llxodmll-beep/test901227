#!/usr/bin/env python3
# 디자인 레퍼런스(005~010) 공통 도구 — 2026-12-25 사용자 요청
# 「design.duonhub.kr 의 레퍼런스를 내 것으로 + 없는 것도 추가」. lib.py 위에 견본 그림 · 색 칩 · 대비 계산을 더한다.
# 견본 그림은 HTML · CSS 로 그려 tiles.mjs 가 그림 파일(taestep/media/dref/)로 뽑는다 — 발표 · PPTX · 오프라인에서 똑같이 보이게.
from lib import *
import json, os, subprocess, tempfile

MEDIA = "media/dref"
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#C0392B"; GRN = "#1E8E5A"
ORIGIN = ("[바탕 자료] 디자인스킨 허브(design.duonhub.kr — 미래이음연구소 편집) · 그 원자료 nextlevelbuilder/ui-ux-pro-max-skill(MIT License). "
          "갈래 · 이름 · 숫자는 그 자료를 따랐고, 우리말 설명 · 견본 그림 · 「우리 판정」 · 소방 교육 예시는 이 교안에서 새로 쓴 것(우리 판단).")

def tiles(specs):
    """specs: [{ out: 'taestep/media/dref/x.jpg', w, h, html, css?, bg? }] → 그림 파일"""
    f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8"); json.dump(specs, f, ensure_ascii=False); f.close()
    subprocess.run(["node", os.path.join(os.path.dirname(__file__), "tiles.mjs"), f.name], check=True); os.unlink(f.name)

def _lin(c):
    c = c / 255.0
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
def lum(hx):
    hx = hx.lstrip("#"); r, g, b = (int(hx[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)
def contrast(a, b):
    """WCAG 2.x 대비(1~21) — (밝은 쪽 + 0.05) / (어두운 쪽 + 0.05)"""
    la, lb = lum(a), lum(b)
    if la < lb: la, lb = lb, la
    return (la + 0.05) / (lb + 0.05)
def ink_on(hx):
    """그 색 위에 얹을 글자색(흰 · 남색 가운데 대비가 큰 쪽)"""
    return WHITE if contrast(hx, WHITE) >= contrast(hx, NAVY) else NAVY

def chips(D, p, x, y, cols, w=150, h=96, gap=10, labels=None, fs=24, **kw):
    """6색 팔레트 칩 — 색 면 + HEX(칩 안) + 역할 이름(칩 아래)"""
    els = []
    for i, c in enumerate(cols):
        cx = x + i * (w + gap)
        els.append(D.S(p, cx, y, w, h, c, shape="round", radius=10, stroke="#C5CDDA", sw=1, **kw))
        els.append(D.T(p, cx, y + h - 40, w, 36, c.upper(), fs=fs, color=ink_on(c), weight=700, align="center", font="mono", lh=1.2, **kw))
        if labels: els.append(D.T(p, cx - 10, y + h + 6, w + 20, 36, labels[i], fs=fs, color=MUT, weight=600, align="center", lh=1.2, **kw))
    return els
