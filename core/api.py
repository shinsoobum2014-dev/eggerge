"""Optional loopback-only JSON API for UAI."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from .assistant import UAssistant


class _Handler(BaseHTTPRequestHandler):
    assistant = UAssistant()

    def _send(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self._send(200, {"status": "ok", "app": "UAI", "model": "rule-baseline", "trained_model": False})
        elif self.path == "/memory":
            with self.assistant.db.connect() as db:
                rows = db.execute("SELECT key,value,updated_at FROM memories ORDER BY updated_at DESC LIMIT 100").fetchall()
            self._send(200, {"items": [{"key": r["key"], "value": json.loads(r["value"]), "updated_at": r["updated_at"]} for r in rows]})
        elif self.path == "/history":
            self._send(200, {"messages": self.assistant.db.recent_messages(100)})
        else:
            self._send(200, {"name": "UAI API", "endpoints": ["GET /health", "GET /history", "GET /memory", "POST /chat"]})

    def do_POST(self):
        if self.path != "/chat":
            self._send(404, {"error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length < 1 or length > 65536:
                self._send(413, {"error": "request must be between 1 byte and 64 KB"})
                return
            data = json.loads(self.rfile.read(length))
            if not isinstance(data, dict) or not isinstance(data.get("message"), str):
                raise ValueError("message string is required")
            self._send(200, {"reply": self.assistant.chat(data["message"])})
        except Exception as exc:
            self._send(400, {"error": str(exc)})

    def log_message(self, fmt, *args):
        return


def serve(host="127.0.0.1", port=8765):
    if host not in {"127.0.0.1", "localhost"}:
        raise ValueError("UAI API is restricted to localhost by default.")
    server = ThreadingHTTPServer((host, port), _Handler)
    print(f"UAI API listening at http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    serve()
