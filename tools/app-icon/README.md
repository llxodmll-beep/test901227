# TAESTEP 앱 아이콘 만들기 (2027-01-01)

`python3.13 -m venv v && v/bin/pip install bpy pillow numpy` 뒤 이 폴더에서:

1. `TS=2048 v/bin/python tex2.py` — 문 안쪽 무늬(sq-c = 네모, sq-r = 둥근 것)
2. `TH=4 SPP=160 PX=1024 v/bin/python ic3d.py p2 $PWD/r-p2.png` — 네모 아이콘, `p3` = 둥글게 자르는 기기용
3. `v/bin/python fin.py p2` — 빛 번짐 · 둥근 모서리 → `i-p2.png`

`ic3d.py` 의 다른 이름(T · flame · deck · gate · k1~3 · m1 · m2 · p1 …)은 고르지 않은 시안이다.
