# 기존 교안 「008. 소방 레퍼런스」(DPV, kwonyujin119/test0 · 2026-12-08 커밋 ee4324c)와 대조해 보완 — 2026-12-08 사용자 지시.
# 포인트 앞 "^" = [기존교안] 표시: 008 교안 · docs/fire-ref.md 에 적힌 기준(교관 기준 · 그림 기준 포함). 법령 원문은 다시 대조 필요.
# 헬멧 · 방화복 그림은 008 교안의 '훈련용 생성 시안'(실물 사진 아님)을 media/ref-008/ 로 복사해 씀.
SRC008 = "기존 교안 「008. 소방 레퍼런스」(DPV · docs/fire-ref.md, 2026-12-08 확인)"
NOTE008 = ("[그림 출처] 기존 교안 「008. 소방 레퍼런스」의 훈련용 생성 시안(실물 사진 아님) — github.com/kwonyujin119/test0 assets/fire-ref/ 에서 복사(2026-12-08, 사용자 지시). "
           "방향은 착용자 기준. 형태 참고 · 근거 링크는 그 저장소 docs/fire-ref.md 「헬멧」 · 「출처」.")
GEN = "생성 시안 · 실물 대조 필요"

def M(name, label): return dict(label=label, src="media/ref-008/%s" % name)
def V4(c): return [M("helmet-%s-front.webp" % c, "정면"), M("helmet-%s-back.webp" % c, "후면"),
                   M("helmet-%s-left.webp" % c, "좌측면"), M("helmet-%s-right.webp" % c, "우측면")]
def G(**kw):
    d = dict(status=GEN, credit="그림 기존 교안 008(생성 시안)", url="", credit_note=NOTE008); d.update(kw); return d

FORM = "^한국 방화헬멧: 챙 없음, 둥근 유광 셸, 정수리 앞뒤 능선, 앞 가운데 금색 새매"
BANDS = "^반사띠(형광연두): 정면 좌우 짧게 · 후면 가로 2줄 · 측면 사선 3개"
NECK = "^귀 높이 검정 브래킷, 황갈색 목 덮개(어깨까지), 검정 턱끈"
VISOR = "~실물(조달 규격)은 큰 안면 보호렌즈가 달림 — 시안은 렌즈 없이 그림"

HELMET_TABLE = [["직무", "헬멧 색(소방청 2021)", "그림 기준(기존 교안)", "방화복 반사띠(그림)"],
                ["현장지휘관", "청색", "청록(하늘색 쪽)", "형광주황"],
                ["화재진압대원", "검정", "검정 유광", "형광연두"],
                ["구조대원", "적색 · 형광오렌지", "빨강 유광", "형광연두"],
                ["운전원 · 생활안전 · 특수차", "확인 필요", "형광오렌지 고글형", "형광연두"],
                ["구급대원", "흰색", "흰색 안전모형", "—"],
                ["현장안전점검관", "형광연두", "—", "—"]]

UPD = {
 "h-cmd": G(name="현장지휘관 헬멧(청색 · 그림은 청록)", photos=V4("teal"),
   desc="현장지휘관이 쓰는 헬멧. 멀리서도 지휘관을 알아보게 색을 따로 정함.",
   points=["@현장지휘관 = 청색(2021.6. 소방청)",
           "^그림 기준은 청록(하늘색 쪽) — 교관 기준이 소방청 표보다 우선",
           "^지휘관 = 현장대응단장 · 지휘팀장 · 센터장 · 선착대장, 방화복 띠 형광주황",
           FORM, BANDS, "?청색 ↔ 청록 — 실물 · 인천 지침 확인"]),
 "h-fire": G(name="화재진압대원 헬멧(검정)", photos=V4("black"),
   points=["@화재진압대원 = 검정색(2021.6.)", FORM, BANDS, NECK, VISOR]),
 "h-res": G(name="구조대원 헬멧(적색)", photos=V4("red"),
   desc="구조대원이 화재 현장에서 쓰는 방화헬멧. 형태는 진압대원과 같고 색만 다름.",
   points=["@구조대원 = 적색 또는 형광오렌지(2021.6.)",
           "^그림 기준: 빨강 유광 방화헬멧, 목 덮개 황색(황갈색), 방화복 띠 형광연두",
           "^형광오렌지는 그림 기준에서 운전원 · 생활안전 · 특수차로 씀(다음 장)", BANDS]),
 "h-ems": G(name="구급대원 헬멧(흰색)", photos=V4("white"),
   desc="구급대원이 쓰는 가벼운 안전모형 헬멧. 방화헬멧과 모양이 다름.",
   points=["@구급대원 = 흰색(2021.6.)",
           "^형태 참고 SCA1205XR(나라장터 구급용 흰색 조달 모델)",
           "^얕은 셸 · 짧은 앞턱, 개폐식 통기 슬롯, 4점 턱끈 · 턱받침",
           "^앞 랜턴, 반사 스티커 · 고글은 선택"]),
}
NEW = [
 ("h-res", G(id="h-tech", name="기술구조형 헬멧(형광오렌지)", photos=V4("orange"),
   desc="고글이 달린 가벼운 기술구조용 헬멧. 방화헬멧이 아닌 비화재 현장용.",
   points=["^그림 기준: 운전원 · 생활안전대 · 특수차",
           "@소방청 2021 표에는 형광오렌지가 '구조대원'으로 적힘 — 기준 차이 확인",
           "^형태 참고 Dräger HPS 3500 — 짧은 물받이형 앞챙, 환기부",
           "^눈 보호 고글, 측면 액세서리 연결부, 조절식 턱끈"],
   check="인천 현장의 형광오렌지 헬멧 사용 직무")),
 ("h-safe", G(id="h-wrong", name="틀린 예 — 챙 달린 미국식 헬멧", status="틀린 예 · 주의 필요",
   photos=[M("helmet-wrong.png", "틀린 예(생성 그림)")],
   desc="그림 엔진이 자주 그리는 챙 달린 미국식 헬멧. 한국 방화헬멧과 다름.",
   points=["^한국 방화헬멧은 챙이 없고, 귀와 뒷머리를 덮는 둥근 셸",
           "^프롬프트 금지어: American brimmed helmet, construction hard hat, yellow American turnout gear",
           "^지휘관 헬멧을 로열블루로 그리지 않음(그림 기준 청록)",
           "^장면 그림에 기관 로고 · 읽히는 글자(FIRE 등) 넣지 않음"])),
]

