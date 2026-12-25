# 오프닝 4판 (은색 공기용기 동작 그림 8장 + 입체 로고 + 자비스식 고리)
- `act/` = PC 의 Codex 가 그린 동작 그림(초록 배경). `cast.py` = 배경 빼기 · 배율 · 변형, `hud.py` = 입체 메달 로고와 고리, `comp.py` = 합성(30fps 345장), `txt.mjs` = 글자 그림.
- 실행하려면 같은 폴더에 `../action/sim.py` 로 만든 불길 `back.npy` · `front.npy`, 로고 `logo.png`, `txt.mjs` 로 만든 `nm.png` · `en.png` 이 있어야 한다. `python3 comp.py all 0~3` 을 함께 돌리면 `fr/` 에 나온다.
- 영어 이름 INCIDENT COMMAND TRAINING CENTER 는 교안들에 쓰던 표기를 따른 것(공식 명칭은 확인 필요).
