"""08 구획(빠진 미니어처 모두)의 목록과 보기용 작은 판(media/iso/t-*). 2026-12-25 사용자 요청 "모든 결과물은 담아".
원본(한 장 1~2MB)을 그대로 실으면 교안이 무거워 칸 크기의 두 배로 줄인 판을 쓴다. 원본 이름은 장마다 노트에 적는다.
쓰기: python3 tools/iso-ref/allpics.py (이미 있는 판은 건너뜀) → gen.py"""
import re, os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageSequence
MM = "taestep/media/"; OUT = MM + "iso/t-"
def L(pre, s, suf=".jpg"): return [(pre + a.split("=")[0] + suf, a.split("=")[1]) for a in s.split(" / ")]
G = "firstin-g-"; P = "firstin-s-"
DAY1 = L(G, "street-n=빈 거리 / road2=출동 길 / enroute2=출동 중 / arrive-n=현장 도착 / arrive2-n=도착 · 지휘관 하차 / cmd0-n=지휘관 없는 판 / cmd-n=지휘 · 무전 / assign-n=임무 지시")
DAY2 = L(G, "request-n=추가 차량 도착 / deploy-n=차량 배치 / entry-n=호스 끌고 진입 / cutz2-n=건물 속이 보이는 판 / rescue-n=구조 뒤 / handover-n=지휘권 이양 ① / handover2-n=지휘권 이양 ② / after-n=진압 뒤 정리")
DUSK1 = L(G, "street-n-d=빈 거리 / road2-d=출동 길 / enroute2-d=출동 중 ① / enroute3-e=출동 중 ② / arrive2-n-d=현장 도착 / cmd0-nw-d=지휘관 없는 판 / cmd-n-d=지휘 · 무전 / assign-nw-d=임무 지시")
DUSK2 = L(G, "request-nw-d=추가 차량 도착 / deploy-nw-d=차량 배치 / entry-n-d=호스 끌고 진입 / cutz2-n-d=건물 속이 보이는 판 / rescue-n-d=구조 뒤 / handover-n-d=지휘권 이양 / after-n-d=진압 뒤 정리 / roof-r-d=옥상 구조대상자")
DUSK3 = L(G, "front-d=표지 · 정면 / cmd-d=지휘 · 가까이 / entry-d=진입 · 가까이 / handover-d=이양 · 가까이 / entry-nw-d=진입 · 넓게 / street-w-f-d=빈 거리 · 넓게 / cmd-w-f-d=지휘 · 넓게 / entry-w-f-d=진입 · 옆길까지")
EVE1 = L(G, "street-n-h=빈 거리 / arrive2-n-h=현장 도착 / cmd0-nw-h=지휘관 없는 판 / cmd-n-i=지휘 · 무전 / assign-nw-h=임무 지시 / request2-nw-h=추가 차량 도착 / deploy2-nw-h=차량 배치 / entry-n-i=호스 끌고 진입")
EVE2 = L(G, "cutz2-n-h=건물 속이 보이는 판 / rescue-n-i=구조 뒤 / handover2-n-i=지휘권 이양 / after-n-i=진압 뒤 정리 / street-w-f-h=빈 거리 · 넓게 / cmd-w-f-i=지휘 · 넓게 / entry-w-f-i=진입 · 넓게 / entry-nw-h=진입 · 더 넓게")
# 「실기평가표 해설」이 지금 쓰는 배경(2026-12-26 사용자 요청 「50페이지 · 지금 교안 배경처럼」) — 해설집 배경이 바뀌면 여기 이름부터 바꾼다
CUR1 = L(G, "street-n-h-c6=빈 거리 / arrive2-n-h-c7h-u=현장 도착 / cmd0-nw-h-c9h=지휘관 없는 판 / cmd-n-i-c9h=지휘 · 무전 / assign-nw-h-c10h-u-k=임무 지시 / request3-nw-h-c9h=추가 차량 도착 / deploy2-nw-h-c9h=차량 배치 / entry-n-i-c9h=호스 끌고 진입")
CUR1 = [(s.replace("-k.jpg", "-k.webp"), k) for s, k in CUR1]
CUR2 = L(G, "cutz2-n-h-c15h=세대마다 다른 집 안 / rescue-n-i-c12h=구조 뒤 / handover2-n-i-c14t=지휘권 이양 / entry-n-i-c12h=불 끈 뒤 · 출입구 / street-w-f-h-c6=빈 거리 · 넓게 / cmd-w-f-i-c9h=지휘 · 넓게 / entry-w-f-i-c9h=진입 · 넓게 / cmd-w-f-i-c12h=불 끈 뒤 · 넓게")
CUR3 = L(G, "front-d-c3h=표지 · 정면 / entry-i-c9h=진입 · 가까이 / handover2-i-c9t=이양 · 가까이 / after-f-eh=정리 · 가까이 / enroute-f-g=출동 중 · 가까이")
EVE3 = L(G, "cmd-i=지휘 · 가까이 / entry-i=진입 · 가까이 / handover2-i=이양 · 가까이 / after-f-e=정리 · 가까이 / enroute-f-e=출동 중 · 가까이")
WIDE1 = L(G, "cmd0-nw=지휘관 없는 판 / cmd-nw=지휘 / assign-nw=임무 지시 / request-nw=추가 차량 도착 / deploy-nw=차량 배치 / entry-nw=진입 / street-w-f=빈 거리 · 옆길까지 / cmd-w-f=지휘 · 옆길까지")
WIDE2 = L(G, "entry-w-f=진입 · 옆길까지 / cmd0-w=받침 · 지휘관 없음 / assign-w=받침 · 임무 지시 / deploy-w=받침 · 배치 / cut1-w=받침 · 단면 / entry-w-r=받침 · 옥상 사람 / cmd-wr=받침 · 왼쪽 비움 / roof-r=옥상 가까이")
W2 = L(G, "street-w2=동네 · 빈 거리 / cmd-w2=동네 · 지휘 / entry-w2=동네 · 진입 / handover-w2=동네 · 이양")
POV = L("firstin-", "g-pov1=곧은 길 / g-pov2=굽은 길 · 연기 / g-pov3=불난 빌라 정면")
# 등에 멘 공기용기는 은색(2026-12-26 사용자 지적) — 검정이던 조각은 은색 판(이름 끝 2, tools/firstin-deck/cut/r21_silver.py)을 싣는다
C = "iso/s-"                                                                 # 깨진 곳을 고친 판(clean.py, 2026-12-26)
FIG = L(C, "cmdr-front-c=현장지휘관 / crew-front-c=진압대원 / rescue-front-c=구조대원", ".png") + L(P, "re02=구조대원 · 옆 / en02=진입 자세 / team2=방수조 2명", ".png") + L(C, "nozzle-c=방수조 · 선 자세", ".png") + L(P, "roofman2=옥상 구조대상자", ".png")
FIGD = L(C, "cmdr-front-cd=지휘관 / crew-front-cd=진압대원 / rescue-front-cd=구조대원", ".png") + L(P, "re0-d2=구조 · 옆", ".png") + L(C, "rescue-back-ed2=구조 · 등", ".png") + L(P, "en0-d2=진입 / team-d2=방수조", ".png") + L(C, "nozzle-cd=방수조 · 섬 / crew-back-cd-h=대원 · 등 / cmdr-back-cd-h=지휘관 · 등 / cmdr-back2-ed-h=지휘 · 무전", ".png") + L(P, "pilot-d=드론 조종", ".png")
WALK = L(C, "walk-cmdr-c=지휘관 / walk-crew-c=진압대원 / walk-rescue-c=구조대원", ".png") + [("iso/s-re24-hf.webp", "구조 · 옆"), ("firstin-s-en24-v.webp", "진입 · 옆")] + L(P, "climb=계단 오르기", ".png")
WALKD = L(C, "walk-cmdr-cd=지휘관 / walk-crew-cd=진압대원 / walk-rescue-cd=구조대원", ".png") + [("iso/s-re24-d-hf.webp", "구조 · 옆"), ("firstin-s-en24-d-w.webp", "진입 · 옆")]      # 2026-12-27 해설집이 쓰는 25칸 띠
CAR = L(P, "ev=전기차 / amb4-dl=구급차 · 저녁", ".png") + L(C, "pump-ed=펌프차 · 저녁 / tank-ed=물탱크 · 저녁", ".png") + L(P, "van-dl=지휘차 · 저녁 / tent4-dl=임시의료소", ".png") + L(C, "lz-ed=드론 이착륙장", ".png") + L(P, "ladder=복식사다리", ".png") + [("firstin-o-amb.png", "구급차 · 받침"), ("iso/s-drone2-e.png", "조명 드론")]
LENS = [(a if "/" in a else P + a, b) for a, b in [("lens-ev.jpg", "전기차 확대"), ("lens-ladder3.jpg", "사다리 확대"), ("iso/s-lens-pump-h.webp", "방수구 확대"), ("lens-tank2.webp", "급수 확대"), ("iso/s-lit-cmd-h.webp", "조명 · 지휘관"),
        ("iso/s-lit-entry-h.webp", "조명 · 출입구"), ("lit-hand-w.webp", "조명 · 이양"), ("iso/s-lit-resc-h.webp", "조명 · 구조"), ("lit-roof.webp", "조명 · 옥상")]] + [("firstin-g-entry-top-n.png", "건물 윗부분")]
