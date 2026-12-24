#!/usr/bin/env python3
# 검사용 서버 — 저장소를 그대로 열되 taestep/admin.json 은 없는 것처럼 준다(있으면 검사 화면이 게스트로 막힌다).
# 쓰기: python3 tools/ref-daily/serve.py [포트=8765]
import http.server, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def do_GET(self):
        if self.path.split("?")[0].endswith("/admin.json"): self.send_error(404); return
        super().do_GET()
    def log_message(self, *a): pass
http.server.ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1]) if len(sys.argv) > 1 else 8765), H).serve_forever()
