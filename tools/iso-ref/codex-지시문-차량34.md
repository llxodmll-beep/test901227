# 입체 미니어처 그림체 — 소방차 34종 (Codex $imagegen)

이 파일은 `tools/iso-ref/gen.py` 가 만든다. 사용자 PC 의 Claude Code 가 읽고 그대로 실행한다. 사용자에게 되묻지 않고 끝까지 한다.

## 할 일
1. 작업 폴더: `내 PC 다운로드 폴더\iso-ref-v2` (없으면 만든다). 이미 `obj-<key>.png` 가 있는 품목은 건너뛴다(중간에 끊겨도 이어서 할 수 있게).
2. 그림체 기준 그림을 받는다: `https://llxodmll-beep.github.io/test901227/taestep/media/iso/scene-sizeup.jpg` → `style.jpg`
3. 표의 기준 사진을 `ref-<key>.jpg` 로 받는다. 받은 파일이 그림인지(크기 · 열림) 확인한다.
4. 품목마다 `codex exec` 를 한 번씩 돌린다. 옵션 이름은 `codex exec --help` 로 먼저 확인한다.
   - 첨부 순서: ① `style.jpg`(그림체만 참고) ② `ref-<key>.jpg`(차의 모양 · 색)
   - 프롬프트 = [공통] + `Subject: <그릴 것>`
   - 결과는 `obj-<key>.png` (16:9, 1536x864 이상)로 작업 폴더에 저장하게 한다.
5. **먼저 `v2-wildfire` · `v2-smoke` · `v2-moto` 3장만 만들어** 아래 점검을 통과하는지 본다. 통과하면 나머지를 돌린다. 사용량 한도에 걸리면 멈추고 어디까지 했는지 알린다.
6. 한 장씩 열어 점검하고, 틀리면 그 부분만 다시 시킨다(품목마다 최대 3번). 세 번에도 안 되면 그 품목을 따로 적는다.
7. 끝나면 34장을 `iso-ref-v2.zip` 하나로 묶고, 파일 경로와 품목별 점검 결과를 알려 준다. 사용자가 그 zip 을 클라우드 채팅에 올린다.

## [공통]
```
$imagegen Isometric 3D miniature diorama illustration, high three-quarter view from above (about 35 degrees), clean detailed clay-like 3D render, soft daylight, soft contact shadows, pastel sky-blue to pale lavender gradient background, no outlines, no photo realism, no text except the red italic number 119 on vehicles.
Image 1 is the STYLE reference only: match its rendering, palette softness, lighting and camera height. Do not copy its building, people or vehicles.
Image 2 is the VEHICLE reference: keep its body shape, proportions, number of axles and wheels, roof equipment and BODY COLOURS. Redraw it as a miniature seen from the high three-quarter front view; do not paste or trace the photo.
Text: only the italic number 119 where the photo has it. Remove every other letter: agency names, slogans, manufacturer logos, licence plate characters (leave the plate blank), and the small numbered dots printed on the photo.
16:9. ONE vehicle only, centered, complete and uncropped, standing on a small cut-out slab of grey asphalt (miniature diorama base). No building, no other vehicles, no people. Plain gradient background. The vehicle fills about 60% of the frame width.
```

## 품목