MOVE = L(P, "flamev=큰 불꽃 · 앞 판 / smokev=검은 연기 · 앞 판 / waterb=굵은 물줄기 / water=가는 물줄기", ".webp") + [("iso/s-sup2-e.webp", "급수 호스 ①")] + L(P, "sup3=급수 호스 ② / debris=떨어지는 물체 / spot=드론 조명 / orbit6=드론 한 바퀴", ".webp") + [("firstin-s-monl-d.webp", "드론 영상 화면")]
NEW = [("iso/mci-goal-02.webp", "지휘소 · 상황판"), ("iso/mci-goal-01.webp", "의료소 · 부드러운 끝"), ("iso/mci-goal-03.webp", "분류 구역 · 부드러운 끝"), ("firstin-s-lens-atk-w.webp", "방수조 확대"),      # 2026-12-26 에 들어온 것
       ("firstin-s-roomfire.webp", "방 전체 불길 · 앞 판"), ("firstin-s-winfire2f.webp", "창문 불길 · 앞 판"), ("firstin-s-plume.webp", "굵은 연기 기둥 · 앞 판"), ("firstin-v-follow-e.jpg", "출동 차량 줄 · 따라가기")]
NEW2 = [("firstin-s-dia-pump.png", "펌프차 · 작은 판"), ("firstin-s-cmdr-hd3-d.webp", "지휘관 · 뒷모습"), ("iso/fig-cmdr-point-l.webp", "지휘관 · 왼팔 가리키기"), ("firstin-g-arrend-c.jpg", "도착 마지막 장면"),      # 정기 3회차(2026-12-26)
        ("firstin-g-cutz2-n-h-c17h.jpg", "건물 속 · 4층 구조대상자"), ("iso/mci-place-soft.webp", "버스 사고 · 부드러운 끝"), ("firstin-v-follow-arr-sim.webp", "차량 도착 · 따라가기"), ("firstin-v-orbit-sim.webp", "방면 돌아보기 · A방면")]
NEW3 = [("firstin-s-cmdr-act3-d.webp", "지휘관 · 가리키며 지시"), ("firstin-s-cmdr-listen4.webp", "지휘관 · 무전 듣기"), ("iso/s-retalk3-hf.webp", "구조대원 · 무전 뒤 출발"), ("firstin-s-rit-ladder.webp", "사다리 옮겨 세우기"),      # 정기 4회차(2026-12-27)
        ("iso/s-aid-n.webp", "부축해 걷기"), ("iso/s-carry-w.webp", "들것 나르기"), ("firstin-s-radiocrew.webp", "방수조 · 호스 끌고 대기"), ("firstin-s-hover.webp", "드론 · 떠 있기")]
