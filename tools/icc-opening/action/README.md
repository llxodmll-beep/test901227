# 지휘역량강화센터 오프닝 (액션 판) 만드는 법

결과: `taestep/media/mbrief/opening-icc-action.mp4` (9.5초 · 1920×1080 · 소리 없음). 생성형 AI 영상이 아니라, 미니어처 지휘관 그림 한 장을 관절별로 나눠 움직이고 계산한 불길과 합친 것이다(크레딧 0).

1. 한 작업 폴더에 세 파일과 `src.png`(= `taestep/media/iso/fig-cmdr-b.png`), `logo.png`(= `taestep/media/mbrief/icc-patch.png`), `nm.png` · `sub.png`(한 단계 위 폴더의 `txt.mjs` 로 만든 글자)를 둔다.
2. `python3 rig.py` = 자세 견본(`rig.jpg`). 자세는 `POSE` 에서 고친다.
3. `python3 sim.py back` · `python3 sim.py front`(불길) → `python3 comp.py all 0` ~ `all 3` 을 함께 돌려 `fr/` 에 285장 → ffmpeg 로 30fps 묶기.
- 시간표는 `comp.py` 의 `RUN · LEAP · LAND · RISE · POINT · HIT`(초). 필요한 것: numpy · scipy · opencv-python-headless.
