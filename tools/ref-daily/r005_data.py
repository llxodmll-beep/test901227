#!/usr/bin/env python3
# 레퍼런스 005 의 자료 — 스타일 84종 일람(우리말로 새로 쓴 한 줄 + 우리 판정)과 견본 그림 42장의 HTML · CSS
# 번호 · 영어 이름 · 갈래는 원자료(nextlevelbuilder/ui-ux-pro-max-skill styles.csv, 디자인스킨 허브 정리)의 차례 그대로.
# 「어울리는 곳 · 피할 곳」은 그 자료의 뜻을 우리말로 줄여 새로 썼고, 판정(A 기본 · B 골라서 · C 안 씀)은 우리 판단이다.

# (번호, 영어 이름, 우리말 이름, 어울리는 곳, 피할 곳, 판정)
LIST = [
 (1, "Minimalism & Swiss", "미니멀 · 스위스", "보고 · 문서 · 현황판", "개성이 먼저인 홍보물", "A"),
 (2, "Neumorphism", "뉴모피즘", "단추 몇 개뿐인 조작 화면", "정보 많은 화면 · 낮은 대비", "C"),
 (3, "Glassmorphism", "글래스모피즘(유리 질감)", "겹친 층을 보여 줄 때", "대비 · 느린 기기", "C"),
 (4, "Brutalism", "브루탈리즘", "예술 · 작품집", "기관 · 격식 자료", "C"),
 (5, "3D & Hyperrealism", "3D · 초사실", "장비 · 제품 보여 주기", "표 · 느린 휴대폰", "B"),
 (6, "Vibrant & Block-based", "비비드 블록", "행사 · 홍보 포스터", "보고 · 의료 · 공공", "B"),
 (7, "Dark Mode (OLED)", "OLED 다크", "어두운 방 · 영상 · 지도", "인쇄 · 밝은 야외", "B"),
 (8, "Accessible & Ethical", "접근성 중심", "공공 · 교육 · 고령층", "없음(어디서나 기본)", "A"),
 (9, "Claymorphism", "클레이모피즘", "어린이 교육", "격식 · 의료 · 자료 중심", "B"),
 (10, "Aurora UI", "오로라", "음악 · 브랜드 첫 화면", "자료 화면 · 대비 중요", "C"),
 (11, "Retro-Futurism", "레트로 퓨처리즘", "게임 · 음악 · 오락", "기관 · 격식", "C"),
 (12, "Flat Design", "플랫 디자인", "교안 · 앱 · 빠른 시안", "고급 · 몰입 연출", "A"),
 (13, "Skeuomorphism", "스큐어모피즘(실물 흉내)", "계기 · 실물 느낌 조작부", "요즘 업무 화면", "C"),
 (14, "Liquid Glass", "리퀴드 글래스", "고급 브랜드", "자료 화면 · 느린 기기", "C"),
 (15, "Motion-Driven", "모션 드리븐", "이야기 흐름 · 표지", "현황판 · 긴 글", "B"),
 (16, "Micro-interactions", "마이크로 인터랙션", "단추 · 터치 반응", "성능이 급한 화면", "A"),
 (17, "Inclusive Design", "인클루시브(모두를 위한)", "공공 · 교육 · 의료", "없음(어디서나 기본)", "A"),
 (18, "Zero Interface", "제로 인터페이스", "음성 비서 · 스마트홈", "입력 많은 업무", "C"),
 (19, "Soft UI Evolution", "소프트 UI", "부드러운 업무 화면", "극단적 단순 · 느린 기기", "B"),
 (20, "Hero-Centric Design", "히어로 중심(큰 첫 화면)", "표지 · 첫 화면", "메뉴 많은 화면", "A"),
 (21, "Conversion-Optimized", "전환 최적화", "신청 · 접수 안내", "긴 설명 · 기술 문서", "B"),
 (22, "Feature-Rich Showcase", "기능 쇼케이스", "기능 많은 도구 소개", "기능 적은 초기 제품", "C"),
 (23, "Minimal & Direct", "미니멀 · 다이렉트", "한 가지 안내 · 공지", "설명할 것이 많을 때", "A"),
 (24, "Social Proof-Focused", "소셜 프루프(후기 중심)", "후기 · 실적 내세우기", "실적 없는 새 서비스", "C"),
 (25, "Interactive Product Demo", "인터랙티브 데모", "직접 눌러 보는 소개", "단순 안내", "C"),
 (26, "Trust & Authority", "신뢰와 권위", "기관 · 의료 · 금융", "가벼운 홍보", "A"),
 (27, "Storytelling-Driven", "스토리텔링", "사례 · 사명 전달", "설명 위주 기술 자료", "B"),
 (28, "Data-Dense Dashboard", "데이터 밀집 대시보드", "분석 · 상세 현황", "요약 보고", "B"),
 (29, "Heat Map Style", "히트맵", "요일×시간 · 지역 밀도", "항목 비교(막대가 낫다)", "B"),
 (30, "Executive Dashboard", "임원 대시보드", "결재권자 요약 · 결정", "상세 분석 · 운영 감시", "A"),
 (31, "Real-Time Monitoring", "실시간 모니터링", "상황판 · 경보", "지난 추세 보고", "B"),
 (32, "Drill-Down Analytics", "드릴다운 분석", "파고드는 다차원 자료", "지표 하나짜리 화면", "B"),
 (33, "Comparative Analysis", "비교 분석", "전후 · 기간 비교", "지표 하나 · 실시간", "A"),
 (34, "Predictive Analytics", "예측 분석", "전망 · 이상 감지", "과거만 보는 보고", "C"),
 (35, "User Behavior Analytics", "사용자 행동 분석", "단계별 이탈 추적", "시스템 감시", "C"),
 (36, "Financial Dashboard", "금융 대시보드", "회계 · 예산 현황", "금융이 아닌 지표", "B"),
 (37, "Sales Intelligence", "세일즈 인텔리전스", "영업 관리", "그 밖의 모든 곳", "C"),
 (38, "Neubrutalism", "뉴브루탈리즘", "젊은 층 브랜드", "공공 · 금융 · 의료", "C"),
 (39, "Bento Box Grid", "벤토 박스 그리드", "여러 기능을 한눈에", "빽빽한 표 · 긴 글", "A"),
 (40, "Y2K Aesthetic", "Y2K 감성", "패션 · 음악", "업무 · 의료 · 고령층", "C"),
 (41, "Cyberpunk UI", "사이버펑크", "게임 · SF", "기관 · 가족 · 고령층", "C"),
 (42, "Organic Biophilic", "오가닉 바이오필릭", "건강 · 친환경", "기술 · 산업", "C"),
 (43, "AI-Native UI", "AI 네이티브", "대화형 AI 화면", "서식 · 자료 화면", "C"),
 (44, "Memphis Design", "멤피스", "행사 · 청소년", "금융 · 의료 · 법률", "C"),
 (45, "Vaporwave", "베이퍼웨이브", "음악 · 작품집", "업무 · 교육 · 의료", "C"),
 (46, "Dimensional Layering", "디멘셔널 레이어링(층 쌓기)", "팝업 · 겹친 카드", "인쇄물 · 느린 기기", "B"),
 (47, "Exaggerated Minimalism", "과장된 미니멀", "패션 · 건축 표지", "서식 · 자료 많은 곳", "B"),
 (48, "Kinetic Typography", "키네틱 타이포", "표지 · 한 문장 강조", "긴 글 · 서식", "B"),
 (49, "Parallax Storytelling", "패럴랙스 스토리텔링", "사례 이야기 · 소개", "현황판 · 검색 화면", "B"),
 (50, "Swiss Modernism 2.0", "스위스 모더니즘 2.0", "기관 · 보고 · 전시", "어린이 · 감성 이야기", "A"),
 (51, "HUD / Sci-Fi FUI", "HUD · SF 화면", "드론 · 관제 장면", "글 많은 공공 화면", "B"),
 (52, "Pixel Art", "픽셀 아트", "옛 게임풍", "기관 · 사진 자료", "C"),
 (53, "Bento Grids", "벤토 그리드", "기능 소개 · 현황판", "긴 글 · 복잡한 서식", "A"),
 (54, "Spatial UI (VisionOS)", "스페이셜 UI", "VR · AR", "글 많은 문서", "C"),
 (55, "E-Ink / Paper", "E-잉크 · 페이퍼", "읽기 · 인쇄물", "영상 · 게임", "B"),
 (56, "Gen Z Chaos / Maximalism", "Gen Z 카오스", "음악 · 또래 문화", "기관 · 의료 · 금융", "C"),
 (57, "Biomimetic / Organic 2.0", "바이오미메틱", "생명 · 명상", "회계 · 표 화면", "C"),
 (58, "Anti-Polish / Raw", "안티폴리시 · 로우", "수공예 · 독립 창작", "기관 · 금융 · 의료", "C"),
 (59, "Tactile Digital", "택타일 디지털(말랑한 화면)", "놀이형 휴대폰 화면", "업무 · 접근성 중요", "C"),
 (60, "Nature Distilled", "네이처 디스틸드", "따뜻한 생활 교육", "기술 · 금융", "B"),
 (61, "Interactive Cursor", "인터랙티브 커서", "작품집 누리집", "휴대폰 · 자료 화면", "C"),
 (62, "Voice-First Multimodal", "보이스 퍼스트", "손을 못 쓰는 상황", "시끄러운 곳 · 복잡한 서식", "C"),
 (63, "3D Product Preview", "3D 제품 프리뷰", "장비 돌려 보기", "글 중심 · 느린 회선", "B"),
 (64, "Gradient Mesh", "그라디언트 메시", "음악 · 첫 화면 배경", "자료 · 글 · 격식", "C"),
 (65, "Editorial Grid / Magazine", "에디토리얼 그리드", "소식지 · 긴 글", "현황판 · 실시간", "B"),
 (66, "Chromatic Aberration", "색수차 · RGB 분리", "음악 · 게임", "기관 · 의료 · 고령층", "C"),
 (67, "Vintage Analog / Film", "빈티지 필름", "사진 · 복고", "기술 · 어린이", "C"),
 (68, "Bauhaus", "바우하우스", "포스터 · 도형 표지", "업무 현황판", "B"),
 (69, "Minimalist Monochrome", "미니멀 모노크롬", "고급 · 흑백 표지", "친근해야 하는 곳", "B"),
 (70, "Modern Dark", "모던 다크", "전문 도구 · 앱 화면", "따뜻해야 하는 곳", "A"),
 (71, "SaaS Mobile", "SaaS 모바일", "업무용 휴대폰 화면", "오락 · 어린이", "B"),
 (72, "Terminal CLI", "터미널", "개발자 도구", "일반 사용자", "C"),
 (73, "Kinetic Brutalism", "키네틱 브루탈리즘", "음악 · 브랜드 대표작", "차분한 정보 화면", "C"),
 (74, "Flat Design Mobile", "플랫 모바일", "정보 많은 휴대폰 화면", "깊이가 필요한 고급", "A"),
 (75, "Material You (MD3)", "머티리얼 유", "안드로이드 앱", "흑백 · 터미널 감성", "B"),
 (76, "Neo Brutalism (Mobile)", "네오 브루탈리즘(모바일)", "창작 · 협업 도구", "격식 있는 업무", "C"),
 (77, "Bold Typography", "볼드 타이포", "표지 · 숫자 한 개 · 행사", "도구형 화면", "A"),
 (78, "Academia", "아카데미아", "깊이 읽는 기록 앱", "최신 기술 느낌", "C"),
 (79, "Cyberpunk Mobile HUD", "사이버펑크 HUD(모바일)", "게임 보조 화면", "신뢰가 필요한 곳", "C"),
 (80, "Bitcoin DeFi", "비트코인 DeFi", "가상자산 지갑", "그 밖의 모든 곳", "C"),
 (81, "Claymorphism (Mobile)", "클레이모피즘(모바일)", "어린이 학습", "업무 · 빽빽한 자료", "B"),
 (82, "Enterprise SaaS (Mobile)", "엔터프라이즈 모바일", "공공 · 업무 관리", "오락 · 게임", "A"),
 (83, "Sketch Hand-Drawn", "스케치 손그림", "활동지 · 그림책 · 시안", "표 · 정밀한 수치", "B"),
 (84, "Neumorphism (Mobile)", "뉴모피즘(모바일)", "기기 조작 단추", "정보 많은 화면", "C"),
]
KIND = lambda n: "일반" if n <= 19 or 38 <= n <= 67 else "랜딩" if n <= 27 else "대시보드" if n <= 37 else "모바일"

