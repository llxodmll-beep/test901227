"""은색 용기 원본(r21_silver.py)으로 움직이는 조각을 다시 만든다. 원래 도구는 그대로 두고 원본 · 저장 이름만 바꿔 돌린다. 새 이름 끝 = -v
  python3 tools/firstin-deck/cut/r21_run.py gait|in|atk"""
import os, sys, re
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); rd = lambda n: open(os.path.join(D, n), encoding='utf-8').read(); w = sys.argv[1]; HEL = os.environ.get('HEL')      # HEL=1 → 레퍼런스 헬멧 원본(r23_helmet.py)으로, 새 이름 끝 = -h
rd0 = rd
def rd(n):
    s = rd0(n); return s if not HEL else re.sub(r'r16_cmdr\.nomark\(|(?<![\w.])nomark\((?=cv2)', '(', s) if n != 'r16_cmdr.py' else s
def fin(s): return s if not HEL else s.replace('firstin-s-re-d2.png', 'firstin-s-re-d3.png').replace("'firstin-s-%s%s2.png'", "'firstin-s-%s%s3.png'").replace('s-rescue-back-cd2.png', 's-rescue-back-ed3.png').replace('-v.webp', '-h.webp')
T = os.environ.get('TMP21', '/tmp/')
G = lambda s: s.replace("'firstin-s-%s%s.png' % (k, sfx)", "'firstin-s-%s%s2.png' % (k, sfx)").replace("firstin-s-re-d.png", "firstin-s-re-d2.png").replace("%d%s.webp' % (k, N, sfx)", "%d%s-v.webp' % (k, N, sfx)").replace("%ds%s.webp' % (k, N, sfx)", "%ds%s-v.webp' % (k, N, sfx)").replace("rerun%d.webp", "rerun%d-v.webp")
def run(n, s): sys.argv = [n]; exec(compile(fin(s), os.path.join(D, n), 'exec'), {'__name__': '__main__', '__file__': os.path.join(D, n)})
if w == 'gait':
    s = G(rd('r8_gait.py')); s = s[:s.index("if __name__ == '__main__':")] + "cv2.setNumThreads(1)\n[job((k, x)) for k, x in [(k, x) for k in (('re',) if os.environ.get('HEL') else ('en', 're')) for x in ('', '-d')]]\n"; os.environ.setdefault('N', '24'); run('r8_gait.py', s)
elif w == 'in':
    import types; m = types.ModuleType('r8_gait'); m.__file__ = os.path.join(D, 'r8_gait.py'); exec(compile(fin(G(rd('r8_gait.py'))), m.__file__, 'exec'), m.__dict__); sys.modules['r8_gait'] = m
    t = types.ModuleType('r17_talk'); t.__file__ = os.path.join(D, 'r17_talk.py'); sys.argv = ['x']; exec(compile(fin(rd('r17_talk.py').replace('firstin-s-re-d.png', 'firstin-s-re-d2.png').replace('s-rescue-back-cd.png', 's-rescue-back-cd2.png')), t.__file__, 'exec'), t.__dict__); sys.modules['r17_talk'] = t      # 말하는 동작도 은색 원본으로
    s = rd('r19_in.py').replace('firstin-s-re-d.png', 'firstin-s-re-d2.png').replace('s-rescue-back-cd.png', 's-rescue-back-cd2.png').replace('firstin-s-rescue-in2.webp', 'firstin-s-rescue-in2-v.webp').replace('firstin-s-retalk3.webp', 'firstin-s-retalk3-v.webp')
    i = s.index("print('한 바퀴', TOT)"); run('r19_in.py', s[:i] + "print('한 바퀴', TOT)\n")
else:
    run('r5_attack.py', rd('r5_attack.py').replace("s-team-d.png", "s-team-d2.png").replace("D + 's-atk-b.webp'", "'%satk-b-old.webp'" % T).replace('s-lens-atk-b.webp', 's-lens-atk-v.webp'))
    import cv2, numpy as np; M = os.path.join(D, '../../../taestep/media/'); a, b = [cv2.imread(M + 'firstin-s-team-d%s.png' % x, -1).astype(np.float32) for x in ('', '2')]
    o = cv2.imread(M + 'firstin-s-atkcrew.webp', -1).astype(np.float32); f = 176 / 656 * 1.5; d = cv2.warpAffine(cv2.GaussianBlur(b[..., :3] - a[..., :3], (0, 0), .9), np.float32([[f, 0, 42], [0, f, 27]]), (o.shape[1], o.shape[0]), flags=cv2.INTER_AREA); o[..., :3] += d
    cv2.imwrite(M + 'firstin-s-atkcrew-v.webp', o.clip(0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 94])