NEW5 = [("firstin-s-st-cyber-a.webp", "사이버교육 · 온라인 강의"), ("firstin-s-st-class-a.webp", "집합교육"), ("firstin-s-st-exam-a.webp", "실기평가 · 응시자"), ("firstin-s-how-room-a.webp", "평가자 · 평가관실"),      # 해설집 7 · 9쪽(2026-12-27)
        ("firstin-s-evcard-a.webp", "전기차 화재 · 앞 판"), ("firstin-s-how-radio-a.webp", "무전기 · 옛 판"), ("firstin-s-how-villa.webp", "빌라"), ("firstin-s-how-gosi.webp", "고시원")]
NEW6 = [("firstin-s-lens-cover2.webp", "질식소화덮개"), ("firstin-s-lens-pool2.webp", "이동식 소화수조"), ("firstin-s-ch-ev4.webp", "전기차 방수"), ("firstin-s-ch-a3.webp", "번지는 불 · 의료소"),      # 해설집 40 · 47쪽(2026-12-27)
        ("firstin-s-ch-b3.webp", "창으로 나오는 불"), ("iso/s-hose-supply-a.webp", "급수 수관 · 새 판"), ("firstin-s-scar-b.webp", "외장재 빠진 벽"), ("firstin-s-prone-a.webp", "쓰러진 대원")]
NEW7 = [("firstin-s-key-do-v-u5.webp", "지휘관 가까이 · 지시"), ("firstin-s-key-say-v.webp", "지휘관 가까이 · 무전"), ("firstin-g-ex-safety.jpg", "인원점검 · 세로 배경"), ("firstin-floor3d-still-d2.jpg", "통제석 네 자리"),      # 정기 6회차(2026-12-28)
        ("firstin-floor3d-still-d4.jpg", "훈련장 한 층 배치"), ("firstin-s-how-apt.webp", "아파트"), ("firstin-s-how-sing.webp", "노래방"), ("firstin-s-how-site.webp", "공사장")]
NEW8 = [("iso/s-sit-control-c.webp", "통제석 요원 · 헤드셋"), ("iso/s-sit-control-boom-c.webp", "통제석 요원 · 마이크"), ("iso/s-sit-eval-c.webp", "평가관 · 보는 중"), ("iso/s-sit-eval-write-c.webp", "평가관 · 적는 중"),      # 해설집 4쪽(2026-12-28 사용자 요청 「새 의자랑 통제석 인물 넣어줘」, 만든 도구 ochair.py)
        ("iso/s-ochair-back-a.webp", "사무용 의자 · 뒤"), ("iso/s-ochair-front-a.webp", "사무용 의자 · 앞"), ("iso/s-desk-control-a.webp", "통제석 책상"), ("firstin-floor3d-still-d3.jpg", "평가관실 세 자리")]
NEW9 = [("iso/s-stand-radio-back-b.webp", "평가자 · 뒤"), ("iso/s-stand-radio-side-b.webp", "평가자 · 옆"), ("iso/s-stand-radio-front-b.webp", "평가자 · 앞"), ("iso/s-sit-eval-think-b.webp", "평가관 · 생각 중"),      # 온몸 입체(2026-12-28 사용자 요청 「새 입체 인물 넣어줘」, 만든 도구 people/)
        ("iso/s-sit-eval-side-b.webp", "평가관 · 옆"), ("iso/s-sit-eval-front-b.webp", "평가관 · 앞"), ("iso/s-sit-control-side-b.webp", "통제석 · 옆"), ("iso/s-sit-control-front-b.webp", "통제석 · 앞")]
NEW10 = [("firstin-s-side-pump-a.webp", "펌프차 · 옆모습"), ("firstin-s-side-tank-a.webp", "물탱크차 · 옆모습"), ("firstin-s-side-amb-a.webp", "구급차 · 옆모습"), ("firstin-s-radio-b.webp", "무전기 · 세운 모습"),      # 해설집 10 · 15 · 22 · 36 · 40 · 42쪽(2026-12-28 사용자 요청)
        ("firstin-s-prop-gas-b.webp", "LP가스 용기"), ("firstin-s-prop-elec-b.webp", "전봇대 변압기"), ("firstin-s-dx-crack-ta.webp", "벽 균열"), ("firstin-s-dx-fall-ta.webp", "외장재 낙하")]
NEW13 = [("iso/i50-25-b.webp", "현장지휘관 · 무전"), ("iso/i50-hand-e.webp", "지휘권 이양 · 무전기"), ("firstin-s-who-crew-b.webp", "진압대원 · 검정"), ("firstin-s-who-resc-b.webp", "구조대원 · 적색"),
         ("firstin-s-ind-assess-n.webp", "상황평가"), ("firstin-s-ind-order-e.webp", "임무 지시"), ("firstin-s-ind-claim-d.webp", "지휘권 선언"), ("firstin-s-ind-hand-n.webp", "이양 · 작은 칸")]      # 2026-12-28 헬멧 앞 새매 = 공식 도안(firstin-deck/cut/r74_emblem.py)
NEW14 = [("iso/i50-26-b.webp", "진압대원 · 관창"), ("iso/i50-27-b.webp", "구조대원 · 로프"), ("iso/i50-28-b.webp", "구급대원 · 태블릿"), ("iso/i50-30-b.webp", "기록 담당"),
         ("firstin-s-meet-l-a-u5.webp", "지휘관 · 가리키기"), ("firstin-s-meet-r-c-u5.webp", "상급지휘관 · 듣기"), ("firstin-s-prac-crew-a.webp", "교신 · 대원 셋"), ("firstin-s-who-ems-b.webp", "구급대원 · 얼굴")]      # 정기 8회차(2026-12-29)
