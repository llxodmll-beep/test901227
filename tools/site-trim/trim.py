"""배포 묶음에서 안 쓰는 그림 · 영상만 뺀다(2026-12-28 사용자 요청 「안 쓰는 파일 빼기」). 저장소의 파일은 그대로다.
  python3 tools/site-trim/trim.py          # 무엇이 얼마나 빠지는지 보기만
  python3 tools/site-trim/trim.py --apply  # 지금 폴더에서 실제로 지움(배포 작업 .github/workflows/pages.yml 안에서만 쓴다)"""
import os, re, sys, json, collections, urllib.parse as u
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
EXT = r'mp4|webm|jpe?g|png|webp|gif|bin|svg|mp3|m4a|wav|glb|pdf'
RX = re.compile(r'\.(?:%s)(?![\w-])' % EXT, re.I); DL = re.compile(r'[\s"\'`/\\<>?#;|]'); MED = re.compile(r'\.(?:%s)$' % EXT, re.I)
SKIP = ('.git', 'bigmedia', 'tools', '.claude', 'docs', '.github')


def names(t):
    o = set()
    for m in RX.finditer(t):
        w = DL.split(t[max(0, m.start() - 160):m.start()])[-1] + m[0]
        for z in (w, w.split('(')[-1], w.split(',')[-1], w.split('&quot')[-1]): o.add(z); '%' in z and o.add(u.unquote(z))
    for z in [z for z in o if z.lower().endswith('.mp4')]: o.update(z[:-4] + x for x in ('.jpg', '.webp', '.png'))      # 영상 이름에서 짝 그림 이름을 만들어 부르는 코드가 있다(ts/floor3d.js)
    return o


def scan():
    used, lib, enc, med = set(), set(), [], {}
    for r, ds, fs in os.walk('.'):
        ds[:] = [d for d in ds if os.path.normpath(os.path.join(r, d)) not in SKIP]
        for f in fs:
            p = os.path.normpath(os.path.join(r, f))
            if MED.search(f) and p.startswith(('taestep/media/', 'assets/')): med[p] = os.path.getsize(p)
            if not f.endswith(('.json', '.html', '.js', '.css', '.webmanifest', '.svg', '.txt', '.md')) or (p.startswith(('taestep/doc/', 'taestep/ts/vendor/')) or p == 'taestep/ts/gone.js'): continue
            t = open(p, encoding='utf-8', errors='ignore').read()
            if p.startswith(('taestep/decks/', 'decks/')) and re.search(r'"enc"\s*:\s*(1|true)', t[:3000] + t[-3000:]): enc.append(p); continue
            (lib if p in ('taestep/media/index.json', 'assets/index.json') else used).update(names(json.dumps(json.loads(t), ensure_ascii=False) if p.endswith('.json') and '\\u' in t else t))
    return used, lib, enc, med


def light():
    """무거운 원본 → 가벼운 판(…-k)"""
    m = {'taestep/media/' + a: 'taestep/media/' + b for a, b in json.load(open('tools/firstin-deck/cut/lite.json')).items()}; m.update(json.load(open('tools/lite-media/map.json'))); return m


def read(n): return [x for x in open('tools/site-trim/' + n, encoding='utf-8').read().split('\n') if x]


def drops():
    """목록에 있고, 지금도 교안 · 화면에서 안 부르는 것만. 나중에 다시 쓰게 되면 저절로 배포에 들어간다.
    drop.txt = 그림 보관함에도 없는 것 / drop-lib.txt = 보관함에 있던 지난 판 · 무거운 원본(사용자 2026-12-28 「그림 보관함 지난 판도 빼줘」)"""
    used, lib, enc, med = scan(); b = os.path.basename
    return {p: med[p] for p in read('drop.txt') + read('drop-lib.txt') if p in med and b(p) not in used and (b(p) not in lib or p in set(read('drop-lib.txt')))}


def prune(D):
    """배포되는 그림 보관함 목록(media/index.json)에서 뺀 것을 지우거나 가벼운 판으로 바꾼다 — 저장소의 목록은 그대로"""
    f = 'taestep/media/index.json'; J = json.load(open(f, encoding='utf-8')); K = light(); O = []; seen = {x['src'] for x in J['items']}
    for x in J['items']:
        p = 'taestep/' + x['src']
        w = K.get(p, ''); q = w[len('taestep/'):]
        if w and os.path.exists(w) and w not in D and q not in seen: x = dict(x, src=q); seen.add(q)      # 가벼운 판이 있으면 원래 이름표로 그것을 보여 준다
        elif p in D: continue
        O.append(x)
    print('그림 보관함', len(J['items']), '→', len(O)); J['items'] = O; json.dump(J, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))


def relist(hist):
    """drop.txt 다시 만들기. 잠긴 교안은 안을 볼 수 없으므로: 마지막으로 잠가 저장한 뒤에 생긴 파일만(그 교안이 쓸 수 없다) + 「실기평가표 해설」용으로 만든 그림(firstin-, iso/t-firstin-. 혹시 빠져도 sw.js 가 저장소에서 대신 받는다)
    hist = 이력이 모두 있는 저장소(git clone --bare --filter=blob:none)"""
    import subprocess; g = lambda *a: subprocess.check_output(['git', '-C', hist, '-c', 'core.quotePath=false', *a]).decode()
    used, lib, enc, med = scan(); last = max(int(g('log', '-1', '--format=%ct', '--', p) or 0) for p in enc); born, cur = {}, 0
    for l in g('log', '--format=@%ct', '--name-only', '--diff-filter=A', '--no-renames', '--', 'taestep/media', 'assets').split('\n'):
        if l.startswith('@'): cur = int(l[1:])
        elif l: born[l] = max(cur, born.get(l, 0))
    ok = lambda p: born.get(p, 0) > last or (re.search(r'\.(webp|png|jpe?g)$', p) and re.match(r'(t-)?firstin-', os.path.basename(p)))
    D = sorted(p for p in med if os.path.basename(p) not in used and os.path.basename(p) not in lib and ok(p)); open('tools/site-trim/drop.txt', 'w', encoding='utf-8').write('\n'.join(D) + '\n')


if __name__ == '__main__':
    if '--list' in sys.argv: relist(sys.argv[sys.argv.index('--list') + 1])
    if '--list-lib' in sys.argv:
        used, lib, enc, med = scan(); K = light(); b = os.path.basename
        L = sorted(p for p in med if b(p) not in used and b(p) in lib and (p in K and os.path.exists(K[p]) or re.match(r'(firstin-|opening-icc-action-)', b(p)))); open('tools/site-trim/drop-lib.txt', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    if '--list' in sys.argv or '--list-lib' in sys.argv:      # 잠긴 교안이 쓸지도 모르는 영상: sw.js 가 저장소에서 대신 받는다
        V = sorted(p for p in read('drop.txt') + read('drop-lib.txt') if p.endswith(('.mp4', '.webm')))
        open('taestep/ts/gone.js', 'w', encoding='utf-8').write('/* 배포에서 뺀 영상 이름(tools/site-trim/trim.py 가 만든다) — sw.js 가 읽는다 */\nself.TS_GONE = new Set(' + json.dumps([os.path.basename(p) for p in V], ensure_ascii=False, separators=(',', ':')) + ');\n')
    D = drops(); print('배포에서 뺄 그림 · 영상', len(D), '개', round(sum(D.values()) / 1e6), 'MB')
    if '--apply' in sys.argv:
        assert len(D) < 3000 and sum(D.values()) < 1.2e9, '너무 많이 빠짐 — 확인 필요'
        prune(D)
        for p in D: os.remove(p)
