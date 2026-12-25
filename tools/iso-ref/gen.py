#!/usr/bin/env python3
# 「소방 레퍼런스 (입체 미니어처 그림체)」 생성기 — 2026-12-25
# 사용자가 고른 그림체(등각 3D 미니어처 · 밝은 하늘 바탕 · 왼쪽 40% 비움) 7장을 기준으로,
# 기존 「소방 레퍼런스 — 차량 · 항공 · 복장 · 계급장 · 헬멧」(사진 · 근거)을 이 그림체로 옮기는 교안.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
# 그림이 새로 오면 taestep/media/iso/obj-<key>.jpg 로 넣고 다시 돌린다 → 「그림 대기」 칸이 그 그림으로 바뀐다.
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "ref-daily"))
from lib import Deck, ROOT, NAVY, INK, MUT, LINE, ORG, PALE, WHITE

M = "media/iso/"
PAGES = "https://llxodmll-beep.github.io/test901227/taestep/"
TITLE = "소방 레퍼런스 (입체 미니어처 그림체) — 차량 · 인물 · 건물 · 드론 · 장면"  # 파일 이름은 그대로 둔다(구급 구역을 더했지만 이름을 바꾸면 주소가 바뀜)
D = Deck(0, TITLE, "이 그림체로 그릴 때의 기준 — 고정 문장 · 알아보는 포인트 · 6컷 장면", "소방 레퍼런스 · 입체 미니어처 그림체")
TEAL = "#0E9AA8"; GRN = "#2E7D4F"; RED = "#C8372D"; GRAY = "#6B7688"

def code(p, x, y, w, h, txt, fs=24, lh=1.35, **kw):
    return D.T(p, x, y, w, h, txt, fs=fs, color=INK, weight=600, font="mono", fill=PALE, radius=10, pad=14, lh=lh, **kw)

def zsrc(key, kind="z"):
    """대상 둘레로 오려 키운 판(tools/iso-ref/crop.py)이 있으면 그것을, 없으면 원본을"""
    f = "obj%s-%s.jpg" % (kind, key)
    return M + (f if os.path.exists(os.path.join(ROOT, "taestep", M, f)) else "obj-%s.jpg" % key)

def have(key):
    return os.path.exists(os.path.join(ROOT, "taestep", M, "obj-%s.jpg" % key))

# ───────── 그림체 공통 문장(모든 그림 앞에 붙임) ─────────
STYLE = ("Isometric 3D miniature diorama illustration, high three-quarter view from above (about 35 degrees), "
         "clean detailed clay-like 3D render, soft daylight, soft contact shadows, pastel sky-blue to pale lavender gradient background, "
         "no outlines, no photo realism, no text except the red italic number 119 on vehicles.")
KOREA = ("Korean fire service: vehicles are safety-orange with a yellow-and-red checker reflective band, silver roll-up shutters, red light bar. "
         "Firefighters wear tan/khaki turnout gear with fluorescent yellow-green reflective stripes, a round brimless glossy helmet (black for crew), "
         "black SCBA air cylinder on the back. The incident commander wears a teal helmet and fluorescent orange stripes. "
         "Never: American brimmed helmet, red American fire engine, diagonal chevrons, the word FIRE.")

# ───────── 아직 그리지 않은 것(= Codex 로 받을 그림 목록) ─────────
# key, 이름, 기준 사진(기존 레퍼런스 교안의 그림 · 없으면 ""), 그릴 내용(영어)
WAIT_V = [
 ("aerial", "고가사다리차", "media/ref-blog/aerial.jpg", "a Korean aerial ladder fire truck, straight multi-section white-grey ladder with a basket at the tip, ladder stowed flat over the cab, outriggers visible"),
 ("snorkel", "굴절차", "media/ref-blog/snorkel.jpg", "a Korean articulating boom (snorkel) fire truck, folded white-grey knuckle boom with a basket"),
 ("rescue", "구조공작차", "media/ref-blog/rescue.jpg", "a Korean rescue truck with a small crane at the rear, many large side equipment shutters, front winch"),
 ("amb", "119 구급차", "media/ref-blog/amb.jpg", "a Korean 119 ambulance van exactly like the reference photo (follow its colours and stripes), light bar on roof"),
 ("chem", "화학차", "media/ref-blog/chem.jpg", "a Korean chemical fire truck with a large roof-mounted foam monitor nozzle and foam tank"),
 ("cmdbus", "현장지휘차(버스)", "media/ref-blog/cmd-s.jpg", "a Korean incident command vehicle like the reference photo (follow its colours), roof antennas and a mast light"),
 ("heli", "소방헬기", "media/ref-blog/heli.jpg", "a Korean fire service helicopter like the reference photo, red-orange-white livery, 119 on the side, rescue hoist, on a small round helipad slab"),
 ("boat", "소방정", "media/ref-blog/fboat.jpg", "a Korean fire boat like the reference photo with water monitors on the wheelhouse roof and bow, on a small slab of blue water"),
]
WAIT_P = [
 ("p-cmdr", "현장지휘관", "media/ref-008/coat-lead-teal.webp", "one Korean incident commander standing, tan turnout gear with fluorescent ORANGE reflective stripes, TEAL round brimless helmet with a small gold emblem, radio in hand, SCBA on back; front three-quarter view"),
 ("p-crew", "진압대원", "media/ref-008/coat-crew.webp", "one Korean firefighter standing, tan turnout gear with fluorescent YELLOW-GREEN stripes, BLACK round brimless helmet, SCBA with face mask hanging on chest, holding a nozzle"),
 ("p-rescue", "구조대원", "media/ref-008/helmet-red-front.webp", "one Korean rescue technician, tan turnout gear with yellow-green stripes, RED round brimless helmet like the reference, rope and carabiners on a harness"),
 ("p-ems", "구급대원", "media/ref-008/helmet-white-front.webp", "one Korean paramedic with a WHITE helmet like the reference, medical bag, next to a folded stretcher"),
 ("p-mobile", "기동복", "media/ref-dawon/24-1.jpg", "one Korean firefighter in the field-duty uniform exactly like the reference: bright orange jacket with dark navy collar, shoulder yoke, side panels and cuffs, navy trousers, black cap"),
 ("p-active", "활동복", "media/ref-dawon/28-2.jpg", "one Korean firefighter in the activity uniform like the reference: orange half-zip top with stand collar and black side panels, dark grey trousers"),
 ("p-duty", "근무복", "media/ref-dawon/33-1.jpg", "one Korean fire officer in the office duty uniform like the reference: light sand shirt, navy tie, navy shoulder boards, dark grey trousers"),
 ("p-dress", "정복", "media/ref-dawon/46-2.jpg", "one Korean fire officer in the dress uniform like the reference: dark charcoal jacket with one row of four silver buttons, peaked cap"),
]
# 드론 — 「현장지휘관의 두 번째 눈 드론 활용 전략」 교안의 기종 · 임무장비 · 활용 장면을 그대로 옮김(2026-12-25 사용자 지시)
A = "../assets/drone2nd-"
NOLOGO = " No brand logos or lettering on the aircraft."
WAIT_D = [
 ("d-m300", "M300", "%sm300.jpg", "the quadcopter drone in the reference photo (large enterprise drone, four arms, tall landing legs, gimbal camera under the nose), dark grey, hovering above a small asphalt slab with a soft shadow." + NOLOGO),
 ("d-m30t", "M30T", "%sm30t.jpg", "the compact folding quadcopter drone in the reference photo with an integrated multi-lens camera block at the front, dark grey, hovering above a small asphalt slab." + NOLOGO),
 ("d-m4t", "M4T", "%sm4t.jpg", "the small folding quadcopter drone in the reference photo, light grey body with orange-tipped propellers and a multi-lens gimbal camera, hovering above a small asphalt slab." + NOLOGO),
 ("d-m200", "M200", "%sm200.jpg", "the quadcopter drone in the reference photo (black, upturned arms, two gimbal cameras under the body), hovering above a small slab of blue water with a riverbank edge." + NOLOGO),
 ("d-mini4", "Mini 4", "%smini4.jpg", "the tiny palm-size light-grey folding drone in the reference photo, hovering above a small asphalt slab; show a firefighter's gloved hand nearby for scale." + NOLOGO),
 ("d-avata2", "Avata2", "%savata2.jpg", "the small FPV drone with ducted propeller guards in the reference photo and its goggles lying beside it, hovering just above an indoor concrete floor slab." + NOLOGO),
 ("d-elios", "ELIOS 3(실내)", "%selios.jpg", "the indoor inspection drone inside a round protective cage in the reference photo, lights on, hovering inside a cut-away slab of a dark factory interior with pipes and debris." + NOLOGO),
 ("d-pilot", "드론 조종자", "media/ref-dawon/24-1.jpg", "one Korean firefighter in the orange and navy field-duty uniform (see reference) holding a drone remote controller with a screen, looking up; a square landing pad and an open drone case at the feet, four small traffic cones marking a safety zone around the pad"),
]
WAIT_DU = [
 ("d-eq1", "열화상 · 줌 카메라", "%seq1.jpg", "close view of the drone in the reference photo with the gimbal camera payload under it, hovering; the camera is the focus." + NOLOGO),
 ("d-eq2", "스포트라이트", "%seq2.jpg", "a large grey quadcopter drone carrying the four-lamp searchlight payload in the reference photo, lamp on, a soft light cone falling on the ground slab." + NOLOGO),
 ("d-eq3", "스피커", "%seq3.jpg", "a large grey quadcopter drone carrying the horn loudspeaker payload in the reference photo, hovering; three thin sound-wave arcs in front of the horn." + NOLOGO),
 ("d-eq4", "장비투하장치", "%seq4.jpg", "a large grey quadcopter drone carrying a drop device under the body, releasing an orange life ring that hangs on a short line, above a small slab of blue water." + NOLOGO),
 ("d-s-recon", "정찰(열화상)", M + "scene-sizeup.jpg", "the SAME building and street as the reference scene, fire on the 3rd floor; a small grey quadcopter drone hovers above and beside the roof (not inside the smoke); the teal-helmet commander on the road looks at a tablet that shows a split screen: normal view on the left, orange-purple thermal view on the right (no readable text); keep the left 40% of the frame empty sky"),
 ("d-s-nozzle", "방수지점 조정", M + "scene-entry.jpg", "the SAME building and street as the reference scene; an aerial ladder truck sprays water at the burning 3rd-floor window from its basket; a small grey drone hovers above looking down at where the water lands; the teal-helmet commander watches a tablet and speaks into a radio; keep the left 40% empty"),
 ("d-s-light", "조명 지원", M + "scene-entry.jpg", "the SAME building and street as the reference scene but at dusk with a darker blue sky; a grey drone with a searchlight hovers above and lights the entrance and the hose team with a soft cone of light from above; keep the left 40% empty"),
 ("d-s-drop", "투하 · 방송", "", "a miniature diorama slab of a river with a small concrete bank: a grey drone lowers an orange life ring to a person in the water, a second drone with a horn speaker hovers nearby, an orange rescue truck and two firefighters on the bank; keep the left 40% empty"),
 ("d-s-lz", "이착륙 장소", M + "scene-handover.jpg", "the SAME street as the reference scene; on an open part of the road away from the building, power lines and trees: a square drone landing pad inside a ring of traffic cones (safety zone), a drone taking off, the pilot in orange and navy uniform beside it with a controller, an open drone case; keep the left 40% empty"),
 ("d-s-monitor", "지휘차 화면", M + "scene-handover.jpg", "the SAME building and street as the reference scene; beside the command van a tripod monitor shows the drone's top view of the roof (no readable text), two teal-helmet commanders watch it, a drone hovering above; keep the left 40% empty"),
]
WAIT_D = [(k, n, (r % A if "%s" in r else r), d) for k, n, r, d in WAIT_D]
WAIT_DU = [(k, n, (r % A if "%s" in r else r), d) for k, n, r, d in WAIT_DU]
# 구급 · 다수사상자 — 사용자가 준 장면 4장(2026-12-25)에 없는 것만 더 받는다
WAIT_E = [
 ("e-stretcher", "주들것", "", "a yellow ambulance wheeled stretcher (main cot) with a grey mattress and black straps, wheels down, standing on a small asphalt slab"),
 ("e-bagset", "구급 장비 세트", "", "a neat set of paramedic equipment laid on a small asphalt slab: a red medical bag, a grey defibrillator monitor, a small silver oxygen cylinder with a mask, an orange spine board; no readable text"),
 ("e-tags", "중증도 분류표 4색", "", "four large blank triage tags on lanyards laid side by side: red, yellow, green, black; no text on them"),
 ("e-ambnp", "음압 · 특수구급차", "media/ref-blog/amb-np.jpg", "the Korean special ambulance in the reference photo (follow its shape and colours), light bar on, on a small asphalt slab"),
 ("e-s-inside", "임시의료소 안", M + "mci-4-transport.jpg", "close view of the white medical tent from the reference scene: two green cots, a paramedic in a white helmet and orange-navy uniform checking a seated patient, a monitor and a red bag on a folding table; keep the left 40% empty"),
 ("e-s-queue", "구급차 대기 줄", M + "mci-4-transport.jpg", "the SAME street as the reference scene: three lime-and-white 119 ambulances waiting in a line with cones marking an ambulance lane, one ambulance leaving, a paramedic with a clipboard directing; keep the left 40% empty"),
 ("e-s-heli", "헬기 이송", "media/ref-blog/heli.jpg", "a miniature diorama slab with a round helipad: the Korean fire helicopter from the reference photo on the pad, two paramedics in white helmets carrying a stretcher from a lime-and-white 119 ambulance to the helicopter; keep the left 40% empty"),
 ("e-s-hospital", "병원 인계", "", "a miniature diorama slab of a hospital emergency entrance with a canopy (green cross sign only, no text): a lime-and-white 119 ambulance with rear doors open, two paramedics hand over a patient on a stretcher to two hospital staff in scrubs; keep the left 40% empty"),
]
ALL_WAIT = WAIT_V + WAIT_P + WAIT_D + WAIT_DU + WAIT_E

