"""V6 4장 · 24장 장 표지에 입체 영상을 깐다(2026-12-31 사용자 「장 표지 4 24장」). 처음 한 번만.
영상 = tools/fsm-deck/sec3d/depth.py(블렌더 — 사진을 깊이대로 세운 두 겹을 카메라로 찍음) + post.py(그늘 · 사진과 잇기).
빈 장면(사람 · 손을 지운 그림) = Codex $imagegen, 깊이 = Depth Anything V2 Small(ONNX)."""
import json, sys
P = "taestep/decks/소방안전관리자 - 소방교육훈련과 소방계획서 (60분) V6.json"
raw = open(P, encoding='utf-8').read(); d = json.loads(raw)
V = {4: ('fsm-sec2-evac-3d', '대피하는 줄 사이로 카메라가 비상구 쪽으로 천천히 다가갔다 돌아옴', '장 표지 영상 — 비상구로 대피하는 복도 입체(8초)', '장 표지 — 비상구로 대피하는 복도(영상 마지막 장)'),
     24: ('fsm-sec3-binder-3d', '도면 바인더 위로 카메라가 천천히 내려앉았다 돌아옴', '장 표지 영상 — 소방계획서 도면 바인더 입체(8초)', '장 표지 — 소방계획서 도면 바인더(영상 마지막 장)')}
for n, (nm, how, _, _) in V.items():
    s = d['slides'][n - 1]
    if any(e.get('id') == 'day' for e in s['els']) and '--force' not in sys.argv: sys.exit('이미 돌림')
    s['els'].insert(0, {"id": "day", "type": "image", "src": f"media/{nm}.jpg", "vsrc": f"media/{nm}.mp4", "loop": False,
                        "x": 0, "y": 0, "w": 1920, "h": 1080, "fit": "cover", "px": 50, "py": 50, "step": 0, "delay": 0, "anim": "none", "dur": 0.55, "rd": 0, "under": True})   # under = 장 표지의 큰 제목 밑에 깐다(엔진 2026-12-31)
    s['bg'].pop('fx', None)   # 영상 밑에 가려 보이지 않는 배경 효과는 뺀다
    s['notes'] = s['notes'].rstrip('\n') + f'\n[영상] 2026-12-31 · 8초 무음 한 번 재생 후 지금 그림에서 멈춤: {how}. 교육용 가상 장면(사진을 깊이대로 세워 블렌더로 찍음 · 사람이 비켜선 자리는 AI 그림). 영상이 끝나기 전에 넘겨도 된다.\n[영상 파일] media/{nm}.mp4(1920×1080 · 30fps) · 정지 그림 media/{nm}.jpg(영상의 마지막 장과 같음)'
d['modified'] = '2026-12-31T10:00:00.000Z'
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
m = json.load(open('taestep/media/index.json', encoding='utf-8'))
for n, (nm, _, a, b) in V.items():
    for it in ({'src': f'media/{nm}.mp4', 'name': f'소방교육훈련과 소방계획서 {n}장 {a}'}, {'src': f'media/{nm}.jpg', 'name': f'소방교육훈련과 소방계획서 {n}장 {b}'}):
        if not any(x.get('src') == it['src'] for x in m['items']): m['items'].append(it)
open('taestep/media/index.json', 'w', encoding='utf-8').write(json.dumps(m, ensure_ascii=False, indent=1) + '\n')
print('ok')
