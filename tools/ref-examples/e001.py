# 001 「영상 카메라 움직임 8가지」에 움직이는 예시 붙이기(2026-12-31). 한 번만 돌린다.
# 4~6장은 이미 그림이 그 움직임대로 돈다 → 그대로. 글뿐이던 7장(zoom in / dolly in)에 같은 장면 비교 시연 하나.
import mex as ex
N = "레퍼런스 001 · AI 영상 카메라 움직임 — 프롬프트에 쓰는 카메라 말 사전"
d = ex.load(N)
s = ex.slide(d, "zoomdolly")
ex.demo(s, "ex-zd", "r001-zoomdolly", 110, 232, 1700, 290, before="zd-104", rd=0)
for box, ttl, sub, line, bl, x in (("zd-104", "zd-105", "zd-106", "zd-107", ("zd-108", "zd-109", "zd-110", "zd-111"), 154),
                                   ("zd-112", "zd-113", "zd-114", "zd-115", ("zd-116", "zd-117", "zd-118", "zd-119"), 1024)):
    ex.put(s, box, y=540, h=340)
    ex.put(s, ttl, y=556, w=320, h=64, fs=48)
    ex.put(s, sub, x=x + 316, y=566, w=424, h=54, fs=34)
    ex.put(s, line, y=630)
    for i, b in enumerate(bl): ex.put(s, b, y=644 + i * 56, h=50, fs=28)
ex.note(s, "[예시] 위 영상: 같은 장면에서 왼쪽은 화면만 키우고(zoom in) 오른쪽은 카메라가 앞으로 간다(dolly in). 오른쪽만 기둥이 화면 밖으로 밀려나며 뒤에 있던 대원이 보인다. 직접 그린 설명용 그림이고 실제 현장이 아니다(2026-12-31 붙임).")
ex.save(N, d)
