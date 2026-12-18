import os, sys, json, threading, webbrowser, subprocess
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

RD = os.path.dirname(os.path.abspath(__file__))
if RD not in sys.path:
    sys.path.insert(0, RD)

def _get_rd():
    return RD

import ui_web
import api_ekstra

class PetongWebHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def _send(self, code, body, ctype="text/html; charset=utf-8"):
        data = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path in ("/", "/index.html"):
            html = ui_web.ambil_html_ui() if hasattr(ui_web, "ambil_html_ui") else getattr(ui_web, "_HTML_APP", "<h1>Petong Web UI</h1>")
            return self._send(200, html, "text/html; charset=utf-8")
        if hasattr(api_ekstra, "proses_api_submenu"):
            res = api_ekstra.proses_api_submenu("GET", self.path, None, RD)
            if res is not None:
                code, ctype, body = res if isinstance(res, tuple) and len(res) == 3 else (200, "application/json", json.dumps(res))
                return self._send(code, body, ctype)
        self._send(404, "Not Found", "text/plain")

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length).decode("utf-8", errors="ignore") if length > 0 else "{}"
        try:
            payload = json.loads(raw) if raw.strip() else {}
        except Exception:
            payload = {"raw": raw}
        if hasattr(api_ekstra, "proses_api_submenu"):
            res = api_ekstra.proses_api_submenu("POST", self.path, payload, RD)
            if res is not None:
                code, ctype, body = res if isinstance(res, tuple) and len(res) == 3 else (200, "application/json", json.dumps(res))
                return self._send(code, body, ctype)
        self._send(404, "Not Found", "text/plain")

if __name__ == "__main__":
    port = 18999
    url = f"http://127.0.0.1:{port}"
    print(f"🚀 Menjalankan Petong Web UI di {url} ...")
    print("   Tekan CTRL + C untuk menghentikan server web.")
    threading.Timer(1.0, lambda: subprocess.run(["termux-open-url", url], stderr=subprocess.DEVNULL)).start()
    server = ThreadingHTTPServer(("127.0.0.1", port), PetongWebHandler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer web dihentikan.")