TW, TH = 500, 170
def B(st, inner=""):
    return "<div class='abs' style='%s'>%s</div>" % (st, inner)
def bars(x, y, ws, h=10, gap=12, c="#C9D1DD", r=5):
    return "".join(B("left:%dpx;top:%dpx;width:%dpx;height:%dpx;border-radius:%dpx;background:%s" % (x, y + i * (h + gap), w, h, r, c)) for i, w in enumerate(ws))

# 번호 → (바탕, html, css)
P = {}
# ---- A. 기본기 ----
P[1] = ("#FFFFFF", B("left:40px;top:34px;width:64px;height:8px;background:#111") + B("left:40px;top:56px;width:300px;height:30px;background:#111") + bars(40, 106, [360, 300, 220], 8, 12, "#B9C0CC", 0) + B("right:40px;top:34px;width:1px;height:104px;background:#111"), "")
P[12] = ("#F4F6FA", B("left:36px;top:38px;width:128px;height:94px;border-radius:10px;background:#1D4ED8") + B("left:186px;top:38px;width:128px;height:94px;border-radius:10px;background:#E8590C") + B("left:336px;top:38px;width:128px;height:94px;border-radius:10px;background:#0F9D6B"), "")
P[8] = ("#FFFFFF", B("left:36px;top:30px;font-size:84px;font-weight:900;color:#000;line-height:1", "Aa") + B("left:210px;top:48px;width:250px;height:74px;border-radius:10px;background:#000;outline:5px solid #F5B800;outline-offset:5px;color:#fff;font-size:30px;font-weight:800;display:flex;align-items:center;justify-content:center", "확인"), "")
P[50] = ("#FAFAF7", "".join(B("left:%dpx;top:0;width:1px;height:170px;background:#E1E1DA" % x) for x in (40, 145, 250, 355, 460)) + B("left:40px;top:28px;width:44px;height:44px;background:#D7261E") + B("left:145px;top:16px;font-size:96px;font-weight:900;color:#111;line-height:1;letter-spacing:-4px", "01") + bars(355, 34, [105, 105, 70], 8, 12, "#111", 0) + B("left:40px;top:136px;width:420px;height:3px;background:#111"), "")
P[65] = ("#FFFFFF", B("left:36px;top:26px;width:270px;height:24px;background:#111") + B("left:36px;top:58px;width:200px;height:24px;background:#111") + bars(36, 100, [128, 128, 100], 7, 10, "#B5BCC8", 0) + bars(180, 100, [128, 128, 80], 7, 10, "#B5BCC8", 0) + B("left:330px;top:26px;width:134px;height:118px;background:#D8DCE3") + B("left:36px;top:92px;width:272px;height:1px;background:#111"), "")
P[55] = ("#EFEBE1", B("left:44px;top:32px;width:210px;height:20px;background:#2B2B2B") + bars(44, 70, [412, 412, 412, 300], 7, 12, "#55524B", 0) + B("left:44px;top:60px;width:412px;height:1px;background:#8B877D"), "")
# ---- B. 깊이 · 질감 ----
P[3] = ("linear-gradient(135deg,#6A8CFF,#04BEFE)", B("left:60px;top:-20px;width:110px;height:110px;border-radius:50%;background:rgba(255,255,255,.55)") + B("right:50px;bottom:-30px;width:130px;height:130px;border-radius:50%;background:rgba(255,214,102,.7)") + B("left:110px;top:34px;width:280px;height:102px;border-radius:18px;background:rgba(255,255,255,.24);backdrop-filter:blur(10px);border:1.5px solid rgba(255,255,255,.65)") + bars(134, 62, [150, 220], 10, 14, "rgba(255,255,255,.85)"), "")
P[14] = ("linear-gradient(120deg,#C084FC,#38BDF8,#F0ABFC)", B("left:120px;top:24px;width:260px;height:122px;border-radius:46% 54% 58% 42% / 52% 46% 54% 48%;background:rgba(255,255,255,.22);backdrop-filter:blur(12px);border:1.5px solid rgba(255,255,255,.75);box-shadow:inset 0 0 34px rgba(255,255,255,.6), inset 10px -14px 26px rgba(120,80,220,.25)"), "")
P[2] = ("#E6E9F0", B("left:60px;top:44px;width:170px;height:82px;border-radius:20px;background:#E6E9F0;box-shadow:9px 9px 18px #c3c7d4,-9px -9px 18px #fff") + B("left:270px;top:44px;width:170px;height:82px;border-radius:20px;background:#E6E9F0;box-shadow:inset 7px 7px 14px #c3c7d4, inset -7px -7px 14px #fff"), "")
P[9] = ("#EEF2FF", B("left:70px;top:36px;width:160px;height:98px;border-radius:34px;background:#8B7CFF;box-shadow:inset 5px 6px 10px rgba(255,255,255,.55), inset -6px -8px 14px rgba(60,40,160,.35), 8px 12px 22px rgba(120,110,255,.45)") + B("left:270px;top:36px;width:160px;height:98px;border-radius:34px;background:#FF9F6B;box-shadow:inset 5px 6px 10px rgba(255,255,255,.55), inset -6px -8px 14px rgba(170,70,20,.35), 8px 12px 22px rgba(255,150,100,.45)"), "")
P[19] = ("#F2F5FB", B("left:70px;top:30px;width:360px;height:110px;border-radius:20px;background:#fff;box-shadow:0 16px 34px rgba(112,144,176,.30)") + B("left:96px;top:56px;width:58px;height:58px;border-radius:16px;background:#DCE7FF") + bars(176, 62, [170, 220], 10, 16, "#C6D0E0"), "")
P[46] = ("#EDF0F5", B("left:70px;top:22px;width:300px;height:100px;border-radius:14px;background:#fff;box-shadow:0 2px 4px rgba(20,30,60,.10)") + B("left:100px;top:38px;width:300px;height:100px;border-radius:14px;background:#fff;box-shadow:0 8px 16px rgba(20,30,60,.16)") + B("left:130px;top:54px;width:300px;height:100px;border-radius:14px;background:#fff;box-shadow:0 20px 36px rgba(20,30,60,.26)") + bars(154, 80, [140, 220], 10, 14, "#C6D0E0"), "")
# ---- C. 강한 개성 ----
P[4] = ("#FDE047", B("left:120px;top:34px;width:260px;height:92px;background:#fff;border:5px solid #000;box-shadow:12px 12px 0 #000;color:#000;font-weight:900;font-size:44px;letter-spacing:4px;display:flex;align-items:center;justify-content:center", "RAW"), "")
P[38] = ("#FFE8F1", B("left:54px;top:32px;width:230px;height:106px;border-radius:16px;background:#fff;border:4px solid #111;box-shadow:8px 8px 0 #111") + bars(76, 58, [120, 170], 12, 14, "#111", 6) + B("left:320px;top:52px;width:130px;height:62px;border-radius:14px;background:#7C5CFF;border:4px solid #111;box-shadow:6px 6px 0 #111"), "")
P[6] = ("#fff", B("left:0;top:0;width:150px;height:170px;background:#E11D48") + B("left:150px;top:0;width:100px;height:85px;background:#F59E0B") + B("left:150px;top:85px;width:100px;height:85px;background:#111") + B("left:250px;top:0;width:250px;height:110px;background:#2563EB") + B("left:250px;top:110px;width:250px;height:60px;background:#10B981"), "")
P[44] = ("#FFF6E5", B("left:40px;top:30px;width:80px;height:80px;border-radius:50%;background:#FF5A8A") + B("left:150px;top:44px;width:0;height:0;border-left:50px solid transparent;border-right:50px solid transparent;border-bottom:86px solid #25C2A0") + B("left:290px;top:28px;width:90px;height:90px;background:#FFD23F;border:5px solid #111;transform:rotate(12deg)") + B("left:400px;top:40px;width:60px;height:100px;background:radial-gradient(#111 3px,transparent 4px) 0 0/16px 16px") + B("left:60px;top:126px;width:330px;height:14px;background:repeating-linear-gradient(135deg,#3B5BFF 0 12px,transparent 12px 24px)"), "")
P[68] = ("#F3EDE0", B("left:54px;top:36px;width:98px;height:98px;border-radius:50%;background:#D62B20") + B("left:200px;top:36px;width:98px;height:98px;background:#1D4E9E") + B("left:346px;top:36px;width:0;height:0;border-left:56px solid transparent;border-right:56px solid transparent;border-bottom:98px solid #F2B705") + B("left:54px;top:146px;width:404px;height:5px;background:#111"), "")
P[77] = ("#0E0E0E", B("left:22px;top:-22px;font-size:210px;font-weight:900;color:#fff;line-height:1;letter-spacing:-10px", "119") + B("right:28px;bottom:22px;width:64px;height:10px;background:#F0863A"), "")
# ---- D. 어두운 화면 ----
P[7] = ("#000", B("left:36px;top:30px;width:150px;height:110px;border-radius:14px;background:#0B0B0B;border:1px solid #1F1F1F") + B("left:56px;top:50px;font-size:54px;font-weight:800;color:#fff;line-height:1", "82") + B("left:56px;top:112px;width:96px;height:8px;border-radius:4px;background:#22C55E") + "<svg class='abs' style='left:210px;top:30px' width='254' height='110'><polyline points='0,90 40,70 80,78 120,40 160,52 200,20 254,30' fill='none' stroke='#22C55E' stroke-width='4'/></svg>", "")
P[70] = ("#121314", B("left:36px;top:30px;width:204px;height:110px;border-radius:10px;background:#1B1C1E;border:1px solid #2C2E31") + bars(56, 54, [110, 150, 84], 10, 14, "#5C6066") + B("left:260px;top:30px;width:204px;height:110px;border-radius:10px;background:#1B1C1E;border:1px solid #2C2E31") + B("left:280px;top:52px;width:164px;height:44px;border-radius:8px;background:#F4F4F4") + B("left:280px;top:110px;width:70px;height:10px;border-radius:5px;background:#F0863A"), "")
P[51] = ("#04121C", "".join(B("left:0;top:%dpx;width:500px;height:1px;background:rgba(80,220,255,.12)" % y) for y in range(10, 170, 20)) + "<svg class='abs' style='left:0;top:0' width='500' height='170'><circle cx='250' cy='85' r='58' fill='none' stroke='#50DCFF' stroke-width='2' stroke-dasharray='6 8'/><circle cx='250' cy='85' r='34' fill='none' stroke='#50DCFF' stroke-width='3'/><path d='M250 20v26M250 124v26M185 85h26M289 85h26' stroke='#50DCFF' stroke-width='3'/><path d='M40 30h30M40 30v30M460 30h-30M460 30v30M40 140h30M40 140v-30M460 140h-30M460 140v-30' stroke='#50DCFF' stroke-width='3' fill='none'/><circle cx='250' cy='85' r='6' fill='#FF7A3D'/></svg>", "")
P[41] = ("#140A26", B("left:44px;top:36px;font-size:78px;font-weight:900;color:#00F0FF;line-height:1;text-shadow:5px 0 #FF2BD1,-3px 0 #FFF200;letter-spacing:2px", "NEON") + B("left:44px;top:128px;width:412px;height:6px;background:linear-gradient(90deg,#FF2BD1,#00F0FF);box-shadow:0 0 16px #FF2BD1") + B("left:330px;top:40px;width:126px;height:66px;border:2px solid #FF2BD1;box-shadow:0 0 14px #FF2BD1, inset 0 0 14px rgba(255,43,209,.5)"), "")
P[31] = ("#0B1220", "".join(B("left:%dpx;top:34px;width:132px;height:58px;border-radius:8px;background:#111B2E;border:1px solid #223150" % (36 + i * 148)) + B("left:%dpx;top:54px;width:18px;height:18px;border-radius:50%%;background:%s" % (52 + i * 148, c)) + B("left:%dpx;top:57px;width:70px;height:12px;border-radius:6px;background:#3B4B6B" % (82 + i * 148)) for i, c in enumerate(("#22C55E", "#F59E0B", "#EF4444"))) + "<svg class='abs' style='left:36px;top:104px' width='428' height='44'><polyline points='0,30 50,26 100,32 150,20 200,28 250,8 300,24 350,18 428,22' fill='none' stroke='#5CCBF7' stroke-width='3'/></svg>", "")
P[72] = ("#050805", B("left:36px;top:32px;font-family:ui-monospace,monospace;font-size:30px;font-weight:700;color:#35E06C;line-height:1.5", "&gt; status --all<br>&gt; ok_<span style='background:#35E06C;color:#050805'>&nbsp;</span>"), "")
# ---- E. 빛 · 그라데이션 ----
P[10] = ("#1B1140", B("left:-20px;top:-40px;width:260px;height:220px;border-radius:50%;background:#7C3AED;filter:blur(46px)") + B("left:170px;top:20px;width:240px;height:200px;border-radius:50%;background:#EC4899;filter:blur(50px);opacity:.9") + B("left:320px;top:-50px;width:240px;height:200px;border-radius:50%;background:#22D3EE;filter:blur(50px);opacity:.85"), "")
P[64] = ("#FFE9D6", B("left:0;top:0;width:500px;height:170px;background:radial-gradient(at 15% 20%,#FF9A8B 0,transparent 45%),radial-gradient(at 80% 15%,#A18CD1 0,transparent 45%),radial-gradient(at 55% 95%,#84FAB0 0,transparent 50%),radial-gradient(at 95% 80%,#8FD3F4 0,transparent 45%)"), "")
P[45] = ("linear-gradient(180deg,#2A0A5E 0%,#FF5FA2 62%,#FFB86B 100%)", B("left:190px;top:22px;width:120px;height:120px;border-radius:50%;background:linear-gradient(180deg,#FFE066,#FF5FA2);-webkit-mask:repeating-linear-gradient(180deg,#000 0 14px,transparent 14px 20px)") + B("left:-60px;top:112px;width:620px;height:120px;background:linear-gradient(#00F0FF 2px,transparent 2px) 0 0/100% 18px,linear-gradient(90deg,#00F0FF 2px,transparent 2px) 0 0/44px 100%;transform:perspective(160px) rotateX(58deg);transform-origin:top;background-color:#1A0540"), "")
P[40] = ("linear-gradient(135deg,#E3D5FF,#C7E9FF,#FFD6F1)", B("left:50px;top:44px;width:220px;height:80px;border-radius:40px;background:linear-gradient(180deg,#fff 0%,#C9B6FF 48%,#8F7BFF 52%,#D8CCFF 100%);border:3px solid #fff;box-shadow:0 8px 18px rgba(120,90,255,.4)") + "<svg class='abs' style='left:310px;top:22px' width='130' height='130'><path d='M65 0 L78 50 L130 65 L78 80 L65 130 L52 80 L0 65 L52 50Z' fill='#FF8AD8' stroke='#fff' stroke-width='4'/></svg>", "")
P[66] = ("#0B0B0F", B("left:54px;top:38px;font-size:88px;font-weight:900;color:#fff;line-height:1;text-shadow:-7px 0 #FF004C, 7px 0 #00E5FF;letter-spacing:4px", "SPLIT"), "")
P[11] = ("#0E1630", "<svg class='abs' style='left:0;top:0' width='500' height='170'><circle cx='250' cy='170' r='140' fill='none' stroke='#FF7A3D' stroke-width='16'/><circle cx='250' cy='170' r='104' fill='none' stroke='#F2C14E' stroke-width='16'/><circle cx='250' cy='170' r='68' fill='none' stroke='#2EC4B6' stroke-width='16'/></svg>" + B("left:0;top:0;width:500px;height:170px;background:repeating-linear-gradient(180deg,rgba(0,0,0,.28) 0 2px,transparent 2px 5px)"), "")
# ---- F. 배치 ----
P[53] = ("#F1F4F9", B("left:36px;top:22px;width:170px;height:126px;border-radius:14px;background:#0B1B33") + B("left:218px;top:22px;width:130px;height:58px;border-radius:14px;background:#fff;border:1px solid #D5DCE8") + B("left:360px;top:22px;width:104px;height:58px;border-radius:14px;background:#E8590C") + B("left:218px;top:90px;width:246px;height:58px;border-radius:14px;background:#fff;border:1px solid #D5DCE8") + bars(236, 108, [150, 96], 8, 10, "#C6D0E0"), "")
P[20] = ("#0B1B33", B("left:260px;top:0;width:240px;height:170px;background:linear-gradient(135deg,#27446F,#5E7FAE)") + B("left:230px;top:0;width:80px;height:170px;background:linear-gradient(90deg,#0B1B33,transparent)") + B("left:36px;top:36px;width:210px;height:26px;border-radius:4px;background:#fff") + B("left:36px;top:72px;width:150px;height:26px;border-radius:4px;background:#fff") + B("left:36px;top:116px;width:110px;height:30px;border-radius:8px;background:#E8590C"), "")
P[28] = ("#F1F4F9", "".join(B("left:%dpx;top:%dpx;width:100px;height:38px;border-radius:6px;background:#fff;border:1px solid #D5DCE8" % (30 + c * 112, 20 + r * 46)) + B("left:%dpx;top:%dpx;width:%dpx;height:8px;border-radius:4px;background:%s" % (40 + c * 112, 35 + r * 46, (60, 40, 76, 52)[(r + c) % 4], "#E8590C" if (r, c) == (1, 2) else "#9AA7BD")) for r in range(3) for c in range(4)), "")
P[30] = ("#FFFFFF", "".join(B("left:%dpx;top:26px;font-size:62px;font-weight:900;color:%s;line-height:1;letter-spacing:-2px" % (40 + i * 150, c), v) + B("left:%dpx;top:98px;width:86px;height:9px;border-radius:5px;background:#C6D0E0" % (42 + i * 150)) for i, (v, c) in enumerate((("96", "#0B1B33"), ("12", "#0B1B33"), ("3", "#E8590C")))) + B("left:40px;top:128px;width:420px;height:2px;background:#0B1B33"), "")
P[33] = ("#FFFFFF", B("left:36px;top:24px;width:200px;height:122px;border-radius:12px;background:#F1F4F9") + B("left:264px;top:24px;width:200px;height:122px;border-radius:12px;background:#FFF1E8;border:2px solid #E8590C") + "".join(B("left:%dpx;bottom:38px;width:30px;height:%dpx;border-radius:5px 5px 0 0;background:#A9B4C6" % (62 + i * 50, h)) for i, h in enumerate((40, 54, 34))) + "".join(B("left:%dpx;bottom:38px;width:30px;height:%dpx;border-radius:5px 5px 0 0;background:#E8590C" % (290 + i * 50, h)) for i, h in enumerate((62, 84, 70))), "")
P[29] = ("#FFFFFF", "".join(B("left:%dpx;top:%dpx;width:46px;height:28px;border-radius:4px;background:rgba(232,89,12,%.2f)" % (40 + c * 53, 20 + r * 34, a)) for r, row in enumerate(((.08, .15, .3, .55, .85, .6, .3, .12), (.1, .25, .5, .9, 1, .8, .4, .15), (.06, .12, .28, .6, .75, .45, .2, .08), (.05, .08, .15, .3, .4, .25, .1, .05))) for c, a in enumerate(row)), "")
# ---- G. 자연 · 손맛 ----
P[42] = ("#F2EEDF", B("left:-30px;top:60px;width:300px;height:180px;border-radius:60% 40% 55% 45% / 55% 60% 40% 45%;background:#8FA77A") + B("left:230px;top:-40px;width:320px;height:170px;border-radius:45% 55% 40% 60% / 60% 45% 55% 40%;background:#C9A77C") + B("left:330px;top:84px;width:140px;height:110px;border-radius:55% 45% 60% 40% / 45% 55% 45% 55%;background:#4F6B4A"), "")
P[60] = ("#EFE6D8", B("left:0;top:0;width:125px;height:170px;background:#B5654A") + B("left:125px;top:0;width:125px;height:170px;background:#D9B58C") + B("left:250px;top:0;width:125px;height:170px;background:#9CAF88") + B("left:375px;top:0;width:125px;height:170px;background:#5E6B56"), "")
P[83] = ("#FFFDF6", B("left:44px;top:32px;width:190px;height:104px;border:4px solid #222;border-radius:255px 18px 225px 20px/20px 225px 18px 255px;transform:rotate(-1.5deg)") + B("left:66px;top:58px;width:130px;height:0;border-top:4px solid #222;border-radius:50%;transform:rotate(1deg)") + B("left:66px;top:86px;width:96px;height:0;border-top:4px solid #222;transform:rotate(-2deg)") + B("left:280px;top:40px;width:170px;height:88px;border:4px solid #222;border-radius:20px 225px 18px 255px/255px 18px 225px 20px;background:repeating-linear-gradient(60deg,#FFD23F 0 6px,transparent 6px 14px);transform:rotate(2deg)"), "")
P[67] = ("#3A2A1C", B("left:60px;top:18px;width:380px;height:134px;background:linear-gradient(135deg,#C9A36B,#8A5A34);filter:sepia(.5) contrast(.9)") + B("left:60px;top:18px;width:380px;height:134px;background:radial-gradient(circle,transparent 40%,rgba(30,15,5,.75) 100%)") + "".join(B("left:%dpx;top:%dpx;width:16px;height:12px;border-radius:3px;background:#E9DCC3" % (24, 24 + i * 26)) + B("left:%dpx;top:%dpx;width:16px;height:12px;border-radius:3px;background:#E9DCC3" % (460, 24 + i * 26)) for i in range(5)), "")
_px = [".XX..XX.", "XXXXXXXX", "XXXXXXXX", ".XXXXXX.", "..XXXX..", "...XX..."]
P[52] = ("#1B1B2F", "".join(B("left:%dpx;top:%dpx;width:20px;height:20px;background:%s" % (170 + c * 20, 26 + r * 20, "#FF5A5A" if ch == "X" else "transparent")) for r, row in enumerate(_px) for c, ch in enumerate(row)) + "".join(B("left:%dpx;top:%dpx;width:20px;height:20px;background:#FFD23F" % (x, y)) for x, y in ((60, 40), (100, 100), (400, 60), (440, 120))), "")
P[78] = ("#F3EAD7", B("left:30px;top:20px;width:440px;height:130px;border:2px solid #5B3A29") + B("left:38px;top:28px;width:424px;height:114px;border:1px solid #5B3A29") + B("left:64px;top:52px;width:230px;height:20px;background:#1F4033") + bars(64, 88, [370, 300], 7, 12, "#6B5646", 0) + B("left:400px;top:46px;width:38px;height:38px;border-radius:50%;background:#7A1F2B"), "")