| key | 이름 | 기준 사진 | 그릴 것 |
|---|---|---|---|
| v2-wildfire | 산불전문진화차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/wildfire.jpg | a Korean wildfire engine: short-nosed high-clearance 4x4 truck with very large off-road tyres, white tubular guard frame around the cab, front winch, small roof monitor, silver side shutter; safety-orange body with yellow-red checker band |
| v2-chem-hp | 고성능 화학차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/chem-hp.jpg | a Korean high-performance chemical fire truck: long 6x4 cab-over truck, open pump panel bay behind the cab, smooth orange tank body in the middle, equipment bay at the rear; safety-orange with yellow-red checker band along the top |
| v2-chem-bp | 내폭화학차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/chem-bp.jpg | a Korean blast-resistant chemical fire truck: black faceted armoured cab with large angled windows, long roof-mounted foam monitor pointing forward, second monitor on the front bumper, huge off-road tyres, red body with silver shutter and yellow-red checker band |
| v2-agent | 소화약제 탱크차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/agent.jpg | a Korean extinguishing-agent tanker: LIME-GREEN cab-over truck, one silver shutter behind the cab, open lime-green tank body with ladder rails at the rear, yellow-red checker band, red light bar |
| v2-u-break | 무인파괴방수차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/u-break.jpg | a Korean unmanned piercing water-tower truck: 6x4 cab-over truck, grey folded boom lying over the roof with a piercing nozzle at its tip, silver side shutters; safety-orange with yellow-red checker band |
| v2-u-water | 무인방수차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/u-water.jpg | a Korean remote-controlled water-tower truck: very long 8x4 truck (four axles), white multi-section folding boom stowed flat along the whole roof with a water cannon at the tip; dark RED body |
| v2-mini-ladder | 소형 사다리차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/mini-ladder.jpg | a Korean compact multipurpose ladder truck: short two-axle truck, silver lattice ladder raised about 35 degrees toward the rear-to-front direction as in the photo, outriggers down; dark RED body with a white side band |
| v2-mini-knuckle | 굴절식 소방차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/mini-knuckle.jpg | a Korean articulating-boom fire truck: long multi-axle truck, thick white boom raised with a rescue basket, outriggers down; safety-orange with yellow-red checker band |
| v2-r-bus | 구조버스 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/r-bus.jpg | a Korean rescue squad minibus: medium bus with a row of side windows, folding door near the front, red light on the roof; RED body with a white band along the side |
| v2-r-mtn | 산악구조차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/r-mtn.jpg | a Korean mountain rescue vehicle: four-door 4x4 pickup with a black hard canopy over the bed, slim red light bar; safety-orange with yellow-red checker band low on the doors |
| v2-r-dog | 119 구조견차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/r-dog.jpg | a Korean rescue-dog transport van: passenger van with a white roof box, WHITE upper body and YELLOW lower body with a curved dividing line, a simple picture of two sitting shepherd dogs on the side |
| v2-r-life | 생활안전차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/r-life.jpg | a Korean life-safety service van: passenger van, red light bar and roof rack; dark RED body with a white band along the side |
| v2-amb-np | 음압구급차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/amb-np.jpg | a Korean negative-pressure ambulance: high-roof van, red corner lights and a white front lamp on the roof; WHITE upper body, LIME-YELLOW lower body, red double stripe with a heartbeat line on the side |
| v2-cbr | 화생방 분석차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/cbr.jpg | a Korean CBRN analysis truck: tall long box body whose rear roof rises in a wedge, dark window strip high on the side; red-orange with dark grey lower panels and yellow-red checker bands |
| v2-cbr-decon | 화생방 제독차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/cbr-decon.jpg | a Korean CBRN decontamination truck: dark RED long box body on a multi-axle truck, side equipment shelves open, a white decontamination tent curtain unfolded at the rear end; yellow-red checker band along the top edge; no people |
| v2-cbr-cargo | 화생방 장비운반차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/cbr-cargo.jpg | a Korean CBRN equipment carrier: LIME-GREEN cab, all side shutters open showing neat red hoses, orange and yellow bags, a red generator and grey storage boxes, folded ladder on the roof |
| v2-invest | 화재조사차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/invest.jpg | a Korean fire investigation van: passenger van, red light bar; safety-orange with a yellow-red checker band along the doors |
| v2-invest-fsi | 첨단 화재조사차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/invest-fsi.jpg | a Korean advanced fire investigation van: large high-roof van, red light bar; RED body with a white side band; leave the roof front blank, no letters |
| v2-light | 조명배연차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/light.jpg | a Korean lighting-and-smoke-exhaust truck: small one-ton truck with a box body, silver side shutter, round light mast on the roof, red light bar; bright YELLOW with a white side band edged in red |
| v2-smoke | 조연차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/smoke.jpg | a Korean smoke-exhaust truck: LIME-GREEN medium truck, three silver side shutters, a very large round black-and-red blower fan mounted on the roof at the rear, yellow-red checker band, red light bar |
| v2-sat | 위성통신 지원차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/sat.jpg | a Korean satellite communication van: WHITE passenger van with a large round satellite dish raised on the roof, side sliding door open showing equipment, thin grey and green side stripe |
| v2-gen | 발전차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/gen.jpg | a Korean mobile generator truck: large cab-over truck with a long box body, roof rails and a lamp, small steps at the side door; bright YELLOW with a white side band edged in red |
| v2-repair | 이동정비차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/repair.jpg | a Korean mobile repair truck: medium truck with a tall box body, two small windows and several side hatches; bright YELLOW with a white side band edged in red |
| v2-tow | 견인차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/tow.jpg | a Korean fire service flatbed recovery truck: small dark RED cab with a white band, long low flatbed with a black rail and winch, EMPTY bed (do not draw the tracked robot that is loaded on it in the photo) |
| v2-cargo | 장비운반차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/cargo.jpg | a Korean equipment transport truck: medium truck, dark RED cab, WHITE cargo box with two red stripes near the bottom, rear lift gate |
| v2-food | 급식지원차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/food.jpg | a Korean mobile kitchen truck: medium truck with a tall box body, roof rails, small side hatches; golden YELLOW with a thin white-red stripe low on the side; no mascot characters |
| v2-recover | 회복지원차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/recover.jpg | a Korean firefighter recovery trailer truck: red-orange tractor unit pulling a long box semi-trailer with a door and small dark windows, white upper band and a yellow-red checker line; draw the whole trailer including its rear axles |
| v2-laundry | 세탁차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/laundry.jpg | a Korean mobile laundry truck: medium truck with a tall box body, one small window and two louvre vents on the side; bright YELLOW with a white lower band edged in red |
| v2-fuel | 유조차(헬기 급유) | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/fuel.jpg | a Korean helicopter refuelling truck: two-axle truck with an oval fuel tank at the rear and a square equipment cabinet behind the cab; red-orange with a white side band |
| v2-moto | 소방 이륜차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/moto.jpg | a Korean fire service scooter: large black-and-orange scooter with a windscreen, orange top box at the rear and a small beacon on a pole, standing on its stand without a rider |
| v2-atv | 전지형 사륜차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/atv.jpg | a fire service ATV: black-and-orange four-wheel ATV with front and rear racks, backrest seat and chunky tyres, without a rider |
| v2-patrol | 소방순찰차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/patrol.jpg | a Korean fire patrol car: compact SUV-style pickup, red light bar; bright YELLOW with a white side band edged in red |
| v2-kids | 안전체험교육차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/kids.jpg | a Korean child safety-experience truck in its unfolded state: long yellow-orange box truck with a railed roof deck, four coloured parasols (red, blue, yellow, green), white stairs at both ends, plain picture panels without letters |
| v2-promo | 소방홍보차 | https://llxodmll-beep.github.io/test901227/taestep/media/ref-blog/promo.jpg | a Korean fire publicity truck: WHITE box truck with a wavy BLUE lower half, a large LED screen raised above the roof showing a simple picture of fire trucks, outriggers down, no people |

## 점검(장마다)
- 그림체가 기준 그림과 같은가(등각 · 점토 질감 · 하늘색 바탕 · 외곽선 없음)
- **차체 색이 기준 사진과 같은가** — 노랑 · 형광연두 · 빨강 · 흰색 차를 주황으로 바꾸지 않았는가
- 바퀴 축 수 · 지붕 위 장비 · 문과 셔터 자리가 사진과 같은가
- 119 말고 글자가 없는가(기관 이름 · 제조사 로고 · 번호판 글자 · 사진에 찍힌 작은 번호 점)
- 차가 잘리지 않고, 한 대만 있는가
