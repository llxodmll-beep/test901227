"""V6 1장 표지에 3D 영상을 깐다(2026-12-31 사용자 「블렌더랑 코덱스 같이 써서 만들어줘」). 처음 한 번만.
영상 = tools/fsm-deck/cover3d/scene.py(블렌더) + glow.py(빛 · 그늘 · 표지와 잇기). 그림 = Codex $imagegen(근무자를 지운 방재실 바탕 · 수신기 앞판)."""
import json, sys
P = "taestep/decks/소방안전관리자 - 소방교육훈련과 소방계획서 (60분) V6.json"
raw = open(P, encoding='utf-8').read(); d = json.loads(raw); s = d['slides'][0]
if any(e.get('id') == 'day' for e in s['els']) and '--force' not in sys.argv: sys.exit('이미 돌림')
day = {"id": "day", "type": "image", "src": "media/fsm-cover-bangjaesil-3d.jpg", "vsrc": "media/fsm-cover-bangjaesil-3d.mp4", "loop": False,
       "x": 0, "y": 0, "w": 1920, "h": 1080, "fit": "cover", "px": 50, "py": 50, "step": 0, "delay": 0, "anim": "none", "dur": 0.55, "rd": 0}
s['els'].insert(0, day)
s['bg'].pop('fx', None)   # 붉은 깜빡임 · 번짐은 영상 안에 있어 배경 효과는 뺀다(영상 밑에 가려 보이지도 않음)
s['notes'] = s['notes'].rstrip('\n') + '\n[영상] 2026-12-31 · 10초 무음 한 번 재생 후 표지에서 멈춤: 표지 구도 → 화재수신기로 다가감(2.8초부터 구역 표시등 하나가 붉게 깜빡) → 표지 구도로 돌아옴. 교육용 가상 장면(블렌더 3D · 바탕과 수신기 앞판은 AI 그림). 영상이 끝나기 전에 넘겨도 된다. 멘트 「경보등이 켜졌습니다」는 수신기에 다가갔을 때 하면 맞는다.\n[영상 파일] media/fsm-cover-bangjaesil-3d.mp4(1920×1080 · 30fps · 약 1.3Mbps) · 정지 그림 media/fsm-cover-bangjaesil-3d.jpg(영상의 마지막 장과 같음)'
d['modified'] = '2026-12-31T08:00:00.000Z'
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
m = json.load(open('taestep/media/index.json', encoding='utf-8'))
for it in ({'src': 'media/fsm-cover-bangjaesil-3d.mp4', 'name': '소방교육훈련과 소방계획서 표지 영상 — 새벽 방재실 3D(10초)'},
           {'src': 'media/fsm-cover-bangjaesil-3d.jpg', 'name': '소방교육훈련과 소방계획서 표지 — 새벽 방재실(영상 마지막 장)'}):
    if not any(x.get('src') == it['src'] for x in m['items']): m['items'].append(it)
open('taestep/media/index.json', 'w', encoding='utf-8').write(json.dumps(m, ensure_ascii=False, indent=1) + '\n')
print('ok')
