# 오프닝 7판(음악 · 구도 왼쪽 이동) (은색 공기용기 동작 그림 + 입체 로고 + 자비스식 고리 + 장비 홀로그램 6개)
- `act/` = PC 의 Codex 가 그린 동작 그림(초록 배경). `cast.py` = 배경 빼기 · 배율 · 변형, `hud.py` = 입체 메달 로고와 고리, `comp.py` = 합성(30fps 345장), `txt.mjs` = 글자 그림.
- 실행하려면 같은 폴더에 `../action/sim.py` 로 만든 불길 `back.npy` · `front.npy`, 로고 `logo.png`, `txt.mjs` 로 만든 `nm.png` · `en.png` 이 있어야 한다. `python3 comp.py all 0~3` 을 함께 돌리면 `fr/` 에 나온다.
- 영어 이름 INCIDENT COMMAND TRAINING CENTER 는 교안들에 쓰던 표기를 따른 것(공식 명칭은 확인 필요).
- `gear.py` = 소방차 · 드론 · 소방호스 · 복식사다리 · 구급차 · 소방헬기 홀로그램(이름 글자는 `lab.mjs` 로 만든 `l0~l5.png`), `tank.py` = 가리키는 그림의 용기만 은색으로.

- 로고 앞면(`hud.py` face)은 결 · 홈 없이 매끈하게 둔다(2026-12-25 사용자 지시 「기스난거 없애주고」). 도는 동안의 잔상 표본을 줄이면 옆면에 줄무늬가 생긴다.
- `comp.py` 의 `SX` = 마지막 구도를 왼쪽으로 옮긴 만큼(px). `sound.py` = 음악 · 효과음(녹음이나 남의 음원 없이 계산으로 만듦, 로고가 찍히는 5.72초를 기준으로 박자를 거꾸로 셈), `sound_check.py` = 장면별 소리 크기(전체 · 노트북 스피커 흉내).
- 장비 홀로그램 6개를 뺀 판(8판): 앞에 `NOGEAR=1` 을 붙여 `comp.py` · `sound.py` 를 돌린다(켜지는 소리도 함께 빠짐).
- `music2.py`(9판 음악): 공개 악기 녹음 음원 MuseScore General SoundFont(MIT, `apt install fluidsynth musescore-general-soundfont`)로 오케스트라를 연주시키고 `fxlib.py`(효과음)와 섞는다. `python3 music2.py` = 연주부터, `python3 music2.py mix` = 섞기만. `music2_check.py` = 화음 · 시각 · 음색 분포 재기.
- 10판(균형): `logofix.py` 가 원본 로고(`lo.png` 로 복사)의 두 원 중심을 맞추고 글자를 한 자씩 띠 한가운데 · 같은 간격으로 다시 놓아 `logo.png`(= `logo-balanced.png`)를 만든다. `comp.py` 의 `SX` · `DY` = 로고 묶음의 좌우 · 상하 자리, `SP0` = 마지막에 흰 호가 위아래로 바로 서게 하는 값.
