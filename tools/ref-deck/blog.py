# 「소방차의 종류 (한국 2)」(네이버 블로그 FIRE ALARM, 2026.10.21.) 내용 반영 — 2026-12-07.
# 사용자가 PDF 로 저장해 준 글을 요약해 넣음. 블로그 사진은 PDF 에 작은 미리보기로만 남아 쓰지 않음.
# 포인트 앞 "%" = [블로그] 표시(공식 원문 아님 — 원출처 미기재, 소방청 소개 자료와 같은 내용으로 보임 · 확인 필요).
BLOG = "블로그 「소방차의 종류 (한국 2)」(FIRE ALARM, 2026.10.21.) — m.blog.naver.com/parkdongha_2/224448692445, 사용자 제공 PDF(2026-12-07). 원출처 미기재 → 공식 자료로 다시 확인 필요"

def V(what, color="{color — check}", extra=""):
    return ("Photorealistic %s, Korean 119 fire service vehicle, %s body with fluorescent reflective decals, '119' markings, "
            "roof light bar%s, clean daylight, {front / left side / right side / rear} view, plain background, no text other than 119, no logos"
            % (what, color, (", " + extra) if extra else ""))

def N(id, name, desc, points, prompt=None, check="외관 사진 · 색 · 표기, 인천 본부 보유 여부"):
    d = dict(id=id, name=name, desc=desc, points=points, src=BLOG, check=check)
    if prompt: d["prompt"] = prompt
    return d

# 기존 장에 더할 포인트(id → 포인트 목록, 맨 앞에 끼움)
ADD = {
 "pump-m": ["%경형 · 소형 · 중형 · 대형 — 차 크기와 물탱크 · 폼탱크 용량으로 구분, 대원 2~5명 탑승",
            "%방수포 · 흡수관(스트레나) · 폼 약제, 복식사다리 · 동력절단기 · 호스 적재"],
 "pump-s": ["%펌프차는 경형 · 소형 · 중형 · 대형 4가지로 구분"],
 "tanker": ["%소형 · 중형 · 대형 구분, 펌프와 물탱크를 함께 갖춤",
            "%도시는 소화전 · 급수탑, 도서 · 산간은 계곡 · 강에서 흡수관으로 물을 받음"],
 "chem":   ["%최대 방수량 6,000ℓ/min, 물탱크 9,000ℓ 이상",
            "%화학차 구분: 일반(중형 · 대형) · 고성능 · 내폭"],
 "tower":  ["%텔레스코프(대롱처럼 늘어나는) 붐 끝 파괴장치로 지붕 · 외벽을 뚫고 물 · 폼 방수",
            "%뚫는 성능: 샌드위치패널 200㎜ · 콘크리트블록 160㎜ · 나무 25㎜ · 철판 4㎜ 이상"],
 "aerial": ["%소방고가차 = 사다리차 · 굴절차 2종(고층 인명구조 · 진압)"],
 "snorkel": ["?블로그 표기 '굴절형 붐 15m 이상 25m 미만' — 소형 사다리차와 같은 범위라 확인 필요"],
 "miniladder": ["%좁은 곳용, 작업 높이 15m 이상 25m 미만 · 사다리식과 굴절식 2종",
                "?굴절식은 '15m 이상 27m 미만'으로도 적혀 있음 — 확인 필요"],
 "rescue": ["%구조차 구분: 구조공작차 · 다목적구조차 · 생화학구조차 · 수난구조차 · 첨단 인명탐색차"],
 "amb":    ["%응급환자 처치와 신속 이송이 주목적인 차량"],
 "amb-np": ["%환자실에 음압을 걸고 공기를 음압 필터로 걸러 내보냄 → 감염원 확산 차단"],
 "cmdbus": ["%재난지휘차 크기: 소형(12인승 이하) · 중형(35인승 미만) · 대형(35인승 이상)"],
 "invest": ["%측정 장비를 실은 차량 — 일반 화재조사차와 첨단 화재조사차(특수 감식 · 감정 장비)"],
 "recover": ["%2층 침대 · 냉난방기 · 공기청정기 · 의자 · 탁자, 냉장고 · 인덕션"],
 "aw139":  ["%블로그 소방헬기 목록에 있음(2026.10.)"],
 "surion": ["%블로그 소방헬기 목록에 'KAI 수리온'으로 있음"],
 "ka32":   ["%블로그 소방헬기 목록에 'KAMOV KA-32'로 있음"],
 "bk117":  ["?블로그 소방헬기 목록(2026.10.)에는 없음 — 현재 운용 확인"],
}
RENAME = {"tower": "무인파괴방수차(무인파괴방수탑차)"}