TALL2 = [("firstin-g-ex-priority.jpg", "층별 단면", "3층은 불을 끄고<br>4층은 사람을 찾는 장면"), ("firstin-g-ex-risk.jpg", "2차 위험", "차에 붙은 불과 떨어진<br>외장재가 함께 보이는 장면"), ("firstin-g-ex-handover-b-u5.webp", "지휘권 인수인계", "지휘차 앞에서 마주 선<br>두 지휘관")]
NEW12 = [("firstin-s-ind-assess-b.webp", "상황평가 · 보고"), ("firstin-s-ind-tactic-b.webp", "불길에 방수"), ("firstin-s-ind-order-b.webp", "임무 지시"), ("firstin-s-ind-rescue-b.webp", "구조 → 구급차"),
         ("firstin-s-ind-ask-b.webp", "질의응답"), ("firstin-s-ind-claim-b.webp", "지휘권 선언"), ("firstin-s-ind-plan-b.webp", "전략 갈림길"), ("firstin-s-ind-more-b.webp", "소방 · 경찰 지원")]      # 2026-12-28 해설집 17쪽 지표 열세 개를 한 기준의 무대로 맞춘 것(cut/r67_stage.py)
NEW11 = [("firstin-s-ind-info-b.webp", "정보수집 · 전파"), ("firstin-s-ind-water-b.webp", "소화전 → 물탱크차"), ("firstin-s-ind-risk-b.webp", "드론 · 영상 송출"), ("firstin-s-ind-radio-b.webp", "무전 교신"),
        ("firstin-s-ind-hand-b.webp", "상급지휘관 대면보고"), ("iso/s-term-a.webp", "차량 단말기"), ("iso/s-hydrant-a.webp", "소화전 · 수관"), ("firstin-v-arrloop-a.jpg", "도착 뒤 불타는 빌라")]      # 2026-12-28 해설집 17 · 22쪽
TALL = [("firstin-g-ex-deploy.jpg", "차량 배치 · 급수", "펌프차와 물탱크차를<br>호스로 이은 장면"), ("firstin-g-ex-assign-b-k.webp", "방수", "두 명이 호스를 잡고<br>물을 쏘는 장면"),      # 세로 배경 2000×2160(2026-12-28 사용자 요청)
        ("firstin-g-ex-radio.jpg", "지휘관 무전", "드론 영상 화면을 두고<br>무전하는 지휘관"), ("firstin-g-ex-request.jpg", "사다리차 도착", "추가로 부른 차가<br>골목에 들어온 장면")]
ROOMD = [("firstin-g-evalroom3-nt2.jpg", "평가실 · 어두운 바탕"), ("firstin-g-control3-nt.jpg", "119종합상황실 · 어두운 바탕")]
NEW4 = [("firstin-g-cmd-n-i-c12h.jpg", "불 끈 뒤 · 지휘"), ("firstin-g-entry-n-i-c11h.jpg", "진입 · 골목 어둡게"), ("firstin-g-deploy-nw-h-c9k.jpg", "차량 배치 · 넓게"), ("firstin-g-entry-nw-h-c9h.jpg", "진입 · 넓게"),      # 정기 5회차(2026-12-27)
        ("iso/s-aerial-e.png", "고가사다리차 · 저녁"), ("firstin-s-late-pump-f.png", "후착 펌프차"), ("iso/mci-amb-mini.png", "구급차 · 새 판"), ("firstin-s-atk-c.webp", "진압 호스")]
DOOR = [("iso/s-litter-medic-b.webp", "들것째 구급대에 인계"), ("firstin-s-late-tank-f.png", "후착 물탱크차")]      # 2026-12-27 해설집 28 · 34 · 42쪽
ICON = [("tongje-n-%s.png" % "clip goal safe amb radio sup hyd-b".split()[i], n) for i, n in enumerate(["상황조사반", "현장지휘반", "안전관리반", "구급지휘반", "통신지원반", "자원지원반", "급수관리반"])] + [("iso/s-star-y.webp", "별 · 노랑"), ("iso/s-star-o.webp", "별 · 주황"), ("tongje-ic-30.png", "펌프차"), ("tongje-ic-29.png", "구급차"), ("iso/s-amb3d-f.png", "구급차 · 흰색")]
MENU = [("deck", "교안"), ("drone", "드론"), ("doc", "문서"), ("indoor", "지도"), ("ictc", "센터"), ("send", "전송"), ("library", "자료실"), ("note", "회의"), ("skins", "스킨"), ("home", "홈")]
VID = [("firstin-v-door10-c1.mp4", 3.6), ("firstin-v-door10-c2.mp4", 5), ("firstin-v-door10-c3.mp4", 6), ("firstin-v-door10-c4.mp4", 5), ("firstin-v-judges2.mp4", 1), ("firstin-cover.mp4", 5), ("firstin-cover-c.mp4", 5), ("firstin-cover-d.mp4", 5), ("mbrief/opening-icc-fire.mp4", 7), ("mbrief/opening-icc-action-j.mp4", 8), ("firstin-cover-g.mp4", 8), ("firstin-v-follow-e.mp4", 1), ("firstin-v-follow-arr-e.mp4", 11), ("firstin-v-orbit-h.mp4", 0.2), ("firstin-v-povgo-b.mp4", 1), ("firstin-v-povarr-b.mp4", 6), ("firstin-v-povgo-f.mp4", 2), ("firstin-v-povarr-c.mp4", 9),
       ("firstin-v-door13-c1.mp4", 3.4), ("firstin-v-door13-c2.mp4", 9.6), ("firstin-v-door13-c3.mp4", 7.6), ("firstin-v-door12-c4.mp4", 5.2), ("firstin-v-judges-sim.mp4", 1), ("firstin-v-follow-arr-sim.mp4", 11), ("firstin-v-orbit-sim.mp4", 0.2), ("firstin-v-povgo-g.mp4", 2),
       ("command-v-enroute-a.mp4", 1), ("command-v-take-a.mp4", 1), ("command-v-orb21-b.mp4", 1), ("command-v-strat-b.mp4", 1), ("command-v-prio-f.mp4", 17), ("command-v-zone-a.mp4", 12),
       ("command-v-town-wide-a.mp4", 1), ("command-v-town-desc-a.mp4", 6), ("command-v-town-pov1-a.mp4", 4), ("command-v-town-pov2-a.mp4", 4), ("command-v-town-radio-a.mp4", 3), ("command-v-town-arrive-a.mp4", 5), ("iso/command-v-pass-d-r.mp4", 10), ("iso/firstin-cover-i.mp4", 7), ("firstin-v-view360-e.mp4", 11)]
