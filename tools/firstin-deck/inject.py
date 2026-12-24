"""scene3d.js 를 taestep/ts/engine.js 의 표시 사이에 넣는다(다시 돌리면 바꿔 넣음)."""
import re, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
eng = root / 'taestep/ts/engine.js'
src = (root / 'tools/firstin-deck/scene3d.js').read_text(encoding='utf-8').rstrip('\n')
s = eng.read_text(encoding='utf-8')
A, B = '  /* <firstin3d> */\n', '\n  /* </firstin3d> */\n'
if A in s:
    s = s[:s.index(A)] + A + src + B + s[s.index(B) + len(B):]
else:
    k = s.index('  function wgHtml(e)')
    s = s[:k] + A + src + B + s[k:]
eng.write_text(s, encoding='utf-8')
print('ok', len(src))
