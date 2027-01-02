#!/usr/bin/env python3
# 「소방 레퍼런스 (입체 미니어처 그림체)」 생성기 — 2026-12-25
# 사용자가 고른 그림체(등각 3D 미니어처 · 밝은 하늘 바탕 · 왼쪽 40% 비움) 7장을 기준으로,
# 기존 「소방 레퍼런스 — 차량 · 항공 · 복장 · 계급장 · 헬멧」(사진 · 근거)을 이 그림체로 옮기는 교안.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
# 그림이 새로 오면 taestep/media/iso/obj-<key>.jpg 로 넣고 다시 돌린다 → 「그림 대기」 칸이 그 그림으로 바뀐다.
import re, os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "ref-daily"))
from lib import Deck, ROOT, NAVY, INK, MUT, LINE, ORG, PALE, WHITE

M = "media/iso/"
PAGES = "https://llxodmll-beep.github.io/test901227/taestep/"
TITLE = "소방 레퍼런스 (입체 미니어처 그림체) — 차량 · 인물 · 건물 · 드론 · 장면"  # 파일 이름은 그대로 둔다(구급 구역을 더했지만 이름을 바꾸면 주소가 바뀜)
D = Deck(0, TITLE, "이 그림체로 그릴 때의 기준 — 고정 문장 · 알아보는 포인트 · 6컷 장면", "소방 그림 — 입체 미니어처 그림체", name="소방 그림 — 입체 미니어처 그림체")      # 목록 이름(2026-12-27 사용자 지시)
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
         "black SCBA harness with a silver air cylinder on the back. The incident commander wears a blue (#2B7FC9) helmet and fluorescent orange stripes. "
         "Never: American brimmed helmet, red American fire engine, diagonal chevrons, the word FIRE.")

# ───────── 아직 그리지 않은 것(= Codex 로 받을 그림 목록) ─────────
# key, 이름, 기준 사진(기존 레퍼런스 교안의 그림 · 없으면 ""), 그릴 내용(영어)
WAIT_V = [
 ("aerial", "고가사다리차", "media/ref-blog/aerial.jpg", "a Korean aerial ladder fire truck, straight multi-section white-grey ladder with a basket at the tip, ladder stowed flat over the cab, outriggers visible"),
 ("snorkel", "굴절차", "media/ref-blog/snorkel.jpg", "a Korean articulating boom (snorkel) fire truck, folded white-grey knuckle boom with a basket"),
 ("rescue", "구조공작차", "media/ref-blog/rescue.jpg", "a Korean rescue truck with a small crane at the rear, many large side equipment shutters, front winch"),
 ("amb", "119 구급차", "media/ref-blog/amb.jpg", "a Korean 119 ambulance van exactly like the reference photo (follow its colours and stripes), light bar on roof"),
 ("chem", "화학차", "media/ref-blog/chem.jpg", "a Korean chemical fire truck with a large roof-mounted foam monitor nozzle and foam tank"),
 ("cmdbus", "재난지휘차(소형)", "media/ref-blog/cmd-s.jpg", "a Korean incident command vehicle like the reference photo (follow its colours), roof antennas and a mast light"),
 ("heli", "소방헬기", "media/ref-blog/heli.jpg", "a Korean fire service helicopter like the reference photo, red-orange-white livery, 119 on the side, rescue hoist, on a small round helipad slab"),
 ("boat", "소방정", "media/ref-blog/fboat.jpg", "a Korean fire boat like the reference photo with water monitors on the wheelhouse roof and bow, on a small slab of blue water"),
]
WAIT_P = [
 ("p-cmdr", "현장지휘관", "media/ref-008/coat-lead-teal.webp", "one Korean incident commander standing, tan turnout gear with fluorescent ORANGE reflective stripes, BLUE (#2B7FC9, not teal) round brimless helmet with a small gold emblem, radio in hand, SCBA on back; front three-quarter view"),
 ("p-crew", "진압대원", "media/ref-008/coat-crew.webp", "one Korean firefighter standing, tan turnout gear with fluorescent YELLOW-GREEN stripes, BLACK round brimless helmet, SCBA with face mask hanging on chest, holding a nozzle"),
 ("p-rescue", "구조대원", "media/ref-008/helmet-red-front.webp", "one Korean rescue technician, tan turnout gear with yellow-green stripes, RED round brimless helmet like the reference, rope and carabiners on a harness"),
 ("p-ems", "구급대원", "media/ref-008/helmet-white-front.webp", "one Korean 119 paramedic: WHITE safety helmet, orange jacket with dark navy shoulder yoke and side panels, navy trousers, black boots, white medical gloves, red medical bag (NOT turnout gear)"),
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
 ("d-s-recon", "정찰(열화상)", M + "scene-sizeup.jpg", "the SAME building and street as the reference scene, fire on the 3rd floor; a small grey quadcopter drone hovers above and beside the roof (not inside the smoke); the blue-helmet commander on the road looks at a tablet that shows a split screen: normal view on the left, orange-purple thermal view on the right (no readable text); keep the left 40% of the frame empty sky"),
 ("d-s-nozzle", "방수지점 조정", M + "scene-entry.jpg", "the SAME building and street as the reference scene; an aerial ladder truck sprays water at the burning 3rd-floor window from its basket; a small grey drone hovers above looking down at where the water lands; the blue-helmet commander watches a tablet and speaks into a radio; keep the left 40% empty"),
 ("d-s-light", "조명 지원", M + "scene-entry.jpg", "the SAME building and street as the reference scene but at dusk with a darker blue sky; a grey drone with a searchlight hovers above and lights the entrance and the hose team with a soft cone of light from above; keep the left 40% empty"),
 ("d-s-drop", "투하 · 방송", "", "a miniature diorama slab of a river with a small concrete bank: a grey drone lowers an orange life ring to a person in the water, a second drone with a horn speaker hovers nearby, an orange rescue truck and two firefighters on the bank; keep the left 40% empty"),
 ("d-s-lz", "이착륙 장소", M + "scene-handover.jpg", "the SAME street as the reference scene; on an open part of the road away from the building, power lines and trees: a square drone landing pad inside a ring of traffic cones (safety zone), a drone taking off, the pilot in orange and navy uniform beside it with a controller, an open drone case; keep the left 40% empty"),
 ("d-s-monitor", "지휘차 화면", M + "scene-handover.jpg", "the SAME building and street as the reference scene; beside the command van a tripod monitor shows the drone's top view of the roof (no readable text), two blue-helmet commanders watch it, a drone hovering above; keep the left 40% empty"),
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
# 사진 레퍼런스 교안(7 · 9~49장)에 사진이 있는데 미니어처가 없던 차량 34종(2026-12-27 사용자 지시 "소방차 레퍼런스에 있는 모델들도 미니어처로") — 색은 기준 사진대로
B_ = "media/ref-blog/"
WAIT_V2A = [
 ("v2-wildfire", "산불전문진화차", B_ + "wildfire.jpg", "a Korean wildfire engine: short-nosed high-clearance 4x4 truck with very large off-road tyres, white tubular guard frame around the cab, front winch, small roof monitor, silver side shutter; safety-orange body with yellow-red checker band"),
 ("v2-chem-hp", "고성능 화학차", B_ + "chem-hp.jpg", "a Korean high-performance chemical fire truck: long 6x4 cab-over truck, open pump panel bay behind the cab, smooth orange tank body in the middle, equipment bay at the rear; safety-orange with yellow-red checker band along the top"),
 ("v2-chem-bp", "내폭화학차", B_ + "chem-bp.jpg", "a Korean blast-resistant chemical fire truck: black faceted armoured cab with large angled windows, long roof-mounted foam monitor pointing forward, second monitor on the front bumper, huge off-road tyres, red body with silver shutter and yellow-red checker band"),
 ("v2-agent", "소화약제 탱크차", B_ + "agent.jpg", "a Korean extinguishing-agent tanker: LIME-GREEN cab-over truck, one silver shutter behind the cab, open lime-green tank body with ladder rails at the rear, yellow-red checker band, red light bar"),
 ("v2-u-break", "무인파괴방수차", B_ + "u-break.jpg", "a Korean unmanned piercing water-tower truck: 6x4 cab-over truck, grey folded boom lying over the roof with a piercing nozzle at its tip, silver side shutters; safety-orange with yellow-red checker band"),
 ("v2-u-water", "무인방수차", B_ + "u-water.jpg", "a Korean remote-controlled water-tower truck: very long 8x4 truck (four axles), white multi-section folding boom stowed flat along the whole roof with a water cannon at the tip; dark RED body"),
 ("v2-mini-ladder", "소형 사다리차", B_ + "mini-ladder.jpg", "a Korean compact multipurpose ladder truck: short two-axle truck, silver lattice ladder raised about 35 degrees toward the rear-to-front direction as in the photo, outriggers down; dark RED body with a white side band"),
 ("v2-mini-knuckle", "굴절식 소방차", B_ + "mini-knuckle.jpg", "a Korean articulating-boom fire truck: long multi-axle truck, thick white boom raised with a rescue basket, outriggers down; safety-orange with yellow-red checker band"),
]
WAIT_V2B = [
 ("v2-r-bus", "구조버스", B_ + "r-bus.jpg", "a Korean rescue squad minibus: medium bus with a row of side windows, folding door near the front, red light on the roof; RED body with a white band along the side"),
 ("v2-r-mtn", "산악구조차", B_ + "r-mtn.jpg", "a Korean mountain rescue vehicle: four-door 4x4 pickup with a black hard canopy over the bed, slim red light bar; safety-orange with yellow-red checker band low on the doors"),
 ("v2-r-dog", "119 구조견차", B_ + "r-dog.jpg", "a Korean rescue-dog transport van: passenger van with a white roof box, WHITE upper body and YELLOW lower body with a curved dividing line, a simple picture of two sitting shepherd dogs on the side"),
 ("v2-r-life", "생활안전차", B_ + "r-life.jpg", "a Korean life-safety service van: passenger van, red light bar and roof rack; dark RED body with a white band along the side"),
 ("v2-amb-np", "음압구급차", B_ + "amb-np.jpg", "a Korean negative-pressure ambulance: high-roof van, red corner lights and a white front lamp on the roof; WHITE upper body, LIME-YELLOW lower body, red double stripe with a heartbeat line on the side"),
 ("v2-cbr", "화생방 분석차", B_ + "cbr.jpg", "a Korean CBRN analysis truck: tall long box body whose rear roof rises in a wedge, dark window strip high on the side; red-orange with dark grey lower panels and yellow-red checker bands"),
 ("v2-cbr-decon", "화생방 제독차", B_ + "cbr-decon.jpg", "a Korean CBRN decontamination truck: dark RED long box body on a multi-axle truck, side equipment shelves open, a white decontamination tent curtain unfolded at the rear end; yellow-red checker band along the top edge; no people"),
 ("v2-cbr-cargo", "화생방 장비운반차", B_ + "cbr-cargo.jpg", "a Korean CBRN equipment carrier: LIME-GREEN cab, all side shutters open showing neat red hoses, orange and yellow bags, a red generator and grey storage boxes, folded ladder on the roof"),
]
WAIT_V2C = [
 ("v2-invest", "화재조사차", B_ + "invest.jpg", "a Korean fire investigation van: passenger van, red light bar; safety-orange with a yellow-red checker band along the doors"),
 ("v2-invest-fsi", "첨단 화재조사차", B_ + "invest-fsi.jpg", "a Korean advanced fire investigation van: large high-roof van, red light bar; RED body with a white side band; leave the roof front blank, no letters"),
 ("v2-light", "조명배연차", B_ + "light.jpg", "a Korean lighting-and-smoke-exhaust truck: small one-ton truck with a box body, silver side shutter, round light mast on the roof, red light bar; bright YELLOW with a white side band edged in red"),
 ("v2-smoke", "조연차", B_ + "smoke.jpg", "a Korean smoke-exhaust truck: LIME-GREEN medium truck, three silver side shutters, a very large round black-and-red blower fan mounted on the roof at the rear, yellow-red checker band, red light bar"),
 ("v2-sat", "위성통신 지원차", B_ + "sat.jpg", "a Korean satellite communication van: WHITE passenger van with a large round satellite dish raised on the roof, side sliding door open showing equipment, thin grey and green side stripe"),
 ("v2-gen", "발전차", B_ + "gen.jpg", "a Korean mobile generator truck: large cab-over truck with a long box body, roof rails and a lamp, small steps at the side door; bright YELLOW with a white side band edged in red"),
 ("v2-repair", "이동정비차", B_ + "repair.jpg", "a Korean mobile repair truck: medium truck with a tall box body, two small windows and several side hatches; bright YELLOW with a white side band edged in red"),
 ("v2-tow", "견인차", B_ + "tow.jpg", "a Korean fire service flatbed recovery truck: small dark RED cab with a white band, long low flatbed with a black rail and winch, EMPTY bed (do not draw the tracked robot that is loaded on it in the photo)"),
 ("v2-cargo", "장비운반차", B_ + "cargo.jpg", "a Korean equipment transport truck: medium truck, dark RED cab, WHITE cargo box with two red stripes near the bottom, rear lift gate"),
]
WAIT_V2D = [
 ("v2-food", "급식지원차", B_ + "food.jpg", "a Korean mobile kitchen truck: medium truck with a tall box body, roof rails, small side hatches; golden YELLOW with a thin white-red stripe low on the side; no mascot characters"),
 ("v2-recover", "회복지원차", B_ + "recover.jpg", "a Korean firefighter recovery trailer truck: red-orange tractor unit pulling a long box semi-trailer with a door and small dark windows, white upper band and a yellow-red checker line; draw the whole trailer including its rear axles"),
 ("v2-laundry", "세탁차", B_ + "laundry.jpg", "a Korean mobile laundry truck: medium truck with a tall box body, one small window and two louvre vents on the side; bright YELLOW with a white lower band edged in red"),
 ("v2-fuel", "유조차(헬기 급유)", B_ + "fuel.jpg", "a Korean helicopter refuelling truck: two-axle truck with an oval fuel tank at the rear and a square equipment cabinet behind the cab; red-orange with a white side band"),
 ("v2-moto", "소방 이륜차", B_ + "moto.jpg", "a Korean fire service scooter: large black-and-orange scooter with a windscreen, orange top box at the rear and a small beacon on a pole, standing on its stand without a rider"),
 ("v2-atv", "전지형 사륜차", B_ + "atv.jpg", "a fire service ATV: black-and-orange four-wheel ATV with front and rear racks, backrest seat and chunky tyres, without a rider"),
 ("v2-patrol", "소방순찰차", B_ + "patrol.jpg", "a Korean fire patrol car: compact SUV-style pickup, red light bar; bright YELLOW with a white side band edged in red"),
 ("v2-kids", "안전체험교육차", B_ + "kids.jpg", "a Korean child safety-experience truck in its unfolded state: long yellow-orange box truck with a railed roof deck, four coloured parasols (red, blue, yellow, green), white stairs at both ends, plain picture panels without letters"),
 ("v2-promo", "소방홍보차", B_ + "promo.jpg", "a Korean fire publicity truck: WHITE box truck with a wavy BLUE lower half, a large LED screen raised above the roof showing a simple picture of fire trucks, outriggers down, no people"),
]
ALL_V2 = WAIT_V2A + WAIT_V2B + WAIT_V2C + WAIT_V2D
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

def sidepic(p, x, y, w, h, src, iw, nm, desc, fs=26, **kw):
    """그림을 왼쪽에 위아래 안 잘리게(장면은 오른쪽 60%라 왼쪽 빈 곳만 덜어냄), 오른쪽에 이름 + 바뀐 것"""
    t = {k: v for k, v in kw.items() if k in ("step", "delay")}
    tx = x + iw + 28; tw = w - iw - 42
    return [D.S(p, x, y, w, h, WHITE, radius=18, stroke=LINE, sw=2, **t),
            D.I(p, x + 10, y + 10, iw, h - 20, src, fit="cover", px=100, radius=10, anim="zoom", dur=0.6, **t),
            D.T(p, tx, y + 18, tw, 84, nm, fs=30, color=NAVY, weight=800, lh=1.25, valign="middle", anim="fade", **t),
            D.T(p, tx, y + 112, tw, h - 128, desc, fs=fs, color=INK, weight=500, lh=1.4, anim="fade", **t)]

def points(p, x, y, w, rows, step=0, gap=92, fs=28):
    """왼쪽 꼬리표 + 한 줄 설명"""
    els = []
    for i, (tag, col, txt) in enumerate(rows):
        yy = y + i * gap
        els.append(D.tag(p, x, yy - 8 + (gap - 8) / 2 - 20, 150, tag, fill=col, step=step, anim="rise", delay=0.12 * i))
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

def section(sid, k, title, sub, src, notes="", fit="cover"):
    def f(n, total):
        els = D.chrome(n, total, "소방 그림 — 입체 미니어처 그림체")
        els += [D.T("sk", 110, 300, 400, 150, k, fs=140, color=ORG, weight=800, lh=1.0, anim="rise"),
                D.T("st", 110, 470, 800, 100, title, fs=76, color=NAVY, weight=800, lh=1.15, anim="blur", dur=0.6),
                D.T("ss", 110, 596, 800, 150, sub, fs=34, color=INK, weight=600, lh=1.4, anim="rise", delay=0.2)]
        els += pic("sp", 960, 232, 850, 640 if fit == "cover" else 498, src, fit=fit)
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
        return D.slide(sid, els, D.light_bg(n), notes + ("\n[상태] 이 장의 %d칸 모두 이 그림체 그림." % len(lst) if done == len(lst) else "\n[상태] 이 장의 %d칸 중 %d칸이 이 그림체 그림. 나머지는 기존 레퍼런스의 기준 사진이며, tools/iso-ref/codex-지시문.md 로 받아 넣는다." % (len(lst), done)))
    return f

# ═════════ 1 표지 ═════════
@D.add
def s_cover(n, total):
    els = [D.T("cv-k", 110, 250, 760, 44, "레퍼런스 · 소방 그림", fs=28, color=ORG, weight=800, anim="rise"),
           D.T("cv-t", 110, 306, 820, 250, "입체 미니어처<br>그림체", fs=84, color=NAVY, weight=800, lh=1.16, anim="blur", dur=0.8, delay=0.15),
           D.T("cv-s", 110, 590, 720, 130, "차량 · 인물 · 건물 · 드론 · 구급 · 장면<br>— 같은 그림체로 이어 그리는 기준", fs=32, color=INK, weight=600, lh=1.4, anim="rise", delay=0.4),
           D.S("cv-l", 110, 748, 90, 6, ORG, shape="rect", radius=0, anim="wipe", delay=0.6),
           D.T("cv-o", 110, 772, 760, 40, "인천소방학교 지휘역량강화센터 지휘역량팀", fs=24, color=INK, weight=700, anim="fade", delay=0.7)]
    bg = {"src": M + "scene-arrive-h.jpg", "dim": 0, "tone": "none", "motion": "zoom-in", "speed": 0.5, "amt": 0.4,
          "fx": [{"t": "glow", "x": 65, "y": 32, "r": 5, "c": "fire", "a": 0.5}, {"t": "smoke", "x": 72, "y": 16, "r": 9, "a": 0.35},
                 {"t": "beacon", "x": 40, "y": 62, "r": 3, "c": "red", "a": 0.6}, {"t": "beacon", "x": 77, "y": 61, "r": 3, "c": "red", "d": 0.4, "a": 0.6}]}
    return D.slide("cover", els, bg, "[표지] 정지 표지(그림 1번 · 도착 장면). 왼쪽 40%가 비어 있는 그림이라 제목을 그대로 얹었다.\n[그림] Codex $imagegen 으로 받은 7장 가운데 1번(2026-12-24).", tr="fade")

# ═════════ 2 무엇이 다른가 ═════════
@D.add
def s_two(n, total):
    els = base(n, total, "이 교안의 자리", "사진 레퍼런스는 '무엇이 맞나', 이 교안은 '이 그림체로 어떻게 그리나'")
    els += pic("a", 110, 250, 820, 470, "media/ref-blog/pump.jpg", "기존 「소방 그림 — 차량 · 복장 · 헬멧 네 방향 도감」 157장 — 사진 · 근거", fit="contain")
    els += pic("b", 990, 250, 820, 470, M + "s-v-pump-c-pump-h.jpg", "이 교안 — 같은 펌프차를 입체 미니어처로", step=1)
    els += [D.L("ar", 940, 470, 40, 0, step=1, anim="wipe")]
    els += [D.T("t1", 110, 740, 820, 130, "색 · 표기 · 장비의 <b>근거</b>는 여기서 확인한다.<br>틀린 곳을 고치는 곳도 이쪽이다.", fs=28, lh=1.4, anim="rise"),
            D.T("t2", 990, 740, 820, 130, "그 근거를 <b>한 가지 그림체</b>로 옮길 때의<br>고정 문장 · 포인트 · 점검표를 모았다.", fs=28, lh=1.4, step=1, anim="rise")]
    els += D.band("b", "근거는 사진 레퍼런스, 그리는 법은 이 교안 — 두 교안을 함께 본다", 2)
    return D.slide("two", els, D.light_bg(n), "[말할 것] 두 교안은 짝이다. 색 · 표기가 헷갈리면 「소방 그림 — 차량 · 복장 · 헬멧 네 방향 도감」을 먼저 본다.\n[그림] 왼쪽 = 블로그 FIRE ALARM 사진(기존 교안 5장), 오른쪽 = 생성 그림 1번에서 오려 냄.")

# ═════════ 3 그림체 여섯 가지 ═════════
@D.add
def s_style(n, total):
    els = base(n, total, "그림체 한눈에", "이 그림체는 여섯 가지로 정해진다")
    els += pic("im", 110, 232, 900, 490, M + "scene-sizeup-h.jpg")
    rows = [("시점", NAVY, "위에서 비스듬히 내려다본 등각(약 35°)"), ("질감", NAVY, "점토 모형 같은 3D · 외곽선 없음"),
            ("받침", NAVY, "도로 · 인도가 잘린 미니어처 판 위"), ("바탕", NAVY, "하늘색 → 연보라, 아래는 옅은 회색"),
            ("여백", ORG, "<b>왼쪽 40% 는 비운다</b>(글자 자리)"), ("글자", NAVY, "차량의 119 · 인천소방 로고만. 간판 · 이름표 없음")]
    els += points("p", 1050, 232, 760, rows, gap=82)
    els += [D.T("fl", 110, 734, 400, 36, "공통 문장(모든 그림 맨 앞)", fs=24, color=MUT, weight=700, step=1, anim="fade"),
            code("fx", 110, 772, 1700, 126, STYLE, fs=24, step=1, anim="rise", lh=1.3)]
    els += D.band("b", "여섯 가지가 같으면, 따로 그린 그림도 한 세트로 보인다", 2, y=912)
    return D.slide("style", els, D.light_bg(n), "[클릭 1] 공통 문장 [클릭 2] 결론.\n[판단] 각도 35°는 그림을 보고 잡은 어림값이다(측정값 아님).\n[공통 문장 전문]\n" + STYLE + "\n" + KOREA)

# ═════════ 4 왼쪽 40% ═════════
@D.add
def s_left(n, total):
    els = base(n, total, "구도", "왼쪽 40% 를 비워야 제목을 그대로 얹을 수 있다")
    els += pic("im", 110, 232, 1140, 640, M + "scene-entry-h.jpg")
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
       ("대원 띠", "#C9E23C", "형광연두"), ("지휘관 띠", "#F58A3C", "형광주황"), ("지휘관 헬멧", "#2B7FC9", "파랑"), ("대원 헬멧", "#2B2B2E", "검정 유광"),
       ("건물", "#DCCFBE", "베이지 석재"), ("도로", "#8F8E95", "회색 아스팔트"), ("하늘 위", "#B8D6FE", "하늘색"), ("하늘 아래", "#CFD7F0", "연보라")]