# 대원이 서 있는 배경 — 작은 헬멧까지 새 헬멧으로 바꿔 싣는다(helm_bg.py, 2026-12-27 사용자 요청). 원본은 그대로
HM = "arrive arrive2 cmd cmd0 assign request request2 request3 deploy deploy2 entry cutz2 cut1 rescue handover handover2 after front".split()
def hm(src): b = os.path.basename(src); return b.startswith(G) and b.endswith(".jpg") and not __import__("re").search(r"(c\d+|f-e)[hkt]$", b[:-4]) and b[len(G):-4].split("-")[0] in HM
NEW15 = [("firstin-s-dx-cut-ia.webp", "층마다 나눈 배치"), ("firstin-s-dx-act-ia.webp", "3층 진압"), ("firstin-s-dx-def-ia.webp", "바깥에서 방수"), ("firstin-s-dx-hyd-ga.webp", "소화전 연결"),
         ("firstin-s-dx-enter-a.webp", "문 조금 열고 방수"), ("firstin-s-dx-bdraft-a.webp", "백드래프트"), ("firstin-s-dx-wait1-a.webp", "대기 1단계 · 현장 앞"), ("firstin-s-dx-wait2-a.webp", "대기 2단계 · 자원대기소")]      # 정기 9회차(2026-12-29)
NEW16 = [("firstin-s-dx-ev-ia.webp", "불붙은 차"), ("firstin-s-dx-crack-ia.webp", "벽 균열"), ("firstin-s-dx-fall-ja.webp", "떨어진 외장재"), ("firstin-s-dx-gas2-ja.webp", "LP가스 용기"),
         ("firstin-s-dx-hot-ga.webp", "발화점 · 전기히터"), ("firstin-s-dx-down-ga.webp", "쓰러진 대원"), ("firstin-s-dx-carry-jba.webp", "들것 운반"), ("firstin-s-dx-two-jba.webp", "옥상 구조대상자")]
_NOGAP = {"iso/s-crew-front-c.png", "iso/s-crew-front-cd.png", "iso/s-nozzle-c.png", "iso/s-nozzle-cd.png", "iso/s-walk-crew-c.png", "iso/s-walk-crew-cd.png", "firstin-s-en02.png", "firstin-s-en0-d2.png", "firstin-s-team2.png", "firstin-s-team-d2.png", "firstin-s-radiocrew.webp"}      # 팔 안쪽 배경 조각을 비운 판(armgap.py)
FIGD[:] = [("iso/s-cmdr-back-gld.webp" if s == "iso/s-cmdr-back-cd-h.png" else s, k) for s, k in FIGD]      # 장갑 낀 손으로 새로 그린 판(2026-12-29, gloves.py)
for _l in (FIG, FIGD, WALK, WALKD, NEW3): _l[:] = [((s[:s.rindex(".")] + "-g.webp") if s in _NOGAP else s, k) for s, k in _l]
FAC1 = [("command-ask-d.webp", "공장 앞 · 저녁"), ("command-v-atk-e-b.webp", "공격전략 · 안으로 방수"), ("command-v-crit-e-b.webp", "지붕이 뚫림"), ("command-v-col-m-b.webp", "벽 · 지붕 붕괴"),
        ("command-v-def-e-a.webp", "방어전략 · 사다리차"), ("command-v-in-e-a.webp", "공장 안 · 위에서"), ("command-v-area-e-a.webp", "구역 배치 · 위에서"), ("command-v-cho-e-a.webp", "초진")]      # 정기 10회차(2026-12-30) 「실기평가표 해설 (지휘대장)」
FAC2 = [("command-s-goal-say-b.webp", "지휘대장 무전"), ("command-s-board-a.webp", "상황판 설명"), ("command-s-meeting-a.webp", "작전회의"), ("command-s-rit-b.webp", "RIT 지정"),
        ("command-s-out-b.webp", "대원 · 작업자 대피"), ("command-s-staging-a.webp", "자원대기소"), ("command-s-medical-a.webp", "임시의료소"), ("command-s-therm-a.webp", "열화상 확인")]
FAC3 = [("command-s6-go-b.webp", "선발대 출동"), ("command-s6-radio-b.webp", "지휘대장 무전"), ("command-s6-attack-b.webp", "공격전략 · 방수"), ("command-s6-escape-b.webp", "긴급 대피"),
        ("command-s6-defense-b.webp", "방어전략 · 방수포"), ("command-s6-finish-b.webp", "잔불 확인 · 열화상"), ("command-ag-meeting-b.webp", "현장지휘소 회의"), ("command-ag-rest-b.webp", "대원 휴식")]      # 정기 11회차(2026-12-30) 같은 교안 6 · 14쪽
FAC4 = [("command-s-smoke-b.webp", "멀리서 본 연기"), ("command-v-go-e-b.webp", "출동 행렬 · 멀리"), ("command-s-convoy-b.webp", "출동 행렬 · 가까이"), ("command-v-now-d1-f.webp", "드론 화면 · 접근"),
        ("command-v-now-v3-b.webp", "불이 커진 골목"), ("command-v-now-v4-b.webp", "방수 시작"), ("command-v-now-d2-f.webp", "드론 화면 · 막힌 입구"), ("command-s-now-workers-a.webp", "고립된 작업자 둘")]      # 정기 12회차(2026-12-31) 같은 교안 출동 · 상황 영상의 그림
