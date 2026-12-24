# 입체 미니어처 그림체 — 품목 그림 23컷 (Codex $imagegen)

이 파일은 `tools/iso-ref/gen.py` 가 만든다. 사용자 PC 의 Claude Code 가 읽고 그대로 실행한다.

## 할 일
1. 작업 폴더: `내 PC 다운로드 폴더\iso-ref` (없으면 만든다).
2. 그림체 기준 그림 2장을 받는다: `https://llxodmll-beep.github.io/test901227/taestep/media/iso/scene-sizeup.jpg` · `https://llxodmll-beep.github.io/test901227/taestep/media/iso/scene-handover.jpg`
3. 아래 표의 품목마다 Codex 를 한 번씩 돌린다(`codex exec`, 프롬프트 맨 앞에 `$imagegen`, 참고 그림은 `-i`). 옵션 이름은 `codex exec --help` 로 먼저 확인한다.
   - 첨부 순서: ① 그림체 기준 `scene-sizeup.jpg` ② 그 품목의 기준 사진(있을 때). 장면 2컷은 표에 적힌 장면 그림을 ①로 쓴다.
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
Korean fire service: vehicles are safety-orange with a yellow-and-red checker reflective band, silver roll-up shutters, red light bar. Firefighters wear tan/khaki turnout gear with fluorescent yellow-green reflective stripes, a round brimless glossy helmet (black for crew), black SCBA air cylinder on the back. The incident commander wears a teal helmet and fluorescent orange stripes. Never: American brimmed helmet, red American fire engine, diagonal chevrons, the word FIRE.
```

## [구도] — 품목 그림(장면 2컷 제외)
```
16:9. ONE subject only, centered slightly right, standing on a small cut-out slab of grey asphalt (miniature diorama base). No building, no other vehicles or people. Plain gradient background. The subject fills about 55% of the frame height.
```
장면 2컷은 `Keep the building, street, camera angle and the empty left 40% exactly as in the first attached image.` 를 쓴다.

## 품목

| key | 이름 | 기준 사진 | 그릴 것 |
|---|---|---|---|
| aerial | 고가사다리차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/aerial.jpg | a Korean aerial ladder fire truck, straight multi-section white-grey ladder with a basket at the tip, ladder stowed flat over the cab, outriggers visible |
| snorkel | 굴절차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/snorkel.jpg | a Korean articulating boom (snorkel) fire truck, folded white-grey knuckle boom with a basket |
| rescue | 구조공작차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/rescue.jpg | a Korean rescue truck with a small crane at the rear, many large side equipment shutters, front winch |
| amb | 119 구급차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/amb.jpg | a Korean 119 ambulance van exactly like the reference photo (follow its colours and stripes), light bar on roof |
| chem | 화학차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/chem.jpg | a Korean chemical fire truck with a large roof-mounted foam monitor nozzle and foam tank |
| cmdbus | 현장지휘차(버스) | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/cmd-s.jpg | a Korean incident command vehicle like the reference photo (follow its colours), roof antennas and a mast light |
| heli | 소방헬기 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/heli.jpg | a Korean fire service helicopter like the reference photo, red-orange-white livery, 119 on the side, rescue hoist, on a small round helipad slab |
| boat | 소방정 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/fboat.jpg | a Korean fire boat like the reference photo with water monitors on the wheelhouse roof and bow, on a small slab of blue water |
| p-cmdr | 현장지휘관 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-008/coat-lead-teal.webp | one Korean incident commander standing, tan turnout gear with fluorescent ORANGE reflective stripes, TEAL round brimless helmet with a small gold emblem, radio in hand, SCBA on back; front three-quarter view |
| p-crew | 진압대원 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-008/coat-crew.webp | one Korean firefighter standing, tan turnout gear with fluorescent YELLOW-GREEN stripes, BLACK round brimless helmet, SCBA with face mask hanging on chest, holding a nozzle |
| p-rescue | 구조대원 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-008/helmet-red-front.webp | one Korean rescue technician, tan turnout gear with yellow-green stripes, RED round brimless helmet like the reference, rope and carabiners on a harness |
| p-ems | 구급대원 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-008/helmet-white-front.webp | one Korean paramedic with a WHITE helmet like the reference, medical bag, next to a folded stretcher |
| p-mobile | 기동복 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-dawon/24-1.jpg | one Korean firefighter in the field-duty uniform exactly like the reference: bright orange jacket with dark navy collar, shoulder yoke, side panels and cuffs, navy trousers, black cap |
| p-active | 활동복 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-dawon/28-2.jpg | one Korean firefighter in the activity uniform like the reference: orange half-zip top with stand collar and black side panels, dark grey trousers |
| p-duty | 근무복 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-dawon/33-1.jpg | one Korean fire officer in the office duty uniform like the reference: light sand shirt, navy tie, navy shoulder boards, dark grey trousers |
| p-dress | 정복 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-dawon/46-2.jpg | one Korean fire officer in the dress uniform like the reference: dark charcoal jacket with one row of four silver buttons, peaked cap |
| d-thermal | 정찰 · 열화상 드론 | (없음 — 설명으로) | a compact grey quadcopter drone with four folding arms and a front gimbal camera (visible + thermal), hovering above a small asphalt slab with a soft shadow below |
| d-speaker | 방송 드론 | (없음 — 설명으로) | a grey quadcopter drone carrying a loudspeaker module under the body, hovering |
| d-light | 조명 드론 | (없음 — 설명으로) | a grey quadcopter drone carrying a bright searchlight module under the body, hovering, soft light cone on the ground |
| d-tether | 유선 드론 | (없음 — 설명으로) | a grey quadcopter drone hovering, connected by a thin cable to a ground power box on the asphalt slab |
| d-pilot | 드론 조종자 | https://raw.githubusercontent.com/llxodmll-beep/test901227/main/.claude/skills/gpt-image/ref/fire-uniform-front.jpg | one Korean firefighter in the orange and navy field-duty uniform (see reference) holding a drone remote controller with a screen, looking up; a small landing pad and a drone case at the feet |
| d-scene-recon | 장면 · 지붕 위 정찰 | https://llxodmll-beep.github.io/test901227/taestep/media/iso/scene-sizeup.jpg | the SAME building and street as the reference scene, fire on the 3rd floor; a small grey quadcopter drone hovers above the roof, the teal-helmet commander on the road looks at a tablet; keep the left 40% of the frame empty sky |
| d-scene-monitor | 장면 · 지휘차 화면 | https://llxodmll-beep.github.io/test901227/taestep/media/iso/scene-handover.jpg | the SAME building and street as the reference scene; beside the command van a tripod monitor shows the drone's top view of the roof (no readable text), two teal-helmet commanders watch it, drone hovering above; keep the left 40% empty |

## 점검(장마다)
- 그림체가 기준 그림과 같은가(등각 · 점토 질감 · 하늘색 바탕 · 외곽선 없음)
- 차량: 주황 차체 · 체크 띠 · 119 말고 글자 없음. 빨간 미국식 소방차가 아닌가. 구급차 · 지휘차 · 헬기 · 소방정은 기준 사진의 색을 따랐는가
- 인물: 챙 없는 둥근 헬멧, 지휘관 청록(파랑 아님) · 진압 검정 · 구조 빨강 · 구급 흰색. 방화복 황갈색, 띠는 지휘관 형광주황 · 대원 형광연두
- 기동복: 주황 + 남색(칼라 · 어깨 · 옆판 · 소매 끝), 오른팔 태극기, 왼팔 소방 엠블럼. 이름표는 읽히지 않게
- 드론: 작고 회색, 상표 · 글자 없음
- 품목 그림은 대상 하나만, 장면 2컷은 왼쪽 40% 가 비어 있고 건물이 기준 그림과 같은가