# 견본 묶음: (묶음 이름, 꼬리말, [번호 6개], 결론 띠)
GROUPS = [
 ("A", "기본기 — 글과 격자로 승부하는 스타일", "우리 교안과 보고의 바탕은 이 줄에서 고릅니다", [1, 12, 8, 50, 65, 55],
  "꾸밈이 아니라 여백 · 격자 · 굵기로 위계를 만드는 줄 — 우리 기본"),
 ("B", "깊이와 질감 — 그림자 · 유리 · 찰흙", "깊이를 꾸밈으로 쓰는 스타일은 거의 쓰지 않습니다", [3, 14, 2, 9, 19, 46],
  "그림자는 ‘떠 있는 것’(팝업 · 알림)에만. 유리 · 뉴모피즘은 대비가 낮아 뺍니다"),
 ("C", "강한 개성 — 굵은 선 · 원색 · 큰 글자", "원색과 굵은 선은 표지 · 포스터에서만 꺼냅니다", [4, 38, 6, 44, 68, 77],
  "보고 · 교안 본문에는 쓰지 않고, 표지 한 장 · 행사 포스터에만 골라 씁니다"),
 ("D", "어두운 화면 — 검정 · 먹색 · 관제 화면", "어두운 화면은 방이 어둡고 그림이 주인공일 때 씁니다", [7, 70, 51, 41, 31, 72],
  "어두운 방 · 영상 · 지도 · 상황판이면 어둡게. 네온과 번쩍임은 넣지 않습니다"),
 ("E", "빛과 그라데이션 — 오로라 · 네온 · 복고 미래", "이 줄이 바로 ‘AI가 만든 티’가 나는 스타일입니다", [10, 64, 45, 40, 66, 11],
  "여섯 가지 모두 안 씁니다 — 번지는 그라데이션과 빛은 뜻을 전하지 않습니다"),
 ("F", "배치 — 화면을 나누는 방식", "배치 스타일은 꾸밈이 아니라 정보의 순서입니다", [53, 20, 28, 30, 33, 29],
  "결재권자에게는 큰 숫자 셋(임원 대시보드), 상세는 붙임(밀집 대시보드)으로"),
 ("G", "자연과 손맛 — 흙색 · 손그림 · 복고", "따뜻한 스타일은 일반인 교육과 활동지에만 골라 씁니다", [42, 60, 83, 67, 52, 78],
  "소방 공무원 대상 자료에는 쓰지 않고, 어린이 · 일반인 자료에서만 고릅니다"),
]
# 견본 카드의 한 줄 풀이(번호 → 글, 40자 안쪽)
ONE = {
 1: "꾸밈을 빼고 여백 · 정렬 · 굵기로만 위계를 만든다", 12: "그림자 없이 색 면과 글자만. 빠르고 분명하다",
 8: "높은 대비 · 큰 글자 · 또렷한 초점 표시가 먼저", 50: "격자에 맞춘 큰 숫자와 한 가지 강조색",
 65: "신문 · 잡지처럼 단을 나눠 긴 글을 읽힌다", 55: "종이 색 바탕에 먹색 글자. 색을 거의 안 쓴다",
 3: "뒤가 비치는 흐린 유리판. 글자 대비가 약해진다", 14: "유리가 물처럼 일그러진다. 고급 브랜드용",
 2: "바탕과 같은 색이 볼록 · 오목. 경계가 흐리다", 9: "찰흙처럼 도톰하고 말랑하다. 어린이 대상",
 19: "흰 카드에 옅은 그림자. 뉴모피즘을 읽기 쉽게 고친 것", 46: "그림자 세기로 앞뒤 층을 나눈다",
 4: "굵은 검은 선 · 원색 · 딱딱한 그림자. 날것", 38: "브루탈리즘에 파스텔과 둥근 모서리를 더한 것",
 6: "채도 높은 색 면을 큼직하게 맞붙인다", 44: "점 · 물결 · 세모가 흩어진 1980년대 장식",
 68: "원 · 네모 · 세모와 빨강 · 파랑 · 노랑", 77: "글자 자체가 그림. 숫자 하나를 화면 가득",
 7: "순검정 바탕에 내용만 밝게. 영상 · 지도가 산다", 70: "먹색 바탕 · 가는 테두리 · 강조색 하나",
 51: "가는 선 · 조준 고리 · 눈금. 관제 화면의 말투", 41: "네온 분홍 · 청록과 깨진 화면 효과",
 31: "상태 점(초록 · 노랑 · 빨강)과 흐르는 선 그래프", 72: "검정 바탕 초록 고정폭 글자",
 10: "여러 색이 흐릿하게 번지는 배경", 64: "색 점 여러 개가 부드럽게 섞인 배경",
 45: "분홍 · 청록 노을과 격자 바닥. 1990년대 복고", 40: "크롬 광택 · 별 · 풍선 같은 단추",
 66: "글자가 빨강 · 청록으로 갈라져 보이는 효과", 11: "옛 SF 의 동심원 · 주사선 · 주황과 청록",
 53: "크기가 다른 칸을 도시락처럼 빈틈없이 맞춘다", 20: "큰 그림 한 장 + 제목 + 단추 하나",
 28: "작은 칸 여러 개에 숫자를 빽빽이. 분석 담당자용", 30: "큰 숫자 서너 개와 추세 하나. 결정용",
 33: "같은 틀 두 개를 나란히 — 전과 후, 지난해와 올해", 29: "칸의 진하기로 몰린 곳을 보여 준다",
 42: "흙색 · 풀색과 잎 같은 둥근 덩어리", 60: "점토 · 모래 · 세이지 색을 평평한 면으로",
 83: "삐뚤빼뚤한 손그림 선과 빗금", 67: "세피아 색 · 가장자리 어둡게 · 필름 구멍",
 52: "네모 점으로 찍은 그림. 옛 게임기", 78: "양피지 색 · 겹 테두리 · 짙은 초록과 자주",
}
