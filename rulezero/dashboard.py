"""Local dashboard (stdlib http.server, no build step): calendar, script review, production,
video assets, performance tracking and concept selection. Binds to 127.0.0.1 only."""
from __future__ import annotations

import json
import mimetypes
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from . import analytics, calendar, config, db, production, recommend
from .scoring import score_concept

HTML = (Path(__file__).parent / "dashboard.html")


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _json(self, obj, code=200):
        b = json.dumps(obj, default=str).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json"); self.end_headers(); self.wfile.write(b)

    def do_GET(self):
        u = urlparse(self.path); q = parse_qs(u.query); mock = q.get("mock", ["0"])[0] == "1"
        con = db.connect()
        try:
            if u.path == "/":
                b = HTML.read_bytes(); self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers(); self.wfile.write(b)
            elif u.path == "/api/calendar":
                eps = {r["concept_id"]: dict(r) for r in con.execute("SELECT * FROM episodes")}
                self._json([{**c, "status": eps.get(c["concept_id"], {}).get("status", "planned"),
                             "video": eps.get(c["concept_id"], {}).get("video_path")} for c in calendar.build()])
            elif u.path == "/api/concepts":
                self._json([{**c, "score": score_concept(c)} for c in db.concepts(con)])
            elif u.path.startswith("/api/script/"):
                s = db.get_script(con, u.path.rsplit("/", 1)[1])
                self._json({"script": s, "prompts": production.all_visual_prompts(s) if s else []})
            elif u.path == "/api/report":
                self._json({"report": analytics.daily_report(con, mock), "rows": analytics.rows(con, mock),
                            "recommend": recommend.recommend(con, 4, mock)})
            elif u.path.startswith("/media/"):
                f = (config.OUTPUT_DIR / u.path[len("/media/"):]).resolve()
                if config.OUTPUT_DIR.resolve() not in f.parents or not f.exists():
                    return self._json({"error": "not found"}, 404)
                self.send_response(200); self.send_header("Content-Type", mimetypes.guess_type(f.name)[0] or "application/octet-stream")
                self.send_header("Content-Length", str(f.stat().st_size)); self.end_headers(); self.wfile.write(f.read_bytes())
            else:
                self._json({"error": "not found"}, 404)
        finally:
            con.close()

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or "{}")
        con = db.connect()
        try:
            if self.path == "/api/performance":
                for k in ("views", "likes", "comments", "shares", "profile_visits", "new_followers"):
                    body[k] = int(body.get(k) or 0)
                for k in ("duration", "avg_watch_time", "completion_rate"):
                    body[k] = float(body[k]) if body.get(k) not in (None, "") else None
                analytics.record(con, body); con.commit(); self._json({"ok": True, "metrics": analytics.metrics(body)})
            elif self.path == "/api/concept-status":
                con.execute("UPDATE concepts SET status=? WHERE id=?", (body["status"], body["id"])); con.commit(); self._json({"ok": True})
            else:
                self._json({"error": "not found"}, 404)
        finally:
            con.close()


def serve(port=8787):
    print(f"RULE ZERO dashboard → http://127.0.0.1:{port}")
    ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()
