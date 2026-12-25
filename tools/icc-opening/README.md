# 지휘역량강화센터 오프닝 (화염 판) 만드는 법

결과: `taestep/media/mbrief/opening-icc-fire.mp4` (9.5초 · 1920×1080 · 소리 없음). 생성형 AI 영상이 아니라 계산으로 그린 것이다(크레딧 0).

1. 한 작업 폴더에 네 파일과 `P.woff2`(= `taestep/ts/fonts/PretendardVariable.woff2`), `logo.png`(= `taestep/media/mbrief/icc-patch.png`), `../mini/obj-p-cmdr.jpg`(= `taestep/media/iso/obj-p-cmdr.jpg`)를 둔다.
2. `python3 cut.py`(지휘관 오려 내기) → `node txt.mjs`(글자) → `python3 sim.py back` · `python3 sim.py front`(불길 계산)
3. `python3 comp.py all 0` ~ `all 3` 을 함께 돌려 `fr/` 에 285장 → ffmpeg 로 30fps 묶기
- 글자를 바꾸려면 `txt.mjs`, 로고가 찍히는 때는 `comp.py` 의 `HIT`. 필요한 것: numpy · scipy · opencv-python-headless.
