"""뒷모습 구조대원 헬멧의 소방새매 마크 지우기(2026-12-26 사용자 지적: 마크는 헬멧 앞쪽에만 있다). 원본(-c · -cd)은 그대로 두고 새 판을 만든다.
쓰기: python3 tools/iso-ref/nomark.py → media/iso/s-rescue-back-e.png · -ed.png → allpics.py → gen.py"""
import cv2, sys
sys.path.insert(0, "tools/firstin-deck/cut"); sys.dont_write_bytecode = True
from r16_cmdr import nomark
for a, b in (("c", "e"), ("cd", "ed")): cv2.imwrite("taestep/media/iso/s-rescue-back-%s.png" % b, nomark(cv2.imread("taestep/media/iso/s-rescue-back-%s.png" % a, -1)))