# 새 장 — (구역 이름, 뒤에 넣을 기존 id, 장)
NEW = [
 ("소방차", "pump-s", N("wildfire", "산불전문진화차(험지 소방차)",
   "차체가 높고 4륜 구동이라 산길 · 침수지에서도 다니는 산불 진화용 펌프차.",
   ["%바닥에서 펜더까지 1.4m, 4륜 구동",
    "%접근각 45° · 이탈각 50° · 좌우 기울기 38°",
    "%9개 시 · 도 14대 보유(기준 시점 미표기 — 확인 필요)",
    "~높은 차체 · 큰 오프로드 타이어"],
   V("high-clearance 4x4 wildfire fire engine", "vivid fire orange", "large off-road tires, high ground clearance"))),
 ("소방차", "chem", N("chem-bp", "내폭화학차",
   "폭발이 센 화재 현장에서도 버티도록 차체를 강화유리 · 장갑판으로 만든 화학차.",
   ["%강화유리 · 장갑판 차체로 폭발 · 화염에서 차를 보호",
    "~화학차 계열이라 연두 바탕일 가능성(추정 — 사진 확인)",
    "~작은 창 · 두꺼운 문, 원격 방수포"],
   V("blast-resistant armored chemical fire truck", "fluorescent lime green (check)", "armored panels, small reinforced windows, remote foam monitor"),
   check="외관 사진 · 색, 운용 기관 · 대수")),
 ("특수차", "tower", N("u-water", "무인방수차",
   "꺾이는 붐 끝의 방수총을 CCTV 화면을 보며 원격으로 조작하는 차량. 사람이 타는 바스켓이 없음.",
   ["%구조작업대(바스켓) 없음 — 접이식(굴절) 붐 끝에 방수총 + CCTV",
    "%모니터로 현장을 보며 원격 조작",
    "?무인파괴방수차와 겉모양 차이 — 사진으로 확인"],
   V("unmanned remote-controlled water cannon fire truck", "fire orange", "articulated folding boom with water monitor and CCTV camera at tip, no basket"))),
 ("특수차", "rescue", N("r-bus", "구조버스",
   "구조대원과 구조 장비를 함께 현장으로 실어 나르는 버스형 차량.",
   ["%인명구조 현장에 대원 · 장비 수송",
    "~버스 섀시 + 뒤쪽 장비 적재 칸"],
   V("rescue team transport bus", "fire orange (check)", "equipment storage at rear"))),
 ("특수차", "r-bus", N("r-mtn", "산악구조차",
   "산악 지형 같은 험한 길을 달리는 4륜 구동 구조 차량.",
   ["%험로 주행이 되는 4륜 구동", "~픽업 · SUV 섀시, 지붕 장비 거치대"],
   V("4x4 mountain rescue pickup truck", "fire orange (check)", "roof rack, off-road tires"))),
 ("특수차", "r-mtn", N("r-dog", "119 구조견차",
   "구조견을 태워 옮기고 돌볼 수 있게 만든 차량.",
   ["%구조견 수송 · 관리 설비", "~뒤 칸 환기 창 · 견사 칸(추정 — 사진 확인)"],
   V("rescue dog transport van", "fire orange (check)", "ventilated rear kennel compartment"))),
 ("특수차", "r-dog", N("r-life", "생활안전차",
   "벌집 제거 · 문 개방 같은 생활안전 · 위험 제거 출동용 차량.",
   ["%생활안전 · 위험 제거 활동이 주목적",
    "~소형 트럭 · 승합 섀시, 장비함"],
   V("small public-safety service truck", "fire orange (check)", "equipment boxes"))),
 ("특수차", "r-life", N("cbr-ana", "화생방 분석차(화생방 대응차)",
   "화학 · 생물 · 방사능 사고 현장에서 물질을 분석하는 장비를 실은 차량.",
   ["%화생방 대응차 = 분석차 · 제독차 · 장비운반차 3가지",
    "%분석차는 화생방 분석 장비 탑재",
    "?외관 · 색(연두 여부) 확인 필요"],
   V("CBRN analysis laboratory truck", "{lime or orange — check}", "sealed box body, sampling equipment"),
   check="외관 사진 · 색, 운용 기관(중앙119구조본부 등)")),
 ("특수차", "cbr-ana", N("cbr-decon", "화생방 제독차",
   "사람 · 장비 · 지역에 묻은 오염 물질을 씻어 내거나 분해하는 차량.",
   ["%인체 · 장비 · 지역 제독 장비, 양압 설비",
    "%시간당 인체 80명 · 장비 10대 · 지역 1,500㎡ 제독(차량에 따라)",
    "~옆으로 펴는 제독 텐트 · 샤워 설비"],
   V("CBRN decontamination truck", "{lime or orange — check}", "deployable decontamination shower tent"),
   check="외관 사진 · 색, 운용 기관")),
 ("특수차", "cbr-decon", N("cbr-cargo", "화생방 장비운반차",
   "제독 장비 · 발전기 같은 화생방 대응 장비를 싣는 차량.",
   ["%제독 장비 · 발전기 등 총 15톤 적재",
    "~대형 화물 섀시, 옆 장비함"],
   V("large CBRN equipment transport truck", "{lime or orange — check}", "big cargo box"),
   check="외관 사진 · 색, 운용 기관")),
 ("지휘 · 지원 차량", "invest", N("smoke", "조명배연차(조연차)",
   "연기를 빼는 큰 배풍기와 야간 조명 · 발전기를 함께 실은 차량.",
   ["%예전 배연차 · 조명차를 합친 차량(약칭 조연차)",
    "%배풍기 + 발전기 · 조명 장치 → 연기 배출, 전원 · 조명 공급",
    "~지붕 조명 마스트, 뒤쪽 대형 배풍기"],
   V("fire smoke-ventilation and lighting truck", "fire orange", "telescopic light mast on roof, large ventilation fan at rear"))),
 ("지휘 · 지원 차량", "smoke", N("sat", "재난현장 지원차(위성통신)",
   "위성통신으로 현장 영상 송출 · 인터넷 · 전화 · 팩스를 쓰게 해 주는 차량.",
   ["%위성통신 장비로 긴급 영상 송출 · 인터넷 · 전화 · FAX 지원",
    "~지붕 위성 안테나(접시)"],
   V("satellite communication support vehicle", "{color — check}", "satellite dish on roof"))),
 ("지휘 · 지원 차량", "sat", N("tow", "견인차",
   "소방차 진입로를 막은 불법 주차 차량을 끌어내는 차량.",
   ["%불법 주차 차량을 견인해 소방차 진입로 확보", "~견인 붐 · 리프트"],
   V("fire department tow truck", "{color — check}", "towing boom and wheel lift"))),
 ("지휘 · 지원 차량", "tow", N("repair", "이동정비차",
   "현장에서 소방차를 고칠 수 있게 공구 · 용접기 · 진단기를 실은 5톤 차량.",
   ["%5톤 차량, 점검 장비 · 공구 28종 597점",
    "%용접기 · 차량 진단기, 주 · 야간 이동 정비"],
   V("5-ton mobile fire apparatus repair workshop truck", "{color — check}", "side-opening tool compartments"))),
 ("지휘 · 지원 차량", "repair", N("gen", "발전차",
   "대형 재난으로 전기가 끊긴 곳에 전기를 대고, 펌프로 급수 · 배수도 돕는 차량.",
   ["%250㎾급 발전기로 단전 지역에 긴급 전기 공급",
    "%수중펌프 · 동력소방펌프로 침수지 · 화재 현장 급수 · 배수"],
   V("mobile 250 kW generator truck", "{color — check}", "large generator enclosure, cable reels"))),
 ("지휘 · 지원 차량", "gen", N("food", "급식지원차",
   "긴 재난 현장에서 대원 식사를 만드는 조리 시설을 갖춘 차량.",
   ["%약 100인분 취사, 야외 급식용 천막 적재"],
   V("field kitchen catering truck", "{color — check}", "serving hatch, awning"))),
 ("지휘 · 지원 차량", "recover", N("fuel", "유조차(헬기 급유)",
   "산불 등 광역 현장에 투입된 소방헬기에 항공유를 싣고 가 넣어 주는 차량.",
   ["%소방헬기용 항공유 이송 · 주유", "~탱크로리형, 위험물 표지(추정)"],
   V("aviation fuel tanker truck for helicopters", "{color — check}", "fuel hose reel"))),
 ("지휘 · 지원 차량", "fuel", N("cargo", "장비운반차",
   "긴급구조통제단 운영 장비(대형 텐트 · 발전기 등)를 싣는 차량.",
   ["%통제단 운영 장비 18종 116점 — 대형 텐트 · 대용량 발전기 등",
    "~장비보관함이 달린 화물 섀시"],
   V("equipment transport truck with storage compartments", "{color — check}", "cargo box with shutters"))),
 ("지휘 · 지원 차량", "cargo", N("laundry", "세탁차",
   "현장이 길어질 때 방화복 등을 그 자리에서 빨고 말리는 차량.",
   ["%세탁기 · 건조기 · 발전 시설 탑재"],
   V("mobile laundry truck for turnout gear", "{color — check}", "side door to washer and dryer"))),
 ("지휘 · 지원 차량", "laundry", N("agent", "소화약제 탱크차",
   "분말 · 기체 · 폼 같은 소화약제를 싣고 나르는 차량.",
   ["%분말 · 기체 · 폼 소화약제 적재 · 운반"],
   V("fire extinguishing agent tanker truck", "{color — check}", "foam concentrate tank"))),
 ("지휘 · 지원 차량", "agent", N("moto", "소방 이륜차(오토바이)",
   "1~2명이 타는 소방 오토바이.",
   ["%1인 또는 2인 운송용 이륜차",
    "?임무(순찰 · 구급 등) · 장비 구성은 확인 필요"],
   "Photorealistic Korean 119 fire service motorcycle, red/orange livery with reflective decals, emergency lights, {front / left side / right side / rear} view, plain background")),
 ("지휘 · 지원 차량", "moto", N("atv", "전지형 사륜차(ATV)",
   "산간 험지 · 해수욕장 · 하천에서 대원이 타고 다니는 사륜 구동 소형 차량.",
   ["%사륜 구동, 산간 험지에서 대원 이동",
    "%여름철 해수욕장 · 하천 등 물놀이 장소에서도 운용",
    "?블로그 본문에 '이륜차'로 적힌 부분은 오기로 보임"],
   "Photorealistic all-terrain vehicle (ATV quad) in Korean 119 fire service livery, rescue equipment rack, {front / left side / right side / rear} view, plain background")),
 ("지휘 · 지원 차량", "atv", N("kids", "아동안전체험교육차",
   "화재 · 지진 · 교통안전 체험 장비를 싣고 찾아가는 안전교육 차량.",
   ["%형태 3가지: 2층으로 펴는 상승형 · 옆으로 펴는 확장형 · 단층형",
    "~밝은 그림 랩핑(추정 — 사진 확인)"],
   V("mobile children's safety education truck with expandable body", "{color — check}", "colorful wrap, expandable side"))),
 ("지휘 · 지원 차량", "kids", N("promo", "소방홍보차(재난예방홍보차)",
   "큰 모니터와 스피커로 홍보 영상 · 행사 중계를 하는 차량.",
   ["%대형 모니터 · 스피커 탑재", "%홍보 영상 상영 · 행사 중계 · 현장 보고"],
   V("fire prevention promotion truck with large LED screen", "{color — check}", "big LED display on side"))),
 ("지휘 · 지원 차량", "promo", N("patrol", "소방순찰차",
   "재래시장 · 화재 취약 대상을 도는 예방 순찰 차량.",
   ["%경광등 · 사이렌 · 방송 설비",
    "%야간 취약 시간 순찰, 지리 · 수리 조사, 예방 캠페인 방송"],
   V("fire prevention patrol car", "{color — check}", "light bar and PA speaker"))),
]

