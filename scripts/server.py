#!/usr/bin/env python3
"""
crack_d local server — replaces `python3 -m http.server`.
Serves static files from the project root and adds two write-API endpoints.

Usage:
    python3 scripts/server.py [--port N]   (default: 8000)
"""
import argparse
import json
import re
import threading
from http.server import SimpleHTTPRequestHandler, HTTPServer
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROBLEMS_JSON = PROJECT_ROOT / "data" / "problems.json"

_lock = threading.Lock()


class CrackDHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(PROJECT_ROOT), **kwargs)

    # ── routing ───────────────────────────────────────────────────────────────

    def do_PATCH(self):
        if self.path == "/api/status":
            self._handle_status()
        else:
            self._send_json({"ok": False, "error": "Not found"}, 404)

    def do_POST(self):
        if self.path == "/api/write":
            self._handle_write()
        else:
            self._send_json({"ok": False, "error": "Not found"}, 404)

    # ── PATCH /api/status ─────────────────────────────────────────────────────

    def _handle_status(self):
        body = self._read_body()
        if body is None:
            return
        slug   = body.get("slug", "").strip()
        status = body.get("status", "").strip()
        if not slug:
            return self._send_json({"ok": False, "error": "slug required"}, 400)
        if status not in ("done", "new"):
            return self._send_json({"ok": False, "error": "status must be 'done' or 'new'"}, 400)

        with _lock:
            try:
                problems = json.loads(PROBLEMS_JSON.read_text(encoding="utf-8"))
            except Exception as e:
                return self._send_json({"ok": False, "error": f"read error: {e}"}, 500)

            idx = next((i for i, p in enumerate(problems) if p.get("slug") == slug), None)
            if idx is None:
                return self._send_json({"ok": False, "error": f"slug not found: {slug}"}, 404)

            problems[idx]["status"] = status
            try:
                PROBLEMS_JSON.write_text(
                    json.dumps(problems, indent=2, ensure_ascii=False) + "\n",
                    encoding="utf-8"
                )
            except Exception as e:
                return self._send_json({"ok": False, "error": f"write error: {e}"}, 500)

        self._send_json({"ok": True})

    # ── POST /api/write ───────────────────────────────────────────────────────

    def _handle_write(self):
        body = self._read_body()
        if body is None:
            return
        rel_path = body.get("path", "").strip()
        content  = body.get("content", "")

        if not rel_path:
            return self._send_json({"ok": False, "error": "path required"}, 400)
        if ".." in rel_path:
            return self._send_json({"ok": False, "error": "path traversal rejected"}, 400)

        resolved = (PROJECT_ROOT / rel_path).resolve()

        # Must stay inside project root
        try:
            resolved.relative_to(PROJECT_ROOT)
        except ValueError:
            return self._send_json({"ok": False, "error": "path outside project root"}, 400)

        # Restrict to lessons/*/plan.md only
        parts = resolved.relative_to(PROJECT_ROOT).parts
        if not (len(parts) == 3 and parts[0] == "lessons" and parts[2] == "plan.md"):
            return self._send_json(
                {"ok": False, "error": "only lessons/<slug>/plan.md writes are allowed"}, 400
            )

        try:
            resolved.parent.mkdir(parents=True, exist_ok=True)
            resolved.write_text(content, encoding="utf-8")
        except Exception as e:
            return self._send_json({"ok": False, "error": f"write error: {e}"}, 500)

        self._send_json({"ok": True})

    # ── helpers ───────────────────────────────────────────────────────────────

    def _read_body(self):
        length = int(self.headers.get("Content-Length", 0))
        try:
            raw = self.rfile.read(length).decode("utf-8")
            return json.loads(raw)
        except Exception as e:
            self._send_json({"ok": False, "error": f"bad request body: {e}"}, 400)
            return None

    def _send_json(self, data, status=200):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        # Suppress static-file noise; show API calls only
        if self.path.startswith("/api/"):
            super().log_message(fmt, *args)


def main():
    parser = argparse.ArgumentParser(description="crack_d local server")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()

    server = HTTPServer(("", args.port), CrackDHandler)
    print(f"crack_d server → http://localhost:{args.port}/dashboard/")
    print(f"Serving from: {PROJECT_ROOT}")
    print("Press Ctrl-C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
