"""34쪽 1선 펌프 → 관창 호스 새 판(2026-12-29 사용자 요청 「소방호스가 끊어진 곳에 연결」): 전에는 호스 끝 이음쇠가 펌프실 옆 허공에 있고
차의 방수구에서 나온 짧은 관이 따로 끊겨 있었다. 배경에 그려진 방수구 관 위에서 그대로 이어 내려오게 길을 바꾼다. 대원 쪽 끝은 그대로.
  python3 tools/firstin-deck/cut/r84_hose.py <임시 폴더>  → firstin-s-atk-c.webp + 놓을 자리(ATKBOX)"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); T = sys.argv[1]; s = open(os.path.join(D, 'r5_attack.py'), encoding='utf-8').read()
def r(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a)); s = s.replace(a, b)
s = s.replace("s-team-d.png", "s-team-d2.png")
r("(1634, 858), (1634, 884), (1624, 916), (1588, 944), (1530, 954), (1478, 938)", "(1647, 862.5), (1653, 875), (1656.5, 892), (1650, 917), (1612, 944), (1545, 956), (1482, 940)")
r("[8.0, 7.6, 28 / 1.5", "[10.6, 7.8, 28 / 1.5")      # 펌프 쪽은 배경의 관 굵기에 맞춘다
r("coup(5.5, 11, 1.42); ", "")      # 이음쇠는 배경에 있는 것을 쓴다
r("a = B.a[..., 3:]; B.a = B.a + F_.a * (1 - a)", "")
r("(seg > 13)", "(seg > 4)")
r("D + 's-atk-b.webp'", "D + 's-atk-c.webp'"); r("D + 's-lens-atk-b.webp'", "'%s/lens.webp'" % T)
open(T + '/r5x.py', 'w').write(s); sys.argv = ['x']; exec(compile(s, 'r5x', 'exec'))
