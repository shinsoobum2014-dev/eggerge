"""Optional loopback-only JSON API for UAI."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from .assistant import UAssistant

class _Handler(BaseHTTPRequestHandler):
    assistant = UAssistant()
    def _send(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type","application/json; charset=utf-8")
        self.send_header("Content-Length",str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def do_GET(self):
        if self.path == "/health":
            self._send(200,{"status":"ok","app":"UAI","model":"rule-baseline","trained_model":False})
        elif self.path == "/memory":
            self._send(200,{"items":self.assistant.db.search_memories(" ")})
        else:
            self._send(200,{"name":"UAI API","endpoints":["GET /health","POST /chat","GET /history"]})
    def do_POST(self):
        if self.path != "/chat":
            self._send(404,{"error":"not found"}); return
        if int(self.headers.get("Content-Length","0")) > 65536:
            self._send(413,{"error":"request too large"}); return
        try:
            data=json.loads(self.rfile.read(int(self.headers.get("Content-Length","0"))))
            if not isinstance(data,dict) or not isinstance(data.get("message"),str):
                raise ValueError("message string is required")
            self._send(200,{"reply":self.assistant.chat(data["message"])})
        except Exception as exc:
            self._send(400,{"error":str(exc)})
    def do_HEAD(self):
        self._send(200,{"status":"ok"})
    def log_message(self, fmt, *args):
        return

def serve(host="127.0.0.1", port=8765):
    if host not in {"127.0.0.1","localhost"}:
        raise ValueError("UAI API is restricted to localhost by default.")
    server=ThreadingHTTPServer((host,port),_Handler)
    print(f"UAI API listening at http://{host}:{port}")
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()
