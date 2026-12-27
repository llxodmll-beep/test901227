"""배경 그림 속 대원 · 지휘관의 옛(챙 달린) 헬멧을 레퍼런스 헬멧으로(2026-12-27 사용자 지적 「18페이지 배경 대원들과 지휘관의 헬멧이 계속 미국 헬멧」).
갈아 끼우는 방법은 tools/iso-ref/acts2.py 의 rest 를 그대로 쓰고, 머리 자리는 배경마다 확대해 직접 쟀다. 원본은 그대로 두고 이름 끝에 새 글자를 붙인다(…-c9 → …-c9h).
  python3 tools/firstin-deck/cut/r36_helmets.py [이름 일부]"""
import sys, os; ONLY = sys.argv[1] if len(sys.argv) > 1 else ''; sys.argv = ['x']
D0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D0, '../../iso-ref')); import acts2 as A, numpy as np
# (조각, 색, 가운데 x, y, 옛 너비, 새 너비, 회전, 뒤집기) — B 뒤 비스듬 · S 옆 · K 뒤 · F 앞 비스듬
SEAT = [('F', 'black', 1647.6, 755, 24, 23, 0, 1), ('B', 'black', 1703, 787, 28, 26, 0, 0)]
HOSE = [('K', 'black', 1351, 667, 21, 19, 0, 0), ('B', 'black', 1389, 708, 25, 23, 0, 0), ('B', 'black', 1703, 766, 26, 24, 0, 0)]
DOOR = [('K', 'black', 827, 711, 24, 21, 0, 0), ('K', 'black', 872.5, 710, 24, 21, 0, 0), ('B', 'teal', 844.5, 806.5, 33, 30, 0, 0)]
SEATW = [('F', 'black', 1084.3, 762.5, 23, 21.5, 0, 1), ('B', 'black', 1127.6, 789, 25, 23.5, 0, 0)]; CMDW = [('F', 'black', 909, 524, 16, 15, 0, 1), ('B', 'black', 948.5, 542, 19, 18, 0, 0)]
HAND = lambda dy: [('K', 'black', 1343, 643 + dy, 21, 19, 0, 0), ('B', 'black', 1381, 679 + dy, 25, 23, 0, 0), ('S', 'teal', 1493, 805 + dy, 34, 31, 6, 1), ('B', 'red', 1595, 815 + dy, 30, 27, 0, 0)]
J = {'arrive2-n-h-c6': [('B', 'black', 1078, 876, 27, 25, 0, 0), ('B', 'black', 1186, 905, 29, 27, 0, 0), ('B', 'black', 1367, 878, 29, 27, 0, 1), ('B', 'black', 1577, 775, 26, 24, 0, 0), ('B', 'teal', 1484, 827, 38, 33, 0, 0)],
     'cmd-n-i-c9': SEAT, 'cmd-n-i-c12': SEAT, 'entry-n-i-c9': HOSE, 'entry-n-i-c11': HOSE, 'entry-n-i-c12': HOSE, 'rescue-n-i-c12': SEAT + [('B', 'teal', 1357, 797, 38, 34, 0, 0)],
     'handover2-n-i-c10': HAND(5), 'handover2-n-i-c12': HAND(5), 'handover2-i-c9': HAND(0), 'entry-i-c9': [h[:3] + (h[3] - 5,) + h[4:] for h in HOSE],
     'cmd0-nw-h-c9': SEATW, 'request3-nw-h-c9': SEATW + [('B', 'teal', 850, 794, 34, 30, 0, 0)], 'deploy-nw-h-c9': DOOR, 'deploy2-nw-h-c9': DOOR + [('B', 'black', 1133.5, 804, 20, 19, 0, 0)],
     'assign-nw-h-c9': [('B', 'teal', 679, 815, 33, 30, 0, 1), ('K', 'black', 759, 824, 31, 27, 0, 0), ('K', 'black', 818, 822.5, 31, 27, 0, 0)],
     'entry-nw-h-c9': [('K', 'black', 846.6, 694, 18, 16.5, 0, 0), ('B', 'black', 878.4, 726.6, 21, 19.5, 0, 0), ('B', 'black', 1129, 772, 21, 19.5, 0, 0)],
     'after-f-e': [('S', 'black', 1049, 744, 25, 23.5, 4, 0), ('S', 'black', 1232, 782, 28, 27, -12, 1), ('S', 'black', 1297.5, 795.5, 28, 27, 12, 0), ('B', 'teal', 1484, 748, 33, 32, 0, 0)],
     'front-d-c3': [('S', 'black', 814, 777, 36, 33, 8, 0), ('F', 'black', 898, 744, 31, 28, 0, 1), ('B', 'black', 1527, 744, 33, 30, 0, 0)],
     'cmd-w-f-i-c9': CMDW, 'cmd-w-f-i-c12': CMDW, 'entry-w-f-i-c9': [('K', 'black', 734, 472, 13, 12, 0, 0), ('B', 'black', 757, 496, 15.5, 14.5, 0, 0), ('B', 'black', 943, 529, 16, 15, 0, 0)],
     'cutz2-n-h-c15': [('B', 'black', 1828, 1098, 46, 43, 0, 0)], 'cutz2-n-h-c16': [('B', 'black', 1828, 1098, 46, 43, 0, 0)], 'cutz2-n-h-c17': [('B', 'black', 1828, 1098, 46, 43, 0, 0)]}
# 조명 · 불빛 조각(1000×435)도 같은 사람 — 배경과 겹쳐 나오므로 함께 바꾼다
_S = [('F', 'black', 746, 109, 23, 22, 0, 1), ('B', 'black', 803, 143, 27, 25, 0, 0)]; _E = [('K', 'black', 449, 22, 18, 17, 0, 0), ('B', 'black', 488, 65, 23, 21, 0, 0), ('B', 'black', 803, 122, 25, 23, 0, 0)]
LIT = {'cmd2': [('B', 'teal', 456, 145, 36, 33, 0, 0)] + _S, 'resc2': [('B', 'teal', 457, 152, 36, 33, 0, 0)] + _S, 'entry': _E, 'entry2': _E, 'hand2': [('K', 'black', 443, 12, 18, 17, 0, 0), ('B', 'black', 483, 41, 22, 21, 0, 0), ('S', 'teal', 593, 165, 32, 30, 6, 1), ('B', 'red', 694, 177, 28, 26, 0, 0)]}
if __name__ == '__main__':
    for n, H in LIT.items():
        if ONLY in 'lit-' + n: A.rest('firstin-s-lit-%s-r.webp' % n, 'firstin-s-lit-%s-rh.webp' % n, 1, H)
    p0 = A.put; A.put = lambda im, k, c, x, y, w, rot=0, flip=0, dark=1.: p0(im, k, c, x, y, w, rot, flip, np.float32([1.04, .80, .77]))      # 밤 배경의 빛깔
    for n, H in J.items():
        if ONLY in n: A.rest('firstin-g-%s.jpg' % n, 'firstin-g-%sh.jpg' % n, 1, H); print(n + 'h', flush=True)