@D.add
def s_color(n, total):
    els = base(n, total, "색", "색은 열두 가지 안에서만 쓴다")
    for i, (nm, hx, use) in enumerate(PAL):
        x = 110 + (i % 6) * 288; y = 240 + (i // 6) * 320
        els += [D.S("sw", x, y, 260, 170, hx, radius=14, stroke=LINE, sw=2, anim="rise", delay=0.05 * i),
                D.T("sn", x, y + 180, 260, 40, nm, fs=28, color=NAVY, weight=800, anim="fade", delay=0.05 * i),
                D.T("su", x, y + 220, 260, 72, use + "<br>" + hx, fs=24, color=MUT, weight=500, lh=1.3, anim="fade", delay=0.05 * i)]
    els += D.band("b", "강한 색은 주황 · 형광 띠 · 파란 헬멧뿐 — 나머지는 옅은 베이지 · 회색 · 하늘", 1)
    return D.slide("color", els, D.light_bg(n), "[판단] 색 값은 받은 그림 7장에서 눈으로 골라 잡은 값이다(규격 색 아님). 차량 · 복장의 규격 색은 사진 레퍼런스 교안을 따른다.\n[확인 필요] 소방주황의 규격 색상값(KFS-1-0006).")

# ═════════ 차량 ═════════
D.add(section("sec-v", "01", "차량", "장면에서 오린 3종 — 펌프차 · 물탱크차 · 지휘차<br>따로 받은 8종 — 사다리 · 굴절 · 구조 · 구급 · 화학<br>재난지휘차(소형) · 헬기 · 소방정<br>사진 레퍼런스에서 옮긴 34종", M + "c-pump-run.jpg"))
D.add(item("v-pump", "01 차량", "펌프차 — 2열 운전실 · 은색 셔터 · 지붕 사다리", M + "s-v-pump-c-pump-h.jpg",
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
D.add(waitgrid("v-wait", "01 차량", "따로 받은 차량 8종 — 기준 사진을 붙여 같은 그림체로", WAIT_V,
               "차종마다 기준 사진 1장 + 공통 문장 — 그림체는 같게, 생김새는 사진대로",
               "[말할 것] 사진 레퍼런스의 기준 사진을 Codex 에 참고로 붙여 같은 그림체로 받았다. 새 차종도 같은 방법으로 받는다. 재난지휘차(소형)는 승합형이다(기준 사진 = 사진 레퍼런스 30장의 충북소방 차량). 버스형 현장지휘차 그림은 아직 없다.\n[사진] 블로그 FIRE ALARM 「소방차의 종류 (한국 2)」(기존 교안에 실린 것)."))
N_V2 = ("[말할 것] 사진 레퍼런스 교안의 차량을 같은 그림체로 옮겼다. 실물 사진은 그 교안에서 같은 이름으로 찾는다.\n"
        "[그림] Codex $imagegen 생성(2026-12-27, 클라우드 세션) — 기준 사진 1장 + 그림체 기준 scene-sizeup.jpg. 기관 이름 · 제조사 로고 · 번호판 글자는 뺐다.\n"
        "[사진] 블로그 FIRE ALARM 「소방차의 종류」(사진 레퍼런스 교안에 실린 것).\n"
        "[확인 필요] 색 · 모양은 사진 한 대를 따른 것이다. 시도 · 제작 연도마다 다르고, 인천 보유 차량과 같은지는 확인하지 못했다.")
D.add(waitgrid("v2-a", "01 차량", "진압 · 특수 8종 — 탱크와 붐의 모양이 차종을 가른다", WAIT_V2A,
               "바퀴 수 · 지붕 위 장비 · 차체 색 — 이 셋이 맞아야 그 차로 보인다", N_V2))
D.add(waitgrid("v2-b", "01 차량", "구조 · 구급 · 화생방 8종 — 차체 색이 저마다 다르다", WAIT_V2B,
               "주황으로 통일하지 않는다 — 기준 사진의 색을 그대로 옮긴다", N_V2))
D.add(waitgrid("v2-c", "01 차량", "조사 · 지원 9종 — 지붕 위 장비가 하는 일을 말한다", WAIT_V2C,
               "조명대 · 송풍기 · 위성 안테나 — 지붕을 빼면 어느 차인지 알 수 없다", N_V2 + "\n[기준] 견인차 사진에는 무인 방수 로봇이 실려 있다. 그림은 짐칸을 비운다.\n[확인 필요] 노란색이 지원 차량의 정해진 색이라는 규정은 확인하지 못했다. 기준 사진의 색일 뿐이다.", cols=5))
D.add(waitgrid("v2-d", "01 차량", "생활 지원 · 소형 · 홍보 9종 — 긴 현장과 예방을 맡는다", WAIT_V2D,
               "펼친 모습이 특징인 차는 펼친 채로 그린다 — 체험차 · 홍보차", N_V2 + "\n[기준] 회복지원차 사진은 뒤가 잘려 있다. 뒤쪽 모양은 추정이라 실차 사진으로 확인해야 한다.", cols=5))

# ═════════ 인물 ═════════
D.add(section("sec-p", "02", "인물 · 복장", "방화복 두 가지(지휘관 · 대원)와 동작 여섯 가지<br>복장 8종 — 지휘관 · 진압 · 구조 · 구급<br>기동복 · 활동복 · 근무복 · 정복", M + "c-handover.jpg"))
D.add(item("p-cmdr", "02 인물 · 복장", "현장지휘관 — 파란 헬멧 · 형광주황 띠", zsrc("p-cmdr", "w") if have("p-cmdr") else M + "c-cmdr-radio.jpg",
           "장면마다 한 명. 건물을 올려다보거나 무전기를 든 모습.",
           [("헬멧", "#2B7FC9", "<b>파랑</b> · 챙 없는 둥근 유광 헬멧"), ("띠", ORG, "형광주황 — 소매 2줄 · 가슴 · 밑단 · 무릎 아래"),
            ("장비", NAVY, "검정 멜빵 + 은색 공기통, 손에 무전기"), ("자리", NAVY, "차량 앞 도로 가운데 — 화면 아래 중앙")],
           "the incident commander: tan turnout gear with fluorescent ORANGE reflective stripes, BLUE (#2B7FC9, not teal) round brimless glossy helmet, black SCBA harness with a silver cylinder, holding a radio",
           "파란 헬멧과 주황 띠 — 작게 그려도 '지휘관'이 한눈에 읽힌다",
           "[그림] 생성 그림 3번에서 오려 냄.\n[기준] 사진 레퍼런스 139 · 145장: 지휘관 헬멧은 그 교안 그림에서 청록, 띠는 형광주황(그림 기준). 소방청 2021 발표는 '청색'. 이 교안은 2026-12-28 사용자 결정으로 파랑(#2B7FC9)으로 통일했다.\n[확인 필요] 지휘관 형광주황 띠의 공식 근거.", fit="contain", imgw=560))
D.add(item("p-crew", "02 인물 · 복장", "진압대원 — 검정 헬멧 · 형광연두 띠 · 공기호흡기", zsrc("p-crew", "w") if have("p-crew") else M + "c-walk.jpg",
           "두세 명이 함께 움직인다. 얼굴은 작게, 이름표는 없다.",
           [("헬멧", NAVY, "검정 유광 · 챙 없는 둥근 셸"), ("띠", GRN, "형광연두 — 소매 · 가슴 · 밑단 · 무릎 아래"),
            ("장비", NAVY, "등에 은색 공기통, 검정 장갑 · 장화"), ("동작", NAVY, "관창을 두 손으로 — 이동은 빠른 걸음")],
           "Korean firefighters: tan turnout gear with fluorescent YELLOW-GREEN reflective stripes, BLACK round brimless glossy helmets, black SCBA harness with a silver cylinder, black gloves and boots, small faces, no name tags",
           "황갈색 방화복은 같고, 띠와 헬멧 색으로만 지휘관과 대원을 가른다",
           "[그림] 받은 진압대원 그림(obj-p-crew)을 인물 둘레로 오린 판 — 그전의 작게 오린 걷는 컷은 흐려서 바꿨다(2026-12-25).\n[기준] 사진 레퍼런스 137 · 139장: 방화복은 모두 황갈색, 대원 = 형광연두 띠. 실물은 형광연두 – 은색 – 형광연두 3줄 묶음.", imgw=760))

ACTS = [("act2-dismount", "하차"), ("act2-run", "이동"), ("act2-hose-in", "호스 끌고 진입"), ("act2-pump", "펌프 조작"), ("act2-handover", "지휘권 인수인계"), ("act2-roll", "호스 정리")]
@D.add
def s_acts(n, total):
    els = base(n, total, "02 인물 · 복장", "동작은 여섯 가지면 한 현장이 그려진다")
    for i, (k, nm) in enumerate(ACTS):
        x = 110 + (i % 3) * 577; y = 232 + (i // 3) * 326
        els += pic("a", x, y, 546, 306, M + k + ".jpg", "%d  %s" % (i + 1, nm), delay=0.08 * i, py={"act2-dismount": 15, "act2-run": 14, "act2-hose-in": 22, "act2-roll": 42}.get(k, 0))   # 위쪽 맞춤 — 가운데로 두면 머리가 잘린다
    els += D.band("b", "새 동작을 지어내기 전에 — 이 여섯 가지를 장면 순서대로 먼저 쓴다", 1)
    return D.slide("acts", els, D.light_bg(n), "[그림] 07 장면 열 컷에서 오려 낸 선명한 판(act2-*.jpg)이다. 2026-12-26: 대원 · 지휘관의 헬멧을 챙 달린 옛 모양에서 16 · 17장과 같은 챙 없는 둥근 헬멧(형광 반사 조각 · 목 가리개)으로 바꿨다(tools/iso-ref/acts2.py). 동작 하나씩은 07 동작 ① · ②.\n[말할 것] 하차 → 이동 → 진입 · 펌프 조작 → 인수인계 → 정리. 6컷 장면의 순서와 같다.")

PKEY = {"p-cmdr": "파란 헬멧<br>주황 띠", "p-crew": "검정 헬멧<br>연두 띠", "p-rescue": "하네스<br>로프", "p-ems": "흰 헬멧<br>주황 + 남색",
        "p-mobile": "주황 + 남색<br>긴소매", "p-active": "주황<br>반소매", "p-duty": "셔츠<br>넥타이", "p-dress": "짙은 정복<br>정모"}
@D.add
def s_pwait(n, total):
    """인물 8종 — 세로로 오린 그림을 한 줄로 세워 크게 보인다(2026-12-25 사용자 지시: 작은 것 키우기)"""
    els = base(n, total, "02 인물 · 복장", "인물 여덟 가지 — 복장은 사진 레퍼런스 그대로")
    gw = 16; cw = (1700 - gw * 7) // 8; done = 0
    for i, (key, name, ref, _) in enumerate(WAIT_P):
        x = 110 + i * (cw + gw); ok = have(key); done += ok
        els.append(D.S("c", x, 232, cw, 640, WHITE, radius=16, stroke=LINE, sw=2, anim="rise", delay=0.06 * i))
        els.append(D.I("ci", x + 8, 240, cw - 16, 440, M + "objs-%s.jpg" % key if ok else ref, fit="cover" if ok else "contain", radius=10, anim="zoom", delay=0.06 * i))
        els.append(D.T("cn", x + 4, 690, cw - 8, 52, name, fs=30, color=NAVY, weight=800, align="center", valign="middle", lh=1.1, anim="fade", delay=0.06 * i))
        els.append(D.T("ck", x + 4, 746, cw - 8, 110, PKEY[key] if ok else "그림 대기", fs=26, color=INK, weight=600, align="center", lh=1.35, anim="fade", delay=0.06 * i))
    els += D.band("b", "복장 색 · 배색 · 패치 자리는 사진 레퍼런스가 기준 — 그림체만 바꾼다", 1)
    return D.slide("p-wait", els, D.light_bg(n), "[그림] Codex $imagegen 으로 받은 인물 8종(2026-12-25). 구급대원은 29장과 같은 복장(obj-p-medic 의 앞모습)으로 맞췄다. 칸에는 여덟 명을 같은 키 · 같은 발 높이로 오려 보였다(objs-p-*.jpg · tools/iso-ref/lineup.py) — 원본(obj-p-*.jpg)은 16:9 그대로 있다.\n[주의] 칸 아래 두 줄은 이 그림에 보이는 특징을 적은 것이다(규정 요약 아님). 복장의 근거는 사진 레퍼런스 교안에서 확인한다.\n[확인 필요] 구조대원 헬멧 색 · 근무복 셔츠 색은 사진 레퍼런스와 대조하지 않았다.\n[상태] 8칸 중 %d칸이 이 그림체 그림." % done)

# ═════════ 건물 · 불 ═════════
D.add(section("sec-b", "03", "건물 · 불 · 연기", "같은 건물을 끝까지 쓴다 — 바뀌는 것은 불과 연기뿐", M + "c-bldg.jpg"))
@D.add
def s_fire(n, total):
    els = base(n, total, "03 건물 · 불 · 연기", "불은 세 단계로 그린다 — 먼 연기 · 창문 화염 · 그을음")
    for i, (k, nm, d) in enumerate([("c-far", "1 출동 중", "지붕 너머 가는 검은 연기 한 줄"), ("c-fire", "2 도착 ~ 진압", "3층 창에 화염, 위로 굵은 검은 연기"), ("s-fire-c-burnt2", "3 진화 뒤", "창 위로 위층까지 번진 짙은 그을음")]):
        x = 110 + i * 577
        els += pic("f", x, 232, 546, 420, M + k + ".jpg", nm, step=i, delay=0)
        els += [D.T("fd", x, 668, 546, 80, d, fs=28, color=INK, weight=600, align="center", lh=1.3, step=i, anim="rise")]
    els += [code("fx", 110, 770, 1700, 96, "(1) a thin column of dark smoke rising far behind the roofs &nbsp; (2) flames in one 3rd-floor window, thick black smoke rising to the upper right &nbsp; (3) fire is out: heavy black soot from the window up to the floor above, no flames", fs=24, step=3, anim="rise", lh=1.3)]
    els += D.band("b", "불이 난 창은 한 곳 · 연기는 오른쪽 위로 — 글자 자리(왼쪽)를 침범하지 않게", 4, y=892)
    return D.slide("fire", els, D.light_bg(n), "[클릭 1 · 2] 단계 2 · 3 [클릭 3] 문장 [클릭 4] 결론.\n[그림] 생성 그림 2 · 3 · 6번에서 오려 냄.")

@D.add
def s_props(n, total):
    els = base(n, total, "03 건물 · 불 · 연기", "건물 · 사람 · 호스 — 장면을 읽게 하는 세 가지 소품")
    for i, (k, nm, d) in enumerate([("c-bldg", "건물", "4층 · 베이지 석재 · 회색 띠 · 옥상 계단실<br>— 층수를 셀 수 있게 창을 줄 맞춰"), ("obj-victim-window", "구조 대상자", "불 난 층 바로 위 창에서 손을 흔든다<br>— 장면에서는 작게, 한 명만"), ("c-hose-c", "호스", "펌프차 방수구 → 출입구, 느슨한 곡선<br>— 베이지색 굵은 한 줄")]):
        x = 110 + i * 577
        els += pic("f", x, 232, 546, 440, M + k + ".jpg", nm, fit="contain" if k == "c-bldg" else "cover", step=i)
        els += [D.T("fd", x, 690, 546, 130, d, fs=26, color=INK, weight=500, align="center", lh=1.35, step=i, anim="rise")]
    els += D.band("b", "소품은 '몇 층 · 누가 · 어디로'를 말해 줄 때만 넣는다", 3)
    return D.slide("props", els, D.light_bg(n), "[그림] 건물은 생성 그림 6번에서, 호스는 진입 장면(firstin-g-entry.jpg)에서 방수구부터 출입구까지 다 보이게 오려 냄(2026-12-25). 구조 대상자는 Codex $imagegen 으로 새로 받은 컷(2026-12-25 — 그전의 오린 컷은 가로 130px 이라 흐렸다).\n[말할 것] 건물은 층수가 읽혀야 '3층 화재 · 4층 구조 대상자'라는 상황 설명이 된다.")

# ═════════ 드론 ═════════
D.add(section("sec-d", "04", "드론", "드론 교안의 기종 7 · 임무장비 4 · 활용 장면 6을<br>같은 그림체로 옮긴다 — 조종자까지 18컷", M + "scene-sizeup-h.jpg",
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
D.add(section("sec-e", "05", "구급 · 다수사상자", "구급차 · 구급대원 · 분류 구역 4색 · 임시의료소<br>버스 사고 4컷 — 도착부터 이송까지", M + "s-sec-e-tent3.jpg",
              "[그림] Codex $imagegen 으로 받은 다수사상자 장면 4장(2026-12-25 사용자 제공)."))
D.add(item("e-amb", "05 구급 · 다수사상자", "119 구급차 — 형광연두 아래 · 흰 위 · 빨간 심전도 선", M + "e-amb.jpg",
           "환자를 처치하며 옮기는 승합형 차량. 소방차의 주황과 한눈에 구분된다.",
           [("차체", GRN, "아래 형광연두 + 위 흰색, 가운데 빨간 띠"), ("표식", RED, "빨간 119, 옆면 심전도(맥박) 선, 앞문 로고"),
            ("지붕", NAVY, "빨간 경광등 바, 높은 지붕(하이루프)"), ("뒷문", NAVY, "뒤가 열리면 주들것이 드나든다(이송 컷)")],
           "a Korean 119 ambulance van: lime yellow-green lower body, white upper body and high roof, a red stripe with a heartbeat line along the side, red italic 119, red light bar",
           "주황 = 진압 · 구조, 형광연두 = 구급 — 차 색만으로 역할이 갈린다",
           "[그림] 다수사상자 장면 1번(도착)에서 오려 냄.\n[기준] 사진 레퍼런스 26장: 현행 색 · 띠 · 표식은 「119구급차 제작규격」(2020) 확인 필요. 이 그림의 배색은 기존 교안의 블로그 사진(형광연두 · 흰색)과 같은 계열이다.\n[로고] 2027-01-02 사용자 요청으로 금색 소방새매 자리에 인천소방 로고를 넣었다(소방차와 같은 기준).\n[확인 필요] 심전도 선의 모양, 실제 인천 구급차의 새매 · 로고 유무와 자리."))
D.add(item("e-medic", "05 구급 · 다수사상자", "구급대원 — 흰 헬멧 · 주황과 남색 · 등에 소방 119", M + "obj-p-medic-b.jpg",
           "두 명이 한 조. 구급가방과 장비 가방을 나눠 든다.",
           [("헬멧", NAVY, "흰색 안전모형 — 방화헬멧과 모양이 다르다"), ("상의", ORG, "주황 몸판 + 남색 어깨 · 옆판, 등에 흰 「소방 119」"),
            ("하의", NAVY, "남색 바지 · 검정 신발, 흰 장갑"), ("손", RED, "빨간 구급가방 · 검정 장비 가방")],
           "Korean 119 paramedics: WHITE safety helmet, orange jacket with navy shoulders and side panels, small white \"소방\" above large white \"119\" on the navy back, navy trousers, white gloves, red medical bag",
           "흰 헬멧이면 구급 — 방화복 대원 · 파란 헬멧 지휘관과 섞여 있어도 바로 찾는다",
           "[그림] Codex $imagegen 으로 새로 받은 구급대원 2명(앞 · 뒤, 2026-12-25) — 그전의 장면에서 오린 컷은 머리가 잘리고 흐려서 바꿨다. 등판의 「소방」은 받은 그림(119 만 있음) 위에 기동복 기준 사진대로 얹었다(tools/iso-ref/lineup.py).\n[기준] 사진 레퍼런스 145장: 구급대원 헬멧 = 흰색(소방청 2021) · 흰색 안전모형(그림 기준). 상의는 기동복 배색(주황 + 남색)과 같다.\n[확인 필요] 구급대원의 현장 복장(감염보호복 · 구급 조끼 등)은 상황에 따라 다르다 — 실제 사진으로 대조.", imgw=760))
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
    P6 = [("s-eprops-tent3", "임시의료소(천막)"), ("e-load", "주들것 적재"), ("e-carry", "들것 운반"), ("e-guide", "걸을 수 있는 사람 안내"), ("e-roll", "분류 깔개 펴기"), ("e-cmd", "지휘차 · 상황판")]
    for i, (k, nm) in enumerate(P6):
        x = 110 + (i % 3) * 577; y = 232 + (i // 3) * 326
        els += pic("a", x, y, 546, 306, M + k + ".jpg", "%d  %s" % (i + 1, nm), delay=0.08 * i)
    els += D.band("b", "천막 · 깔개 · 상황판이 보이면 '체계가 섰다'는 뜻 — 도착 컷에는 넣지 않는다", 1)
    return D.slide("eprops", els, D.light_bg(n), "[그림] 다수사상자 장면 2 · 4번에서 오려 냄.\n[말할 것] 도착 컷(혼란)과 뒤 컷(체계)의 차이는 소품으로 만든다: 깔개 · 천막 · 상황판 · 구급차 줄.")
ECUTS = [("mci-1-arrive", "1 도착", "구급차 한 대<br>흩어진 사람들<br>지휘관이 방향 지시"), ("mci-2-setup", "2 구역 설치 · 안내", "네 색 깔개를 편다<br>걷는 사람 안내<br>지휘차 도착"),
         ("mci-3-triage", "3 분류 · 처치", "색마다 환자를 나눈다<br>빨강에 구급대원 둘<br>상황판이 선다"), ("mci-4-transport", "4 의료소 · 이송", "흰 천막 의료소<br>구급차 세 대가 줄<br>빨강부터 비었다")]
@D.add
def s_ecuts(n, total):
    els = base(n, total, "05 구급 · 다수사상자", "네 컷이면 혼란이 체계로 바뀌는 과정이 보인다")
    for i, (k, nm, d) in enumerate(ECUTS):
        x = 110 + (i % 2) * 865; y = 232 + (i // 2) * 326
        els += sidepic("a", x, y, 835, 306, M + k + ".jpg", 420, nm, d, fs=28, step=i)
    els += D.band("b", "버스 · 도로 · 카메라는 네 컷 모두 같다 — 늘어나는 것은 구급차와 질서다", 4)
    return D.slide("ecuts", els, D.light_bg(n), "[클릭 1~3] 2~4컷 [클릭 4] 결론.\n[그림] Codex $imagegen 으로 받은 장면 4장(2026-12-25 사용자 제공). 칸에는 왼쪽 빈 곳만 덜어 내고 장면은 위아래를 자르지 않았다 — 원본은 왼쪽 40%가 비어 있다.\n[쓰임] 「다수사상자 현장, 지휘관은 무엇을 세는가」 교안의 장 배경 · 삽화.")
D.add(waitgrid("e-wait", "05 구급 · 다수사상자", "따로 받은 구급 8컷 — 장비 4 · 장면 4", WAIT_E,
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
    els += D.band("b", "42컷 목록 밖이지만 같은 그림체 — 필요한 교안에서 그대로 가져다 쓴다", 1)
    return D.slide("extra", els, D.light_bg(n), "[그림] 버스 전복 5컷째 · XVR 훈련실 · 터미널 대피는 「다수사상자 교육」 그림 세션(ChatGPT), 드론 2컷은 Codex $imagegen (2026-12-25).\n[확인 필요] 조명 · 유선 드론은 기종 사진 없이 그린 일반형이다.")

# ═════════ 장면 ═════════
D.add(section("sec-s", "06", "6컷 장면", "출동부터 정리까지 — 같은 건물 · 같은 카메라로 잇는다", M + "scene-handover-h.jpg"))
CUTS = [("scene-enroute", "1 출동", "펌프차<br>물탱크차<br>먼 검은 연기"), ("scene-dismount-h", "2 도착<br>하차", "대원 네 명<br>지휘관 한 명"),
        ("scene-sizeup-h", "3 상황<br>파악", "지휘관이<br>올려다보며<br>무전"), ("scene-entry-h", "4 진입<br>방수", "출입문 열림<br>호스 한 줄<br>펌프 조작"),
        ("scene-handover-h", "5 지휘권<br>인수인계", "지휘차 도착<br>지휘관 두 명"), ("scene-overhaul-h", "6 진화<br>정리", "그을음 · 흰 연기<br>호스 말기")]
@D.add
def s_cuts(n, total):
    els = base(n, total, "06 6컷 장면", "여섯 컷이면 한 출동이 처음부터 끝까지 이어진다")
    for i, (k, nm, d) in enumerate(CUTS):
        x = 110 + (i % 3) * 577; y = 232 + (i // 3) * 326
        els += sidepic("a", x, y, 546, 306, M + k + ".jpg", 320, nm, d, step=0 if i < 3 else 1, delay=0.1 * (i % 3))
    els += D.band("b", "한 컷 = 한 행동. 차량 · 사람 수는 컷마다 한두 가지만 바꾼다", 2)
    return D.slide("cuts", els, D.light_bg(n), "[클릭 1] 4~6컷 [클릭 2] 결론.\n[그림] Codex $imagegen 으로 받은 장면(2026-12-24). 칸에는 왼쪽 빈 곳만 덜어 내고 장면은 위아래를 자르지 않았다 — 원본은 왼쪽 40%가 비어 있다.")

@D.add
def s_keep(n, total):
    els = base(n, total, "06 6컷 장면", "건물과 카메라는 그대로, 바뀌는 것만 적는다")
    for i, (k, nm, d) in enumerate([("scene-sizeup-h", "3컷", "지휘관<br>혼자 무전"), ("scene-entry-h", "4컷", "+ 호스<br>+ 문 열림<br>+ 펌프 조작"), ("scene-handover-h", "5컷", "+ 지휘차<br>지휘관 두 명")]):
        x = 110 + i * 577
        els += sidepic("f", x, 232, 546, 330, M + k + ".jpg", 346, nm, d, step=0)
    els += [code("fx", 110, 590, 1700, 176, "Use the attached image as the base. Keep the building, the street, the camera angle, the lighting and the empty left 40% EXACTLY the same.<br>Change only: (1) … (2) …<br>Do not add text. Do not change the art style.", fs=26, step=1, anim="rise", lh=1.4),
            D.T("fn", 110, 796, 1700, 80, "앞 컷의 그림을 <b>첨부</b>하고 이 세 줄로 시작한다. 건물이 달라지면 그 컷만 다시 받는다(최대 3번).", fs=28, color=INK, weight=600, lh=1.35, step=1, anim="rise", delay=0.2)]
    els += D.band("b", "새로 그리지 말고 '앞 컷을 고친다' — 이어지는 장면의 요령은 이것 하나", 2, y=900)
    return D.slide("keep", els, D.light_bg(n), "[클릭 1] 지시문 [클릭 2] 결론.\n[주의] 받은 7장 가운데 1번(표지용 도착 장면)은 건물 · 카메라가 다른 컷과 다르다. 그래서 6컷 흐름에는 7번(하차)을 넣고 1번은 표지에만 썼다.")

# ═════════ 07 배경 · 조각 · 동작 — 「실기평가표 해설」 교안에서 새로 만든 미니어처(2026-12-25 사용자 지시 "새로 생산된 모든 것 · 배경부터 동작 하나하나까지") ═════════
MM = "media/"
def grid(sid, kicker, title, cells, cols, band, notes, fit="cover", tip=None):
    """그림 칸 격자 — cells = [(주소, 이름, {그림 옵션})]. tip 이 있으면 마지막 빈 칸에 안내 글."""
    def f(n, total):
        rows = (len(cells) + (1 if tip else 0) + cols - 1) // cols
        gap = 20; cw = (1700 - gap * (cols - 1)) / cols; ch = 632 if rows == 1 else 306
        els = base(n, total, kicker, title)
        for i, (src, nm, kw) in enumerate(cells):
            kw = dict(kw); dark = kw.pop("dark", 0)
            x = 110 + (i % cols) * (cw + gap); y = 232 + (i // cols) * (ch + gap)
            o = dict(fit=fit, delay=0.05 * i); o.update(kw)
            q = pic("g", x, y, cw, ch, src, nm, **o)
            if dark: q.insert(1, D.S("gd", x + 10, y + 10, cw - 20, ch - 74, "#2B3A55", radius=10, delay=0.05 * i))
            els += q
        if tip:
            i = len(cells); x = 110 + (i % cols) * (cw + gap); y = 232 + (i // cols) * (ch + gap)
            els += [D.S("gu", x, y, cw, ch, PALE, radius=18, stroke=LINE, sw=2, anim="rise"),
                    D.T("gt", x + 22, y + 16, cw - 44, ch - 32, tip, fs=26, color=INK, weight=500, lh=1.4, valign="middle", anim="fade")]
        els += D.band("b", band, 1)
        return D.slide(sid, els, D.light_bg(n), notes)
    return f
FI = "[그림] 「현장지휘관 실기평가표 해설」 교안을 만들며 받은 미니어처 그림(Codex $imagegen · 2026-12-25) — 그림 보관함에서 「실기평가표 해설」로 찾는다."
SC = dict(px=100, zoom=1.5, py=62)
D.add(section("sec-k", "07", "배경 · 조각 · 동작", "새로 만든 것 전부 — 빈 배경 · 단면 · 장면 10컷 · 오려 낸 조각<br>걷기 8걸음 · 동작 29가지를 하나씩", M + "g-assign-h.jpg"))
D.add(grid("k-bg", "07 배경", "빈 배경 여섯 — 차와 사람을 지운 판 위에 조각을 얹는다",
    [(MM + "firstin-g-street.jpg", "빌라 앞 빈 도로", SC), (MM + "firstin-g-road.jpg", "출동 길 빈 도로", SC), (MM + "firstin-g-cmd0.jpg", "지휘관만 지운 판", SC),
     (MM + "firstin-g-street-w.jpg", "넓힌 판 · 빈 거리", {}), (MM + "firstin-g-cmd-w-t.jpg", "넓힌 판 · 지휘", {}), (MM + "firstin-g-entry-w.jpg", "넓힌 판 · 진입", {})], 3,
    "배경은 한 번 받아 두고 — 움직이는 것(차 · 사람 · 불)은 조각으로 얹어 옮긴다",
    FI + "\n[쓰는 법] 윗줄 = 1920×1080(왼쪽 40% 비움). 아랫줄 = 3840×2160 넓힌 판 — 카메라를 당기거나 옮기는 장에 쓴다.\n[판단] 차 · 사람을 지운 판은 지운 자리에 흔적이 남을 수 있다 — 조각을 얹어 가린다.\n[지난 판] 넓힌 판 · 지휘 firstin-g-cmd-w.jpg."))
D.add(grid("k-cut", "07 배경 · 단면", "건물 속을 보여 줄 때는 단면 판 — 겉 → 유리벽 → 걷어 낸 벽",
    [(MM + "firstin-g-cut.jpg", "단면 · 유리벽", SC), (MM + "firstin-g-cutz.jpg", "단면 확대 · 방과 계단", {}), (MM + "firstin-g-cutz2.jpg", "단면 · 층별 불과 사람", {}),
     (MM + "firstin-g-entry-top.png", "건물 윗부분(덮개)", dict(fit="contain")), (M + "g-front-h.jpg", "정면 판(표지)", {}), (MM + "firstin-g-qa-t.jpg", "평가실", dict(px=85, zoom=1.5, py=60)),
     (M + "g-cut2-c.jpg", "단면 · 방수 중", SC), (M + "g-cut3-c.jpg", "단면 · 구조 완료", SC)], 4,
    "속을 보여 주는 장은 단면 판으로 바꾸고 — 드론이 건물 뒤로 돌 때는 윗부분 덮개를 얹는다",
    FI + "\n[쓰는 법] 「건물 윗부분」은 투명 배경 조각이다 — 진입 그림 위에 겹쳐, 드론 조각이 건물 뒤로 지나갈 때 가린다.\n[주의] 단면 속 방 배치 · 계단 위치는 그린 것이지 실제 도면이 아니다.\n[색 고침] 「방수 중」 · 「구조 완료」(media/iso/g-cut2-c.jpg · g-cut3-c.jpg)는 받은 그림의 빨간 호스를 크림색으로 바꾼 판이다(tools/iso-ref/cuttint.py, 2026-12-27).\n[지난 판] 평가실 firstin-g-qa.jpg.\n[헬멧] 「유리벽」 · 「단면 확대」의 작은 대원은 2026-12-30 에 새 헬멧으로 바꾼 판이다(tools/iso-ref/cuthelm.py). 지난 판: iso/s-k-cut-firstin-g-cut.jpg · iso/s-k-cut-firstin-g-cutz.jpg."))
D.add(grid("k-scene", "07 장면", "장면 열 컷 — 출동부터 정리까지 한 건물로 잇는다",
    [((MM + "firstin-g-%s.jpg" if k == "enroute" else M + "g-%s-h2.jpg" if k == "after" else M + "g-%s-h.jpg") % k, nm, SC) for k, nm in [("enroute", "1 출동"), ("arrive", "2 도착 · 하차"), ("cmd", "3 지휘권 확립"), ("assign", "4 임무 지시"), ("deploy", "5 소방력 배치"),
     ("entry", "6 진입 · 방수"), ("request", "7 추가 소방력"), ("rescue", "8 구조 후"), ("handover", "9 지휘권 이양"), ("after", "10 정리")]], 5,
    "6컷 장면(06)보다 촘촘한 열 컷 — 평가표의 순서대로 한 컷씩 넘긴다",
    FI + "\n[말할 것] 06의 여섯 컷과 같은 건물 · 같은 카메라다. 임무 지시 · 소방력 배치 · 추가 소방력 요청 · 구조 후가 더해졌다.\n[확인 필요] 컷 이름은 그림 보관함의 이름을 줄인 것이다 — 평가표의 항목 이름과 글자까지 같은지는 대조하지 않았다."))
D.add(grid("k-piece", "07 조각", "차 · 드론 · 불은 투명 조각 — 배경 위에서 따로 움직인다",
    [(M + "car-pump.png", "펌프차 · 출동", {}), (M + "car-pump.png", "펌프차 · 도착", {}), (MM + "firstin-s-tank.png", "물탱크차 · 출동", {}), (MM + "firstin-s-tank.png", "물탱크차 · 도착", {}), (MM + "firstin-s-van.png", "지휘차", {}),
     (M + "s-drone-e.png", "드론", {}), (M + "fig-flame.png", "불꽃", {}), (M + "fig-flame-loop.webp", "움직이는 불꽃", {}), (M + "fig-victim.png", "구조대상자", {}), (MM + "firstin-patch-iic.png", "지휘관 패치", {})], 5,
    "출동도 도착도 같은 차 — 자리에 맞추려고 비틀거나 눌러 늘이지 않는다",
    FI + "\n[드론] 다리 · 카메라 밑에 남아 있던 회색 받침을 없애려 원본에서 다시 오렸다(s-drone-e.png · tools/iso-ref/piecefix.py, 2026-12-26).\n[움직이는 불꽃] 새로 그린 판(fig-flame-loop.webp · tools/iso-ref/flameloop.py, 2026-12-25) — 약 2초를 끊김 없이 반복. 그전 판은 위가 잘리고 바닥이 일자이며 불길이 아래로 흘렀다.\n[불꽃] 장면에서 오릴 때 딸려 온 창틀 자국을 지운 판(fig-flame.png, 2026-12-25).\n[구조대상자] Codex $imagegen 으로 새로 받아 초록 바탕을 뺀 조각(fig-victim.png, 2026-12-25) — 그전 조각은 가로 114px 이라 흐리고 머리카락 · 손끝이 잘려 있었다. 허리 아래가 없는 상반신이라 창틀 뒤에 놓고 쓴다.\n[차량] 도착 칸도 출동과 같은 그림이다. 그전의 도착 조각(firstin-s-pump-b · tank-b)은 출동 차량을 비틀어 만들어 넓적해 보여 뺐다(2026-12-25). 펌프차는 뚫려 있던 지붕도 메웠다(car-pump.png · tools/iso-ref/carfix.py).\n[쓰는 법] 모두 배경이 투명한 조각이다. 빈 배경(07 배경) 위에 얹고 길 따라 움직이기(path)로 옮긴다.\n[주의] 조각은 작다(가로 100~430px) — 화면에서 원래 크기보다 크게 키우면 흐려진다.", fit="contain"))
FIGS = [("fig-cmdr-c", "현장지휘관"), ("fig-crew-c", "진압대원"), ("fig-rescue-c", "구조대원"), ("fig-medic", "구급대원"), ("fig-mobile-c", "기동복"), ("fig-active-c", "활동복"), ("fig-duty-c", "근무복"), ("fig-dress-c", "정복")]
@D.add
def s_kfig(n, total):
    """복장 여덟 — 칸을 나누지 않고 한 줄로 세워 키와 발 높이를 맞춘다(2026-12-25 사용자 지시: 대원들 크기 비슷하게)"""
    from PIL import Image
    els = base(n, total, "07 조각 · 인물", "복장 여덟 — 받침을 지운 정면 인물, 그대로 걸어 다닌다")
    els.append(D.S("g", 110, 232, 1700, 640, WHITE, radius=18, stroke=LINE, sw=2))
    H = 500; fig = []
    for f, nm in FIGS:
        im = Image.open(os.path.join(ROOT, "taestep", M, f + ".png")); b = im.getchannel("A").point(lambda v: 255 * (v > 60)).getbbox()
        k = H / (b[3] - b[1]); fig.append((f, nm, im.width * k, im.height * k, b[0] * k, b[1] * k, (b[2] - b[0]) * k))
    gap = (1700 - 40 - sum(t[6] for t in fig)) / len(fig); x = 130 + gap / 2; foot = 790
    els.append(D.S("gl", 140, foot - 2, 1640, 3, LINE))
    for i, (f, nm, w, h, bx, by, bw) in enumerate(fig):
        els.append(D.I("g", round(x - bx, 1), round(foot - H - by, 1), round(w, 1), round(h, 1), M + f + ".png", fit="contain", anim="rise", delay=0.05 * i))
        els.append(D.T("g", round(x + bw / 2 - 105, 1), 804, 210, 50, nm, fs=28, color=NAVY, weight=800, align="center", valign="middle", lh=1.1, anim="fade", delay=0.05 * i))
        x += bw + gap
    els += D.band("b", "정면으로 선 한 장이면 된다 — 걷는 인물 기능이 다리를 번갈아 든다", 1)
    return D.slide("k-fig", els, D.light_bg(n), "[그림] 02의 「복장 여덟」(obj-p-*)에서 받침을 지운 투명 조각(media/iso/fig-*-c.png). 2026-12-26 에 받은 원본에서 다시 오려 신발 밑창 · 공기통 · 몸 둘레의 하늘색 테를 고쳤다(tools/iso-ref/clean.py). 그전 판(fig-*.png · -b)은 다른 교안이 쓰므로 남겨 두었다. 구급대원만 29장 복장의 조각(fig-medic.png · tools/iso-ref/medic.py).\n[쓰는 법] 그림 요소에 걷는 인물(walk)을 켜고 길 따라 움직이면, 움직이는 동안 다리를 번갈아 든다.\n[한계] 다리 관절까지 굽는 걸음은 아니다 — 옆모습 · 뒷모습 그림에는 어색하다(TAESTEP 스킬 문서).")
D.add(grid("k-fig2", "07 조각 · 인물", "장면 속 인물 아홉 — 뒷모습 · 옆모습은 장면에서 오렸다",
    [(M + "s-cmdr-back-gl.webp", "지휘관 · 뒷모습", {}), (M + "s-cmdr-back2-e-h.png", "지휘관 · 무전", {}), (M + "s-rescue-back-e3.png", "구조대원 · 뒷모습", {}), (M + "fig-walk1-gl.webp", "대원 · 걷는 중 ①", {}), (M + "fig-walk2-gl.webp", "대원 · 걷는 중 ②", {}),
     (M + "s-crew-back-c-h.png", "대원 · 뒷모습", {}), (M + "s-crew-front-c-g.webp", "대원 · 관창 듦", {}), (M + "s-cmdr-front-c.png", "지휘관 · 앞모습", {}), (MM + "firstin-s-pilot.png", "드론 조종자", {})], 5,
    "장면 속 사람을 바꿀 때 — 같은 각도의 조각으로 바꿔야 발이 땅에 붙는다",
    FI + "\n[그림] 2026-12-26 에 온전한 원본에서 다시 오린 판(media/iso/s-*-c.png · tools/iso-ref/clean.py). 뒷모습은 임무 지시 · 도착 · 지휘 장면(firstin-g-assign · arrive · cmd)과 받은 구조대원 뒷모습 원본에서 왔다.\n[뺀 것] 예전 대원 뒷모습(firstin-s-ffs · ffs2 · ffs3)은 공기통이 찢기고 허리가 어긋나 뺐다. 지휘관 큰 판(firstin-fig-cmd)은 다리 사이에 도로 조각이 남아 뺐다. 파일은 남아 있다.\n[장갑] 2026-12-29 지휘관 뒷모습 · 걷는 대원 둘을 장갑 낀 손으로 새로 그렸다(s-cmdr-back-gl · fig-walk1-gl · fig-walk2-gl, tools/iso-ref/gloves.py). 자세와 각도는 같다.\n[지난 판] 맨손으로 보이던 s-cmdr-back-c-h.png · fig-walk1-h.png · fig-walk2-h.png.\n[주의] 구조대원 뒷모습은 검정 공기통이다 — 그 원본이 은색으로 바뀌기 전 그림이다.", fit="contain",
    tip="<b>쓰는 법</b><br>장면 속 사람을 바꿀 때는 같은 각도의 조각을 쓴다. 두세 배로 키워도 가장자리가 깨끗하다."))
D.add(grid("k-walk", "07 동작 · 걷기", "걷기는 여덟 걸음 — 선 자세에서 시작해 한 걸음씩",
    [(M + "walk4-%d-g.webp" % i, "선 자세" if i == 0 else "걸음 %d" % i, {}) for i in range(9)], 9,
    "선 자세 1 + 걸음 8 = 한 줄 그림 한 장 — 차례로 넘기면 걷는다",
    FI + "\n[그림] 한 줄 그림(iso/s-walk-crew-c.png, 9칸 × 380px)을 칸마다 나눠 보였다(media/iso/walk4-0~8-g.webp — 2026-12-29 팔 안쪽에 남은 하늘색 바탕을 지운 판, 지난 판 walk4-0~8.png). 받은 진압대원 원본의 다리를 허벅지 · 정강이로 나눠 걷게 했다(tools/iso-ref/clean.py, 2026-12-26).\n[뺀 것] 예전 뒷모습 걷기 세 판(ff · ff2 · ff3)은 공기통 · 허리 · 무릎이 깨져 뺐다. 파일은 남아 있다.", fit="contain"))
ACT1 = [("dismount", "하차 · 운전석"), ("dismount-front", "하차 · 정면"), ("dismount-tank", "하차 · 물탱크차"), ("run", "뛰어서 이동"), ("sizeup", "상황 파악"),
        ("radio", "무전 보고"), ("standby", "차 옆 대기"), ("assign", "임무 지시"), ("door", "출입구 앞 대기"), ("hose-in", "호스 끌고 진입")]
ACT2 = [("pump", "펌프 조작"), ("request", "구급차 유도"), ("rescue", "구조대상자 부축"), ("handover", "지휘권 인수인계"), ("roll", "호스 말기"),
        ("stow", "장비 싣기"), ("check", "뒷짐 지고 확인"), ("eval-radio", "평가관 · 무전"), ("eval-desk", "평가관 · 기록"), ("eval-tablet", "평가관 · 태블릿")]
AN = "[그림] 07 장면의 열 컷과 평가실 그림에서 동작 하나씩 오려 냄(media/iso/act2-*.jpg · 평가관 셋은 act-eval-*.jpg, 원본 좌표는 tools/iso-ref/acts2.py). 헬멧은 16 · 17장의 챙 없는 둥근 헬멧으로 바꿨다(2026-12-26).\n[쓰는 법] 새 그림을 받을 때 이 칸을 참고 그림으로 붙이고 「이 동작 그대로」라고 적는다.\n[판단] 동작 이름은 그림을 보고 붙인 것이다 — 규정의 용어가 아니다."
D.add(grid("k-act1", "07 동작 ①", "동작 하나씩 ① — 내리고, 보고, 알리고, 시킨다", [(M + "act2-%s.jpg" % k, nm, {}) for k, nm in ACT1], 5,
    "도착해서 진입하기까지 열 가지 — 한 칸이 한 동작이다", AN))
D.add(grid("k-act2", "07 동작 ②", "동작 하나씩 ② — 물 보내고, 구하고, 넘기고, 정리한다", [(M + ("act-%s.jpg" if "eval" in k else "act2-%s.jpg") % k, nm, dict(py=6) if k == "eval-tablet" else {}) for k, nm in ACT2], 5,
    "진압부터 정리까지 일곱 가지 + 평가실 세 가지", AN + "\n[주의] 평가실 세 칸은 기동복(주황 + 남색 · 등에 「소방 119」)이다."))
ACT3 = [("run1", "달리기 ①"), ("run2", "달리기 ②"), ("run3", "달리기 ③"), ("run4", "달리기 ④"), ("leap", "뛰어넘기"), ("land", "착지"), ("rise", "일어서기"), ("point", "가리키기 · 오른팔"), ("point-l", "가리키기 · 왼팔")]
D.add(grid("k-act3", "07 동작 ③", "지휘관 동작 아홉 — 달리고, 뛰어넘고, 양팔로 가리킨다", [(M + "fig-cmdr-%s.webp" % k, nm, {}) for k, nm in ACT3], 5,
    "투명 조각이라 어느 배경에나 얹는다 — 장면 속 작은 사람보다 크게 쓴다",
    "[그림] 초록 배경으로 받은 현장지휘관 아홉 컷의 배경을 지운 투명 조각(media/iso/fig-cmdr-*.webp, 높이 1,230~1,395px, tools/iso-ref/cmdract.py).\n[주의] 눈높이에서 본 그림이다 — 위에서 내려다본 07 · 08 장면 속에 같은 크기로 넣으면 각도가 어긋난다. 표지 · 설명 장에 크게 쓴다.\n[판단] 동작 이름은 그림과 파일 이름을 보고 붙인 것이다 — 규정의 용어가 아니다.\n[왼팔] 2026-12-26 사용자 요청으로 반대손 판을 더했다 — 좌우로 뒤집은 그림이 아니라 따로 받은 그림이라 패치 · 글자가 바르다.", fit="contain",
    tip="<b>가리키는 손</b><br>둘 다 화면 오른쪽을 가리킨다. 얼굴이 정면에 가까워야 하면 왼팔 판을 쓴다."))
D.add(grid("k-icon", "07 조각 · 아이콘", "입체 아이콘 아홉 — 도식 장에 그대로 얹는다",
    [({"01": MM + "tongje-n-pump.png", "06": MM + "tongje-n-amb.png", "23": MM + "tongje-n-vest.png", "26": MM + "tongje-n-mor.png", "16": M + "ic-board-n.png", "18": M + "ic-tent-n.png", "21": M + "ic-horn-n.png", "25": M + "i50-25-b.webp"}.get(k, MM + "tongje-ic-%s.png" % k), nm, {}) for k, nm in [("01", "펌프차"), ("06", "구급차"), ("16", "상황판"), ("18", "지휘 천막"), ("21", "확성기"), ("23", "반사 조끼"), ("25", "현장지휘관"), ("26", "임시영안소 천막"), ("27", "출입증")]], 5,
    "글자 대신 아이콘 하나 — 조직도 · 절차 도식의 칸 머리에 쓴다",
    "[그림] 「긴급구조통제단」 교안에서 쓰는 입체 아이콘(투명 배경).\n[새로 그림] 2026-12-28 에 아홉 가운데 여덟을 「소방 그림 — 아이콘 50종」의 새 그림체로 맞췄다: 펌프차 tongje-n-pump.png · 구급차 tongje-n-amb.png · 상황판 iso/ic-board-n.png · 지휘 천막 iso/ic-tent-n.png · 확성기 iso/ic-horn-n.png · 반사 조끼 tongje-n-vest.png · 현장지휘관 iso/i50-25-b.webp · 임시영안소 천막 tongje-n-mor.png(배경을 지운 도구: tools/tongje-icons/cut.py · tools/iso-ref/iconwhite.py).\n[그대로] 출입증(tongje-ic-27.png, 320px)은 받은 양식을 본뜬 그림이라 바꾸지 않았다.\n[지난 판] tongje-ic-01 · 06 · 16 · 18 · 21 · 23 · 25 · 26.png, iso/ic-pump-n.png · iso/ic-cmdr-n.png · iso/s-ic06-e.png — 지우지 않고 보관함에 있다.\n[확인 필요] 천막 · 조끼는 생성 그림이라 우리 보유품과 대조하지 않았다.", fit="contain",
    tip="<b>쓰는 법</b><br>그림 보관함에서 「통제단 아이콘」으로 찾는다. 출입증 말고는 크게 써도 된다."))
D.add(grid("k-more", "07 조각 · 그 밖", "오려 두고 아직 안 쓴 열 컷 — 화재 5 · 다수사상자 5",
    [(M + k + ".jpg", nm, {}) for k, nm in [("s-k-more-c-cmdr-radio-h", "지휘관 무전"), ("c-house", "옆 건물"), ("s-k-more-c-pump-b-h", "펌프차 · 뒤"), ("s-k-more-c-stow-h", "장비 싣기"), ("s-k-more-c-tank-h", "물탱크차"),
     ("e-ambrow", "구급차 대열"), ("e-bus", "전도 버스"), ("e-kit", "구급 장비"), ("e-tarps", "분류 방수포"), ("e-walk", "걸어 나오는 경상자")]], 5,
    "앞 장들에 못 실은 조각도 여기 모았다 — 시간대 · 움직임 판은 08에 모았다",
    "[그림] 06 장면 6컷과 05 버스 사고 4컷에서 오려 낸 것 가운데 앞 장에 쓰지 않은 것(media/iso/c-*.jpg · e-*.jpg).\n[기준일] 2026-12-25 그림 보관함 기준 — 그 뒤 들어온 그림은 정기 보완 때 더한다."))

# ═════════ 08 평가실 · 저녁 · 움직임 — 빠져 있던 미니어처 모두(2026-12-25 사용자 요청 "평가관과 평가자 구획해 놓은 것도 · 모든 결과물은 담아") ═════════
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import allpics as AP
T8 = "[그림] 화면에는 칸 크기로 줄인 판(media/iso/t-*, tools/iso-ref/allpics.py)을 썼다. 원본은 그림 보관함에 있다.\n[원본] "
def cells(g): return [(AP.t(s), nm, dict(fx=AP.fire(s)) if g in (AP.CUR1, AP.CUR2, AP.CUR3, AP.NEW2, AP.NEW4) and AP.fire(s) else dict(fit='contain') if re.search(r's-side-|s-radio-b|s-prop-', s) else dict(fit='contain', dark=1) if re.search(r's-sim(win|big|room|full|mini|evcard)-', s) else dict(px=50, py=12) if 'dx-enter-d' in s else {}) for s, nm in g]      # 투명 조각은 잘리지 않게 통째로
def org(*gs): return T8 + " · ".join("%s = %s" % (nm, s) for g in gs for s, nm in g)
def g8(sid, k, title, g, cols, band, more="", **kw): D.add(grid(sid, "08 " + k, title, cells(g), cols, band, org(g) + ("\n" + more if more else ""), **kw))
D.add(section("sec-r", "08", "평가실 · 저녁 · 움직임", "평가실 두 칸 — 평가받는 사람과 평가관<br>주택가 낮 · 저녁, 운전실 시점, 움직이는 조각", AP.t("firstin-g-evalroom3.jpg"), fit="contain"))
@D.add
def r_room(n, total):
    els = base(n, total, "08 평가실", "평가실은 두 칸이다 — 벽 하나로 평가받는 사람과 평가관을 나눈다")
    els += [D.S("im", 110, 232, 1080, 640, WHITE, radius=18, stroke=LINE, sw=2), D.I("im", 120, 242, 1060, 596, AP.t("firstin-g-evalroom3.jpg"), fit="cover", radius=10, anim="zoom", dur=0.6)]
    rows = [("왼쪽 칸", ORG, "평가받는 사람", "혼자 서서 무전기로 지휘한다.<br>큰 화면 · 마이크 · 상황판 · 펜"),
            ("오른쪽 칸", NAVY, "평가관 3명", "나란히 앉아 기록한다.<br>화면 3대 · 기록판 3개"),
            ("가운데", TEAL, "벽", "서로 얼굴을 보지 않는다.<br>목소리로만 묻고 답한다")]
    for i, (tg, col, h, b) in enumerate(rows):
        y = 232 + i * 217
        els += [D.S("rc", 1220, y, 590, 206, WHITE, radius=18, stroke=LINE, sw=2, step=i, anim="rise"), D.tag("rt", 1246, y + 24, 150, tg, fill=col, step=i, anim="rise"),
                D.T("rh", 1414, y + 16, 380, 56, h, fs=34, color=NAVY, weight=800, valign="middle", lh=1.2, step=i, anim="rise"), D.T("rb", 1246, y + 86, 544, 104, b, fs=28, color=INK, lh=1.4, step=i, anim="fade")]
    els += D.band("b", "평가 장면을 새로 그릴 때는 이 두 칸을 그대로 쓴다 — 사람 수와 벽을 바꾸지 않는다", 3)
    return D.slide("r-room", els, D.light_bg(n), "[클릭 1 · 2] 오른쪽 칸 · 벽 [클릭 3] 결론.\n[그림] media/firstin-g-evalroom3.jpg(3344×1882) — 「실기평가표 해설」이 지금 쓰는 판(2026-12-27 대조).\n[지난 판] iso/evalroom2-b.jpg.\n[용어] 그 교안에서 왼쪽은 「선착대장 — 혼자」, 오른쪽은 「평가관 3명 — 다른 칸」이다. 벽으로 나눠 서로 얼굴을 보지 않는다(상호 블라인드)는 것도 그 교안의 노트에서 옮겼다.\n[복장] 등판은 「소방 119」 — 큰 119 위에 작은 소방(기준 사진과 같은 배치).\n[확인 필요] 실제 평가실의 모습 · 평가관 자리는 운영기관마다 다를 수 있다(교육용 그림).")
_rooms = grid("r-rooms", "08 실내 배경", "실내 여섯 컷 — 평가실 · 훈련실 · 상황실 · 병원",
    [(M + "t-qa-t.jpg", "평가실 한 칸 · 낮 화면", {}), (M + "t-qa-d-t.jpg", "평가실 한 칸 · 저녁 화면", {}), (M + "t-xvr-room.jpg", "XVR 훈련실", {}),
     (AP.t("firstin-g-control3.jpg"), "119종합상황실", {}), (M + "mci-hospital-soft.webp", "병원 응급실 앞", {}), (AP.t("firstin-v-judges-sim.mp4", "mp4")[:-4] + "-p.jpg", "영상 · 평가관 세 명", {})], 3,
    "실내는 벽 두 면을 덜어 낸 상자로 그린다 — 안이 한눈에 보인다",
    "[그림] media/firstin-g-qa.jpg · firstin-g-qa-d.jpg · iso/x-xvr-room.jpg · firstin-g-control3.jpg(「실기평가표 해설」이 지금 쓰는 판 — 지난 판 iso/control2-b.jpg) · iso/mci-hospital-soft.webp(다수사상자 교안 미니어처 판 4장) · firstin-v-judges-sim.mp4(「실기평가표 해설」 3쪽 — 평가실 두 칸 그림의 평가관 칸에 현장이 움직이는 모니터 세 대를 넣은 영상, tools/firstin-deck/cut/r25_judges.py · 2026-12-27).\n[복장] 네 그림과 영상 모두 등판 「소방 119」.\n[판단] 평가실은 한 칸 판보다 앞 장의 두 칸 판이 나중 것이다(한 칸 판은 평가관과 평가받는 사람이 같은 방에 있다).", fit="contain")
@D.add
def r_rooms(n, total):
    sl = _rooms(n, total)
    for e in sl["els"]:
        if "judges" in str(e.get("src")): e.update(vsrc=e["src"][:-6] + ".mp4", fit="cover", px=50, py=8)      # 평가관 칸은 움직인다
    return sl
NN = "[판] 같은 장면을 시간대별로 만들었다: 낮(-n) → 해 질 녘(-d) → 저녁 · 구급차와 임시의료소까지(-e → -h → -i). 넓게 본 판은 -nw · -w-f."
FACN = "[그림] media/iso/factory-day.jpg · factory-fire-day.jpg · factory-fire-eve.jpg — Codex $imagegen 으로 받았다(2026-12-26 사용자 요청 「밀집공장화재 배경」).\n[쓰는 법] 세 장의 건물 · 길 위치가 같아 겹쳐 바꾸면 불이 번지는 장면이 된다.\n[주의] 실제 공장 · 지역을 그린 것이 아니다."
CN = "[배경] 「실기평가표 해설」이 지금 쓰는 판이다(2026-12-26 대조). 배경 그림에는 그을음과 붉은 빛만 있고 불꽃 · 연기는 없다. 불타는 중인 칸에는 해설집과 같은 자리에 움직이는 불 · 연기(「움직이는 불 · 연기」 장의 창 불 · 거실 불)를 위에 얹어 보인다(2026-12-31 사용자 요청). 배경만 가져다 쓸 때는 불도 따로 얹는다.\n[그을음] 이름 끝 -c6 · -c9 = 불타는 중(창 둘레 그을음), -c12 = 불 끈 뒤(위층까지 번진 그을음).\n[앞 판] 그을음 · 의료소를 더하기 전 판(-h · -i)은 그림 보관함에 남아 있다."
g8("r-cur1", "주택가 배경 · 지금 판 ①", "주택가 배경 ① — 해설집이 지금 쓰는 저녁 판, 도착에서 진입까지", AP.CUR1, 4, "불난 창의 그을음 · 구급차 · 임시의료소까지 들어간 최신 판 — 새 장은 여기서 고른다", CN)
g8("r-cur2", "주택가 배경 · 지금 판 ②", "주택가 배경 ② — 불을 끈 뒤에는 그을음이 위층까지 번진다", AP.CUR2, 4, "불타는 중과 불 끈 뒤는 그을음으로 가른다 — 한 장면 안에서 섞지 않는다", CN + "\n[지난 판] 지휘권 이양 firstin-g-handover2-n-i-c12h.jpg(지휘팀장 빨간 헬멧).")
g8("r-cur3", "주택가 배경 · 지금 판 ③", "주택가 배경 ③ — 가까이 본 다섯 컷", AP.CUR3, 3, "글을 얹는 전면 장에는 가까운 판이 맞다", CN + "\n[지난 판] 이양 firstin-g-handover2-i-c9h.jpg(지휘팀장 빨간 헬멧).", tip="<b>고르는 순서</b><br>① 지금 판 ② 해 질 녘 ③ 낮.<br>한 교안 안에서는 시간대를 섞지 않는다.")
if os.path.exists("taestep/" + M + "factory-day.jpg"):
    @D.add
    def r_factory(n, total):
        els = base(n, total, "08 공장 밀집지역", "공장 밀집지역 배경 — 시나리오를 바꿀 때 바로 쓴다")
        for i, (f, nm, x, y, w, h) in enumerate([("factory-fire-day", "공장 화재 · 낮", 110, 232, 1090, 632), ("factory-day", "불나기 전 · 낮", 1220, 232, 590, 306), ("factory-fire-eve", "공장 화재 · 저녁", 1220, 558, 590, 306)]):
            els += pic("f", x, y, w, h, M + f + ".jpg", nm, delay=0.08 * i)
        els += D.band("b", "앞길은 비워 두었다 — 차량 · 대원 · 의료소 조각을 얹어 새 시나리오를 만든다", 1)
        return D.slide("r-factory", els, D.light_bg(n), FACN)
g8("r-day1", "주택가 · 낮 ①", "주택가 배경 낮 ① — 빈 거리에서 임무 지시까지", AP.DAY1, 4, "빈 거리 하나에 차와 사람을 차례로 얹어 여덟 장면을 만들었다", NN)
g8("r-day2", "주택가 · 낮 ②", "주택가 배경 낮 ② — 차량 도착에서 정리까지", AP.DAY2, 4, "카메라를 움직이지 않는다 — 그래서 앞뒤 장면이 이어진다", NN + "\n[지난 판] 지휘권 이양 ② iso/t-firstin-g-handover2-n-hm.jpg(지휘팀장 빨간 헬멧).")
g8("r-wide1", "넓은 구도 ①", "넓은 구도 ① — 동네가 화면 끝까지 채워진 판", AP.WIDE1, 4, "빈 바탕이 싫은 전면 장에는 끝까지 채운 판을 쓴다", NN)
g8("r-wide2", "넓은 구도 ②", "넓은 구도 ② — 받침 위에 올린 여섯 컷, 그 밖의 두 컷", AP.WIDE2, 4, "글을 함께 놓을 장에는 받침 판 — 빈 하늘이 글 자리다", NN)
D.add(grid("r-w2", "08 동네 전체", "동네 전체 네 컷 — 현장이 어디인지 먼저 보여 준다", [(a, b, {}) for a, b, _ in cells(AP.W2)], 2, "첫 장은 넓게, 다음 장은 가까이 — 위치를 알려 주고 들어간다", org(AP.W2)))
g8("r-dusk1", "해 질 녘 ①", "해 질 녘 ① — 불빛이 살아나는 시간", AP.DUSK1, 4, "저녁 판에서는 창문 불빛과 불이 먼저 눈에 들어온다", NN)
g8("r-dusk2", "해 질 녘 ②", "해 질 녘 ② — 차량 도착에서 정리까지", AP.DUSK2, 4, "낮 판과 구도가 같다 — 낮에서 저녁으로 바꿔 보여 줄 수 있다", NN)
g8("r-dusk3", "해 질 녘 ③", "해 질 녘 ③ — 가까이 본 네 컷, 넓게 본 네 컷", AP.DUSK3, 4, "같은 순간을 가까이와 넓게 — 장을 넘기며 다가가는 효과에 쓴다", NN)
def vid(p, x, y, w, h, src, nm, i):
    a = AP.t(src, "mp4")
    return [D.S(p, x, y, w, h, WHITE, radius=18, stroke=LINE, sw=2, delay=0.05 * i), D.I(p, x + 10, y + 10, w - 20, h - 74, a[:-4] + "-p.jpg", vsrc=a, fit="cover", radius=10, anim="fade"),
            D.T(p, x + 10, y + h - 58, w - 20, 50, nm, fs=28, color=NAVY, weight=800, align="center", valign="middle", lh=1.1, anim="fade", delay=0.05 * i)]
@D.add
def r_pov(n, total):
    els = base(n, total, "08 운전실 시점", "운전실에서 본 여섯 컷 — 출동부터 현장 도착까지"); cw, ch, g = 553.3, 306, 20
    c = [(a, b) for a, b, _ in cells(AP.POV)] + [(AP.t("firstin-o-cab.png"), "운전실 앞 유리 틀")]
    for i, (s, nm) in enumerate(c): els += pic("g", 110 + (i % 3) * (cw + g), 232 + (i // 3) * (ch + g), cw, ch, s, nm, delay=0.05 * i, fit="contain" if "cab" in s else "cover")
    for i, (s, nm) in ((4, ("firstin-v-povgo-g.mp4", "영상 · 달리는 길")), (5, ("firstin-v-povarr-c.mp4", "영상 · 현장 도착"))): els += vid("v", 110 + (i % 3) * (cw + g), 232 + (i // 3) * (ch + g), cw, ch, s, nm, i)
    els += D.band("b", "앞 유리 틀은 한 장, 바깥 풍경만 바꾼다 — 그래서 달리는 것처럼 보인다", 1)
    return D.slide("r-pov", els, D.light_bg(n), org(AP.POV) + " · 운전실 앞 유리 틀 = firstin-o-cab.png · 달리는 길 = firstin-v-povgo-g.mp4(반복) · 현장 도착 = firstin-v-povarr-c.mp4(원래는 한 번 재생).\n[화면] 영상 두 칸은 저절로 돌고 소리가 없다.")
@D.add
def r_vid(n, total):      # 2026-12-27 사용자 요청: 「실기평가표 해설」이 지금 쓰는 최신판으로 모두 바꿈
    els = base(n, total, "08 영상", "움직이는 장면 여섯 — 지금 교안에서 쓰는 최신판이다"); cw, ch, g = 553.3, 306, 20
    c = [("mbrief/opening-icc-action-j.mp4", "화염 속 지휘관"), ("iso/firstin-cover-i.mp4", "표지 · 투입 직전"), ("firstin-v-follow-e.mp4", "출동 행렬 · 뒤따르기"), ("firstin-v-follow-arr-sim.mp4", "현장 도착"), ("firstin-v-orbit-sim.mp4", "방면 돌아보기"), ("firstin-v-view360-e.mp4", "드론 영상 화면")]
    for i, (s, nm) in enumerate(c): els += vid("v", 110 + (i % 3) * (cw + g), 232 + (i // 3) * (ch + g), cw, ch, s, nm, i)
    [e.update(py=(12 if "opening" in e.get("vsrc", "") else 88 if "cover-i" in e.get("vsrc", "") else 50)) for e in els if e.get("vsrc")]      # 머리 · 발이 잘리지 않게
    els += D.band("b", "사람이 뛰어들고, 차가 줄지어 서고, 드론이 돈다 — 움직임마다 보여 줄 것은 하나", 1)
    return D.slide("r-vid", els, D.light_bg(n), T8 + " · ".join("%s = %s" % (b, a) for a, b in c) + ".\n[쓰는 곳] 「실기평가표 해설」 1쪽(화염 속 지휘관) · 2쪽(표지 — 2쪽 화면을 2027-01-02 에 다시 찍은 것, 글자도 그 교안 그대로) · 21쪽(출동 행렬 · 현장 도착) · 26쪽(방면 돌아보기) · 40쪽(드론 영상 화면).\n[지난 판] 표지 · 헬멧이 옛 모양인 판 firstin-cover-g.mp4 · 드론 영상 화면 firstin-s-view360-c.webp · 표지 · 처음 판 firstin-cover.mp4 · 보강판 firstin-cover-c.mp4 · 글 자리 비움 firstin-cover-d.mp4 · 처음 색 firstin-cover-f.mp4 · 화염 속 지휘관 mbrief/opening-icc-fire.mp4 · 표지 정지 그림 firstin-cover-b.jpg · 방면 돌아보기 firstin-v-orbit-d.mp4 — 파일은 그림 보관함에 그대로 있다.\n[화면] 이 장은 보기용이라 영상이 모두 반복된다. 소리 없음.")
CARS8 = [("firstin-s-car-cargo.webp", "1톤 화물차"), ("firstin-s-car-boxt.webp", "탑차"), ("firstin-s-car-van.webp", "승합차"), ("firstin-s-car-suv.webp", "SUV"), ("firstin-s-car-taxi.webp", "택시"), ("firstin-s-car-sedan.webp", "승용차"), ("firstin-s-car-hatch.webp", "해치백 · 빨강"), ("firstin-s-car-kei.webp", "해치백 · 민트")]
@D.add
def r_drive(n, total):      # 2026-12-27 사용자 요청: "출동 달리는 길 디테일 살려주고 주변 주차 차량이 너무비슷해 트럭이랑 등등 다르게"
    els = base(n, total, "08 달리는 길", "주차 차량 여덟 종 — 서로 달라야 진짜 골목길로 보인다"); a = AP.t("firstin-v-povgo-g.mp4", "mp4")
    els += [D.S("v", 110, 232, 1100, 640, WHITE, radius=18, stroke=LINE, sw=2), D.I("v", 120, 242, 1080, 607.5, a[:-4] + "-p.jpg", vsrc=a, fit="cover", radius=10, anim="fade")]
    for i, (s_, nm) in enumerate(CARS8): x, y = 1230 + (i % 2) * 295, 232 + (i // 2) * 162; els += [D.S("c", x, y, 285, 154, WHITE, radius=14, stroke=LINE, sw=2, delay=.04 * i), D.I("c", x + 12, y + 8, 261, 100, "media/" + s_, fit="contain", radius=0, anim="rise", dur=.5, delay=.04 * i), D.T("c", x + 6, y + 110, 273, 38, nm, fs=24, color=NAVY, weight=800, align="center", valign="middle", lh=1.1, anim="fade", delay=.04 * i)]
    els += D.band("b", "차종 · 색 · 높이를 섞고, 같은 차가 이어 나오지 않게 세운다", 1)
    return D.slide("r-drive", els, D.light_bg(n), org(CARS8) + " · 달리는 길 = firstin-v-povgo-g.mp4.\n[만든 법] 차 여덟 대를 입체로 만들어(tools/firstin-deck/town/cars3d.py) 거리마다 다른 각도로 뽑고, 길 그림(firstin-g-pov1.jpg) 양옆에 세워 지나가게 했다(tools/firstin-deck/cut/r24_pov.py). 처음과 끝이 같은 자리라 끊김 없이 되풀이된다.\n[쓰는 곳] 「실기평가표 해설」 21쪽 클릭 2.\n[주의] 차 모양과 번호판은 지어낸 것이고 실제 차종 · 차량 번호가 아니다. 횡단보도 · 맨홀 자리도 연출이다.")
D.add(grid("r-fig", "08 인물 조각", "새로 오린 인물 여덟 — 앞모습 · 진입 자세 · 방수조", [(a, b, {}) for a, b, _ in cells(AP.FIG)], 4, "장면 속 인물은 이 여덟을 먼저 쓴다 — 신발과 공기통까지 온전한 판이다", org(AP.FIG), fit="contain"))
D.add(grid("r-figd", "08 인물 조각 · 저녁", "저녁 색 인물 열둘 — 저녁 배경에 얹어도 떠 보이지 않는다", [(a, b, {}) for a, b, _ in cells(AP.FIGD)], 6, "배경이 저녁이면 사람도 저녁 색으로 — 낮 조각을 그대로 얹지 않는다", org(AP.FIGD), fit="contain"))
def walks(sid, title, g, band):
    @D.add
    def f(n, total):
        els = base(n, total, "08 걷기 컷", title); rh = 640 / ((len(g) + 1) // 2)
        for i, (s, nm) in enumerate(g):
            x = 110 + (i % 2) * 860; y = 232 + (i // 2) * rh; h = rh - 14
            els += [D.S("w", x, y, 840, h, WHITE, radius=18, stroke=LINE, sw=2, delay=0.05 * i), D.T("wt", x + 20, y, 190, h, nm, fs=28, color=NAVY, weight=800, valign="middle", lh=1.2, anim="fade", delay=0.05 * i),
                    D.I("wi", x + 214, y + 8, 612, h - 16, AP.t(s), fit="contain", radius=0, anim="wipe", dur=0.8, delay=0.1 * i)]
        els += D.band("b", band, 1)
        return D.slide(sid, els, D.light_bg(n), org(g) + "\n[쓰는 법] 한 줄 그림 한 장을 이미지 요소에 넣고 걷기(walk · sheet)를 켜면 길을 따라 걷는다. 칸 수 - 1 이 sheet 값이다(9칸 → 8, 25칸 → 24). 「구조 · 옆」과 「진입 · 옆」은 원본이 25칸이라 화면에는 아홉 칸만 뽑아 보였다.\n[그림] 「구조 · 옆」은 공기용기의 밝은 자리가 뚫려 있던 것을 메운 판이다(tools/iso-ref/piecefix5.py).\n[지난 판] 5칸 띠 firstin-s-re2 · en2 · re-d2 · en-d2.png.")
walks("r-walk", "걷기 컷 여섯 줄 — 지휘관 · 진압 · 구조 · 진입 · 계단", AP.WALK, "한 줄이 한 사람의 걸음이다 — 이 한 장만 넣으면 길을 따라 걷는다")
walks("r-walkd", "걷기 컷 저녁 다섯 줄 — 저녁 장면에서 걷는 사람", AP.WALKD, "낮 컷과 걸음이 같다 — 시간대만 바꿔 끼운다")
D.add(grid("r-car", "08 차량 · 장비 조각", "차량과 장비 열 — 투명 조각이라 어디든 얹는다", [(a, b, {}) for a, b, _ in cells(AP.CAR)], 5, "장면에 하나씩 더한다 — 구급차 · 의료소 · 이착륙장이 자리를 잡는다", org(AP.CAR) + "\n[그림] 펌프차 · 물탱크 · 이착륙장은 2026-12-26 에 다시 만든 판이다 — 뒤 모서리의 구멍, 조종자 발밑의 도로 조각, 잘린 고깔을 없앴다(tools/iso-ref/piecefix.py). 임시의료소는 오른쪽 아래가 잘려 있던 판(firstin-s-tent-d.png)을 새로 만든 천막으로 바꿨다. 조명 드론은 조명 상자 모서리와 날개 축 둘레의 뚫린 틈을 메웠다(piecefix5.py · 2026-12-27).\n[지난 판] 구급차 · 저녁 firstin-s-amb3-dl.png · amb2-dl.png · 임시의료소 firstin-s-tent3-dl.png(2026-12-28 해설집이 쓰는 판으로 맞춤) · 조명 드론 iso/s-drone2-c.png.", fit="contain"))
g8("r-lens", "확대 · 조명", "확대 그림 넷, 조명이 비춘 자리 다섯, 건물 윗부분 하나", AP.LENS, 5, "작아서 안 보이는 것은 확대 그림으로, 봐야 할 곳은 조명으로 알려 준다", "[쓰는 법] 「조명」 다섯은 저녁 장면 위 같은 자리에 겹치면 그곳만 밝아진다. 건물 윗부분은 드론을 가리는 덮개다.\n[지난 판] 급수 확대 firstin-s-lens-tank.webp(차 몸체가 잘려 물탱크차로 읽히지 않았다) · 사다리 확대 firstin-s-lens-ladder2.jpg · 조명 · 이양 iso/s-lit-hand-h.webp(지휘팀장 빨간 헬멧).")
D.add(grid("r-move", "08 움직이는 조각", "저절로 움직이는 조각 열 — 불 · 연기 · 물 · 드론", [(a, b, dict(dark=any(q in a for q in ("water", "spot", "orbit", "debris")))) for a, b, _ in cells(AP.MOVE)], 5, "그림 위에 얹기만 하면 움직인다 — 한 장에 둘까지만 쓴다",
    org(AP.MOVE) + "\n[앞 판] firstin-s-flamea · smokea · sup1 · mon · orbit · orbit2 · orbit3.webp 는 고치기 전 판이라 화면에 싣지 않았다.\n[그림] 급수 호스 ① 원본 firstin-s-sup2.webp 는 나무 뒤로 지나가게 가운데를 지운 판이라, 지우지 않은 판을 따로 만들었다. 드론 영상 화면은 비어 있던 가운데 다리를 채웠다(tools/iso-ref/piecefix3.py).\n[판단] 「한 장에 둘까지」는 눈이 흩어지지 않게 하려는 내 의견이다.", fit="contain"))
g8("r-new", "새 조각", "새로 들어온 여덟 — 지휘소 · 분류 · 방수 · 불길", AP.NEW, 4, "가장자리가 풀린 그림은 칸 없이 바탕에 바로 놓는다",
   "[들어온 날] 2026-12-26 — 다수사상자 교안(미니어처)과 「실기평가표 해설」에서 새로 만든 것.\n[움직임] 방수조 확대 · 방 전체 불길 · 창문 불길 · 굵은 연기 기둥은 저절로 움직인다. 출동 차량 줄은 영상 firstin-v-follow-b.mp4 의 그림이다.\n[지난 판] 방수조 확대 firstin-s-lens-atk-b.webp(검은 용기) · -v.webp(테 둘린 옛 헬멧) · 출동 차량 줄 firstin-v-follow.jpg.\n[싣지 않은 것] 시민 다섯(iso/mci-civ-*.png)은 가로 82px 로 작아 키우면 흐리다. 저녁 장면의 -c2 판은 63 · 64장과 같은 장면의 색 보정 판이다.", fit="contain")
g8("r-new2", "새 조각 ②", "새로 들어온 여덟 ② — 도착 · 현장 · 지휘관", AP.NEW2, 4, "도착하고, 돌아보고, 지시한다 — 도착 장면은 이 판에서 고른다",
   "[들어온 날] 2026-12-26 — 「실기평가표 해설」과 다수사상자 교안(미니어처)에서 새로 만든 것.\n[영상] 차량 도착 · 방면 돌아보기는 영상 firstin-v-follow-arr-sim.mp4 · firstin-v-orbit-sim.mp4 의 그림이다.\n[지난 판] 건물 속 firstin-g-cutz2-n-h-c16h.jpg · 차량 도착 firstin-v-follow-arr.jpg · -b.jpg · 드론 한 바퀴 firstin-v-orbit.jpg · 부축 iso/s-aid-1.png · 들것 iso/s-carry-1.png(움직이는 판이 다음 장에 있다).\n[함께 들어온 것] 진입 · 구조 걷기 12컷 띠(firstin-s-en12 · re12.webp).", fit="contain")
g8("r-new3", "새 조각 ③", "새로 들어온 여덟 ③ — 저절로 움직이는 사람과 드론", AP.NEW3, 4, "움직이는 사람은 한 장에 한 팀만 — 눈이 그 동작을 따라간다",
   "[들어온 날] 2026-12-27 — 「실기평가표 해설」에서 새로 만든 것.\n[움직임] 방수조만 멈춘 그림이고 나머지 일곱은 저절로 움직인다. 들것은 걷기 띠(firstin-s-carry20.webp)를 제자리에서 걷게 만든 판이다 — 길을 따라 걷게 하려면 띠 원본에 걷기(walk · sheet 20)를 켠다. 부축은 2026-12-30 에 크게 새로 그렸다(여섯 컷 · 420×520, tools/iso-ref/aidwalk.py). 멈춘 그림은 iso/s-aid-n1.png.\n[지난 판] 부축 iso/s-aid-w.webp(260×268 — 흐림).\n[그림] 구조대원은 공기용기의 밝은 자리가 뚫려 있던 것을 메운 판이다(tools/iso-ref/piecefix5.py).\n[판단] 「한 장에 한 팀만」은 눈이 흩어지지 않게 하려는 내 의견이다.\n[싣지 않은 것] 전기차 불(firstin-s-evfire.webp)은 가로등 자리를 세로로 비워 둔 판이라 그 장면에서만 맞는다.", fit="contain")
g8("r-new4", "새 조각 ④", "새로 들어온 여덟 ④ — 저녁 배경 넷과 차 · 호스 넷", AP.NEW4, 4, "넓은 판은 오른쪽 끝이 흐려진다 — 글 상자는 그쪽에 둔다",
   "[들어온 날] 2026-12-27 — 「실기평가표 해설」(배경 넷 · 사다리차 · 펌프차 · 호스)과 다수사상자 교안(구급차)이 지금 쓰는 판.\n[그림] 배경 넷은 건물 앞이 보이게 당겨 자른 작은 판이다. 원본은 동네 전체가 보인다. 「골목 어둡게」는 왼쪽 골목 전기차를 어둡게 한 판으로, 전기차 조명을 따로 얹을 때 쓴다.\n[고친 것] 고가사다리차는 바구니 둘레의 나뭇잎 조각과 바퀴 밑 도로 조각을 지운 판이다(tools/iso-ref/piecefix7.py, 원본 firstin-s-aerial.png). 후착 펌프차는 네모나게 잘려 보이던 그림자 끝을 풀었다(원본 firstin-s-late-pump-d.png).\n[확인 필요] 구급차 새 판의 도색이 인천 현행 구급차와 같은지 확인하지 못했다.", fit="contain")
g8("r-new5", "새 조각 ⑤", "새로 들어온 여덟 ⑤ — 교육 · 평가 장면 넷과 물건 · 건물 넷", AP.NEW5, 4, "단계는 사람으로 보여 준다 — 듣는 사람, 앉은 사람, 무전하는 사람",
   "[쓰인 곳] 「실기평가표 해설」 8쪽(교육 · 평가 세 단계)과 10쪽(관찰 방식 · 돌발 상황 · 핵심 · 추첨) — 2026-12-27.\n[만든 도구] tools/firstin-deck/cut/r40_steps.py · r41_evcard.py · town/how3d.py.\n[주의] 전기차 화재는 상황을 알아보게 하는 연출이고 실제 화재를 재현한 그림이 아니다. 추첨 건물 다섯 채(노래방 · 고시원 · 공사장 · 빌라 · 아파트) 가운데 나머지 셋은 「새 조각 ⑦」에 있다.", fit="contain")
g8("r-new6", "새 조각 ⑥", "새로 들어온 여덟 ⑥ — 전기차 화재 대응과 화염 · 수관 · 벽 자국", AP.NEW6, 4, "물을 뿌리고, 덮고, 담근다 — 전기차 대응은 세 단계로 보여 준다",
   "[쓰인 곳] 「실기평가표 해설」 41쪽(선택 상자 · B 결과)과 29 · 43 · 48쪽 — 2026-12-27.\n[만든 도구] tools/firstin-deck/town/evcover3d.py(입체 모형) · cut/r49_burn.py · r50_evops.py · r47_supply.py · r46_scar.py · r45_prone.py.\n[지난 판] 급수 수관 firstin-s-sup2.webp(가운데가 끊겨 보임) · firstin-s-sup5-a.webp · 펌프차 옆모습 firstin-s-pump-side.png(단순한 모형) · 차량 배치 firstin-g-deploy-nw-h-c9h.jpg(둥근 탱크차, 2026-12-28 도착 장면과 같은 차로 바꿈) · 번지는 불 firstin-s-ch-a2.webp · -b2.webp(멈춘 그림).\n[확인 필요] 수조의 물 높이 · 필요 인원은 소방청 지침 원문으로 확인하지 못했다.\n[생김새] 덮개 · 수조는 2024 계양구 긴급구조종합훈련 드론 영상의 실물을 따랐다(검은 팔각 벽 · 모서리 흰 띠 · 흰 새매). 실물의 「인천소방」 자리에 빨간 119 를 넣었다.", fit="contain")
g8("r-new7", "새 조각 ⑦", "새로 들어온 여덟 ⑦ — 가까운 지휘관, 훈련장, 추첨 건물", AP.NEW7, 4, "말할 내용은 가까운 얼굴로, 있는 자리는 층 배치로 보여 준다",
   "[들어온 날] 2026-12-28 — 「실기평가표 해설」이 지금 쓰는 판.\n[쓰는 법] 지휘관 가까이 두 컷은 허리 아래가 부드럽게 끝난다 — 화면 아래나 칸 아래에 붙여 쓴다. 세로 배경은 원본이 2000×2160 이라 화면 한쪽 절반을 채울 때 맞고, 여기서는 가운데만 잘라 보였다.\n[추첨 건물] 빌라 · 고시원은 「새 조각 ⑤」에 있어 이것으로 다섯 채가 모두 실렸다.\n[층 배치] 입체 모형 화면에서 멈춘 그림이고 방 이름표가 그림에 박혀 있다. 방 배치 · 자리 수가 실제 건물과 같은지는 이 교안에서 확인하지 않았다(확인 필요).\n[노래방 글자] 간판 글자는 추첨 건물을 알아보게 하려고 남긴 것이다 — 새로 그리는 장면에는 119 말고 글자를 넣지 않는다.\n[지난 판] 통제석 firstin-floor3d-still-a2 · -b2.jpg, 층 배치 firstin-floor3d-still-a4 · -b4 · -c4.jpg(사람이 뒷모습 그림이던 판).", fit="contain")
g8("r-new8", "새 조각 ⑧", "새로 들어온 여덟 ⑧ — 앉은 사람과 사무용 의자, 통제석 책상", AP.NEW8, 4, "앉은 사람은 의자 다리까지 — 방석 · 등받이 · 바퀴가 보여야 앉은 것으로 읽힌다",
   "[들어온 날] 2026-12-28 — 「실기평가표 해설」 4쪽(입체 평면도)의 통제석 · 평가관실과 같은 사람 · 같은 의자다.\n[복장] 통제석 퍼실리테이터 · 무전요원 = 검정 교관복 + 헤드셋, 평가관 = 주황 기동복. 등판 글자는 「소방 119」.\n[쓰는 법] 모두 투명 조각이다(평가관실 세 자리만 장면 그림). 사람과 의자가 한 장이라 책상 앞에 그대로 놓고, 같은 줄에 앉힐 때는 두 자세를 번갈아 쓴다. 뒷모습은 책상 · 화면이 사람 앞쪽에 오게 놓는다. 옆 · 앞모습은 다음 장에 있다.\n[만든 도구] 의자 · 책상 tools/iso-ref/ochair.py, 사람 tools/iso-ref/people/(온몸 입체 — 어느 방향으로도 다시 그릴 수 있음).\n[지난 판] 앉은 사람 네 장 s-sit-…-a.webp(뒷모습 그림에 의자를 끼운 것, 다리가 없음), 평가관실 firstin-floor3d-still-b3.jpg · -c3.jpg, 앉은 사람 -b.webp(옷 · 얼굴이 단순하던 판).\n[확인 필요] 헤드셋 · 탁상 마이크 · 평가표 자리는 그린 것이다 — 실제 운영 배치와 같은지는 확인하지 않았다.", fit="contain")
g8("r-new9", "새 조각 ⑨", "새로 들어온 여덟 ⑨ — 온몸 입체 인물의 앞 · 뒤 · 옆", AP.NEW9, 4, "앉은 사람도 옆 · 앞이 있다 — 화면 방향에 맞는 쪽을 골라 쓴다",
   "[들어온 날] 2026-12-28 — 「실기평가표 해설」 4쪽에서 끌어 돌려 보는 입체 인물과 같은 모형이다.\n[복장] 평가자 · 평가관 = 주황 · 남색 기동복(등판 「소방 119」, 오른팔 태극기, 왼팔 소방마크), 통제석 = 검정 교관복 + 헤드셋.\n[쓰는 법] 모두 투명 조각이다. 같은 장면에서는 카메라 방향이 같은 것끼리 쓴다(옆모습 옆에 뒷모습을 섞지 않는다). 새 방향 · 자세가 필요하면 tools/iso-ref/people/isoman.py 의 방위 · 높이만 바꿔 다시 그린다(크레딧 없음).\n[얼굴 · 옷감] 2026-12-28 새 판 — Codex $imagegen 으로 네 방향을 그려 입체 모형에 입혔다(천 주름 · 주머니 · 지퍼 · 소매 마크까지). 특정인을 닮지 않은 얼굴이다.\n[지난 판] 사람 여덟 장 -a.webp(색만 칠한 단순한 판).\n[확인 필요] 교관복 소매 · 가슴 표지가 실물과 같은지는 대조하지 못했다.", fit="contain")
g8("r-new10", "새 조각 ⑩", "새로 들어온 여덟 ⑩ — 옆모습 차 · 무전기 · 위험 요소", AP.NEW10, 4, "길을 따라 달리는 차는 옆모습으로 — 바퀴가 길에 닿아야 운행하는 것으로 보인다",
   "[들어온 날] 2026-12-28 — 「실기평가표 해설」 10 · 15 · 22 · 36 · 40 · 42 · 44 · 53 · 54쪽에 쓴 것이다.\n[쓰는 법] 옆모습 차는 가로 길 위를 달리는 장면에만 쓴다. 요소에 wheels(바퀴 자리 · 반지름)를 주면 간 거리만큼 바퀴가 구른다. 비스듬히 내려다본 장면에는 지금까지의 차 조각을 쓴다(섞지 않는다). 무전기는 눕히지 않고 세워서 살짝만 기울인다.\n[위험 요소] LP가스 용기(붉은 불꽃 표지) · 전봇대 변압기(노란 감전 표지) · 벽 균열 · 외장재 낙하.\n[확인 필요] 구급차 옆문의 금색 새매 마크 모양은 실물 차와 대조하지 못했다.\n[그림] Codex $imagegen 생성, 바탕 떼기 tools/firstin-deck/cut/r61_side.py")
g8("r-new11", "새 조각 ⑪", "새로 들어온 여덟 ⑪ — 말 한마디를 한 장면으로 줄인 작은 그림", AP.NEW11, 4, "작은 칸에는 물건 둘까지 — 무엇이 무엇에 이어지는지만 보여 준다",
   "[들어온 날] 2026-12-28 — 「실기평가표 해설」 7점 지표를 장면으로 만든 다섯(17쪽에는 지금 아이콘 50종을 쓴다)과 22쪽(도착한 뒤 불 · 연기가 도는 장면).\n[쓰는 법] 앞의 다섯은 690×246 무대 그림이라 가로로 긴 낮은 칸(화면에서 230×82)에 맞는다. 도착 장면은 영상 firstin-v-arrloop-sim.mp4(6초 되풀이, 이름표 없음)의 그림이다.\n[만든 도구] 단말기 · 소화전 · 무전기 tools/firstin-deck/town/indic3d.py(입체 모형, 크레딧 없음), 조합 cut/r67_stage.py(지난 판 -a 는 r66_indic.py), 도착 되풀이 town/arr_post.py(NOTAG=1, 399~579).\n[주의] 단말기 지도와 드론 화면은 꾸민 그림이다(실제 프로그램 화면이 아님).", fit="contain")
g8("r-new12", "새 조각 ⑫", "새로 들어온 여덟 ⑫ — 크기를 맞춘 지표 그림", AP.NEW12, 4, "크기 · 바닥선 · 밀도를 하나로 맞추면 그림 여러 개가 한 벌로 보인다",
   "[강의] 지표 열세 개를 장면으로 만든 판이다. 「실기평가표 해설」 17쪽은 더 작은 칸이라 「소방 그림 — 아이콘 50종」으로 바꿨고(2026-12-28 사용자 결정), 이 장면판은 큰 칸에 쓴다. 새 조각 ⑪의 앞 다섯과 같은 기준: 같은 남회색 무대, 사람은 상반신으로 크게, 차와 건물은 같은 바닥선.\n[기준] 화면 230×82 칸의 세 배(690×246), 5점 지표는 231×70. 경찰차 도색은 뜻을 알아보게 단순화한 것으로 실물 규격은 확인 필요.\n[그림] tools/firstin-deck/cut/r67_stage.py · r67_patrol.py · town/indic3d.py(갈림길 표지)", fit="contain")
g8("r-new13", "새 조각 ⑬", "새로 들어온 여덟 ⑬ — 새매 마크를 공식 도안으로 바꾼 사람들", AP.NEW13, 4, "소방새매 마크는 헬멧 앞쪽에만 — 날개 · 육각형 · 횃불 · 관창까지 도안 그대로",
   more="[원본] 「실기평가표 해설」 17 · 44 · 49쪽. 마크는 media/ref-logo/fire-symbol.png 를 금속 부조로 만들어 입힌 것(firstin-deck/cut/r74_emblem.py). 뒷모습에는 넣지 않는다.\n[상징 그림] 두 지휘관이 무전기를 건네는 그림은 지휘권이 넘어간다는 뜻을 나타낸 상징 그림이다. 실제 이양 절차에 무전기를 건네는 순서가 있는지는 확인 필요.", fit="contain")
g8("r-new14", "새 조각 ⑭", "새로 들어온 여덟 ⑭ — 직무마다 다른 헬멧과 손에 든 것", AP.NEW14, 4, "헬멧 색과 손에 든 것만 봐도 누구인지 읽힌다",
   more="[들어온 날] 2026-12-29 정기 8회차 — 「소방 그림 — 아이콘 50종」의 인물 26 · 27 · 28 · 30번과 「실기평가표 해설」의 교신 연습 · 지휘권 이양 · 구조 장이 지금 쓰는 판이다.\n[쓰는 법] 구급대원 얼굴만 네모 그림이고 나머지는 투명 조각이다. 교신 대원 셋은 양옆이 부드럽게 끝나므로 화면이나 칸의 가장자리에 붙이지 않는다. 온몸 지휘관 둘은 저녁 색이라 저녁 배경에 얹는다.\n[크기] 가리키는 지휘관은 원본이 212×325 로 작다 — 화면에서 300 높이를 넘기지 않는다.\n[색] 지휘관 파랑 · 진압대원 검정 · 구조대원 빨강 · 구급대원 흰 헬멧은 이 교안의 기준이다. 우리 지역 실물과의 대조는 확인 필요.", fit="contain")
g8("r-new15", "장면 카드 ①", "장면 카드 여덟 ① — 진입 · 방수 · 대기", AP.NEW15, 4, "카드 한 장에는 행동 하나 — 멀리서도 무엇을 하는지 읽힌다",
   more="[들어온 날] 2026-12-29 정기 9회차 — 「실기평가표 해설」의 25~59쪽이 칸마다 쓰는 장면 그림(firstin-s-dx-*) 가운데 여덟이다. 같은 장면이 칸 모양마다 따로 있다(이름 끝 -ia 는 가로로 넓은 칸, -ja · -ga 는 보통 칸, -kba 는 세로 칸).\n[쓰는 법] 크기에 맞는 판을 고르고, 작은 판을 늘려 쓰지 않는다. 문 여는 방법과 백드래프트는 해설집 28쪽의 가정(창이 닫힌 방)에서 그린 교육용 장면이다. 대기 1 · 2단계의 뜻은 해설집 35쪽과 같다(1단계 현장 100여 m 앞, 2단계 자원대기소).\n[주의] 실제 현장 사진이 아니고 축척도 맞지 않는다.")
g8("r-new16", "장면 카드 ②", "장면 카드 여덟 ② — 위험 요소와 사람", AP.NEW16, 4, "위험은 물건을 크게, 구조는 사람을 크게 — 볼 것이 칸의 주인공이다",
   more="[들어온 날] 2026-12-29 정기 9회차 — 「실기평가표 해설」의 위험성 평가 · 안전관리 · 인명구조 장이 쓰는 장면 그림이다.\n[쓰는 법] 위험 넷(차 · 벽 · 외장재 · 가스)은 한 줄에 나란히, 사람 셋은 따로 묶는다. 쓰러진 대원 · 옥상 구조대상자는 상황을 알리는 데만 쓰고 크게 키우지 않는다.\n[주의] 교육용 가상 장면이다.")
g8("r-fac1", "공장 화재 ①", "공장 화재 여덟 ① — 도착부터 초진까지 한 현장", AP.FAC1, 4, "공격에서 방어로 — 지붕이 뚫리고 벽이 무너지는 차례를 같은 공장으로 보여 준다",
   more="[바뀐 판] 2026-12-30 정기 11회차 — 그 교안이 공장을 낡고 그을린 모습으로 고쳐, 지금 쓰는 판(ask-d · atk-e-b · crit-e-b · col-m-b)으로 맞췄다. 지난 판은 같은 이름의 -c · -a.\n[들어온 날] 2026-12-30 정기 10회차 — 「실기평가표 해설 (지휘대장)」이 쓰는 샌드위치 패널 공장 화재 현장이다. 첫 칸은 그린 그림이고 나머지 일곱은 Blender 로 지은 입체 현장(tools/command-deck/)을 찍은 장면이라 질감이 조금 다르다 — 한 장에 섞지 않는다.\n[움직이는 판] 같은 이름의 영상 command-v-*.mp4 가 있다(atk · crit · col · def · in · area · cho).\n[주의] 교육용 가상 장면이다. 실제 공장 · 실제 화재가 아니다.")
g8("r-fac2", "공장 화재 ②", "공장 화재 여덟 ② — 지휘대장이 하는 일", AP.FAC2, 4, "말하는 장면, 모이는 장면, 자리 배치 — 지시할 일에 맞춰 고른다",
   more="[들어온 날] 2026-12-30 정기 10회차 — 「실기평가표 해설 (지휘대장)」의 칸 그림(command-s-*)이다. 파란 헬멧 = 지휘관, 빨간 헬멧 = 구조대원, 검정 헬멧 = 진압대원, 노란 안전모 = 공장 작업자.\n[주의] 상황판 글씨와 열화상 색은 예시 화면이다. 자원대기소 · 임시의료소의 크기와 차량 수는 이 그림을 근거로 삼지 않는다.")
g8("r-fac3", "공장 화재 ③", "공장 화재 여덟 ③ — 출동부터 잔불 확인까지", AP.FAC3, 4, "사람이 크게 보이는 장면은 여기서 고른다 — 앞의 열여섯은 현장 전체를 볼 때 쓴다",
   more="[지난 판] 2027-01-01 확인 — 「선발대 출동」은 그 교안이 이제 쓰지 않는다. 새로 만들 때는 「공장 화재 ⑤ · ⑥」 장의 그림을 먼저 본다.\n[들어온 날] 2026-12-30 정기 11회차 — 「실기평가표 해설 (지휘대장)」의 14쪽 여섯 국면(command-s6-*)과 진행 순서 장(command-ag-*)이 쓰는 그림이다. ChatGPT 로 그린 장면이라 앞의 두 장(Blender 로 지은 현장)과 질감이 다르다 — 한 장에 섞지 않는다.\n[크기] 여섯 국면은 819×636, 회의 · 휴식은 822×750 — 화면 절반보다 크게 늘리지 않는다.\n[주의] 교육용 가상 장면이다. 회의 천막 · 화면 · 상황판의 모양은 예시이고 인천 보유품과의 대조는 확인 필요.")
g8("r-fac4", "공장 화재 ④", "공장 화재 여덟 ④ — 가는 길과 드론이 본 현장", AP.FAC4, 4, "가는 길에는 연기를, 도착해서는 사람을 본다 — 볼 것이 바뀌는 차례대로 고른다",
   more="[지난 판] 2027-01-01 확인 — 「출동 행렬」 둘을 뺀 여섯은 그 교안이 이제 쓰지 않는다. 새로 만들 때는 「공장 화재 ⑤ · ⑥」 장의 그림을 먼저 본다.\n[들어온 날] 2026-12-31 정기 12회차 — 「실기평가표 해설 (지휘대장)」의 출동 영상(command-v-go)과 상황 영상(command-v-now)이 쓰는 그림이다. 같은 이름의 mp4 가 있으면 움직이는 판이다.\n[쓰는 법] 드론 화면 「막힌 입구」의 이름표 둘은 그림 안에 들어 있다. 골목 두 장(불이 커진 골목 · 방수 시작)은 같은 자리에서 본 앞뒤 장면이라 이어서 쓴다.\n[주의] 교육용 가상 화재다.")
g8("r-fac5", "공장 화재 ⑤", "공장 화재 여덟 ⑤ — 지휘관을 가까이 본 새 그림", AP.FAC5, 4, "출동, 인계, 무전, 지시 — 지휘대장이 하는 차례대로 이어 쓴다",
   more="[들어온 날] 2027-01-01 정기 14회차 — 「실기평가표 해설 (지휘대장)」이 17~27쪽에서 지금 쓰는 그림이다. 비에 젖은 바닥과 해 질 녘 하늘, 파란 지붕 창고가 모든 장면에 이어진다.\n[쓰는 법] 다음 장(대원 여덟)과 같은 화풍이라 한 장에 섞어도 된다. 앞의 네 장(공장 화재 ① ~ ④)과는 공장 모습과 질감이 달라 섞지 않는다.\n[움직이는 판] 출동 행렬(command-v-enroute-a)과 어깨너머(command-v-strat-b)는 같은 이름의 mp4 가 있다.\n[주의] 교육용 가상 장면이다. 상황판과 도면의 그림은 예시다.", fit="contain")
g8("r-fac6", "공장 화재 ⑥", "공장 화재 여덟 ⑥ — 대원이 하는 일을 가까이 본 새 그림", AP.FAC6, 4, "안전 확인에서 통제선까지 — 한 칸에 할 일 하나만 보인다",
   more="[들어온 날] 2027-01-01 정기 14회차 — 「실기평가표 해설 (지휘대장)」의 25쪽(전략 셋), 27쪽(우선순위), 29쪽(통제선)이 지금 쓰는 그림이다.\n[말] 그 교안에서 장비 서로 확인 = 대원안전, 작업자 구조 = 인명구조, 남은 불 끄기 = 사고안정화, 배수구 막기 = 환경보호의 예다. 병행전략은 불난 건물은 공격, 옆 건물은 방어하는 장면이다.\n[크기] 같은 장면의 세로판(끝이 p-a)이 전략 셋에는 따로 있다. 세로 칸에는 가로판을 자르지 말고 그것을 쓴다.\n[주의] 교육용 가상 장면이다. 배수구를 막는 흰 재료의 이름과 실제 보유 장비는 확인 필요.", fit="contain")
@D.add
def r_fac7(n, total):      # 정기 15회차(2027-01-01)
    els = base(n, total, "08 공장 화재 ⑦", "한 현장에서 하나씩 비춘다 — 전체 한 장, 확대 다섯 장"); cw, ch, g = 553.3, 306, 20
    for i, (s, nm) in enumerate(AP.FAC7): els += pic("g", 110 + (i % 3) * (cw + g), 232 + (i // 3) * (ch + g), cw, ch, AP.t(s), nm, delay=0.05 * i, fit="cover")
    els += D.band("b", "전체를 먼저 보여 주고 한 곳만 밝힌다 — 나머지는 어둡게 두면 볼 곳이 저절로 정해진다", 1)
    return D.slide("r-fac7", els, D.light_bg(n), org(AP.FAC7) + "\n[들어온 날] 2027-01-01 정기 15회차 — 「실기평가표 해설 (지휘대장)」 13쪽이 지표 다섯을 한 현장에 모아 놓고 클릭마다 한 자리로 들어가는 그림이다.\n[움직이는 판] 같은 이름의 mp4 가 있다. 전체에서 그 자리로 들어갔다가 다음 클릭에 물러난다.\n[말] 칸 이름은 지표 이름을 짧게 줄인 말이다. 정식 이름은 그 교안 13쪽 노트를 따른다.\n[주의] 교육용 가상 장면이다. 천막 · 상황판 · 장비 깔개의 모양은 예시이고 실제 보유품과의 대조는 확인 필요.")
@D.add
def r_facv(n, total):      # 정기 15회차(2027-01-01)
    els = base(n, total, "08 공장 화재 영상", "공장 화재 영상 여섯 — 도착에서 통제까지 이어진다"); cw, ch, g = 553.3, 306, 20
    for i, (s, nm) in enumerate(AP.FACV): els += vid("v", 110 + (i % 3) * (cw + g), 232 + (i // 3) * (ch + g), cw, ch, s, nm, i)
    els += D.band("b", "넓게 보여 준 뒤 사람 곁으로 들어간다 — 어디인지 알고 나서 무엇을 하는지 본다", 1)
    return D.slide("r-facv", els, D.light_bg(n), T8 + " · ".join("%s = %s" % (b, a) for a, b in AP.FACV) + "\n[쓰는 곳] 「실기평가표 해설 (지휘대장)」의 도착 · 전략 · 우선순위 · 통제선 장. 「작업자를 데리고 나오기」는 12쪽 바탕 영상(원래 파일 command-v-pass-d.mp4, 왼쪽 절반은 글 자리로 비어 있음)에서 사람 둘레만 오린 것이다.\n[지난 판] 「출동 행렬」(command-v-enroute-a)은 2027-01-02 정기 17회차에 뺐다 — 출동 장면은 다음 장에서 고른다.\n[들어온 날] 2027-01-01 정기 15회차. 이 장은 보기용이라 작게 줄인 판이 처음부터 끝까지 되풀이된다. 교안에 쓸 때는 media 의 원래 파일을 쓴다(앞부분은 한 번, 마지막 장면만 되풀이하는 것이 있다).\n[주의] 드론 한 바퀴는 방면을 이해시키려는 설명 화면이다. 통제선의 크기와 거리는 보기 쉽게 그린 예이며 규정 거리가 아니다. 모두 교육용 가상 장면이다. 소리 없음.")
@D.add
def r_town(n, total):      # 정기 16회차(2027-01-02)
    els = base(n, total, "08 공장 화재 출동 길", "출동 길 여섯 — 하늘에서 시작해 차 안을 거쳐 현장에 닿는다"); cw, ch, g = 553.3, 306, 20
    for i, (s, nm) in enumerate(AP.TOWN): els += vid("v", 110 + (i % 3) * (cw + g), 232 + (i // 3) * (ch + g), cw, ch, s, nm, i)
    els += D.band("b", "연기 기둥을 길 끝에 계속 둔다 — 화면이 바뀌어도 어디로 가는지 잊지 않는다", 1)
    return D.slide("r-town", els, D.light_bg(n), T8 + " · ".join("%s = %s" % (b, a) for a, b in AP.TOWN) + "\n[쓰는 곳] 「실기평가표 해설 (지휘대장)」 17 · 18쪽. 지난 판 출동 행렬(command-v-enroute-a)은 그 교안이 이제 쓰지 않는다 — 출동 장면은 이 장에서 고른다.\n[들어온 날] 2027-01-02 정기 16회차. 이 장은 보기용이라 작게 줄인 판이 되풀이된다. 교안에 쓸 때는 media 의 원래 파일을 쓴다. 같은 이름의 webp 는 멈춘 그림이다.\n[그림 속 표시] 길 위의 주황 띠는 가는 길을 알려 주는 표시이고 실제 도로에는 없다.\n[주의] 교육용 가상 동네다. 계기판 · 무전기 · 단말기의 모양은 예시이고 실제 지휘차와의 대조는 확인 필요. 소리 없음.")
g8("r-sim", "움직이는 불 · 연기", "움직이는 불 · 연기 여덟 — 배경 위에 얹어 쓴다", AP.SIM, 4, "불은 크기로 가른다 — 작은 불, 거실 불, 방 전체 차례로 놓으면 번진 것이 읽힌다",
   more="[들어온 날] 2026-12-31 정기 12회차 — 「실기평가표 해설 (선착대장)」이 오늘 불 · 연기를 모두 이 판으로 바꿨다.\n[쓰는 법] 앞의 다섯은 투명 조각이다. 「전기차 불」은 차까지 든 투명 조각, 「확대」와 「창 불 · 가까이」는 배경까지 든 그림이다. 거실 불 · 방 전체는 단면 그림의 3층 방 모양에 맞춘 기울기라 다른 방에는 그대로 맞지 않는다. 「창 불 · 가까이」만 멈춘 그림이다.\n[주의] 불의 세기나 연기 색으로 연소 단계를 판단하는 자료로 쓰지 않는다 — 교육용 그림이다.")
@D.add
def r_tall(n, total):      # 2026-12-28 사용자 요청 — 세로 배경 넷
    els = base(n, total, "08 세로 배경", "세로 배경 넷 — 화면 한쪽 절반을 그대로 채운다"); cw, g = 410, 20
    for i, (s, nm, tx) in enumerate(AP.TALL):
        x = 110 + i * (cw + g)
        els += [D.S("cd", x, 232, cw, 630, WHITE, radius=18, stroke=LINE, sw=2, anim="rise"), D.I("im", x + 10, 242, cw - 20, 421, AP.t(s), fit="cover", radius=10, anim="zoom", dur=0.6),
                D.T("nm", x + 10, 676, cw - 20, 52, nm, fs=34, color=NAVY, weight=800, align="center", valign="middle", lh=1.2), D.T("tx", x + 10, 736, cw - 20, 100, tx, fs=28, color=INK, align="center", lh=1.4)]
    els += D.band("b", "그림 반, 글 반 — 가로 그림을 억지로 자르지 말고 세로 판을 쓴다", 1)
    return D.slide("r-tall", els, D.light_bg(n), "[클릭 1] 결론.\n" + org([x[:2] for x in AP.TALL]) + "\n[크기] 원본은 네 장 모두 2000×2160 — 발표 화면(1920×1080)의 오른쪽이나 왼쪽 절반(960×1080 안팎)에 맞는다. 다섯째 세로 배경 「인원점검」(firstin-g-ex-safety.jpg)은 「새 조각 ⑦」에 있다.\n[쓰인 곳] 「실기평가표 해설」의 예시 답안 장(2026-12-28 기준 36 · 38 · 40 · 47쪽).\n[지난 판] 방수 = firstin-g-ex-assign.jpg.\n[주의] 저녁 장면이라 낮 배경 장과 섞지 않는다.")
@D.add
def r_tall2(n, total):      # 정기 8회차(2026-12-29) — 세로 배경 셋 더
    els = base(n, total, "08 세로 배경 ②", "세로 배경 셋 더 — 층별 단면 · 2차 위험 · 인수인계"); cw, g = 553, 20
    for i, (s, nm, tx) in enumerate(AP.TALL2):
        x = 110 + i * (cw + g)
        els += [D.S("cd", x, 232, cw, 630, WHITE, radius=18, stroke=LINE, sw=2, anim="rise"), D.I("im", x + 10, 242, cw - 20, 421, AP.t(s), fit="cover", radius=10, anim="zoom", dur=0.6),
                D.T("nm", x + 10, 676, cw - 20, 52, nm, fs=34, color=NAVY, weight=800, align="center", valign="middle", lh=1.2), D.T("tx", x + 10, 736, cw - 20, 100, tx, fs=28, color=INK, align="center", lh=1.4)]
    els += D.band("b", "한 층에 한 일만 보이면 우선순위를 말하기 쉽다", 1)
    return D.slide("r-tall2", els, D.light_bg(n), "[클릭 1] 결론.\n" + org([x[:2] for x in AP.TALL2]) + "\n[크기] 층별 단면 · 2차 위험은 2000×2160, 인수인계는 1600×1727. 여기서는 가운데만 잘라 보였다 — 원본은 위아래가 더 있다.\n[쓰인 곳] 「실기평가표 해설」의 전술 우선순위 · 위험성 평가 · 지휘권 이양 장.\n[주의] 저녁 장면이라 낮 배경 장과 섞지 않는다. 층마다 벌어지는 일은 교육용 가상 장면이다.")

@D.add
def r_roomd(n, total):      # 2026-12-28 사용자 요청 — 어두운 바탕 실내 둘
    els = base(n, total, "08 실내 · 어두운 바탕", "어두운 화면에는 어두운 바탕 판을 쓴다 — 평가실과 상황실")
    for i, (s, nm) in enumerate(AP.ROOMD):
        x = 110 + i * 860
        els += [D.S("cd", x, 236, 840, 606, WHITE, radius=18, stroke=LINE, sw=2, anim="rise"), D.I("im", x + 10, 246, 820, 476, AP.t(s), fit="cover", radius=10, anim="zoom", dur=0.6),
                D.T("nm", x + 10, 746, 820, 72, nm, fs=38, color=NAVY, weight=800, align="center", valign="middle", lh=1.2)]
    els += D.band("b", "저녁 배경 교안에 밝은 판을 얹으면 네모가 떠 보인다 — 바탕색부터 맞춘다", 1)
    return D.slide("r-roomd", els, D.light_bg(n), "[클릭 1] 결론.\n" + org([x[:2] for x in AP.ROOMD]) + "\n[크기] 평가실 3344×1882 · 상황실 3120×1810. 여기서는 평가실의 양옆 빈 바탕만 조금 덜어 보였다.\n[밝은 판] 평가실 firstin-g-evalroom3.jpg · 상황실 firstin-g-control3.jpg — 이 구획 앞쪽 「평가실」 · 「실내 배경」 장에 있다.\n[쓰인 곳] 「실기평가표 해설」(2026-12-28 기준 평가실 5 · 9 · 51 · 53 · 54쪽, 상황실 39쪽). 52쪽은 다른 평가실 판(firstin-g-evalroom3-nt.jpg)을 쓴다.\n[확인 필요] 상황실 화면 · 자리 배치는 그림으로 꾸민 것이라 실제 119종합상황실과 다를 수 있다.")
@D.add
def r_door(n, total):      # 2026-12-27 「실기평가표 해설」 29 · 35 · 43쪽에 새로 들어온 장면
    els = base(n, total, "08 문 개방 · 인계", "문 하나를 여는 장면 — 지키면 진입, 건너뛰면 폭발"); cw, ch, g = 553.3, 306, 20
    c = [("firstin-v-door13-c1.mp4", "문 옆에서 준비"), ("firstin-v-door13-c2.mp4", "조금 열고 쏘고 닫기"), ("firstin-v-door13-c3.mp4", "건너뛰면 — 폭발"), ("firstin-v-door12-c4.mp4", "RIT 가 끌어낸다")]
    for i, (s, nm) in enumerate(c): els += vid("v", 110 + (i % 3) * (cw + g), 232 + (i // 3) * (ch + g), cw, ch, s, nm, i)
    [e.update(py=60) for e in els if e.get("vsrc")]
    els += pic("g", 110 + cw + g, 232 + ch + g, cw, ch, AP.t("iso/s-litter-medic-b.webp"), "들것째 구급대에 인계", fit="contain") + pic("g", 110 + 2 * (cw + g), 232 + ch + g, cw, ch, AP.t("firstin-s-late-tank-f.png"), "후착 물탱크차", fit="contain")
    els += D.band("b", "같은 방에서 지킨 결과와 건너뛴 결과를 나란히 보여 준다", 1)
    return D.slide("r-door", els, D.light_bg(n), T8 + " · ".join("%s = %s" % (b, a) for a, b in c) + " · 들것째 인계 = iso/s-litter-medic-b.webp · 후착 물탱크차 = firstin-s-late-tank-f.png(지난 판 iso/s-late-tank-e.png 은 119 글자가 뭉개져 2026-12-29 에 바꿈).\n[만든 법] 3층 거실 · 복도 단면 위에 불 · 연기 · 대원 조각을 얹어 영상으로 묶었다(tools/firstin-deck/cut/r90_door10.py). 들것째 인계는 cut/r51_litter.py(원본 그림은 사용자 PC 의 Codex).\n[지난 판] firstin-v-door10-c1~c4(2026-12-31 에 해설집이 쓰는 door13 · door12 로 맞춤 — 연기가 위에 깔리고 불이 더 자연스럽다).\n[지난 판] 문 개방 영상 firstin-v-door5-c1~c4(2026-12-30 에 해설집이 쓰는 door10 으로 맞춤 — 대원이 크게 보이고 낮은 자세로 문을 짚으며, 진압대원 헬멧이 실물 기준).\n[지난 판] firstin-v-door3-c1~c4.mp4(2026-12-28 에 해설집이 쓰는 door5 로 맞춤 — 방 안 불이 잦아든 상태, 찬 공기가 들어가고 뜨거운 가스가 나오는 순서, 끌어내는 동작이 더 들어 있다). 소리는 뺐다. 이름표 「뜨거운 가스 · 찬 공기」는 영상 안에 있다.\n[지난 판] 끌어내 들것에 옮기던 장면 firstin-s-drag.webp(2026-12-27 들것 인계로 바꿈).\n[쓰는 곳] 「실기평가표 해설」 28쪽 · 부록 2(문 개방 지시) · 35쪽(후착대 대기) · 43쪽(구조 · 인계).\n[확인 필요] 문을 조금 열고 쏘고 닫는 순서는 가진 자료에 없어 교재 · 표준작전절차와 맞춰 본 뒤 쓴다.")
D.add(grid("r-icon", "08 아이콘", "입체 아이콘 열둘 — 통제단 일곱 반 · 별 · 차량", [(a, b, {}) for a, b, _ in cells(AP.ICON)], 6, "조직도 칸 머리에 하나씩 — 반 이름을 읽기 전에 알아본다", org(AP.ICON) + "\n[그림] 「긴급구조통제단」 교안과 다수사상자 교안에서 만든 것.\n[새로 그림] 일곱 반 아이콘은 2026-12-28 에 「소방 그림 — 아이콘 50종」과 같은 그림체로 새로 그렸다(media/tongje-n-*.png, 480px) — 급수관리반은 물방울에서 소화전으로, 안전관리반은 방패 속 헬멧에서 체크 표시로 바뀌었다. 지난 판: tongje-icp-icon-1~7.png · iso/ic-amb-n.png.", fit="contain"))
D.add(grid("r-menu", "08 메뉴 그림", "앱 메뉴 입체 그림 — 윗줄이 지금 판, 아랫줄이 처음 판", [("ts/art/mini-%s-r.webp" % k, nm, {}) for k, nm in AP.MENU] + [("ts/art/mini-%s-%s.webp" % (k, "b" if k in ("indoor", "note") else "a"), nm, {}) for k, nm in AP.MENU], 10,
    "색은 회색 · 흰색 · 주황 셋뿐 — 그래서 열 개가 한 세트로 보인다", "[그림] taestep/ts/art/mini-*-r.webp(지금 메뉴에 쓰는 판) · mini-*-a · -b.webp(처음 판). 돌아가는 판은 spin-*.webp(한 줄 그림 25칸)로 앱에서만 쓴다.", fit="contain"))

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
    els += pic("im", 110, 232, 560, 640, M + "c-cmdr.jpg", "실제 예 — 1번 그림의 챙 달린 안전모", fit="contain")
    rows = [("헬멧", RED, "챙 달린 미국식 헬멧 · 공사장 안전모. <b>헬멧은 챙 없는 둥근 모양 — 지휘관은 파랑</b>"),
            ("차량", RED, "빨간 미국식 소방차 · 사선 무늬 · 글자 FIRE"),
            ("글자", RED, "119 말고 다른 글자 — 간판 · 이름표 · 번호판 글씨"),
            ("구도", RED, "왼쪽 40% 를 채운 그림, 컷마다 달라진 건물"),
            ("질감", RED, "실사 사진 느낌 · 굵은 외곽선 만화 — 한 세트에 섞지 않는다")]
    els += points("p", 720, 240, 1090, rows, gap=124, fs=28)
    els += D.band("b", "받은 그림도 틀린다 — 1번의 챙 달린 안전모처럼, 넣기 전에 확대해서 본다", 1)
    return D.slide("dont", els, D.light_bg(n), "[실제 예] 받은 7장 가운데 1번 그림의 지휘관은 공사장 안전모처럼 챙이 있고 형광 조각 · 목 가리개가 없다. 색은 파랑이 맞다(2026-12-28 사용자 결정 — 그전에는 청록을 기준으로 삼아 이 그림을 「색이 틀린 예」로 실었다).\n[기준] 사진 레퍼런스 153 · 155장의 금지어.")

@D.add
def s_check(n, total):
    els = base(n, total, "점검표", "넣기 전 여섯 가지 — 하나라도 아니면 넣지 않는다")
    qs = ["차체가 주황인가 — 체크 띠 · 은색 셔터 · 119 · 앞문 로고", "대원: 황갈색 방화복 + 형광연두 띠 + 검정 헬멧 + 공기통", "지휘관: 파란 헬멧 + 형광주황 띠<br>— 한 명, 인수인계 컷만 두 명",
          "119 · 인천소방 로고 말고 읽히는 글자가 없는가", "왼쪽 40% 가 비어 있는가", "앞 컷과 건물 · 카메라 · 그림체가 같은가"]
    for i, q in enumerate(qs):
        x = 110 + (i % 2) * 865; y = 240 + (i // 2) * 208
        els += [D.S("q", x, y, 835, 180, WHITE, radius=18, stroke=LINE, sw=2, anim="rise", delay=0.07 * i),
                D.T("qn", x + 28, y + 30, 110, 120, "%d" % (i + 1), fs=84, color=ORG, weight=800, lh=1.0, valign="middle", anim="fade", delay=0.07 * i),
                D.T("qt", x + 140, y + 20, 670, 140, q, fs=30, color=NAVY, weight=700, lh=1.3, valign="middle", anim="fade", delay=0.07 * i)]
    els += D.band("b", "점검은 100% 로 확대해서 — 헬멧 색 · 띠 색 · 글자는 줄여 보면 놓친다", 1)
    return D.slide("check", els, D.light_bg(n), "[근거] codex-image 스킬 3장 품질 점검표 + 사진 레퍼런스의 그림 기준.\n[로고] 그림을 받을 때는 119 말고 글자가 없어야 한다. 인천소방 로고는 받은 뒤 앞문에 얹는다(3쪽 글자 기준, 2027-01-01 사용자 지시).")

@D.add
def s_next(n, total):
    done = sum(have(k) for k, *_ in ALL_WAIT); left = len(ALL_WAIT) - done
    els = base(n, total, "받은 것 · 확인 범위", (("품목 그림 %d컷을 모두 받았다 — 남은 것은 실물 확인 네 가지" % (done + len(ALL_V2)) if all(have(k) for k, *_ in ALL_V2) else "품목 그림 %d컷을 받았고, 차량 34종을 더 채우는 중이다" % done)) if not left else "품목 그림 %d컷 가운데 %d컷이 남았다" % (len(ALL_WAIT), left))
    rows = [("장면", GRN, "화재 7장 + 다수사상자 4장, 거기서 오려 낸 차량 · 인물 · 소품"),
            ("품목", GRN, "차량 8 · 인물 8 · 드론 18 · 구급 8 = %d컷 (받은 것 %d컷)" % (len(ALL_WAIT), done)),
            ("더한 차량", GRN, "사진 레퍼런스에서 옮긴 차량 %d종 (받은 것 %d종)" % (len(ALL_V2), sum(have(k) for k, *_ in ALL_V2))),
            ("확인 필요", RED, "지휘차 색 · 지휘관 띠 근거 · 체크 띠 규격 · 구급차 현행 도색"),
            ("근거", NAVY, "색 · 표기 · 복장은 「소방 그림 — 차량 · 복장 · 헬멧 네 방향 도감」을 따른다")]
    els += points("p", 110, 250, 1100, rows, gap=124, fs=28)
    els += pic("im", 1250, 250, 560, 600, M + "scene-overhaul-h.jpg", "6컷 — 진화 · 정리", px=100, zoom=1.9, py=70)
    els += D.band("b", ("그림은 갖췄다" if all(have(k) for k, *_ in ALL_V2) else "그림은 자료일 뿐이다") + " — 색 · 규격은 실물과 사진 레퍼런스로 확인한 뒤 근거로 쓴다", 1)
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
          "- 인물: 챙 없는 둥근 헬멧, 지휘관 파랑(#2B7FC9 — 청록 아님) · 진압 검정 · 구조 빨강 · 구급 흰색. 방화복 황갈색, 띠는 지휘관 형광주황 · 대원 형광연두",
          "- 기동복: 주황 + 남색(칼라 · 어깨 · 옆판 · 소매 끝), 오른팔 태극기, 왼팔 소방 엠블럼. 이름표는 읽히지 않게",
          "- 드론: 기준 사진의 생김새(팔 · 다리 · 카메라 자리)를 따랐는가, 제조사 로고 · 글자 없음, 장면 컷에서는 창문 한 칸보다 작게",
          "- 구급: 구급차는 형광연두 + 흰색(주황 아님), 구급대원은 흰 헬멧 + 주황 · 남색 상의. 분류표 · 깔개에 글자 없음, 깔개 색 순서 빨강 · 노랑 · 초록 · 검정",
          "- 품목 그림은 대상 하나만, 장면 컷(key 가 d-s- 로 시작)은 왼쪽 40% 가 비어 있고 건물이 기준 그림과 같은가", ""]
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "codex-지시문.md"), "w", encoding="utf-8").write("\n".join(L))

def codex_v2_md():
    """차량 34종만 따로 — 이 묶음은 차체 색이 저마다 달라 KOREA(주황 고정) 문장을 쓰지 않는다"""
    L = ["# 입체 미니어처 그림체 — 소방차 34종 (Codex $imagegen)", "",
         "이 파일은 `tools/iso-ref/gen.py` 가 만든다. 사용자 PC 의 Claude Code 가 읽고 그대로 실행한다. 사용자에게 되묻지 않고 끝까지 한다.", "",
         "## 할 일",
         "1. 작업 폴더: `내 PC 다운로드 폴더\\iso-ref-v2` (없으면 만든다). 이미 `obj-<key>.png` 가 있는 품목은 건너뛴다(중간에 끊겨도 이어서 할 수 있게).",
         "2. 그림체 기준 그림을 받는다: `%smedia/iso/scene-sizeup.jpg` → `style.jpg`" % PAGES,
         "3. 표의 기준 사진을 `ref-<key>.jpg` 로 받는다. 받은 파일이 그림인지(크기 · 열림) 확인한다.",
         "4. 품목마다 `codex exec` 를 한 번씩 돌린다. 옵션 이름은 `codex exec --help` 로 먼저 확인한다.",
         "   - 첨부 순서: ① `style.jpg`(그림체만 참고) ② `ref-<key>.jpg`(차의 모양 · 색)",
         "   - 프롬프트 = [공통] + `Subject: <그릴 것>`",
         "   - 결과는 `obj-<key>.png` (16:9, 1536x864 이상)로 작업 폴더에 저장하게 한다.",
         "5. **먼저 `v2-wildfire` · `v2-smoke` · `v2-moto` 3장만 만들어** 아래 점검을 통과하는지 본다. 통과하면 나머지를 돌린다. 사용량 한도에 걸리면 멈추고 어디까지 했는지 알린다.",
         "6. 한 장씩 열어 점검하고, 틀리면 그 부분만 다시 시킨다(품목마다 최대 3번). 세 번에도 안 되면 그 품목을 따로 적는다.",
         "7. 끝나면 34장을 `iso-ref-v2.zip` 하나로 묶고, 파일 경로와 품목별 점검 결과를 알려 준다. 사용자가 그 zip 을 클라우드 채팅에 올린다.", "",
         "## [공통]", "```", "$imagegen " + STYLE,
         "Image 1 is the STYLE reference only: match its rendering, palette softness, lighting and camera height. Do not copy its building, people or vehicles.",
         "Image 2 is the VEHICLE reference: keep its body shape, proportions, number of axles and wheels, roof equipment and BODY COLOURS. Redraw it as a miniature seen from the high three-quarter front view; do not paste or trace the photo.",
         "Text: only the italic number 119 where the photo has it. Remove every other letter: agency names, slogans, manufacturer logos, licence plate characters (leave the plate blank), and the small numbered dots printed on the photo.",
         "16:9. ONE vehicle only, centered, complete and uncropped, standing on a small cut-out slab of grey asphalt (miniature diorama base). No building, no other vehicles, no people. Plain gradient background. The vehicle fills about 60% of the frame width.", "```", "",
         "## 품목", "", "| key | 이름 | 기준 사진 | 그릴 것 |", "|---|---|---|---|"]
    L += ["| %s | %s | %s | %s |" % (k, n, PAGES + r, d) for k, n, r, d in ALL_V2]
    L += ["", "## 점검(장마다)",
          "- 그림체가 기준 그림과 같은가(등각 · 점토 질감 · 하늘색 바탕 · 외곽선 없음)",
          "- **차체 색이 기준 사진과 같은가** — 노랑 · 형광연두 · 빨강 · 흰색 차를 주황으로 바꾸지 않았는가",
          "- 바퀴 축 수 · 지붕 위 장비 · 문과 셔터 자리가 사진과 같은가",
          "- 119 말고 글자가 없는가(기관 이름 · 제조사 로고 · 번호판 글자 · 사진에 찍힌 작은 번호 점)",
          "- 차가 잘리지 않고, 한 대만 있는가", ""]
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "codex-지시문-차량34.md"), "w", encoding="utf-8").write("\n".join(L))

# 장마다 다시 만든 그림(recrop.py · whole.py)이 있으면 그 장에서만 바꿔 쓴다: iso/s-<장 id>-<원본 이름>.jpg (2026-12-25 흐리거나 잘린 그림)
_slide = D.slide
def slide(sid, els, *a, **k):
    for e in els:
        s = e.get("src") or ""; n = M + "s-%s-%s.jpg" % (sid, os.path.basename(s).rsplit(".", 1)[0]); h_ = n[:-4] + "-hm.jpg"; n = h_ if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "taestep", h_)) else n      # 새 헬멧 판(cuthelm.py)이 있으면 그것
        if s.startswith("media/") and os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "taestep", n)): 
            e["src"] = n; e["fit"] = "cover"; [e.pop(z, 0) for z in ("zoom", "px", "py")]                          # 칸에 맞춰 만든 그림이라 확대하지 않는다
        elif sid in ("d-use", "e-wait", "k-scene") and ("-s-" in s or "firstin-g-" in s): e.pop("zoom", 0); e["px"] = 100        # 장면은 오른쪽 60% — 오른쪽이 잘리지 않게
    return _slide(sid, els, *a, **k)
D.slide = slide

if __name__ == "__main__":
    D.save(audience="교안 · 이미지 제작(본인 · 팀 참고)", folder="레퍼런스")
    import json, sys; sys.path.insert(0, "tools/cmdr-blue"); import blue      # 지휘관 헬멧은 모두 파랑(2026-12-28 사용자 지시)
    _p = "taestep/decks/%s.json" % D.id; _d = json.load(open(_p, encoding="utf-8")); blue.apply(_d["slides"], note=True); json.dump(_d, open(_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sys.path.insert(0, "tools/lite-media"); import lite; lite.apply(D.id)      # 큰 그림은 가벼운 판(…-k)으로(tools/lite-media/map.json)
    import re; _d = json.load(open(_p, encoding="utf-8")); _h = {"fig-crew-c": "fig-crew-c", "objw-p-crew": "objw-p-crew", "objs-p-crew": "objs-p-crew", "s-sec-p-c-handover-u": "s-sec-p-c-handover-u", "s-crew-front-c-g": "s-crew-front-c-g"}; _h.update({"walk4-%d-g" % i: "walk4-%d-g" % i for i in range(9)})
    for _s in _d["slides"]:      # 진압대원 헬멧 실물 기준 판(helm5.py, 2026-12-30)
        _n = set()
        for _e in _s["els"]:
            _b = re.match(r"media/iso/([\w-]+?)(?:-k)?\.(?:png|jpg|webp)$", _e.get("src") or "")
            if _b and _b[1] in _h: _n.add(_e["src"].split("/")[-1]); _e["src"] = "media/iso/%s-h5.webp" % _b[1]
        _u = {(_e.get("src") or "").split("/")[-1] for _e in _s["els"]}; _n |= {k.split("/")[-1] for k, v in AP._H5.items() if AP.t(v).split("/")[-1] in _u}
        if _n: _s["notes"] += "\n[지난 판] 2026-12-30 에 해설집과 같은 새 판으로 맞췄다(진압대원 헬멧은 실물 사진 기준 — 옆면 반사 조각이 앞쪽 사다리꼴 하나 + 뒤쪽 기운 조각 둘). 전에 쓰던 그림: " + " · ".join(sorted(_n)[:9])
    for _s in _d["slides"]:      # 해설집이 새 불 · 연기로 바꾼 판(allpics _FR, 2026-12-31)
        _u = {(_e.get("src") or "").split("/")[-1] for _e in _s["els"]}; _n = {k.split("/")[-1] for k, v in AP._FR.items() if AP.t(v).split("/")[-1] in _u}
        if _n: _s["notes"] += "\n[지난 판] 2026-12-31 에 불 · 연기를 해설집과 같은 새 판으로 맞췄다. 전에 쓰던 그림: " + " · ".join(sorted(_n))
        if any("· 앞 판" in str(_e.get("html") or _e.get("text") or "") for _e in _s["els"]): _s["notes"] += "\n[앞 판] 이름에 「앞 판」이 붙은 불 · 연기는 해설집이 2026-12-31 에 새 판으로 바꾸기 전의 것이다. 새로 만들 때는 「움직이는 불 · 연기 여덟」 장의 판을 쓰고, 한 장면에 두 판을 섞지 않는다."
        if _s["id"] in ("r-new2", "r-new4"): _s["notes"] += "\n[불] 거리 · 단면 배경 그림에는 그을음과 붉은 빛만 있다. 불타는 중인 칸에는 해설집과 같은 자리에 움직이는 불 · 연기를 위에 얹었다(2026-12-31)."
    _u5 = {"media/iso/fig-cmdr-%s-u.webp" % k: "media/iso/fig-cmdr-%s-u5.webp" % k for k in "land leap point-l point rise run1 run2 run3 run4".split()}      # 지휘관 · 구조대원 헬멧 실물 기준 판(helm_blue.py, 2026-12-30)
    _u5.update({"media/iso/t-fig-cmdr-point-l-u.webp": "media/iso/t-fig-cmdr-point-l-u5.webp", "media/iso/t-firstin-s-re02.webp": "media/iso/t-firstin-s-re03.webp", "media/iso/t-firstin-s-re0-d2.webp": "media/iso/t-firstin-s-re0-d3.webp"})
    _u5.update({"media/iso/t-firstin-s-%s.webp" % k: "media/iso/t-firstin-s-%s-u5.webp" % k for k in ("climb-u", "cmdr-hd3-d-u", "cmdr-act3-d-u-k", "cmdr-listen4-u-k")})
    for _s in _d["slides"]:
        _n = set()
        for _e in _s["els"]:
            if _e.get("src") in _u5: _n.add(_e["src"].split("/")[-1]); _e["src"] = _u5[_e["src"]]
        if _n: _s["notes"] += "\n[지난 판] 2026-12-30 에 지휘관(파랑) · 구조대원(빨강) 헬멧의 옆면 반사 조각을 실물 사진 배치(앞쪽 사다리꼴 하나 + 뒤쪽 기운 조각 둘)로 고쳤다. 전에 쓰던 그림: " + " · ".join(sorted(_n))
    for _s in _d["slides"]:      # 비스듬한 뒷모습 진압대원 헬멧을 완전한 검정으로 바꾼 판(helm_black.py, 2026-12-31)
        _n = set()
        for _e in _s["els"] + [v for v in _s.values() if isinstance(v, dict)]:      # 표지 그림은 요소 밖에 있다
            _q = _e.get("src") or ""; _w = "-b8.".join(_q.rsplit(".", 1))
            if _q.startswith("media/iso/") and "-b8." not in _q and os.path.exists("taestep/" + _w): _n.add(_q.split("/")[-1]); _e["src"] = _w
        if _n: _s["notes"] += "\n[지난 판] 2026-12-31 에 비스듬한 뒷모습 진압대원 헬멧을 정뒷모습과 같은 완전한 검정으로 맞췄다. 전에 쓰던 그림: " + " · ".join(sorted(_n)[:9])
    _gl = {"media/iso/" + k for k in ("act2-handover-u-k.webp", "act2-assign-u-k.webp", "act2-check-u.jpg", "act2-sizeup-u.jpg", "scene-handover-h-u-k-b8.webp", "g-handover-h-u-k-b8.webp", "g-assign-h-u-k.webp", "t-firstin-s-lit-hand-w-u.webp")}      # 지휘관 맨손 → 검은 장갑(gloves2.py, 2026-12-31)
    for _s in _d["slides"]:
        _n = set()
        for _e in _s["els"]:
            if _e.get("src") in _gl: _n.add(_e["src"].split("/")[-1]); _e["src"] = "-gl.".join(_e["src"].rsplit(".", 1))
        if _n: _s["notes"] += "\n[지난 판] 2026-12-31 에 맨손이던 지휘관 손을 검은 장갑으로 바꿨다. 전에 쓰던 그림: " + " · ".join(sorted(_n))
    sys.path.insert(0, "tools/iso-ref"); import inclogo; inclogo.apply(_d["slides"]); import logo_iso; logo_iso.apply(_d["slides"])      # 차량 앞문에 인천소방 로고를 넣은 판(inclogo.py, 2027-01-01 사용자 지시)
    json.dump(_d, open(_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); _t = open(_p, encoding="utf-8").read(); _m = sorted(x for x in set(re.findall(r"media/[\w./-]+?\.(?:webp|png|jpg|mp4|svg)", _t)) if not os.path.exists("taestep/" + x))      # 파일이 없는 그림 = 화면의 빈칸(2026-12-29)
    if _m: sys.exit("없는 그림 %d개 — python3 tools/iso-ref/allpics.py 를 먼저 돌린다: %s" % (len(_m), _m[:9]))
    codex_md()
    codex_v2_md()