# 헬기 — 블로그 목록에만 있는 기종(새 장)
H = "Photorealistic %s helicopter in Korean fire service livery (red, orange and white), '119' on side and tail, {front / left side / right side / rear} view, clear sky"
HELI = [
 N("aw169", "AW169", "쌍발 중형(경중형) 헬기. AW139 보다 한 급 작음.",
   ["%블로그 소방헬기 목록에 있음", "~바퀴식 접이 착륙장치", "?운용 시 · 도 · 대수 확인 필요"],
   H % "AgustaWestland AW169", "운용 기관 · 대수 · 사진"),
 N("aw189", "AW189", "쌍발 대형급 헬기. AW139 와 닮았으나 더 크고 무거움.",
   ["%블로그 소방헬기 목록에 있음", "~AW139 와 비슷한 모양, 더 큰 동체", "?운용 기관 · 대수 확인 필요"],
   H % "AgustaWestland AW189", "운용 기관 · 대수 · 사진"),
 N("h225", "H225(슈퍼퓨마 계열)", "에어버스의 쌍발 대형 헬기.",
   ["%블로그 소방헬기 목록에 'AIRBUS H-225'로 있음", "~큰 동체 · 바퀴식 착륙장치", "?운용 기관 · 대수 확인 필요"],
   H % "Airbus H225 Super Puma", "운용 기관 · 대수 · 사진"),
 N("as365", "AS365N3(돌핀)", "쌍발 중형 헬기. 꼬리 회전날개가 꼬리 안에 숨은 모양(페네스트론).",
   ["%블로그 소방헬기 목록에 있음", "~꼬리 안 감싸인 회전날개(페네스트론) → 한눈에 구분", "?운용 기관 · 대수 확인 필요"],
   H % "Airbus AS365N3 Dauphin with fenestron tail", "운용 기관 · 대수 · 사진"),
 N("s92", "S-92A", "시코르스키의 쌍발 대형 헬기.",
   ["%블로그 소방헬기 목록에 'SIKORSKY S-92A'로 있음", "~큰 상자형 동체, 옆 스폰슨(착륙장치 수납)", "?운용 기관 · 대수 확인 필요"],
   H % "Sikorsky S-92", "운용 기관 · 대수 · 사진"),
 N("b430", "Bell 430", "벨의 쌍발 소형 헬기.",
   ["%블로그 소방헬기 목록에 'Bell Helicopter B-430'으로 있음", "?운용 기관 · 대수 · 현재 운용 여부 확인 필요"],
   H % "Bell 430", "운용 기관 · 대수 · 사진"),
]