FAC5 = [("command-v-enroute-a.webp", "지휘차와 출동 행렬"), ("command-s-uvq1-a.webp", "선착대장과 만남"), ("command-s-uvmeet-a.webp", "현장을 가리키며 인계"), ("command-s-uvq4-a.webp", "무전 · 가까이"),
        ("command-s-uvorder-a.webp", "임무 지시"), ("command-s-np2l-a.webp", "상황판 앞 설명"), ("command-s-np3l-a.webp", "도면 보고 전달"), ("command-v-strat-b.webp", "어깨너머로 본 현장")]
FAC6 = [("command-s-nr1l-a.webp", "장비 서로 확인"), ("command-s-na1l-a.webp", "공격전략"), ("command-s-na2l-a.webp", "방어전략"), ("command-s-na3l-a.webp", "병행전략"),
        ("command-s-nr2l-a.webp", "작업자 구조"), ("command-s-nr4l-a.webp", "남은 불 끄기"), ("command-s-nr5l-a.webp", "배수구 막기"), ("command-s-nz1l-a.webp", "통제선")]      # 정기 14회차(2027-01-01) 지휘대장 교안 17~29쪽이 지금 쓰는 그림
FAC7 = [("command-v-macro0-a.webp", "현장 전체"), ("command-v-macro2-a.webp", "상황평가 · 보고"), ("command-v-macro3-a.webp", "먼저 구하고 길 지키기"),
        ("command-v-macro4-a.webp", "소방력 배치 · 급수"), ("command-v-macro5-a.webp", "대응조직 · 진행 확인"), ("command-v-macro6-a.webp", "대원을 구할 팀 대기")]      # 정기 15회차(2027-01-01) 지휘대장 교안 13쪽
TOWN = [("command-v-town-wide-a.mp4", "하늘에서 본 단지"), ("command-v-town-desc-a.mp4", "행렬로 내려가기"), ("command-v-town-pov1-a.mp4", "차 안으로 들어가기"), ("command-v-town-pov2-a.mp4", "차 안 · 무전기"), ("command-v-town-radio-a.mp4", "무전이 뒤차로"), ("command-v-town-arrive-a.mp4", "불난 공장 도착")]      # 정기 16회차(2027-01-02) 같은 교안 17 · 18쪽
FACV = [("command-v-take-a.mp4", "도착 · 지휘권 인수"), ("command-v-orb21-b.mp4", "드론으로 네 방면 돌기"), ("command-v-strat-b.mp4", "전략을 정하는 자리"), ("command-v-prio-f.mp4", "진입 · 방수 · 구조"), ("iso/command-v-pass-d-r.mp4", "작업자를 데리고 나오기"), ("command-v-zone-a.mp4", "통제선과 시민 안내")]
SIM = [("firstin-s-simwin-a.webp", "창에서 나오는 불"), ("firstin-s-simbig-a.webp", "커진 창 불"), ("firstin-s-simroom-b.webp", "거실 불 · 짙은 연기"), ("firstin-s-simfull-b.webp", "방 전체가 탐"),
       ("firstin-s-simmini-a.webp", "작은 불"), ("firstin-s-simevcard-a.webp", "전기차 불"), ("firstin-s-lens-simev-a.webp", "전기차 불 · 확대"), ("firstin-s-dx-smoke-ta.webp", "창 불 · 가까이")]      # 정기 12회차 — 해설집이 오늘 바꾼 움직이는 불 · 연기
_H5 = {"firstin-s-en02-g.webp": "iso/firstin-s-en02-g-h5.webp", "firstin-s-en0-d2-g.webp": "iso/firstin-s-en0-d2-g-h5.webp", "firstin-s-team2-g.webp": "iso/firstin-s-team2-g-h5.webp", "firstin-s-team-d2-g.webp": "iso/firstin-s-team-d2-g-h5.webp", "firstin-s-dx-enter-a.webp": "iso/firstin-s-dx-enter-a-h5.webp",
       "firstin-s-en24-v.webp": "firstin-s-en24-v-h5.webp", "firstin-s-en24-d-w.webp": "firstin-s-en24-d-w-h5.webp", "firstin-s-lens-atk-w.webp": "firstin-s-lens-atk-w-u-h5-u5.webp", "firstin-s-who-crew-b.webp": "firstin-s-who-crew-b-h5.webp",
       "firstin-g-ex-assign-b-k.webp": "firstin-g-ex-assign-b-k-h5.webp", "firstin-g-ex-deploy.jpg": "firstin-g-ex-deploy-k-h5.webp", "firstin-g-ex-priority.jpg": "firstin-g-ex-priority-k-h5.webp", "firstin-g-ex-safety.jpg": "firstin-g-ex-safety-k-h5.webp"}
_H5.update({"firstin-s-dx-%s-ia.webp" % k: "firstin-s-dx-%s-ia-h5.webp" % k for k in ("cut", "act", "def")}); _H5.update({"iso/s-%s-%s-g.webp" % (a, b): "iso/s-%s-%s-g-h5.webp" % (a, b) for a in ("crew-front", "nozzle", "walk-crew") for b in ("c", "cd")})
_H5.update({"firstin-s-ind-%s-b.webp" % k: "firstin-s-ind-%s-q.webp" % k for k in "ask assess claim hand info more order plan radio rescue risk tactic water".split()})      # 지표 칸 그림은 해설집이 지금 쓰는 판
for _k, _l in list(globals().items()):      # 진압대원 헬멧을 실물 기준으로 바꾼 판(2026-12-30, helm5.py · 해설집 cut/helm5)
    if _k.isupper() and isinstance(_l, list): _l[:] = [(_H5.get(x[0], x[0]),) + tuple(x[1:]) if isinstance(x, tuple) else x for x in _l]