# ───────── 장 짓는 도구 ─────────
def base(n, total, kicker, title, seed=0, fs=54):
    return D.chrome(n, total, kicker) + [D.H1("h%d" % n, title, fs=fs)]

def pic(p, x, y, w, h, src, cap=None, fit="cover", **kw):
    """흰 테두리 카드 + 그림(+ 아래 이름표)"""
    o = dict(anim="zoom", dur=0.6); o.update(kw)
    els = [D.S(p, x, y, w, h, WHITE, radius=18, stroke=LINE, sw=2, **{k: v for k, v in o.items() if k in ("step", "delay")}),
           D.I(p, x + 10, y + 10, w - 20, h - 20 - (54 if cap else 0), src, fit=fit, radius=10, **o)]
    if cap:
        els.append(D.T(p, x + 10, y + h - 58, w - 20, 50, cap, fs=28, color=NAVY, weight=800, align="center", valign="middle", lh=1.1,
                       **{k: v for k, v in o.items() if k in ("step", "delay")}, anim="fade"))
    return els

def points(p, x, y, w, rows, step=0, gap=92, fs=28):
    """왼쪽 꼬리표 + 한 줄 설명"""
    els = []
    for i, (tag, col, txt) in enumerate(rows):
        yy = y + i * gap
        els.append(D.tag(p, x, yy + 4, 150, tag, fill=col, step=step, anim="rise", delay=0.12 * i))
        els.append(D.T(p, x + 170, yy - 8, w - 170, gap - 8, txt, fs=fs, valign="middle", lh=1.3, step=step, anim="rise", delay=0.12 * i))
    return els

def item(sid, kicker, title, src, what, rows, fixed, band, notes, fit="cover", imgw=760):
    def f(n, total):
        x2 = 110 + imgw + 50; w2 = 1810 - x2
        els = base(n, total, kicker, title)
        els += pic("im", 110, 232, imgw, 640, src, fit=fit)
        els += [D.T("w", x2, 232, w2, 84, what, fs=30, color=NAVY, weight=700, lh=1.3, anim="rise")]
        els += points("p", x2, 330, w2, rows, gap=82)
        els += [D.T("fl", x2, 330 + len(rows) * 82 + 4, w2, 36, "고정 문장(그대로 붙여 넣기)", fs=24, color=MUT, weight=700, step=1, anim="fade"),
                code("fx", x2, 330 + len(rows) * 82 + 42, w2, 874 - (330 + len(rows) * 82 + 42), fixed, fs=24, step=1, anim="rise")]
        els += D.band("b", band, 2)
        return D.slide(sid, els, D.light_bg(n), notes)
    return f

def section(sid, k, title, sub, src, notes=""):
    def f(n, total):
        els = D.chrome(n, total, "소방 레퍼런스 · 입체 미니어처 그림체")
        els += [D.T("sk", 110, 300, 400, 150, k, fs=140, color=ORG, weight=800, lh=1.0, anim="rise"),
                D.T("st", 110, 470, 800, 100, title, fs=76, color=NAVY, weight=800, lh=1.15, anim="blur", dur=0.6),
                D.T("ss", 110, 596, 800, 150, sub, fs=34, color=INK, weight=600, lh=1.4, anim="rise", delay=0.2)]
        els += pic("sp", 960, 232, 850, 640, src)
        return D.slide(sid, els, D.light_bg(n), notes, tr="zoom")
    return f