B = "Photorealistic Korean 119 fire service %s, red/orange and white livery, '119' markings, {front / port side / starboard side / stern} view, on water, clear day"
BOATS = dict(name="소방정 · 구조보트", sub="소방정 · 구조정 · 고속구조보트 · 공기부양정", items=[
 N("fboat", "소방정", "배 화재를 끄고 구조 · 구급도 하는 20톤 이상 소방 선박.",
   ["%고정식 소방펌프 1개 이상, 20톤 이상 선박",
    "%조타실 위 · 뱃머리 갑판에 방수포, 화기 차단 장치",
    "%고속구조보트 탑재, 응급환자 이송 의료장비"],
   B % "fireboat with water monitors on wheelhouse and bow", "인천 소방정 보유 여부 · 사진"),
 N("rboat", "구조정", "한강 등 내수면에서 구조하는 5톤 이상 선박. 소방정보다 작음.",
   ["%5톤 이상, 수난구조 출동 · 실종자 수색",
    "%수난구조대원 공기호흡 지원, 방수포 설치",
    "%장시간 임무는 제한 → 내수면 위주"],
   B % "rescue vessel with water monitor", "보유 기관 · 사진"),
 N("hsboat", "고속구조보트", "25노트 이상으로 달리는 구조 보트.",
   ["%25knots 이상",
    "%구조보트 종류: 구조보트 · 고속구조보트 · 수상오토바이 · 고무보트 · 공기부양정"],
   B % "high-speed rescue boat", "기종 · 사진"),
 N("hover", "공기부양정", "물과 땅을 모두 다니는(수륙양용) 구조 선박.",
   ["%수륙양용 운용", "~뒤쪽 큰 프로펠러 · 둘레 고무 치마(스커트)"],
   B % "rescue hovercraft with rear propeller fan and rubber skirt", "보유 기관 · 사진"),
])