_FR = {"firstin-s-dx-%s-h5.webp" % k: "firstin-s-dx-%s-h5-x.webp" % k for k in ("cut-ia", "act-ia")}; _FR.update({"firstin-s-dx-%s.webp" % k: "firstin-s-dx-%s-w.webp" % k for k in ("ev-ia", "crack-ia", "hot-ga")})
_FR.update({"firstin-s-ind-%s-q.webp" % k: "firstin-s-ind-%s-q-w.webp" % k for k in ("assess", "plan")}); _FR.update({"firstin-s-ch-%s.webp" % k: "firstin-s-ch-%s-sim.webp" % k for k in ("ev4", "a3", "b3")})
_FR.update({"command-ask-d.webp": "command-ask-e.webp", "command-ag-meeting-b.webp": "command-ag-meeting-c.webp", "command-ag-rest-b.webp": "command-ag-rest-c.webp", "command-s-goal-say-b.webp": "command-s-goal-say-c.webp", "command-s-uvq1-a.webp": "command-s-uvq1-b.webp", "firstin-s-amb4-dl.webp": "firstin-s-amb4-inc-a.webp", "firstin-s-amb4-dl.png": "firstin-s-amb4-inc-a.webp"})      # 로고까지 든 지금 판(정기 16회차)
_FR.update({"iso/firstin-s-dx-enter-a-h5.webp": "firstin-s-dx-enter-d.webp", "firstin-s-dx-bdraft-a.webp": "firstin-s-dx-bdraft-e.webp", "firstin-g-ex-priority-k-h5.webp": "firstin-g-ex-priority-k-h5-x.webp", "firstin-g-ex-risk.jpg": "firstin-g-ex-risk-k-w.webp",
            "firstin-v-arrloop-a.jpg": "firstin-v-arrloop-sim.jpg", "command-s6-go-b.webp": "command-s6-go-c.webp"})      # 해설집이 불 · 연기를 새 판으로 바꾼 것(2026-12-31)
for _k, _l in list(globals().items()):
    if _k.isupper() and isinstance(_l, list): _l[:] = [(_FR.get(x[0], x[0]),) + tuple(x[1:]) if isinstance(x, tuple) else x for x in _l]
# 배경에는 그을음만 있고 불은 없다 — 해설집처럼 새 불 · 연기를 위에 얹는다(2026-12-31 사용자 요청). (조각, 아래 가운데 x%, y%, 너비%) = 원본 그림 기준, 해설집 요소의 fx 값 그대로. -i- 두 장은 -n-i- 판과 맞대어 옮긴 값
_N, _NW, _WF, _I = ("simwin-a", 53.75, 37.5, 25.56), ("simwin-a", 36.42, 40.22, 21.72), ("simwin-a", 46.75, 40.0, 24.2), ("simwin-a", 74.47, 46.76, 35.41)
FIRE = {"street-n-h-c6": _N, "arrive2-n-h-c7h": _N, "cmd-n-i-c9h": _N, "entry-n-i-c9h": _N, "cmd0-nw-h-c9h": _NW, "assign-nw-h-c10h": _NW, "request3-nw-h-c9h": _NW, "deploy2-nw-h-c9h": _NW, "street-w-f-h-c6": _WF, "cmd-w-f-i-c9h": _WF, "entry-w-f-i-c9h": _WF,
        "entry-i-c9h": _I, "handover2-i-c9t": _I, "front-d-c3h": ("simfront-a", 74.48, 37.04, 36.48), "cutz2-n-h-c15h": ("simroom-b", 38.58, 45.2, 11.92),
        "cutz2-n-h-c17h": ("simroom-b", 38.2, 47.43, 18.05), "entry-n-i-c11h": _N, "deploy-nw-h-c9k": _NW, "entry-nw-h-c9h": _NW}      # 아랫줄은 77 · 79쪽(정기 13회차)
def fire(src):
    """칸에 맞춰 자른 판(t-) 위에서 불이 놓일 자리 → 요소의 fx"""
    m = re.match(r"firstin-g-(.+?)(?:-u|-k|-hm|-h5)*\.\w+$", src); f = m and FIRE.get(m[1])
    if not f: return None
    W, H = Image.open(MM + src).size; w, h, fx, fy, z = (1066, 464, .5, .62, 1) if src in [x[0] for x in CUR3] else (700, 464, 0, 0, 1) if src in [x[0] for x in NEW2] else (780, 464, .5, .5, 1) if "-w-f-" in src or "cutz" in src else (780, 464, *((.33, .53) if "-nw-" in src else (.45, .48)), 1.35)
    k = max(w / W, h / H) * z; cw, ch = w / k, h / k; x, y = (W - cw) * fx, (H - ch) * fy
    if z > 1: x, y = min(max(W * fx - cw / 2, 0), W - cw), min(max(H * fy - ch / 2, 0), H - ch)
    q = min(1, (w / h) / (390 / 232)) if w == 700 else 1      # 칸보다 좁은 그림은 양옆이 비므로 그만큼 가운데로
    return [dict(t="flame", x=round(50 + ((f[1] / 100 * W - x) / cw * 100 - 50) * q, 2), y=round((f[2] / 100 * H - y) / ch * 100, 2), r=round(f[3] * W / cw * q, 2), a=1, src="media/iso/f-%s.webp" % f[0])]
def t(src, ext=None):
    b = os.path.basename(src); n, e = b.rsplit(".", 1); n += ("-hm2" if "handover2" in b else "-hm") if hm(src) else ""; return "media/iso/t-" + n + "." + (ext or ("jpg" if e == "jpg" else "webp"))