def waitgrid(sid, kicker, title, lst, band, notes, cols=4):
    def f(n, total):
        els = base(n, total, kicker, title)
        rows = (len(lst) + cols - 1) // cols
        gw = 30; cw = (1700 - gw * (cols - 1)) // cols; ch = (640 - 24 * (rows - 1)) // rows
        done = 0
        for i, (key, name, ref, _) in enumerate(lst):
            x = 110 + (i % cols) * (cw + gw); y = 232 + (i // cols) * (ch + 24)
            ok = have(key); done += ok
            src = zsrc(key) if ok else (ref if ref.startswith(("media/", "../assets/")) else "")
            els.append(D.S("c", x, y, cw, ch, WHITE, radius=18, stroke=LINE, sw=2, anim="rise", delay=0.06 * i))
            if src:
                els.append(D.I("ci", x + 10, y + 10, cw - 20, ch - 74, src, fit="cover" if ok else "contain", radius=10, anim="zoom", delay=0.06 * i,
                               ))
            else:
                els.append(D.S("cx", x + 10, y + 10, cw - 20, ch - 74, PALE, radius=10, html="기준 사진 없음<br>설명으로 그림", fs=24, color=MUT, anim="fade", delay=0.06 * i))
            els.append(D.T("cn", x + 14, y + ch - 62, cw - 28 - (0 if ok or cols > 4 else 150), 52, name, fs=28, color=NAVY, weight=800, valign="middle", lh=1.1, anim="fade", delay=0.06 * i))
            if not ok:
                els.append(D.tag("ct", x + cw - 158, (y + 18) if cols > 4 else (y + ch - 56), 144, "그림 대기", fill=GRAY, anim="fade", delay=0.06 * i))
        els += D.band("b", band, 1)
        return D.slide(sid, els, D.light_bg(n), notes + "\n[상태] 이 장의 %d칸 중 %d칸이 이 그림체 그림. 나머지는 기존 레퍼런스의 기준 사진(흐리게)이며, tools/iso-ref/codex-지시문.md 로 받아 넣는다." % (len(lst), done))
    return f

# ═════════ 1 표지 ═════════
@D.add
def s_cover(n, total):
    els = [D.T("cv-k", 110, 250, 760, 44, "소방 레퍼런스 · 그림체 판", fs=28, color=ORG, weight=800, anim="rise"),
           D.T("cv-t", 110, 306, 820, 250, "입체 미니어처로 그리는<br>소방 현장", fs=84, color=NAVY, weight=800, lh=1.16, anim="blur", dur=0.8, delay=0.15),
           D.T("cv-s", 110, 590, 720, 130, "차량 · 인물 · 건물 · 드론 · 구급 · 장면<br>— 같은 그림체로 이어 그리는 기준", fs=32, color=INK, weight=600, lh=1.4, anim="rise", delay=0.4),
           D.S("cv-l", 110, 748, 90, 6, ORG, shape="rect", radius=0, anim="wipe", delay=0.6),
           D.T("cv-o", 110, 772, 760, 40, "인천소방학교 지휘역량강화센터 지휘역량팀", fs=24, color=INK, weight=700, anim="fade", delay=0.7)]
    bg = {"src": M + "scene-arrive.jpg", "dim": 0, "tone": "none", "motion": "zoom-in", "speed": 0.5, "amt": 0.4,
          "fx": [{"t": "glow", "x": 65, "y": 32, "r": 5, "c": "fire", "a": 0.5}, {"t": "smoke", "x": 72, "y": 16, "r": 9, "a": 0.35},
                 {"t": "beacon", "x": 40, "y": 62, "r": 3, "c": "red", "a": 0.6}, {"t": "beacon", "x": 77, "y": 61, "r": 3, "c": "red", "d": 0.4, "a": 0.6}]}
    return D.slide("cover", els, bg, "[표지] 정지 표지(그림 1번 · 도착 장면). 왼쪽 40%가 비어 있는 그림이라 제목을 그대로 얹었다.\n[그림] Codex $imagegen 으로 받은 7장 가운데 1번(2026-12-24).", tr="fade")

# ═════════ 2 무엇이 다른가 ═════════
@D.add
def s_two(n, total):
    els = base(n, total, "이 교안의 자리", "사진 레퍼런스는 '무엇이 맞나', 이 교안은 '이 그림체로 어떻게 그리나'")
    els += pic("a", 110, 250, 820, 470, "media/ref-blog/pump.jpg", "기존 「소방 레퍼런스」 157장 — 사진 · 근거", fit="contain")
    els += pic("b", 990, 250, 820, 470, M + "c-pump.jpg", "이 교안 — 같은 펌프차를 입체 미니어처로", step=1)
    els += [D.L("ar", 940, 470, 40, 0, step=1, anim="wipe")]
    els += [D.T("t1", 110, 740, 820, 130, "색 · 표기 · 장비의 <b>근거</b>는 여기서 확인한다.<br>틀린 곳을 고치는 곳도 이쪽이다.", fs=28, lh=1.4, anim="rise"),
            D.T("t2", 990, 740, 820, 130, "그 근거를 <b>한 가지 그림체</b>로 옮길 때의<br>고정 문장 · 포인트 · 점검표를 모았다.", fs=28, lh=1.4, step=1, anim="rise")]
    els += D.band("b", "근거는 사진 레퍼런스, 그리는 법은 이 교안 — 두 교안을 함께 본다", 2)
    return D.slide("two", els, D.light_bg(n), "[말할 것] 두 교안은 짝이다. 색 · 표기가 헷갈리면 「소방 레퍼런스 — 차량 · 항공 · 복장 · 계급장 · 헬멧」을 먼저 본다.\n[그림] 왼쪽 = 블로그 FIRE ALARM 사진(기존 교안 5장), 오른쪽 = 생성 그림 1번에서 오려 냄.")

# ═════════ 3 그림체 여섯 가지 ═════════
@D.add
def s_style(n, total):
    els = base(n, total, "그림체 한눈에", "이 그림체는 여섯 가지로 정해진다")
    els += pic("im", 110, 232, 900, 490, M + "scene-sizeup.jpg")
    rows = [("시점", NAVY, "위에서 비스듬히 내려다본 등각(약 35°)"), ("질감", NAVY, "점토 모형 같은 3D · 외곽선 없음"),
            ("받침", NAVY, "도로 · 인도가 잘린 미니어처 판 위"), ("바탕", NAVY, "하늘색 → 연보라, 아래는 옅은 회색"),
            ("여백", ORG, "<b>왼쪽 40% 는 비운다</b>(글자 자리)"), ("글자", NAVY, "차량의 119 만. 간판 · 이름표 없음")]
    els += points("p", 1050, 232, 760, rows, gap=82)
    els += [D.T("fl", 110, 734, 400, 36, "공통 문장(모든 그림 맨 앞)", fs=24, color=MUT, weight=700, step=1, anim="fade"),
            code("fx", 110, 772, 1700, 126, STYLE, fs=24, step=1, anim="rise", lh=1.3)]
    els += D.band("b", "여섯 가지가 같으면, 따로 그린 그림도 한 세트로 보인다", 2, y=912)
    return D.slide("style", els, D.light_bg(n), "[클릭 1] 공통 문장 [클릭 2] 결론.\n[판단] 각도 35°는 그림을 보고 잡은 어림값이다(측정값 아님).\n[공통 문장 전문]\n" + STYLE + "\n" + KOREA)

# ═════════ 4 왼쪽 40% ═════════
@D.add
def s_left(n, total):
    els = base(n, total, "구도", "왼쪽 40% 를 비워야 제목을 그대로 얹을 수 있다")
    els += pic("im", 110, 232, 1140, 640, M + "scene-entry.jpg")
    w = 1120 * 0.4
    els += [D.S("ov", 120, 242, w, 620, "#0B1B33", radius=10, op=0.10, stroke=ORG, sw=4, dash="10 8", step=1, anim="wipe"),
            D.T("ot", 120, 470, w, 160, "글자 자리<br><b>40%</b>", fs=44, color=NAVY, weight=800, align="center", lh=1.25, step=1, anim="fade", delay=0.3),
            D.T("ot2", 120 + w, 800, 1120 - w, 50, "장면 60%", fs=28, color=WHITE, weight=800, align="center", fill="#0B1B33", radius=8, pad=6, step=1, anim="fade", delay=0.3)]
    rows = [("넣기", NAVY, "\"keep the left 40% of the frame empty: plain sky and plain road\""),
            ("쓰임", NAVY, "표지 · 장 구분 · 한 문장 장의 전면 배경"),
            ("주의", RED, "차량 · 연기가 왼쪽으로 넘어오면 다시 받는다"),
            ("반대", NAVY, "글이 오른쪽이면 \"right 40%\" 로 바꾼다")]
    els += points("p", 1290, 250, 520, rows, gap=150, fs=28)
    els += D.band("b", "그림을 자르거나 밀지 않는다 — 처음부터 글자 자리를 비워 받는다", 2)
    return D.slide("left", els, D.light_bg(n), "[클릭 1] 40% 표시 [클릭 2] 결론.\n[근거] CLAUDE.md 「기기별 시인성 점검」 — 전면 그림 장은 글의 줄바꿈 · 폭 · 위치를 먼저 고치고 그림은 받은 구도 그대로.")

# ═════════ 5 색 ═════════
PAL = [("소방주황", "#F06A2A", "차체"), ("체크 노랑", "#FFD91A", "반사 띠"), ("체크 빨강", "#E23A2E", "반사 띠 · 119"), ("방화복", "#B9955B", "황갈색"),
       ("대원 띠", "#C9E23C", "형광연두"), ("지휘관 띠", "#F58A3C", "형광주황"), ("지휘관 헬멧", "#14A89C", "청록"), ("대원 헬멧", "#2B2B2E", "검정 유광"),
       ("건물", "#DCCFBE", "베이지 석재"), ("도로", "#8F8E95", "회색 아스팔트"), ("하늘 위", "#B8D6FE", "하늘색"), ("하늘 아래", "#CFD7F0", "연보라")]
@D.add
def s_color(n, total):
    els = base(n, total, "색", "색은 열두 가지 안에서만 쓴다")
    for i, (nm, hx, use) in enumerate(PAL):
        x = 110 + (i % 6) * 288; y = 240 + (i // 6) * 320
        els += [D.S("sw", x, y, 260, 170, hx, radius=14, stroke=LINE, sw=2, anim="rise", delay=0.05 * i),
                D.T("sn", x, y + 180, 260, 40, nm, fs=28, color=NAVY, weight=800, anim="fade", delay=0.05 * i),
                D.T("su", x, y + 220, 260, 72, use + "<br>" + hx, fs=24, color=MUT, weight=500, lh=1.3, anim="fade", delay=0.05 * i)]
    els += D.band("b", "강한 색은 주황 · 형광 띠 · 청록 헬멧뿐 — 나머지는 옅은 베이지 · 회색 · 하늘", 1)
    return D.slide("color", els, D.light_bg(n), "[판단] 색 값은 받은 그림 7장에서 눈으로 골라 잡은 값이다(규격 색 아님). 차량 · 복장의 규격 색은 사진 레퍼런스 교안을 따른다.\n[확인 필요] 소방주황의 규격 색상값(KFS-1-0006).")

# ═════════ 차량 ═════════
D.add(section("sec-v", "01", "차량", "지금 있는 3종 — 펌프차 · 물탱크차 · 지휘차<br>받을 8종 — 사다리 · 굴절 · 구조 · 구급 · 화학 · 지휘버스 · 헬기 · 소방정", M + "c-pump-run.jpg"))
D.add(item("v-pump", "01 차량", "펌프차 — 2열 운전실 · 은색 셔터 · 지붕 사다리", M + "c-pump.jpg",
           "화재진압에 가장 먼저 나가는 주력 차량. 모든 장면의 기본 차량.",
           [("차체", ORG, "소방주황 + 노랑 · 빨강 체크 띠(아래 · 위 두 줄)"), ("옆면", NAVY, "은색 셔터 2칸, 빨간 기울임 숫자 119"),
            ("지붕", NAVY, "빨간 경광등 바, 접은 사다리 · 흡수관"), ("조작반", NAVY, "셔터를 열면 계기판 · 방수구(4컷 진입 장면)")],
           "a Korean fire pump truck: safety-orange double cab, yellow-and-red checker reflective band, two silver roll-up shutters with red italic 119, red light bar, folded ladder on the roof",
           "차체 주황 · 체크 띠 · 은색 셔터 · 119 — 네 가지가 보이면 한국 펌프차로 읽힌다",
           "[그림] 생성 그림 1번에서 오려 냄.\n[기준] 사진 레퍼런스 5장: 2019년부터 새 차는 소방주황 바탕 + 형광 반사 데칼(그 전 차량은 짙은 적색).\n[확인 필요] 체크 띠의 실제 무늬 · 색(그림은 노랑 · 빨강 체크) — KFS-1-0006 과 실차 사진으로 대조."))
D.add(item("v-tank", "01 차량", "물탱크차 — 둥근 탱크 몸체 · 뒤 2축 · 셔터는 아래에만", M + "c-tank-run.jpg",
           "펌프차에 물을 대 주는 차량. 펌프차 뒤 · 옆에 한 대 더 세울 때 쓴다.",
           [("몸체", ORG, "주황 둥근 탱크가 차 길이의 대부분"), ("바퀴", NAVY, "뒤 2축(바퀴 3줄) — 펌프차보다 길다"),
            ("옆면", NAVY, "탱크 아래에 낮은 은색 셔터, 119"), ("구분", RED, "지붕에 사다리가 없고 탱크 뚜껑이 보인다")],
           "a Korean water tanker fire truck: orange single cab, long rounded orange water tank body, three axles, low silver shutters under the tank, checker reflective band, red italic 119",
           "둥근 탱크와 뒤 2축 — 펌프차와 나란히 세워도 한눈에 구분된다",
           "[그림] 생성 그림 2번(출동 중)에서 오려 냄.\n[기준] 사진 레퍼런스 8장: 펌프차보다 길고 장비함이 적음, 큰 탱크 몸체(추정 표시).\n[확인 필요] 탱크 용량 · 축 수는 보유 차량 제원 확인."))
D.add(item("v-cmd", "01 차량", "지휘차 — 승합형 · 지붕 경광등 · 색은 확인 필요", M + "c-cmdcar.jpg",
           "지휘관이 타고 오는 차량. 지휘권 인수인계 장면(5컷)에 한 번 나온다.",
           [("형태", NAVY, "승합형 · 지붕에 경광등 바와 안테나 상자"), ("그림 색", ORG, "적색 + 흰 띠 + 119(받은 그림 그대로)"),
            ("확인", RED, "<b>현행 지휘차 색은 사진 레퍼런스에서도 확인 필요</b>"), ("대안", NAVY, "실차 사진을 받으면 그 색으로 다시 그린다")],
           "a Korean fire command van: mid-size van, roof light bar and antenna box, 119 on the side (follow the colours of the attached reference photo of the real vehicle)",
           "지휘차만은 '그림 기준' — 실제 색을 확인하기 전에는 근거로 쓰지 않는다",
           "[그림] 생성 그림 5번에서 오려 냄.\n[확인 필요] 사진 레퍼런스 31장: 지휘차 현행 색(주황 · 흰색 · 검정) 확인 필요. 30장: 도색 개정안 방향은 현장지원 차량 = 검정, 행정지원 = 흰색(개정안 — 확인 필요). 이 그림의 적색 · 흰색은 근거가 없다.", imgw=820))
D.add(waitgrid("v-wait", "01 차량", "받을 차량 8종 — 기준 사진을 붙여 같은 그림체로", WAIT_V,
               "차종마다 기준 사진 1장 + 공통 문장 — 그림체는 같게, 생김새는 사진대로",
               "[말할 것] 흐린 그림은 기존 사진 레퍼런스의 기준 사진이다. Codex 에 이 사진을 참고로 붙여 같은 그림체로 받는다.\n[사진] 블로그 FIRE ALARM 「소방차의 종류 (한국 2)」(기존 교안에 실린 것)."))

# ═════════ 인물 ═════════
D.add(section("sec-p", "02", "인물 · 복장", "방화복 두 가지(지휘관 · 대원)와 동작 여섯 가지<br>받을 8종 — 구조 · 구급 · 기동복 · 활동복 · 근무복 · 정복", M + "c-handover.jpg"))
D.add(item("p-cmdr", "02 인물 · 복장", "현장지휘관 — 청록 헬멧 · 형광주황 띠", zsrc("p-cmdr", "w") if have("p-cmdr") else M + "c-cmdr-radio.jpg",
           "장면마다 한 명. 건물을 올려다보거나 무전기를 든 모습.",
           [("헬멧", TEAL, "<b>청록</b> · 챙 없는 둥근 유광 헬멧"), ("띠", ORG, "형광주황 — 소매 2줄 · 가슴 · 밑단 · 무릎 아래"),
            ("장비", NAVY, "검정 멜빵 + 은색 공기통, 손에 무전기"), ("자리", NAVY, "차량 앞 도로 가운데 — 화면 아래 중앙")],
           "the incident commander: tan turnout gear with fluorescent ORANGE reflective stripes, TEAL (not royal blue) round brimless glossy helmet, black SCBA harness with a silver cylinder, holding a radio",
           "청록 헬멧과 주황 띠 — 작게 그려도 '지휘관'이 한눈에 읽힌다",
           "[그림] 생성 그림 3번에서 오려 냄.\n[기준] 사진 레퍼런스 139 · 145장: 지휘관 = 청록 헬멧(그림 기준) · 형광주황 띠(그림 기준). 소방청 2021 발표는 '청색'.\n[확인 필요] 지휘관 형광주황 띠의 공식 근거, 청록 ↔ 청색.", fit="contain", imgw=560))
D.add(item("p-crew", "02 인물 · 복장", "진압대원 — 검정 헬멧 · 형광연두 띠 · 공기호흡기", M + "c-walk.jpg",
           "두세 명이 함께 움직인다. 얼굴은 작게, 이름표는 없다.",
           [("헬멧", NAVY, "검정 유광 · 챙 없는 둥근 셸"), ("띠", GRN, "형광연두 — 소매 · 가슴 · 밑단 · 무릎 아래"),
            ("장비", NAVY, "등에 은색 공기통, 검정 장갑 · 장화"), ("동작", NAVY, "뛰지 않고 빠르게 걷는 자세")],
           "Korean firefighters: tan turnout gear with fluorescent YELLOW-GREEN reflective stripes, BLACK round brimless glossy helmets, black SCBA harness with a silver cylinder, black gloves and boots, small faces, no name tags",
           "황갈색 방화복은 같고, 띠와 헬멧 색으로만 지휘관과 대원을 가른다",
           "[그림] 생성 그림 7번에서 오려 냄.\n[기준] 사진 레퍼런스 137 · 139장: 방화복은 모두 황갈색, 대원 = 형광연두 띠. 실물은 형광연두 – 은색 – 형광연두 3줄 묶음.", imgw=760))

ACTS = [("c-crew-dismount", "하차"), ("c-walk", "이동"), ("c-entry", "호스 끌고 진입"), ("c-pumpop", "펌프 조작"), ("c-handover", "지휘권 인수인계"), ("c-roll", "호스 정리")]
@D.add
def s_acts(n, total):
    els = base(n, total, "02 인물 · 복장", "동작은 여섯 가지면 한 현장이 그려진다")
    for i, (k, nm) in enumerate(ACTS):
        x = 110 + (i % 3) * 577; y = 232 + (i // 3) * 326
        els += pic("a", x, y, 546, 306, M + k + ".jpg", "%d  %s" % (i + 1, nm), delay=0.08 * i)
    els += D.band("b", "새 동작을 지어내기 전에 — 이 여섯 가지를 장면 순서대로 먼저 쓴다", 1)
    return D.slide("acts", els, D.light_bg(n), "[그림] 생성 그림 1 · 7 · 4 · 4 · 5 · 6번에서 오려 냄.\n[말할 것] 하차 → 이동 → 진입 · 펌프 조작 → 인수인계 → 정리. 6컷 장면의 순서와 같다.")

PKEY = {"p-cmdr": "청록 헬멧<br>주황 띠", "p-crew": "검정 헬멧<br>연두 띠", "p-rescue": "하네스<br>로프", "p-ems": "흰 헬멧<br>구급가방",
        "p-mobile": "주황 + 남색<br>긴소매", "p-active": "주황<br>반소매", "p-duty": "셔츠<br>넥타이", "p-dress": "짙은 정복<br>정모"}
@D.add
def s_pwait(n, total):
    """인물 8종 — 세로로 오린 그림을 한 줄로 세워 크게 보인다(2026-12-25 사용자 지시: 작은 것 키우기)"""
    els = base(n, total, "02 인물 · 복장", "인물 여덟 가지 — 복장은 사진 레퍼런스 그대로")
    gw = 16; cw = (1700 - gw * 7) // 8; done = 0
    for i, (key, name, ref, _) in enumerate(WAIT_P):
        x = 110 + i * (cw + gw); ok = have(key); done += ok
        els.append(D.S("c", x, 232, cw, 640, WHITE, radius=16, stroke=LINE, sw=2, anim="rise", delay=0.06 * i))
        els.append(D.I("ci", x + 8, 240, cw - 16, 440, zsrc(key) if ok else ref, fit="cover" if ok else "contain", radius=10, anim="zoom", delay=0.06 * i))
        els.append(D.T("cn", x + 4, 690, cw - 8, 52, name, fs=30, color=NAVY, weight=800, align="center", valign="middle", lh=1.1, anim="fade", delay=0.06 * i))
        els.append(D.T("ck", x + 4, 746, cw - 8, 110, PKEY[key] if ok else "그림 대기", fs=26, color=INK, weight=600, align="center", lh=1.35, anim="fade", delay=0.06 * i))
    els += D.band("b", "복장 색 · 배색 · 패치 자리는 사진 레퍼런스가 기준 — 그림체만 바꾼다", 1)
    return D.slide("p-wait", els, D.light_bg(n), "[그림] Codex $imagegen 으로 받은 인물 8종(2026-12-25). 칸에는 인물 둘레로 오려 키워 보였다 — 원본(obj-p-*.jpg)은 16:9 그대로 있다.\n[주의] 칸 아래 두 줄은 이 그림에 보이는 특징을 적은 것이다(규정 요약 아님). 복장의 근거는 사진 레퍼런스 교안에서 확인한다.\n[확인 필요] 구조대원 헬멧 색 · 근무복 셔츠 색은 사진 레퍼런스와 대조하지 않았다.\n[상태] 8칸 중 %d칸이 이 그림체 그림." % done)

# ═════════ 건물 · 불 ═════════
D.add(section("sec-b", "03", "건물 · 불 · 연기", "같은 건물을 끝까지 쓴다 — 바뀌는 것은 불과 연기뿐", M + "c-bldg.jpg"))
@D.add
def s_fire(n, total):
    els = base(n, total, "03 건물 · 불 · 연기", "불은 세 단계로 그린다 — 먼 연기 · 창문 화염 · 그을음")
    for i, (k, nm, d) in enumerate([("c-far", "1 출동 중", "지붕 너머 가는 검은 연기 한 줄"), ("c-fire", "2 도착 ~ 진압", "3층 창에 화염, 위로 굵은 검은 연기"), ("c-burnt", "3 진화 뒤", "창틀 그을음, 가는 흰 연기")]):
        x = 110 + i * 577
        els += pic("f", x, 232, 546, 420, M + k + ".jpg", nm, step=i, delay=0)
        els += [D.T("fd", x, 668, 546, 80, d, fs=28, color=INK, weight=600, align="center", lh=1.3, step=i, anim="rise")]
    els += [code("fx", 110, 770, 1700, 96, "(1) a thin column of dark smoke rising far behind the roofs &nbsp; (2) flames in one 3rd-floor window, thick black smoke rising to the upper right &nbsp; (3) fire is out: soot around the window frame, a thin wisp of white smoke", fs=24, step=3, anim="rise", lh=1.3)]
    els += D.band("b", "불이 난 창은 한 곳 · 연기는 오른쪽 위로 — 글자 자리(왼쪽)를 침범하지 않게", 4, y=892)
    return D.slide("fire", els, D.light_bg(n), "[클릭 1 · 2] 단계 2 · 3 [클릭 3] 문장 [클릭 4] 결론.\n[그림] 생성 그림 2 · 3 · 6번에서 오려 냄.")

@D.add
def s_props(n, total):
    els = base(n, total, "03 건물 · 불 · 연기", "건물 · 사람 · 호스 — 장면을 읽게 하는 세 가지 소품")
    for i, (k, nm, d) in enumerate([("c-bldg", "건물", "4층 · 베이지 석재 · 회색 띠 · 옥상 계단실<br>— 층수를 셀 수 있게 창을 줄 맞춰"), ("c-victim", "구조 대상자", "불 난 층 바로 위 창에서 손을 흔든다<br>— 얼굴은 작게, 한 명만"), ("c-hose", "호스", "펌프차 방수구 → 출입구, 느슨한 곡선<br>— 베이지색 굵은 한 줄")]):
        x = 110 + i * 577
        els += pic("f", x, 232, 546, 440, M + k + ".jpg", nm, fit="contain" if k == "c-bldg" else "cover", step=i)
        els += [D.T("fd", x, 690, 546, 130, d, fs=26, color=INK, weight=500, align="center", lh=1.35, step=i, anim="rise")]
    els += D.band("b", "소품은 '몇 층 · 누가 · 어디로'를 말해 줄 때만 넣는다", 3)
    return D.slide("props", els, D.light_bg(n), "[그림] 생성 그림 6 · 3 · 4번에서 오려 냄.\n[말할 것] 건물은 층수가 읽혀야 '3층 화재 · 4층 구조 대상자'라는 상황 설명이 된다.")

# ═════════ 드론 ═════════
D.add(section("sec-d", "04", "드론", "드론 교안의 기종 7 · 임무장비 4 · 활용 장면 6을<br>같은 그림체로 옮긴다 — 조종자까지 18컷", M + "scene-sizeup.jpg",
              "[기준] 「현장지휘관의 두 번째 눈 드론 활용 전략」 교안 2 · 3 · 4장(보유 기종 · 임무장비 · 활용 · 이착륙 장소)."))
D.add(waitgrid("d-fleet", "04 드론 · 기체", "기체 7종과 조종자 — 드론 교안의 기종 사진이 기준", WAIT_D,
               "크기 차이가 읽혀야 한다 — M300 은 크게, Mini 4 는 손바닥만 하게",
               "[기준] 드론 교안 29~35장: 인천 소방 보유 16대(중형 7 · 소형 3 · 초소형 6 — 인천소방본부 드론운용 기본계획, 드론 교안 기재). 기종: M200 · M300 · M30T · M4T · Mini 4 · Avata2. ELIOS 3 는 드론 교안 7장의 실내 드론(영상 촬영 기종).\n[주의] 기체에 제조사 로고 · 글자를 넣지 않는다. 생김새는 기준 사진을 따른다.\n[확인 필요] ELIOS 3 의 인천 소방 보유 여부는 드론 교안에서 확인하지 못함(영상 사례로만 실림)."))
D.add(waitgrid("d-use", "04 드론 · 임무장비 · 장면", "임무장비 4(윗줄)와 활용 장면 6 — 보고, 비추고, 말하고, 떨어뜨린다", WAIT_DU,
               "장면 컷은 앞의 6컷과 같은 건물에 드론만 더한다 — 그래서 교안 어디에나 이어 붙는다",
               "[기준] 드론 교안 32장(M300 임무장비: 열화상 · 줌 카메라 / 스포트라이트 / 스피커 / 장비투하장치), 42장(가시광 · 열화상 분할 화면), 45장(방수지점 조정), 46장(조명 지원), 47장(투하 · 스피커), 55장(이착륙 장소 5가지 기준 — 안전지대 최소 5m).\n[주의] 태블릿 · 화면 속 글자는 읽히지 않게. 열화상 색은 분위기 표현이며 실제 화면과 다르다.", cols=5))
@D.add
def s_drule(n, total):
    els = base(n, total, "04 드론", "드론을 넣을 때는 다섯 가지만 지킨다")
    els += pic("im", 110, 232, 820, 640, M + "c-roof.jpg")
    els += [D.S("dz", 140, 300, 300, 130, "#0E9AA8", radius=12, op=0.14, stroke=TEAL, sw=4, dash="10 8", step=1, anim="wipe"),
            D.T("dt", 140, 300, 300, 130, "드론 자리<br>지붕 옆 · 위 하늘", fs=28, color=NAVY, weight=800, align="center", valign="middle", lh=1.25, step=1, anim="fade", delay=0.2)]
    rows = [("크기", NAVY, "창문 한 칸보다 작게 — 장난감처럼 크게 그리지 않는다"), ("자리", TEAL, "지붕 옆 · 위 하늘. 연기 속은 피한다"),
            ("색", NAVY, "회색 기체 + 작은 붉은 등 하나. 상표 · 글자 없음"), ("짝", ORG, "지휘관 손의 태블릿 · 지휘차 옆 화면과 함께"),
            ("이착륙", NAVY, "착륙 판 둘레에 고깔로 안전지대(최소 5m)")]
    els += points("p", 980, 250, 830, rows, gap=122, fs=28)
    els += D.band("b", "드론만 띄우지 않는다 — '누가 그 화면을 보는가'를 같이 그린다", 2)
    return D.slide("drule", els, D.light_bg(n), "[클릭 1] 드론 자리 [클릭 2] 결론.\n[판단] 크기 · 자리 · 색 · 짝은 이 그림체에 맞춘 제작 기준이다(운용 규정 아님).\n[기준] 안전지대 최소 5m = 드론 교안 55장 「이착륙 장소 선정 5가지 기준」.")

# ═════════ 구급 · 다수사상자 ═════════
D.add(section("sec-e", "05", "구급 · 다수사상자", "구급차 · 구급대원 · 분류 구역 4색 · 임시의료소<br>버스 사고 4컷 — 도착부터 이송까지", M + "e-red.jpg",
              "[그림] Codex $imagegen 으로 받은 다수사상자 장면 4장(2026-12-25 사용자 제공)."))
D.add(item("e-amb", "05 구급 · 다수사상자", "119 구급차 — 형광연두 아래 · 흰 위 · 빨간 심전도 선", M + "e-amb.jpg",
           "환자를 처치하며 옮기는 승합형 차량. 소방차의 주황과 한눈에 구분된다.",
           [("차체", GRN, "아래 형광연두 + 위 흰색, 가운데 빨간 띠"), ("표식", RED, "빨간 119, 옆면 심전도(맥박) 선, 금색 새매"),
            ("지붕", NAVY, "빨간 경광등 바, 높은 지붕(하이루프)"), ("뒷문", NAVY, "뒤가 열리면 주들것이 드나든다(이송 컷)")],
           "a Korean 119 ambulance van: lime yellow-green lower body, white upper body and high roof, a red stripe with a heartbeat line along the side, red italic 119, red light bar",
           "주황 = 진압 · 구조, 형광연두 = 구급 — 차 색만으로 역할이 갈린다",
           "[그림] 다수사상자 장면 1번(도착)에서 오려 냄.\n[기준] 사진 레퍼런스 26장: 현행 색 · 띠 · 표식은 「119구급차 제작규격」(2020) 확인 필요. 이 그림의 배색은 기존 교안의 블로그 사진(형광연두 · 흰색)과 같은 계열이다.\n[확인 필요] 심전도 선 · 새매 표식의 정확한 모양과 자리."))
D.add(item("e-medic", "05 구급 · 다수사상자", "구급대원 — 흰 헬멧 · 주황과 남색 · 등에 119", M + "e-medics.jpg",
           "두 명이 한 조. 가방을 들고 뛰거나, 무릎을 꿇고 처치한다.",
           [("헬멧", NAVY, "흰색 안전모형 — 방화헬멧과 모양이 다르다"), ("상의", ORG, "주황 몸판 + 남색 어깨 · 옆판, 등에 흰 119"),
            ("하의", NAVY, "남색 바지 · 검정 신발, 흰 장갑"), ("손", RED, "빨간 구급가방 · 검정 장비 가방")],
           "Korean 119 paramedics: WHITE safety helmet, orange jacket with dark navy shoulder yoke and side panels, white 119 on the navy upper back, navy trousers, white medical gloves, carrying a red medical bag",
           "흰 헬멧이면 구급 — 방화복 대원 · 청록 지휘관과 섞여 있어도 바로 찾는다",
           "[그림] 다수사상자 장면 1번에서 오려 냄.\n[기준] 사진 레퍼런스 145장: 구급대원 헬멧 = 흰색(소방청 2021) · 흰색 안전모형(그림 기준). 상의는 기동복 배색(주황 + 남색)과 같다.\n[확인 필요] 구급대원의 현장 복장(감염보호복 · 구급 조끼 등)은 상황에 따라 다르다 — 실제 사진으로 대조.", imgw=760))
TRI = [("e-red", "긴급", "#C8372D", "빨강 — 구급대원이 붙어 처치한다"), ("e-yellow", "응급", "#D9A400", "노랑 — 은박 보온포를 두르고 앉아 대기"),
       ("e-green", "비응급", "#2E7D4F", "초록 — 스스로 걷고 서 있다"), ("e-black", "사망", "#2B2B2E", "검정 — 회색 덮개만, 사람 모습은 그리지 않는다")]
@D.add
def s_triage(n, total):
    els = base(n, total, "05 구급 · 다수사상자", "분류 구역은 네 가지 색 깔개로 그린다")
    for i, (k, nm, col, d) in enumerate(TRI):
        x = 110 + i * 432
        els += pic("t", x, 232, 404, 330, M + k + ".jpg", step=i)
        els += [D.tag("tt", x, 580, 404, nm, fill=col, step=i, anim="rise"),
                D.T("td", x, 634, 404, 110, d, fs=26, color=INK, weight=600, align="center", lh=1.35, step=i, anim="rise")]
    els += [code("fx", 110, 762, 1700, 112, "four large tarps laid in a row on the road: RED, YELLOW, GREEN, BLACK (left to right). Red: paramedics treating a patient on an orange board. Yellow: seated patients wrapped in silver blankets. Green: people standing. Black: a grey cover only. No text on the tarps.", fs=24, step=4, anim="rise", lh=1.3)]
    els += D.band("b", "색 순서는 늘 빨강 · 노랑 · 초록 · 검정 — 컷이 바뀌어도 자리를 바꾸지 않는다", 5, y=896)
    return D.slide("triage", els, D.light_bg(n), "[클릭 1~3] 응급 · 비응급 · 사망 [클릭 4] 문장 [클릭 5] 결론.\n[그림] 다수사상자 장면 3번(분류 · 처치)에서 오려 냄.\n[기준] 중증도 분류 4단계: 긴급(적색) · 응급(황색) · 비응급(녹색) · 사망(흑색).\n[확인 필요] 「긴급구조대응활동 및 현장지휘에 관한 규칙」 중증도 분류표 원문과 용어 · 색 대조(이 세션에서 원문을 열어 보지 않음).\n[주의] 처치 자세(가슴압박 손 위치 등)는 생성 그림으로 가르치지 않는다 — 분위기용 장면으로만 쓴다.")
@D.add
def s_eprops(n, total):
    els = base(n, total, "05 구급 · 다수사상자", "현장을 읽게 하는 여섯 가지 — 의료소 · 들것 · 지휘")
    P6 = [("e-tent", "임시의료소(천막)"), ("e-load", "주들것 적재"), ("e-carry", "들것 운반"), ("e-guide", "걸을 수 있는 사람 안내"), ("e-roll", "분류 깔개 펴기"), ("e-cmd", "지휘차 · 상황판")]
    for i, (k, nm) in enumerate(P6):
        x = 110 + (i % 3) * 577; y = 232 + (i // 3) * 326
        els += pic("a", x, y, 546, 306, M + k + ".jpg", "%d  %s" % (i + 1, nm), delay=0.08 * i)
    els += D.band("b", "천막 · 깔개 · 상황판이 보이면 '체계가 섰다'는 뜻 — 도착 컷에는 넣지 않는다", 1)
    return D.slide("eprops", els, D.light_bg(n), "[그림] 다수사상자 장면 2 · 4번에서 오려 냄.\n[말할 것] 도착 컷(혼란)과 뒤 컷(체계)의 차이는 소품으로 만든다: 깔개 · 천막 · 상황판 · 구급차 줄.")
ECUTS = [("mci-1-arrive", "1 도착 — 흩어진 사람들"), ("mci-2-setup", "2 구역 설치 · 안내"), ("mci-3-triage", "3 분류 · 처치"), ("mci-4-transport", "4 의료소 · 이송")]
@D.add
def s_ecuts(n, total):
    els = base(n, total, "05 구급 · 다수사상자", "네 컷이면 혼란이 체계로 바뀌는 과정이 보인다")
    for i, (k, nm) in enumerate(ECUTS):
        x = 110 + (i % 2) * 865; y = 232 + (i // 2) * 326
        els += pic("a", x, y, 835, 306, M + k + ".jpg", nm, px=100, zoom=1.45, py=55, step=i)
    els += D.band("b", "버스 · 도로 · 카메라는 네 컷 모두 같다 — 늘어나는 것은 구급차와 질서다", 4)
    return D.slide("ecuts", els, D.light_bg(n), "[클릭 1~3] 2~4컷 [클릭 4] 결론.\n[그림] Codex $imagegen 으로 받은 장면 4장(2026-12-25 사용자 제공). 칸에는 오른쪽 장면 부분을 키워 보였다 — 원본은 왼쪽 40%가 비어 있다.\n[쓰임] 「다수사상자 현장, 지휘관은 무엇을 세는가」 교안의 장 배경 · 삽화.")
D.add(waitgrid("e-wait", "05 구급 · 다수사상자", "더 받을 구급 8컷 — 장비 4 · 장면 4", WAIT_E,
               "장비는 하나씩, 장면은 받은 4컷과 같은 도로 위에 — 그래야 이어 붙는다",
               "[판단] 받은 4장에 없는 것 가운데 구급 교안에서 자주 쓰일 것을 골랐다(주들것 · 장비 세트 · 분류표 · 특수구급차 · 의료소 안 · 구급차 대기 · 헬기 이송 · 병원 인계).\n[주의] 분류표(태그)는 글자 없이 색만. 병원 간판은 녹십자 표시만.\n[확인 필요] 음압 · 특수구급차의 겉모습 구분(사진 레퍼런스 27 · 28장에서도 확인 필요)."))
# 받을 목록(칸)에 없지만 같은 그림체로 그려 둔 것 — 2026-12-25 사용자 지시("다 넣어줘")
EXTRA = [("mci-5-handover", "버스 전복 5 — 지휘권 인수인계"), ("x-xvr-room", "XVR 훈련실(평가관실)"), ("x-terminal", "터미널 화재 · 대피"),
         ("x-d-light", "조명 드론(일반형)"), ("x-d-tether", "유선 드론")]
@D.add
def s_extra(n, total):
    els = base(n, total, "05 구급 · 다수사상자 · 그 밖", "칸 밖에 더 그려 둔 다섯 컷")
    for i, (k, nm) in enumerate(EXTRA):
        x = 110 + (i % 3) * 577; y = 232 + (i // 3) * 326
        kw = dict(zoom=1.5) if k.startswith("x-d-") else dict(px=100, zoom=1.45, py=55)
        els += pic("x", x, y, 547, 306, M + k + ".jpg", nm, **kw)
    els += [D.S("xu", 110 + 2 * 577, 232 + 326, 547, 306, PALE, radius=18, stroke=LINE, sw=2, anim="rise"),
            D.T("xt", 140 + 2 * 577, 232 + 326 + 30, 487, 246, "<b>쓰는 법</b><br>그림 보관함에서 「입체 미니어처」로 찾는다.<br>장면 컷은 왼쪽 40%가 비어 있어 제목을 그대로 얹는다.", fs=28, color=INK, weight=500, lh=1.45, valign="middle", anim="fade")]
    els += D.band("b", "받을 목록에는 없지만 같은 그림체 — 필요한 교안에서 그대로 가져다 쓴다", 1)
    return D.slide("extra", els, D.light_bg(n), "[그림] 버스 전복 5컷째 · XVR 훈련실 · 터미널 대피는 「다수사상자 교육」 그림 세션(ChatGPT), 드론 2컷은 Codex $imagegen (2026-12-25).\n[확인 필요] 조명 · 유선 드론은 기종 사진 없이 그린 일반형이다.")

# ═════════ 장면 ═════════
D.add(section("sec-s", "06", "6컷 장면", "출동부터 정리까지 — 같은 건물 · 같은 카메라로 잇는다", M + "scene-handover.jpg"))
CUTS = [("scene-enroute", "1 출동"), ("scene-dismount", "2 도착 · 하차"), ("scene-sizeup", "3 상황 파악"), ("scene-entry", "4 진입 · 방수"), ("scene-handover", "5 지휘권 인수인계"), ("scene-overhaul", "6 진화 · 정리")]
@D.add
def s_cuts(n, total):
    els = base(n, total, "06 6컷 장면", "여섯 컷이면 한 출동이 처음부터 끝까지 이어진다")
    for i, (k, nm) in enumerate(CUTS):
        x = 110 + (i % 3) * 577; y = 232 + (i // 3) * 326
        els += pic("a", x, y, 546, 306, M + k + ".jpg", nm, px=100, zoom=1.5, py=60, step=0 if i < 3 else 1, delay=0.1 * (i % 3))
    els += D.band("b", "한 컷 = 한 행동. 차량 · 사람 수는 컷마다 한두 가지만 바꾼다", 2)
    return D.slide("cuts", els, D.light_bg(n), "[클릭 1] 4~6컷 [클릭 2] 결론.\n[그림] Codex $imagegen 으로 받은 장면(2026-12-24). 칸에는 오른쪽 장면 부분을 키워 보였다 — 원본은 왼쪽 40%가 비어 있다.")

@D.add
def s_keep(n, total):
    els = base(n, total, "06 6컷 장면", "건물과 카메라는 그대로, 바뀌는 것만 적는다")
    for i, (k, nm, d) in enumerate([("scene-sizeup", "3컷", "지휘관 혼자 무전"), ("scene-entry", "4컷", "+ 호스 · 출입문 열림 · 펌프 조작"), ("scene-handover", "5컷", "+ 지휘차 · 지휘관 2명")]):
        x = 110 + i * 577
        els += pic("f", x, 232, 546, 330, M + k + ".jpg", nm + " — " + d, px=100, zoom=1.5, py=55, step=0)
    els += [code("fx", 110, 590, 1700, 176, "Use the attached image as the base. Keep the building, the street, the camera angle, the lighting and the empty left 40% EXACTLY the same.<br>Change only: (1) … (2) …<br>Do not add text. Do not change the art style.", fs=26, step=1, anim="rise", lh=1.4),
            D.T("fn", 110, 796, 1700, 80, "앞 컷의 그림을 <b>첨부</b>하고 이 세 줄로 시작한다. 건물이 달라지면 그 컷만 다시 받는다(최대 3번).", fs=28, color=INK, weight=600, lh=1.35, step=1, anim="rise", delay=0.2)]
    els += D.band("b", "새로 그리지 말고 '앞 컷을 고친다' — 이어지는 장면의 요령은 이것 하나", 2, y=900)
    return D.slide("keep", els, D.light_bg(n), "[클릭 1] 지시문 [클릭 2] 결론.\n[주의] 받은 7장 가운데 1번(표지용 도착 장면)은 건물 · 카메라가 다른 컷과 다르다. 그래서 6컷 흐름에는 7번(하차)을 넣고 1번은 표지에만 썼다.")

# ═════════ 지시문 · 금지 · 점검 ═════════
@D.add
def s_prompt(n, total):
    els = base(n, total, "지시문 틀", "지시문은 네 덩어리 — 그림체 · 한국 기준 · 그릴 것 · 구도")
    blocks = [("1 그림체", NAVY, STYLE), ("2 한국 기준", ORG, KOREA),
              ("3 그릴 것", TEAL, "ONE subject or ONE action. e.g. \"two firefighters drag a hose into the entrance\""),
              ("4 구도", GRAY, "16:9. Keep the left 40% empty (plain sky and road). Main scene in the right 60%. Attach: style image + reference photo.")]
    y = 232
    for i, (t, c, body) in enumerate(blocks):
        h = [130, 170, 70, 100][i]
        els += [D.tag("pt", 110, y + 6, 190, t, fill=c, step=i, anim="rise"),
                code("pc", 320, y, 1490, h, body, fs=24, step=i, anim="rise", lh=1.3)]
        y += h + 16
    els += D.band("b", "1 · 2 는 매번 그대로, 3 · 4 만 바꾼다 — 그래서 몇 달 뒤에 그려도 같은 세트다", 4, y=900)
    return D.slide("prompt", els, D.light_bg(n), "[클릭 1~3] 덩어리 2 · 3 · 4 [클릭 4] 결론.\n[전문] tools/iso-ref/codex-지시문.md 에 품목별 지시문이 있다.")

@D.add
def s_dont(n, total):
    els = base(n, total, "하지 말 것", "이 다섯 가지가 보이면 그 그림은 다시 받는다")
    els += pic("im", 110, 232, 560, 640, M + "c-cmdr.jpg", "실제 예 — 1번 그림의 지휘관은 파란 헬멧", fit="contain")
    rows = [("헬멧", RED, "챙 달린 미국식 헬멧 · 공사장 안전모. <b>지휘관은 파랑이 아니라 청록</b>"),
            ("차량", RED, "빨간 미국식 소방차 · 사선 무늬 · 글자 FIRE"),
            ("글자", RED, "119 말고 다른 글자 — 간판 · 이름표 · 번호판 글씨"),
            ("구도", RED, "왼쪽 40% 를 채운 그림, 컷마다 달라진 건물"),
            ("질감", RED, "실사 사진 느낌 · 굵은 외곽선 만화 — 한 세트에 섞지 않는다")]
    els += points("p", 720, 240, 1090, rows, gap=124, fs=28)
    els += D.band("b", "받은 그림도 틀린다 — 1번의 파란 헬멧처럼, 넣기 전에 확대해서 본다", 1)
    return D.slide("dont", els, D.light_bg(n), "[실제 예] 받은 7장 가운데 1번 그림의 지휘관 헬멧은 파랑, 3 · 5 · 6 · 7번은 청록이다. 표지에는 그대로 썼다(지휘관이 작다) — 고쳐 받으면 표지를 새 이름으로 바꾼다.\n[기준] 사진 레퍼런스 153 · 155장의 금지어.")

@D.add
def s_check(n, total):
    els = base(n, total, "점검표", "넣기 전 여섯 가지 — 하나라도 아니면 넣지 않는다")
    qs = ["차체가 주황인가 — 체크 띠 · 은색 셔터 · 119", "대원: 황갈색 방화복 + 형광연두 띠 + 검정 헬멧 + 공기통", "지휘관: 청록 헬멧 + 형광주황 띠 — 한 명(인수인계 컷만 두 명)",
          "119 말고 읽히는 글자가 없는가", "왼쪽 40% 가 비어 있는가", "앞 컷과 건물 · 카메라 · 그림체가 같은가"]
    for i, q in enumerate(qs):
        x = 110 + (i % 2) * 865; y = 240 + (i // 2) * 208
        els += [D.S("q", x, y, 835, 180, WHITE, radius=18, stroke=LINE, sw=2, anim="rise", delay=0.07 * i),
                D.T("qn", x + 28, y + 30, 110, 120, "%d" % (i + 1), fs=84, color=ORG, weight=800, lh=1.0, valign="middle", anim="fade", delay=0.07 * i),
                D.T("qt", x + 140, y + 20, 670, 140, q, fs=30, color=NAVY, weight=700, lh=1.3, valign="middle", anim="fade", delay=0.07 * i)]
    els += D.band("b", "점검은 100% 로 확대해서 — 헬멧 색 · 띠 색 · 글자는 줄여 보면 놓친다", 1)
    return D.slide("check", els, D.light_bg(n), "[근거] codex-image 스킬 3장 품질 점검표 + 사진 레퍼런스의 그림 기준.")

@D.add
def s_next(n, total):
    els = base(n, total, "다음에 채울 것 · 확인 범위", "지금은 장면 11장 기준 — 품목 그림 %d컷을 받아 채운다" % len(ALL_WAIT))
    done = sum(have(k) for k, *_ in ALL_WAIT)
    rows = [("지금", GRN, "화재 장면 7장 + 다수사상자 장면 4장, 거기서 오려 낸 차량 · 인물 · 소품"),
            ("받을 것", ORG, "차량 8 · 인물 8 · 드론 18 · 구급 8 = %d컷 (받은 것 %d컷)" % (len(ALL_WAIT), done)),
            ("방법", NAVY, "PC 의 Claude Code 에 지시문 주소 한 줄 → Codex 가 그림 → 채팅에 올리면 교안에 넣음"),
            ("확인 필요", RED, "지휘차 색 · 지휘관 띠 근거 · 체크 띠 규격 · 구급차 현행 도색"),
            ("근거", NAVY, "색 · 표기 · 복장은 「소방 레퍼런스 — 차량 · 항공 · 복장 · 계급장 · 헬멧」을 따른다")]
    els += points("p", 110, 250, 1100, rows, gap=124, fs=28)
    els += pic("im", 1250, 250, 560, 600, M + "scene-overhaul.jpg", "6컷 — 진화 · 정리", px=100, zoom=1.9, py=70)
    els += D.band("b", "그림체는 정해졌다 — 남은 일은 품목을 한 컷씩 같은 문장으로 받는 것", 1)
    return D.slide("next", els, D.light_bg(n), "[출처] 그림: Codex $imagegen 생성(2026-12-24, 사용자 PC) 7장. 사진: 블로그 FIRE ALARM · ㈜다원 · 한컴라이프케어(기존 사진 레퍼런스 교안에 실린 것).\n[확인 범위] 이 교안의 색 · 각도 · 포인트는 받은 그림을 보고 적은 '그림 기준'이다. 규격 · 법령 근거가 아니다.")

# ───────── Codex 지시문 파일 ─────────
def codex_md():
    L = ["# 입체 미니어처 그림체 — 품목 그림 %d컷 (Codex $imagegen)" % len(ALL_WAIT), "",
         "이 파일은 `tools/iso-ref/gen.py` 가 만든다. 사용자 PC 의 Claude Code 가 읽고 그대로 실행한다.", "",
         "## 할 일",
         "1. 작업 폴더: `내 PC 다운로드 폴더\\iso-ref` (없으면 만든다).",
         "2. 그림체 기준 그림 2장을 받는다: `%smedia/iso/scene-sizeup.jpg` · `%smedia/iso/scene-handover.jpg`" % (PAGES, PAGES),
         "3. 아래 표의 품목마다 Codex 를 한 번씩 돌린다(`codex exec`, 프롬프트 맨 앞에 `$imagegen`, 참고 그림은 `-i`). 옵션 이름은 `codex exec --help` 로 먼저 확인한다.",
         "   - 첨부 순서: ① 그림체 기준 `scene-sizeup.jpg` ② 그 품목의 기준 사진(있을 때). 장면 컷(key 가 d-s- 로 시작)은 표에 적힌 장면 그림을 ①로 쓴다.",
         "   - 프롬프트 = [공통] + [한국 기준] + `Subject: <그릴 것>` + [구도].",
         "   - 결과는 `obj-<key>.png` (16:9, 1536x864 이상)로 작업 폴더에 저장하게 한다.",
         "4. 한 장씩 열어 점검하고, 틀리면 그 부분만 다시 시킨다(최대 3번).",
         "5. 끝나면 파일 경로와 품목별 점검 결과를 알려 준다. 사용자가 그 그림들을 클라우드 채팅에 올린다.", "",
         "## [공통]", "```", "$imagegen " + STYLE, "Match the art style of the first attached image exactly (same rendering, same palette, same camera height).", "```", "",
         "## [한국 기준]", "```", KOREA, "```", "",
         "## [구도] — 품목 그림(장면 컷(key 가 d-s- 로 시작) 제외)", "```",
         "16:9. ONE subject only, centered slightly right, standing on a small cut-out slab of grey asphalt (miniature diorama base). No building, no other vehicles or people. Plain gradient background. The subject fills about 55% of the frame height.", "```",
         "장면 컷(key 가 d-s- 로 시작)은 `Keep the building, street, camera angle and the empty left 40% exactly as in the first attached image.` 를 쓴다.", "",
         "## 품목", "", "| key | 이름 | 기준 사진 | 그릴 것 |", "|---|---|---|---|"]
    for key, name, ref, desc in ALL_WAIT:
        if ref.startswith("media/"): r = PAGES + ref
        elif ref.startswith("../assets/"): r = PAGES.replace("taestep/", "") + ref[3:]
        elif ref: r = "https://raw.githubusercontent.com/llxodmll-beep/test901227/main/" + ref
        else: r = "(없음 — 설명으로)"
        L.append("| %s | %s | %s | %s |" % (key, name, r, desc))
    L += ["", "## 점검(장마다)",
          "- 그림체가 기준 그림과 같은가(등각 · 점토 질감 · 하늘색 바탕 · 외곽선 없음)",
          "- 차량: 주황 차체 · 체크 띠 · 119 말고 글자 없음. 빨간 미국식 소방차가 아닌가. 구급차 · 지휘차 · 헬기 · 소방정은 기준 사진의 색을 따랐는가",
          "- 인물: 챙 없는 둥근 헬멧, 지휘관 청록(파랑 아님) · 진압 검정 · 구조 빨강 · 구급 흰색. 방화복 황갈색, 띠는 지휘관 형광주황 · 대원 형광연두",
          "- 기동복: 주황 + 남색(칼라 · 어깨 · 옆판 · 소매 끝), 오른팔 태극기, 왼팔 소방 엠블럼. 이름표는 읽히지 않게",
          "- 드론: 기준 사진의 생김새(팔 · 다리 · 카메라 자리)를 따랐는가, 제조사 로고 · 글자 없음, 장면 컷에서는 창문 한 칸보다 작게",
          "- 구급: 구급차는 형광연두 + 흰색(주황 아님), 구급대원은 흰 헬멧 + 주황 · 남색 상의. 분류표 · 깔개에 글자 없음, 깔개 색 순서 빨강 · 노랑 · 초록 · 검정",
          "- 품목 그림은 대상 하나만, 장면 컷(key 가 d-s- 로 시작)은 왼쪽 40% 가 비어 있고 건물이 기준 그림과 같은가", ""]
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "codex-지시문.md"), "w", encoding="utf-8").write("\n".join(L))

if __name__ == "__main__":
    D.save(audience="교안 · 이미지 제작(본인 · 팀 참고)", folder="레퍼런스")
    codex_md()
