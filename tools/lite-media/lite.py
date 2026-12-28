"""교안의 큰 그림 · 영상을 가벼운 판(…-k)으로 (2026-12-28 사용자 요청 「다른 교안도 용량 큰 것 줄여줘」).
  python3 tools/lite-media/lite.py make <나올 폴더> still|anim|video   # 다시 누르기(14% 넘게 줄 때만 남김)
  python3 tools/lite-media/lite.py apply                              # map.json 의 이름을 교안에 바꿔 끼움(노트 · 수정일은 그대로, 몇 번 돌려도 같음)
옛 파일은 지우지 않는다. 잠긴 교안(enc)과 고치지 않기로 한 교안(SKIP)은 건너뛴다. 실기평가표 해설은 따로 관리한다(tools/firstin-deck/cut/lite.json)."""
import os, sys, json, re, glob
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); MAP = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'map.json')
sys.path.insert(0, os.path.join(R, 'tools', 'firstin-deck', 'cut')); import r57_lite2 as L
L.M = R + '/'
SKIP = ('실기평가표 해설 (선착대장)', '공기호흡기 착용 이론 · 실습 (소방안전관리자 120분) V3', '공기호흡기 착용 이론 · 실습 (소방안전관리자 120분) V2', '공기호흡기 착용 이론 · 실습 (소방안전관리자 120분)', '현장지휘관의 두 번째 눈 드론 활용 전략', '현장지휘관의 두 번째 눈 드론 활용 전략 (화이트)', '현장지휘관의 두 번째 눈 드론 활용 전략 (결재 남색)')
PAT = re.compile(r'(?:\.\./)*(?:media|assets)/[^"\'()\\<>?#&;,]+?\.(?:mp4|jpe?g|png|webp)')


def disk(q):
    for p in ('taestep/' + q, q.replace('../', '')):
        p = os.path.normpath(p)
        if os.path.exists(os.path.join(R, p)): return p


def decks():
    for f in sorted(glob.glob(R + '/taestep/decks/*.json')):
        n = os.path.basename(f)[:-5]
        if n == 'index' or n in SKIP or '공기호흡기' in n and 'V4' not in n: continue
        t = open(f, encoding='utf-8').read(); D = json.loads(t)
        if not D.get('enc'): yield n, f, t, D


def body(D): return {k: ([{a: b for a, b in s.items() if a != 'notes'} for s in v] if k == 'slides' else v) for k, v in D.items()}


def files():
    U = {}
    for n, f, t, D in decks():
        for q in set(PAT.findall(json.dumps(body(D), ensure_ascii=False))):
            p = disk(q)
            if p and not re.search(r'-k\.\w+$', p): U.setdefault(p, set()).add(n)
    return U


def apply(only=None):
    m = json.load(open(MAP, encoding='utf-8'))
    def walk(o):
        if isinstance(o, dict): return {k: (v if k == 'notes' else walk(v)) for k, v in o.items()}
        if isinstance(o, list): return [walk(v) for v in o]
        if isinstance(o, str) and ('media/' in o or 'assets/' in o):
            def f(x):
                p = disk(x[0]); w = m.get(p)
                return x[0][:len(x[0]) - len(os.path.basename(x[0]))] + os.path.basename(w) if w else x[0]
            return PAT.sub(f, o)
        return o
    for n, f, t, D in decks():
        if only and n != only: continue
        E = walk(D)
        if E == D: continue
        ind = re.match(r'\{\n( +)', t); s = json.dumps(E, ensure_ascii=False, indent=len(ind[1]) if ind else None, separators=None if ind or t[:8].count(': ') else (',', ':'))
        open(f, 'w', encoding='utf-8').write(s + ('\n' if t.endswith('\n') else '')); print('바꿈', n)


if __name__ == '__main__':
    if sys.argv[1] == 'apply': apply(); sys.exit()
    from PIL import Image; from concurrent.futures import ProcessPoolExecutor
    out, kind = os.path.join(sys.argv[2], ''), sys.argv[3]; J = []
    for p in files():
        z = os.path.getsize(R + '/' + p); x = p.rsplit('.', 1)[1]
        if x == 'mp4': kd = 'video' if z > 700e3 else ''
        else:
            an = getattr(Image.open(R + '/' + p), 'n_frames', 1) > 1
            kd = ('anim' if z > 250e3 else '') if an else ('still' if z > (250e3 if x == 'webp' else 150e3) else '')
        if kd == kind: J.append((p, 1920 if kd == 'still' else 9999, out, kd))       # 정지 그림은 가로 2560 까지, 움직이는 그림은 크기 그대로
    if kind == 'still': J = [(p, 2560 / 2.2, o, k) for p, _, o, k in J]
    J.sort(key=lambda a: -os.path.getsize(R + '/' + a[0])); G = {}
    with ProcessPoolExecutor(2 if kind == 'video' else 3) as e:
        for a, b, x, y, p in e.map(L.one, J):
            ok = y < x * .86 and (p or 99) > (34 if kind == 'video' else 30)
            if ok: G[a] = b
            else: os.remove(out + b)
            print(x, y, p, '' if ok else '— 그대로', a, flush=True)
    json.dump(G, open(out + kind + '.json', 'w'), ensure_ascii=False, indent=1); print(kind, len(G), sum(os.path.getsize(R + '/' + a) for a in G) // 1000, '→', sum(os.path.getsize(out + b) for b in G.values()) // 1000, 'KB')
