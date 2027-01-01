# 입체 미니어처 그림체 — 품목 그림 42컷 (Codex $imagegen)

이 파일은 `tools/iso-ref/gen.py` 가 만든다. 사용자 PC 의 Claude Code 가 읽고 그대로 실행한다.

## 할 일
1. 작업 폴더: `내 PC 다운로드 폴더\iso-ref` (없으면 만든다).
2. 그림체 기준 그림 2장을 받는다: `https://llxodmll-beep.github.io/test901227/taestep/media/iso/scene-sizeup.jpg` · `https://llxodmll-beep.github.io/test901227/taestep/media/iso/scene-handover.jpg`
3. 아래 표의 품목마다 Codex 를 한 번씩 돌린다(`codex exec`, 프롬프트 맨 앞에 `$imagegen`, 참고 그림은 `-i`). 옵션 이름은 `codex exec --help` 로 먼저 확인한다.
   - 첨부 순서: ① 그림체 기준 `scene-sizeup.jpg` ② 그 품목의 기준 사진(있을 때). 장면 컷(key 가 d-s- 로 시작)은 표에 적힌 장면 그림을 ①로 쓴다.
   - 프롬프트 = [공통] + [한국 기준] + `Subject: <그릴 것>` + [구도].
   - 결과는 `obj-<key>.png` (16:9, 1536x864 이상)로 작업 폴더에 저장하게 한다.
4. 한 장씩 열어 점검하고, 틀리면 그 부분만 다시 시킨다(최대 3번).
5. 끝나면 파일 경로와 품목별 점검 결과를 알려 준다. 사용자가 그 그림들을 클라우드 채팅에 올린다.

## [공통]
```
$imagegen Isometric 3D miniature diorama illustration, high three-quarter view from above (about 35 degrees), clean detailed clay-like 3D render, soft daylight, soft contact shadows, pastel sky-blue to pale lavender gradient background, no outlines, no photo realism, no text except the red italic number 119 on vehicles.
Match the art style of the first attached image exactly (same rendering, same palette, same camera height).
```

## [한국 기준]
```
Korean fire service: vehicles are safety-orange with a yellow-and-red checker reflective band, silver roll-up shutters, red light bar. Firefighters wear tan/khaki turnout gear with fluorescent yellow-green reflective stripes, a round brimless glossy helmet (black for crew), black SCBA harness with a silver air cylinder on the back. The incident commander wears a blue (#2B7FC9) helmet and fluorescent orange stripes. Never: American brimmed helmet, red American fire engine, diagonal chevrons, the word FIRE.
```

## [구도] — 품목 그림(장면 컷(key 가 d-s- 로 시작) 제외)
```
16:9. ONE subject only, centered slightly right, standing on a small cut-out slab of grey asphalt (miniature diorama base). No building, no other vehicles or people. Plain gradient background. The subject fills about 55% of the frame height.
```
장면 컷(key 가 d-s- 로 시작)은 `Keep the building, street, camera angle and the empty left 40% exactly as in the first attached image.` 를 쓴다.

## 품목