def one(a):
    src, w, h, fx, fy, *zm = a; o = "taestep/" + t(src)
    if os.path.exists(o): return
    im = Image.open(MM + src)
    if src.endswith(".jpg") or src.startswith(G) and im.convert("RGBA").getchannel("A").getextrema()[0] > 250:      # 꽉 찬 장면은 webp 라도 칸에 맞춰 자름
        im = im.convert("RGB")
        if hm(src): import helm_bg, numpy as np; a, c = helm_bg.helm(np.array(im)[..., ::-1].copy(), os.path.basename(src)[len(G):-4]); im = Image.fromarray(a[..., ::-1]); print(src, "헬멧", c)
        W, H = im.size; k = max(w / W, h / H); cw, ch = w / k, h / k; x, y = (W - cw) * fx, (H - ch) * fy
        if zm: cw, ch = cw / zm[0], ch / zm[0]; x, y = min(max(W * fx - cw / 2, 0), W - cw), min(max(H * fy - ch / 2, 0), H - ch)      # fx · fy = 가운데로 둘 곳
        im.resize((w, h), Image.LANCZOS, box=(x, y, x + cw, y + ch)).save(o, quality=86, optimize=True, progressive=True); return
    if getattr(im, "n_frames", 1) > 1:
        fr = []; du = []
        for f in ImageSequence.Iterator(im): fr.append(f.convert("RGBA").copy()); du.append(f.info.get("duration", 60))
        st = 2 if len(fr) > 40 else 1; du = [sum(du[i:i + st]) for i in range(0, len(du), st)]; fr = fr[::st]
        bb = None
        for f in fr:
            q = f.getchannel("A").point(lambda v: 255 if v > 12 else 0).getbbox()
            if q: bb = q if bb is None else (min(bb[0], q[0]), min(bb[1], q[1]), max(bb[2], q[2]), max(bb[3], q[3]))
        k = min(1, w / (bb[2] - bb[0]), h / (bb[3] - bb[1])); z = (round((bb[2] - bb[0]) * k), round((bb[3] - bb[1]) * k))
        du[0] = min(du[0], 700); fr = [f.crop(bb).resize(z, Image.LANCZOS) for f in fr]; fr[0].save(o, save_all=True, append_images=fr[1:], duration=du, loop=0, quality=70, method=3); return
    if im.width > im.height * 14 and im.width % 25 == 0:      # 25칸 띠는 세 칸마다 하나씩, 아홉 칸만 보여 준다
        c = im.width // 25; q = Image.new("RGBA", (c * 9, im.height)); [q.paste(im.crop((i * 3 * c, 0, (i * 3 + 1) * c, im.height)), (i * c, 0)) for i in range(9)]; im = q
    im = im.convert("RGBA"); im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 12 else 0).getbbox()); im.thumbnail((w, h), Image.LANCZOS); im.save(o, quality=88, method=5)
if __name__ == "__main__":
    J = [(s, 780, 464, .5, .5) for g in (DAY1, DAY2, DUSK1, DUSK2, DUSK3, WIDE1, WIDE2) for s, _ in g] + [(s, 1066, 464, .5, .62) for g in (CUR3, POV) for s, _ in g] + [(s, 1066, 464, .5, .5) for s, _ in W2]
    J += [(s, 780, 464, *((.33, .53) if "-nw-" in s else (.45, .48)), 1.35) if "-w-f-" not in s and "cutz" not in s else (s, 780, 464, .5, .5) for g in (CUR1, CUR2, NEW4[:4]) for s, _ in g]      # 작은 칸에서도 건물 앞이 보이게 당겨 자름
    J += [(s, 700, 464, 0, 0) for g in (FIG, FIGD, CAR, MOVE, ICON, NEW, NEW2, NEW3, NEW4[4:], NEW5, NEW6, NEW7, NEW8, NEW9, NEW10, NEW11, NEW12, NEW13, NEW14, NEW15, NEW16, FAC1, FAC2, FAC3, FAC4, FAC5, FAC6, FAC7, DOOR) for s, _ in g] + [(s, 480, 320, 0, 0) for s, _ in SIM] + [(s, 608, 464, .5, .5) for s, _ in LENS] + [(s, 1500, 260, 0, 0) for g in (WALK, WALKD) for s, _ in g] + [(x[0], 780, 842, .5, .5) for x in TALL] + [(x[0], 1060, 842, .5, .5) for x in TALL2] + [(x[0], 1640, 952, .5, .5) for x in ROOMD] + [("firstin-g-control3.jpg", 1066, 618, .5, .5), ("firstin-g-evalroom3.jpg", 1920, 1080, .5, .5)] + [("firstin-o-cab.png", 1066, 700, 0, 0), ("firstin-s-view360-c.webp", 640, 430, 0, 0)]
    with ProcessPoolExecutor() as ex: list(ex.map(one, J))
    for s, bx, o in (("firstin-g-qa-t.jpg", (700, 40, 1920, 1040), "qa-t"), ("firstin-g-qa-d-t.jpg", (700, 40, 1920, 1040), "qa-d-t"), ("iso/x-xvr-room.jpg", (601, 0, 1672, 941), "xvr-room")):   # 실내: 왼쪽 빈 바탕을 덜어 냄
        if not os.path.exists("taestep/media/iso/t-%s.jpg" % o): i = Image.open(MM + s).convert("RGB").crop(bx); i.resize((1066, round(1066 * i.height / i.width)), Image.LANCZOS).save("taestep/media/iso/t-%s.jpg" % o, quality=88, optimize=True)
    for n in ("simwin-a", "simfront-a", "simroom-b"):      # 배경 위에 얹는 불: 자리 맞춤이 틀어지지 않게 자르지 않고 줄이기만
        o = "taestep/media/iso/f-%s.webp" % n
        if os.path.exists(o): continue
        i = Image.open(MM + "firstin-s-%s.webp" % n); z = 380 / i.width; fr = []; du = []
        for f in ImageSequence.Iterator(i): fr.append(f.convert("RGBA").resize((380, round(i.height * z)), Image.LANCZOS)); du.append(f.info.get("duration", 60))
        du = [sum(du[j:j + 2]) for j in range(0, len(du), 2)]; fr = fr[::2]; fr[0].save(o, save_all=True, append_images=fr[1:], duration=du, loop=0, quality=62, method=4)
    for s, at in VID:
        o = "taestep/" + t(s, "mp4")
        if os.path.exists(o): continue
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", MM + s, "-an", "-vf", "scale=960:-2", "-r", "24", "-c:v", "libx264", "-preset", "slow", "-crf", "31", "-pix_fmt", "yuv420p", "-movflags", "+faststart", o], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(at), "-i", o, "-frames:v", "1", "-q:v", "3", o[:-4] + "-p.jpg"], check=True)