SUB = {"소방차": "펌프차 · 산불전문진화차 · 물탱크차 · 화학차 — 화재진압 주력 차량",
       "특수차": "무인방수 · 고가 · 굴절 · 소형 사다리 · 구조 · 화생방",
       "지휘 · 지원 차량": "지휘 · 조사 · 조연 · 통신 · 정비 · 급식 · 회복 · 운반 · 홍보 · 순찰",
       "소방헬기": "기종별 — AW139 · AW169 · AW189 · 수리온 · Ka-32 · H225 · AS365 · S-92 · Bell 430 · BK117"}
BRIEF = {"지휘 · 지원 차량": "현장지휘차 · 지휘차 · 화재조사차 · 조연차 · 위성통신 지원차 · 견인차 · 이동정비차 · 발전차 · 급식지원차 · 안전점검차 · 회복지원차 · 유조차 · 장비운반차 · 세탁차 · 약제 탱크차 · 이륜차 · ATV · 안전체험차 · 홍보차 · 순찰차"}

def apply(CATS):
    by = {c["name"]: c for c in CATS}
    for c in CATS:
        for it in c["items"]:
            if it["id"] in ADD:
                it["points"] = ADD[it["id"]] + it["points"]
                it["src"] = (it.get("src", "") + " / " if it.get("src") else "") + BLOG
            if it["id"] in RENAME: it["name"] = RENAME[it["id"]]
    for cname, after, new in NEW:
        items = by[cname]["items"]
        k = [i["id"] for i in items].index(after)
        items.insert(k + 1, new)
    by["소방헬기"]["items"][3:3] = HELI[:2]    # AW139 · 수리온 · Ka-32 · AW169 · AW189 · 나머지 · BK117
    bk = [i["id"] for i in by["소방헬기"]["items"]].index("bk117")
    by["소방헬기"]["items"][bk:bk] = HELI[2:]
    for k, v in SUB.items(): by[k]["sub"] = v
    for k, v in BRIEF.items(): by[k]["brief"] = v
    i = [c["name"] for c in CATS].index("소방헬기")
    CATS.insert(i + 1, BOATS)
    return CATS

