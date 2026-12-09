# 기존 교안 「008. 소방 레퍼런스」 2차 보완(2026-12-09 사용자 지시: "기동복 빠져 있다 — 없는 것은 모두 가져와 추가").
# 1차(kw008.py)는 헬멧 · 방화복 반사띠 · 부착 규격 글만 옮겼고, 이번에는 008 의 복장 착용 4방향 · 정복 도식 · 예장계급장 12종 ·
# 근무복 계급장 · 헬멧 원안(청색) · 그림 기준(프롬프트 · 47 AI) 장을 새로 만든다. 그림은 media/ref-008/ 에 복사.
from kw008 import M, G, SRC008, GEN

PHOTO = "실사 · 대조 필요"

def W4(base):
    return [M("%s.webp" % base, "정면"), M("%s-1.webp" % base, "후면"),
            M("%s-2.webp" % base, "좌측면"), M("%s-3.webp" % base, "우측면")]

RANKS = ["소방사시보", "소방사", "소방교", "소방장", "소방위", "소방경",
         "소방령", "소방정", "소방준감", "소방감", "소방정감", "소방총감"]
def DR(a, b): return [M("dress-rank-%d.webp" % (k + 1), RANKS[k]) for k in range(a, b)]

NEW = [
 ("u-act-p", G(id="u-act-wear", name="활동복 착용 — 4방향 · 실사",
   photos=W4("act-long") + [M("act-long-ref.png", "실사"), M("activity-labels.png", "부착물 확대")],
   desc="주황 활동복 상의와 검회색 하의를 입은 모습. 4방향은 생성 시안, 나머지 두 칸은 실사.",
   points=["^왼가슴 금색 새매 자수, 오른가슴 이름표",
           "^왼소매 119 표장, 그 밑 0.5cm 검정 고무 계급장",
           "^등 119 프린트, 하의는 검회색",
           "?반팔 착용 사진은 008 교안에도 없음"])),
 ("u-vest", G(id="u-mob-wear", name="기동복 착용 — 4방향 · 반팔 실사",
   photos=W4("mobile-long") + [M("mobile-short.png", "반팔 실사(남 · 여)")],
   desc="진한 주황 · 군청 기동복을 상하로 입은 모습. 지퍼 여밈 셔츠와 군청 카고 바지.",
   points=["^어깨견장에 자수 계급장",
           "^양가슴 주머니 0.5cm 위 새매 · 이름표",
           "^소매표장 · 태극기장 = 어깨 끝 3cm 아래",
           "?태극기 소매: 008 = 오른소매, 교안 그림 규칙 = 왼팔"],
   check="기동복 태극기장 소매(왼 · 오른) — 복제 규칙 별표 2 와 실물로 확정 · 등 119 크기 · 높이")),
 ("u-duty-p", G(id="u-duty-wear", name="근무복 착용 — 4방향 · 실사",
   photos=W4("duty-long") + [M("duty-long-ref.png", "실사"), M("duty-labels.png", "부착물 확대")],
   desc="연모래색 근무복 셔츠와 검회색 정장 바지를 입은 모습. 넥타이는 군청.",
   points=["^군청 어깨견장에 자수 계급장",
           "^왼가슴 가슴표장, 오른가슴 이름표",
           "^동복은 커프스에 소방표장 자수",
           "~금속 표장 · 이름표 · 자수는 시안에 덜 드러남"])),
 ("u-dress-s", G(id="u-dress-draw", name="정복 상의 — 공식 앞 · 뒤 도식", status="법령 도식 · 확정",
   photos=[M("formal.webp", "별표 1 도식(남 · 여)")],
   desc="소방공무원 복제 규칙 별표 1 에 실린 남성용 · 여성용 정복 상의의 앞면과 뒷면 그림.",
   points=["@복제 규칙 별표 1 「소방복의 형상」 도식",
           "^정복 상의는 검회색, 은색 단추 4개",
           "^남성용 · 여성용 앞면과 뒷면을 나란히 비교",
           "#실물 사진은 앞 장(정복 상의 — 동계 · 여성)"])),
 ("rk-kind", G(id="rk-dress-a", name="예장계급장 12종 ① 소방사시보 ~ 소방경", photos=DR(0, 6),
   desc="정복 양쪽 어깨에 다는 예장계급장. 금색 자수 바탕 위에 금속 계급장.",
   points=["^좁은 쪽이 목을 향하게 단다",
           "^시보 ~ 소방장 = 육각수 1 ~ 4개",
           "^소방위 = 태극 둘레 육각수 6개 문양 1개",
           "^소방경 = 소방위 문양 2개",
           "~생성 시안 — 문양 개수는 별표 4 원본 대조"])),
 ("rk-dress-a", G(id="rk-dress-b", name="예장계급장 12종 ② 소방령 ~ 소방총감", photos=DR(6, 12),
   desc="예장계급장 뒤쪽 6종. 소방준감부터는 준감 문양으로 바뀐다.",
   points=["^소방령 · 소방정 = 소방위 문양 3 · 4개",
           "^소방준감 = 소방위 문양 5개를 오각형으로 둘러 1개",
           "^소방감 ~ 소방총감 = 준감 문양 2 ~ 4개",
           "~생성 시안 — 문양 개수는 별표 4 원본 대조"])),
 ("rk-dress-b", G(id="rk-duty", name="근무복 · 활동복 계급장 — 소방사 ~ 소방정", status=PHOTO,
   photos=[M("rank-junior.png", "소방사 ~ 소방위"), M("rank-mids.png", "소방경 ~ 소방정")],
   desc="검정 바탕에 흰 문양을 놓은 계급장 실사. 육각수 개수로 계급을 읽는다.",
   points=["^활동복: 왼소매 119 표장 밑 검정 고무 계급장(75×27㎜, 흰 문양)",
           "^근무복 · 기동복: 군청 바탕 자수 계급장을 양 어깨 견장에 고리로",
           "^고무 문양 = 금속 규격 80%, 자수 = 90%",
           "#008 교안 첨부 실사 7종"])),
 ("h-wrong", G(id="h-blue", name="지휘관 헬멧 원안 — 청색 · 앞가리개형",
   photos=[M("helmet-blue-front.webp", "정면"), M("helmet-blue-back.webp", "후면"),
           M("helmet-blue-left.webp", "좌측면"), M("helmet-blue-right.webp", "우측면")],
   desc="008 교안이 처음 받은 지휘관 헬멧 원안(청색, 큰 안면렌즈). 지금은 이전 자료로만 둠.",
   points=["^HTML v2 원안 = 청색(로열블루) · 안면렌즈형",
           "^008 은 이후 청록 · 렌즈 없는 형태(앞 장)로 바꿈",
           "@소방청 2021 표는 지휘관 = 청색 — 이 원안 색과 같음",
           "?청색 · 청록 중 기준 확정 필요"])),
 ("h-blue", G(id="h-prompt", name="그림 만들 때 — 헬멧 · 방화복 고정 문장", status="그림 기준 · 확인 필요",
   photos=[M("helmet-teal-front.webp", "지휘관"), M("helmet-black-front.webp", "진압"),
           M("helmet-red-front.webp", "구조"), M("coat-crew.webp", "방화복 · 대원")],
   desc="ChatGPT 로 소방 장면을 그릴 때 처음부터 넣는 영어 문장. 전문은 노트에 있음.",
   points=["^챙 없는 둥근 셸 · 정수리 능선 · 금색 새매(글자 없이)",
           "^직무별 색: 지휘관 청록 · 진압 검정 · 구조 빨강 · 구급 흰색",
           "^방화복 황갈색, 띠는 지휘관 형광주황 · 대원 형광연두",
           "^금지: 챙 달린 미국식 헬멧 · 로열블루 지휘관 헬멧 · 글자 FIRE · 노인 얼굴",
           "^이 장의 그림을 참고 그림으로 함께 첨부"],
   prompt=("Helmet: Korean fire service helmet, NO brim, rounded glossy shell with a raised ridge running front-to-back over the crown and molded ribs, "
           "no visible face visor, gold eagle-wing Korean fire service emblem at the front center (shape only, no readable text), fluorescent yellow-green "
           "reflective strips: one short strip on each side of the emblem at the front, two horizontal strips across the back, three slanted strips on each side, "
           "black side bracket at ear level, tan fabric neck curtain hanging to the shoulders, black chin strap with buckle.\n"
           "Helmet color by role: incident commander = glossy TEAL (sky-blue-leaning teal, not royal blue); fire suppression = glossy black; rescue = glossy red; "
           "driver / community safety / special vehicle crew = fluorescent orange technical-rescue helmet with goggles; EMS = white lightweight safety helmet.\n"
           "Turnout: tan/khaki aramid turnout coat and trousers (identical for every firefighter), wide reflective trim: two bands on each sleeve, one band across "
           "chest and back, one band at the hem, one band below each knee; black SCBA harness, SCBA face mask hanging on the chest, orange right-angle flashlight "
           "on the shoulder strap, black gloves, black fire boots. Reflective bands: fluorescent orange for commanders, fluorescent yellow-green for crew.\n"
           "Avoid: American brimmed helmet, construction hard hat, yellow American turnout gear, royal-blue commander helmet, the word FIRE or any readable text, "
           "logos of real companies, aged or weathered faces."),
   check="지휘관 색(청록 ↔ 청색)이 정해지면 문장의 TEAL 부분을 함께 고침")),
 ("h-prompt", G(id="h-ai47", name="47 AI 캐릭터 — 그림 기준", status="008 캐릭터 · 확정",
   photos=[M("ai47-base.png", "47 AI 기준 얼굴")],
   desc="008 교안 장면에 나오는 보조 캐릭터. 사람 헬멧 색 규칙을 적용하지 않음.",
   points=["^흰 로봇 헬멧 고정, 지휘대장보다 한 발 뒤에서 보조 동작만",
           "^반사띠 색으로 구분: 47 AI(현장 보조) 노랑",
           "^47 AI vCOM(지휘보조 · 코치) 형광주황",
           "^41 AI(검정 교관복)와 다른 캐릭터 — 섞지 않음"])),
]

REAL = {"u-dress-draw": "그림 기존 교안 008(법령 도식)", "rk-duty": "그림 기존 교안 008(실사)", "h-ai47": "그림 기존 교안 008(캐릭터)"}

def apply(CATS):
    for _, n in NEW:
        if n["id"] in REAL: n["credit"] = REAL[n["id"]]
    for after, new in NEW:
        for c in CATS:
            ids = [i["id"] for i in c["items"]]
            if after in ids:
                n = dict(new); n["src"] = SRC008
                c["items"].insert(ids.index(after) + 1, n); break
        else:
            raise KeyError(after)
    for c in CATS:
        if c["name"] == "소방헬멧":
            c["brief"] += "  ·  청색 원안  ·  그림 고정 문장  ·  47 AI"
    return CATS
