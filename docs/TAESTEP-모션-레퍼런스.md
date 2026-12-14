# TAESTEP 모션 · 효과 레퍼런스 — 코드 표

사용자가 「3장 숫자 N1」처럼 **장 · 요소 · 코드**로 지시하면 아래 값을 넣는다. 살아 움직이는 견본: TAESTEP 교안 「TAESTEP 모션 · 효과 레퍼런스」(폴더 레퍼런스, 생성기 `tools/motion-ref/gen.py`).
세부 값(빠르기 · 늦춤 · 클릭)을 말하지 않으면 기본값: dur 0.7초, 클릭 없이 장이 열릴 때(step 0), 같은 줄 요소는 delay 0.06~0.1초씩.
코드를 새로 만들거나 바꾸면 이 표 · 생성기 · 교안을 함께 고친다(번호는 바꾸지 않고 뒤에 붙인다).

## A 등장 — 요소의 `anim` (+ `step` 클릭 번호, `dur`, `delay`)
| 코드 | 값 | 쓰는 곳 |
|---|---|---|
| A1 | rise | 기본 · 본문 · 카드 |
| A2 | fade | 보조 설명 · 출처 · 배경 글 |
| A3 | drop | 제목 띠 · 알림 배너 |
| A4 | left | 흐름의 시작 · 시간 순서 |
| A5 | right | 다음 단계 · 결과 |
| A6 | zoom | 사진 · 지도 · 큰 숫자 |
| A7 | pop | 정답 · 도장 · 배지(아껴서) |
| A8 | wipe | 선 · 막대 · 밑줄 · 진행 막대 |
| A9 | blur | 제목 · 핵심 문장 |
| A10 | flip | 카드 뒤집기 · 퀴즈 |
| A11 | chars | 글자마다 — 표지 제목 · 한 문장(글상자만) |
장 유형(bullets · cards · steps …)의 항목은 장의 `itemAnim` 에 같은 값.

## E 강조 — `emph` + `emphAt`(강조할 클릭, 없으면 나오자마자)
E1 pulse(두근) · E2 shake(흔들기 — 위험 · 틀린 답) · E3 glow(빛나기 — 장의 단 하나) · E4 blink(깜빡임 — 경보, 짧게)

## X 퇴장 — `exit`(사라질 클릭) + `exitAnim`
X1 fade · X2 fall · X3 zoom · X4 교체 = 같은 클릭에 앞 요소 `exit` + 새 요소 `step`

## T 장 넘김 — 장의 `tr`(그 장으로 들어올 때) · 교안 기본은 `transition`
T1 fade · T2 slide · T3 up · T4 cover · T5 wipe · T6 zoom · T7 blur · T8 morph(앞 장과 id 가 같은 요소가 이어 움직임 — 장 복제 후 자리 · 크기만 바꿈) · T9 none

## B 배경 움직임 — 장의 `bg.motion` (+ `speed`, `amt`)
B1 zoom-in · B2 zoom-out · B3 pan-left · B4 pan-right · B5 rise · B6 fall

## F 살아 있는 효과 — 장의 `bg.fx: [{ t, x, y, r, c, a, s, d, n, h, k }]` (x · y · r = 장 기준 %)
| 코드 | t | 장 | 메모 |
|---|---|---|---|
| F1 | beacon | 어두운 | 경광등 — 차량 지붕 자리 |
| F2 | glow | 어두운 | 불빛 일렁임 — c fire · amber |
| F3 | smoke | 어두운 | 연기 |
| F4 | embers | 어두운 | 불티 · 먼지(n 개수) |
| F5 | rain | 어두운 | 비 |
| F6 | sweep | 어두운 | 빛줄기 한 번 |
| F7 | aura | 밝은 | 은은한 색 번짐(orange · sky · navy) |
| F8 | ring | 밝은 | 퍼지는 가는 고리 |
| F9 | dots | 밝은 | 점 격자 |
| F10 | flow | 밝은 | 아래 흐르는 띠(y = 윗변 %, r = 높이 %) — 제목 뒤 금지 |
| F11 | orbit | 밝은 | 도는 계측 고리 |
| F12 | dust | 밝은 | 떠다니는 입자(n) |
| F13 | shine | 밝은 | 가끔 지나가는 빛 띠 |
| F14 | layer | 표지급 | 오려 낸 투명 PNG가 날아 들어와 제자리 비행(src · ar · ax · ay · az · 안쪽 fx) — 물체를 지운 배경이 함께 필요 |
| F15 | beam | 표지급 | 흔들리는 탐색등(h 길이) |
| F16 | glint | 표지급 | 도시 불빛 · 물결 반짝임(k line · dot) |
| F17 | scan | 표지급 | 위→아래 조준선 |
한 장 12개 안팎까지, 그림 속 실제 불빛 · 연기 자리에 맞춘다. 발표 화면에서만 움직인다.

## N 숫자 · 그래프
N1 숫자 카운트 `<span data-count="46">46</span>`(연도 · 날짜 · 문서번호 제외) · N2 진행 막대 = 바탕 도형 + 채움 도형 `anim: wipe` · N3 chart bar + wipe · N4 chart line + wipe(선이 그려지듯) · N5 chart donut/pie + pop · N6 막대를 도형으로 그려 `rise` 차례로(delay 0.25초씩)

## S 글자
S1 chars(=A11) · S2 `metal: gold` · S3 `metal: silver`(금속 글자는 어두운 바탕 · 남색 칸 위에) · S4 `font: serif`(교안 fonts 에 Noto Serif KR) · S5 `<mark>` + E3 · S6 강조색 한 낱말 `<span style="color:…">`

## C 조합 레시피
| 코드 | 이름 | 넣는 것 |
|---|---|---|
| C1 | 시네마틱 표지 | B1 + F7 2개 + F11 + F8 + F10 + F13, 제목 A11, 선 A8 |
| C2 | 결론 먼저 | 제목 A9 → 결론 카드 A1 → 핵심 숫자 N1 + E3 한 번 |
| C3 | 현재 → 개선 | 현재 A4 → 클릭에 X2, 개선 A7 (X4) |
| C4 | 단계 흐름 | 단계 카드 A4 차례로 + 사이 화살표 A8 |
| C5 | 질문 → 정답 공개 | 질문 A9 → 클릭에 정답 A7 + N1 → 다음 클릭 E1 |
| C6 | 스포트라이트 | 고른 하나만 남기고 나머지 X1 → 남은 것 E3 |
| C7 | 확대해서 자세히 | 장 복제 → 다음 장에서 크게, 장 넘김 T8 |
| C8 | 현장 사진 브리핑 | 사진 B1 + 실제 불빛 F1 · F2, 글은 어두운 면에 A1 |

## 아직 없는 효과(요청하면 앱에 추가)
경로 따라 움직이기(모션 패스) · 아래에서 자라는 세로 막대 · 타자기 · 3D 회전 · 지도 핀 떨어지기 + 파문 · 소리 효과