# ── 블로그 사진(사용자가 사진이 잘 나오게 다시 저장한 PDF, 2026-12-07 — 사용자 지시로 적용)
# 장 id → [(PDF 그림 번호, 칸 이름, 파일 이름)]. 블로그 사진은 차종마다 한 장(대개 45° 앞 · 옆)뿐 → 네 방향은 계속 보완.
BLOG_URL = "https://m.blog.naver.com/parkdongha_2/224448692445"
PH = {
 "pump-m": [(4, "펌프차 · 45° 앞", "pump")],
 "wildfire": [(7, "45° 앞", "wildfire")],
 "tanker": [(8, "좌측면", "tanker")],
 "chem": [(18, "고성능 화학차 · 좌측면", "chem-hp"), (17, "화학차(일반) · 45° 앞", "chem")],
 "chem-bp": [(21, "45° 앞", "chem-bp")],
 "u-water": [(11, "좌측면", "u-water")],
 "tower": [(14, "45° 앞", "u-break")],
 "aerial": [(29, "사다리 편 모습", "aerial")],
 "snorkel": [(32, "붐 편 모습", "snorkel")],
 "miniladder": [(35, "소형 사다리차", "mini-ladder"), (38, "굴절식 소방차", "mini-knuckle")],
 "rescue": [(44, "45° 앞", "rescue")],
 "r-bus": [(45, "우측면", "r-bus")],
 "r-mtn": [(48, "45° 뒤", "r-mtn")],
 "r-dog": [(49, "45° 앞", "r-dog")],
 "r-life": [(52, "45° 앞", "r-life")],
 "cbr-ana": [(22, "좌측면 · 화생방 대응차", "cbr")],
 "cbr-decon": [(25, "제독 텐트 편 모습", "cbr-decon")],
 "cbr-cargo": [(26, "좌측면 · 장비함 연 모습", "cbr-cargo")],
 "amb": [(53, "45° 앞", "amb")],
 "amb-np": [(56, "45° 앞", "amb-np")],
 "cmdbus": [(41, "재난지휘차(소형) · 45° 앞", "cmd-s")],
 "invest": [(59, "화재조사차 · 45° 앞", "invest"), (60, "첨단 화재조사차 · 45° 앞", "invest-fsi")],
 "smoke": [(63, "조명배연차 · 45° 앞", "light"), (66, "조연차 · 45° 앞", "smoke")],
 "sat": [(67, "위성 안테나 편 모습", "sat")],
 "tow": [(70, "45° 뒤", "tow")],
 "repair": [(71, "좌측면", "repair")],
 "gen": [(74, "45° 앞", "gen")],
 "food": [(77, "좌측면", "food")],
 "recover": [(78, "45° 앞", "recover")],
 "fuel": [(81, "좌측면", "fuel")],
 "cargo": [(82, "45° 뒤", "cargo")],
 "laundry": [(85, "좌측면", "laundry")],
 "agent": [(86, "45° 앞", "agent")],
 "moto": [(89, "우측면", "moto")],
 "atv": [(90, "45° 앞", "atv")],
 "kids": [(93, "편 모습", "kids")],
 "promo": [(96, "화면 편 모습", "promo")],
 "patrol": [(99, "45° 앞", "patrol")],
 "aw169": [(111, "대구소방 HL9649 · 우측 45°", "heli")],
 "fboat": [(100, "우현", "fboat")],
 "rboat": [(103, "좌현", "rboat")],
 "hsboat": [(107, "고속구조보트", "hsboat"), (106, "구조보트", "rboat-s")],
 "hover": [(110, "좌현", "hover")],
}
PH_EXTRA = {
 "aw169": ["?블로그 사진(대구소방 HL9649)에 기종 글씨가 없음 — 모양으로 AW169 로 봄, 확인 필요"],
}
def src(name): return "media/ref-blog/%s.jpg" % name

def apply_photos(CATS):
    for c in CATS:
        for it in c["items"]:
            if it["id"] not in PH: continue
            it["photos"] = [dict(label=l, src=src(f)) for _, l, f in PH[it["id"]]]
            it["credit"] = "사진 블로그 FIRE ALARM 「소방차의 종류 (한국 2)」"
            it["url"] = BLOG_URL
            it["credit_note"] = ("[사진 출처] 네이버 블로그 FIRE ALARM 「소방차의 종류 (한국 2)」(2026.10.21.) %s — 사용자가 PDF 로 저장해 주고 적용을 지시(2026-12-07). "
                                 "원 사진 출처는 블로그에 표기 없음(시 · 도 소방본부 홍보 사진으로 보임). 칸: %s"
                                 % (BLOG_URL, ", ".join("PDF 그림 #%d" % n for n, _, _ in PH[it["id"]])))
            it["status"] = "사진 1방향 · 보완 필요"
            it["stack"] = True   # 옆으로 긴 차량 사진 → 두 장이면 위아래로
            it["points"] = PH_EXTRA.get(it["id"], []) + it["points"]
    return CATS