| key | 이름 | 기준 사진 | 그릴 것 |
|---|---|---|---|
| aerial | 고가사다리차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/aerial.jpg | a Korean aerial ladder fire truck, straight multi-section white-grey ladder with a basket at the tip, ladder stowed flat over the cab, outriggers visible |
| snorkel | 굴절차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/snorkel.jpg | a Korean articulating boom (snorkel) fire truck, folded white-grey knuckle boom with a basket |
| rescue | 구조공작차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/rescue.jpg | a Korean rescue truck with a small crane at the rear, many large side equipment shutters, front winch |
| amb | 119 구급차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/amb.jpg | a Korean 119 ambulance van exactly like the reference photo (follow its colours and stripes), light bar on roof |
| chem | 화학차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/chem.jpg | a Korean chemical fire truck with a large roof-mounted foam monitor nozzle and foam tank |
| cmdbus | 재난지휘차(소형) | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/cmd-s.jpg | a Korean incident command vehicle like the reference photo (follow its colours), roof antennas and a mast light |
| heli | 소방헬기 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/heli.jpg | a Korean fire service helicopter like the reference photo, red-orange-white livery, 119 on the side, rescue hoist, on a small round helipad slab |
| boat | 소방정 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/fboat.jpg | a Korean fire boat like the reference photo with water monitors on the wheelhouse roof and bow, on a small slab of blue water |
| p-cmdr | 현장지휘관 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-008/coat-lead-teal.webp | one Korean incident commander standing, tan turnout gear with fluorescent ORANGE reflective stripes, BLUE (#2B7FC9, not teal) round brimless helmet with a small gold emblem, radio in hand, SCBA on back; front three-quarter view |
| p-crew | 진압대원 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-008/coat-crew.webp | one Korean firefighter standing, tan turnout gear with fluorescent YELLOW-GREEN stripes, BLACK round brimless helmet, SCBA with face mask hanging on chest, holding a nozzle |
| p-rescue | 구조대원 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-008/helmet-red-front.webp | one Korean rescue technician, tan turnout gear with yellow-green stripes, RED round brimless helmet like the reference, rope and carabiners on a harness |
| p-ems | 구급대원 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-008/helmet-white-front.webp | one Korean 119 paramedic: WHITE safety helmet, orange jacket with dark navy shoulder yoke and side panels, navy trousers, black boots, white medical gloves, red medical bag (NOT turnout gear) |
| p-mobile | 기동복 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-dawon/24-1.jpg | one Korean firefighter in the field-duty uniform exactly like the reference: bright orange jacket with dark navy collar, shoulder yoke, side panels and cuffs, navy trousers, black cap |
| p-active | 활동복 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-dawon/28-2.jpg | one Korean firefighter in the activity uniform like the reference: orange half-zip top with stand collar and black side panels, dark grey trousers |
| p-duty | 근무복 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-dawon/33-1.jpg | one Korean fire officer in the office duty uniform like the reference: light sand shirt, navy tie, navy shoulder boards, dark grey trousers |
| p-dress | 정복 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-dawon/46-2.jpg | one Korean fire officer in the dress uniform like the reference: dark charcoal jacket with one row of four silver buttons, peaked cap |
| d-m300 | M300 | https://llxodmll-beep.github.io/test901227/assets/drone2nd-m300.jpg | the quadcopter drone in the reference photo (large enterprise drone, four arms, tall landing legs, gimbal camera under the nose), dark grey, hovering above a small asphalt slab with a soft shadow. No brand logos or lettering on the aircraft. |
| d-m30t | M30T | https://llxodmll-beep.github.io/test901227/assets/drone2nd-m30t.jpg | the compact folding quadcopter drone in the reference photo with an integrated multi-lens camera block at the front, dark grey, hovering above a small asphalt slab. No brand logos or lettering on the aircraft. |
| d-m4t | M4T | https://llxodmll-beep.github.io/test901227/assets/drone2nd-m4t.jpg | the small folding quadcopter drone in the reference photo, light grey body with orange-tipped propellers and a multi-lens gimbal camera, hovering above a small asphalt slab. No brand logos or lettering on the aircraft. |
| d-m200 | M200 | https://llxodmll-beep.github.io/test901227/assets/drone2nd-m200.jpg | the quadcopter drone in the reference photo (black, upturned arms, two gimbal cameras under the body), hovering above a small slab of blue water with a riverbank edge. No brand logos or lettering on the aircraft. |
| d-mini4 | Mini 4 | https://llxodmll-beep.github.io/test901227/assets/drone2nd-mini4.jpg | the tiny palm-size light-grey folding drone in the reference photo, hovering above a small asphalt slab; show a firefighter's gloved hand nearby for scale. No brand logos or lettering on the aircraft. |
| d-avata2 | Avata2 | https://llxodmll-beep.github.io/test901227/assets/drone2nd-avata2.jpg | the small FPV drone with ducted propeller guards in the reference photo and its goggles lying beside it, hovering just above an indoor concrete floor slab. No brand logos or lettering on the aircraft. |
| d-elios | ELIOS 3(실내) | https://llxodmll-beep.github.io/test901227/assets/drone2nd-elios.jpg | the indoor inspection drone inside a round protective cage in the reference photo, lights on, hovering inside a cut-away slab of a dark factory interior with pipes and debris. No brand logos or lettering on the aircraft. |
| d-pilot | 드론 조종자 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-dawon/24-1.jpg | one Korean firefighter in the orange and navy field-duty uniform (see reference) holding a drone remote controller with a screen, looking up; a square landing pad and an open drone case at the feet, four small traffic cones marking a safety zone around the pad |
| d-eq1 | 열화상 · 줌 카메라 | https://llxodmll-beep.github.io/test901227/assets/drone2nd-eq1.jpg | close view of the drone in the reference photo with the gimbal camera payload under it, hovering; the camera is the focus. No brand logos or lettering on the aircraft. |
| d-eq2 | 스포트라이트 | https://llxodmll-beep.github.io/test901227/assets/drone2nd-eq2.jpg | a large grey quadcopter drone carrying the four-lamp searchlight payload in the reference photo, lamp on, a soft light cone falling on the ground slab. No brand logos or lettering on the aircraft. |
| d-eq3 | 스피커 | https://llxodmll-beep.github.io/test901227/assets/drone2nd-eq3.jpg | a large grey quadcopter drone carrying the horn loudspeaker payload in the reference photo, hovering; three thin sound-wave arcs in front of the horn. No brand logos or lettering on the aircraft. |
| d-eq4 | 장비투하장치 | https://llxodmll-beep.github.io/test901227/assets/drone2nd-eq4.jpg | a large grey quadcopter drone carrying a drop device under the body, releasing an orange life ring that hangs on a short line, above a small slab of blue water. No brand logos or lettering on the aircraft. |
| d-s-recon | 정찰(열화상) | https://llxodmll-beep.github.io/test901227/taestep/media/iso/scene-sizeup.jpg | the SAME building and street as the reference scene, fire on the 3rd floor; a small grey quadcopter drone hovers above and beside the roof (not inside the smoke); the blue-helmet commander on the road looks at a tablet that shows a split screen: normal view on the left, orange-purple thermal view on the right (no readable text); keep the left 40% of the frame empty sky |
| d-s-nozzle | 방수지점 조정 | https://llxodmll-beep.github.io/test901227/taestep/media/iso/scene-entry.jpg | the SAME building and street as the reference scene; an aerial ladder truck sprays water at the burning 3rd-floor window from its basket; a small grey drone hovers above looking down at where the water lands; the blue-helmet commander watches a tablet and speaks into a radio; keep the left 40% empty |
| d-s-light | 조명 지원 | https://llxodmll-beep.github.io/test901227/taestep/media/iso/scene-entry.jpg | the SAME building and street as the reference scene but at dusk with a darker blue sky; a grey drone with a searchlight hovers above and lights the entrance and the hose team with a soft cone of light from above; keep the left 40% empty |
| d-s-drop | 투하 · 방송 | (없음 — 설명으로) | a miniature diorama slab of a river with a small concrete bank: a grey drone lowers an orange life ring to a person in the water, a second drone with a horn speaker hovers nearby, an orange rescue truck and two firefighters on the bank; keep the left 40% empty |
| d-s-lz | 이착륙 장소 | https://llxodmll-beep.github.io/test901227/taestep/media/iso/scene-handover.jpg | the SAME street as the reference scene; on an open part of the road away from the building, power lines and trees: a square drone landing pad inside a ring of traffic cones (safety zone), a drone taking off, the pilot in orange and navy uniform beside it with a controller, an open drone case; keep the left 40% empty |
| d-s-monitor | 지휘차 화면 | https://llxodmll-beep.github.io/test901227/taestep/media/iso/scene-handover.jpg | the SAME building and street as the reference scene; beside the command van a tripod monitor shows the drone's top view of the roof (no readable text), two blue-helmet commanders watch it, a drone hovering above; keep the left 40% empty |
| e-stretcher | 주들것 | (없음 — 설명으로) | a yellow ambulance wheeled stretcher (main cot) with a grey mattress and black straps, wheels down, standing on a small asphalt slab |
| e-bagset | 구급 장비 세트 | (없음 — 설명으로) | a neat set of paramedic equipment laid on a small asphalt slab: a red medical bag, a grey defibrillator monitor, a small silver oxygen cylinder with a mask, an orange spine board; no readable text |
| e-tags | 중증도 분류표 4색 | (없음 — 설명으로) | four large blank triage tags on lanyards laid side by side: red, yellow, green, black; no text on them |
| e-ambnp | 음압 · 특수구급차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/amb-np.jpg | the Korean special ambulance in the reference photo (follow its shape and colours), light bar on, on a small asphalt slab |
| e-s-inside | 임시의료소 안 | https://llxodmll-beep.github.io/test901227/taestep/media/iso/mci-4-transport.jpg | close view of the white medical tent from the reference scene: two green cots, a paramedic in a white helmet and orange-navy uniform checking a seated patient, a monitor and a red bag on a folding table; keep the left 40% empty |
| e-s-queue | 구급차 대기 줄 | https://llxodmll-beep.github.io/test901227/taestep/media/iso/mci-4-transport.jpg | the SAME street as the reference scene: three lime-and-white 119 ambulances waiting in a line with cones marking an ambulance lane, one ambulance leaving, a paramedic with a clipboard directing; keep the left 40% empty |
| e-s-heli | 헬기 이송 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/heli.jpg | a miniature diorama slab with a round helipad: the Korean fire helicopter from the reference photo on the pad, two paramedics in white helmets carrying a stretcher from a lime-and-white 119 ambulance to the helicopter; keep the left 40% empty |
| e-s-hospital | 병원 인계 | (없음 — 설명으로) | a miniature diorama slab of a hospital emergency entrance with a canopy (green cross sign only, no text): a lime-and-white 119 ambulance with rear doors open, two paramedics hand over a patient on a stretcher to two hospital staff in scrubs; keep the left 40% empty |

## 점검(장마다)
- 그림체가 기준 그림과 같은가(등각 · 점토 질감 · 하늘색 바탕 · 외곽선 없음)
- 차량: 주황 차체 · 체크 띠 · 119 말고 글자 없음. 빨간 미국식 소방차가 아닌가. 구급차 · 지휘차 · 헬기 · 소방정은 기준 사진의 색을 따랐는가
- 인물: 챙 없는 둥근 헬멧, 지휘관 파랑(#2B7FC9 — 청록 아님) · 진압 검정 · 구조 빨강 · 구급 흰색. 방화복 황갈색, 띠는 지휘관 형광주황 · 대원 형광연두
- 기동복: 주황 + 남색(칼라 · 어깨 · 옆판 · 소매 끝), 오른팔 태극기, 왼팔 소방 엠블럼. 이름표는 읽히지 않게
- 드론: 기준 사진의 생김새(팔 · 다리 · 카메라 자리)를 따랐는가, 제조사 로고 · 글자 없음, 장면 컷에서는 창문 한 칸보다 작게
- 구급: 구급차는 형광연두 + 흰색(주황 아님), 구급대원은 흰 헬멧 + 주황 · 남색 상의. 분류표 · 깔개에 글자 없음, 깔개 색 순서 빨강 · 노랑 · 초록 · 검정
- 품목 그림은 대상 하나만, 장면 컷(key 가 d-s- 로 시작)은 왼쪽 40% 가 비어 있고 건물이 기준 그림과 같은가
