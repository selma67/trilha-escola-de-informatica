"""Static file server for the TRILHA site preview."""

import json
import os
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.abspath(__file__))


def requested_port():
    argv = sys.argv[1:]
    for index, value in enumerate(argv):
        if value == "--port" and index + 1 < len(argv):
            return int(argv[index + 1])
        if value.startswith("--port="):
            return int(value.split("=", 1)[1])
    return int(os.environ.get("PORT") or 8080)


class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, max-age=0")
        super().end_headers()

    def do_GET(self):
        if self.path.split("?", 1)[0] == "/__hmr_gate":
            body = json.dumps({"ok": True}).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()

    def do_HEAD(self):
        super().do_HEAD()


if __name__ == "__main__":
    port = requested_port()
    handler = partial(Handler, directory=ROOT)
    server = ThreadingHTTPServer(("0.0.0.0", port), handler)
    print(f"TRILHA static server listening on http://localhost:{port}", flush=True)
    server.serve_forever()