BAND = G(id="t-band", name="방화복 반사띠 — 대원 · 지휘관 구분", status=GEN,
  photos=[M("coat-crew.webp", "대원(진압 · 구조) · 형광연두"), M("coat-lead-teal.webp", "지휘관 · 대장 · 형광주황")],
  desc="방화복은 모두 황갈색. 그림에서는 반사띠 색으로 대원과 지휘관을 구분.",
  points=["^대원 = 형광연두 띠, 지휘관 · 대장 = 형광주황 띠(그림 기준)",
          "^띠 위치: 소매 2줄 · 가슴 · 등 1줄 · 밑단 1줄 · 무릎 아래 1줄",
          "^검정 공기호흡기 하네스 · 가슴 면체 · 어깨 주황 직각 랜턴, 검정 장갑 · 장화",
          "^지휘대장은 조끼 없이 표현",
          "#실물 사진(앞 장)은 형광연두 – 은색 – 형광연두 3줄 묶음",
          "?지휘관 형광주황 띠의 공식 근거 확인 필요"])

ATTACH = {
 "u-act": ["^소매표장 · 태극기장 어깨 끝 3cm 아래 · 등 119 프린트 20×8.7cm"],
 "u-mob": ["^새매 40×18㎜ · 소매 119 75×88㎜ · 태극기 80×64㎜"],
 "u-duty": ["^군청 어깨견장 자수 계급장 · 왼가슴 가슴표장 · 오른가슴 이름표, 동복 커프스 소방표장 자수"],
 "rk-kind": ["^예장계급장은 12종 — 소방사시보(육각수 1개)부터 소방총감까지",
             "^고무 계급장 문양 = 금속 규격의 80%, 자수 = 90%(흰 레이온사), 견장 고리 105×45㎜"],
 "p-logo-ic": ["^장면 그림에는 기관 로고를 넣지 않음 — 금색 새매만 작게, 글자 없이"],
}

def apply(CATS):
    by = {c["name"]: c for c in CATS}
    hc = by["소방헬멧"]; items = hc["items"]
    for it in items:
        if it["id"] in UPD:
            u = dict(UPD[it["id"]]); it.pop("vp", None); it.update(u)
            it["src"] = (it.get("src") or "") + " / " + SRC008
    for after, new in NEW:
        k = [i["id"] for i in items].index(after); new = dict(new); new["src"] = SRC008; items.insert(k + 1, new)
    hc["table"] = HELMET_TABLE
    hc["sub"] = "임무별 색 — 소방청 2021 · 그림 기준(기존 교안)"
    hc["brief"] = "한눈에 표  ·  지휘관(청색 · 청록)  ·  통제단장  ·  진압(검정)  ·  구조(적색)  ·  기술구조형(형광오렌지)  ·  구급(흰색)  ·  안전점검관(형광연두)  ·  틀린 예"
    hc["items"] = items
    for c in CATS:
        for it in c["items"]:
            if it["id"] == "t-suit":
                tb = dict(BAND); tb["src"] = SRC008
                c["items"].insert(c["items"].index(it) + 1, tb); break
    for c in CATS:
        for it in c["items"]:
            if it["id"] in ATTACH:
                it["points"] = it["points"] + ATTACH[it["id"]]
                it["src"] = (it.get("src") or "") + " / " + SRC008
                it["check"] = ((it.get("check") or "") + " · [기존교안] 수치는 복제 규칙 별표 2 · 4 원문 대조 필요").lstrip(" ·")
    return CATS
