#!/usr/bin/env python3
"""
Debt Tracker – local server
Serves static files AND a /api/data endpoint so all devices on the same
WiFi share the same debt data (stored in data.json).
"""
import http.server, json, os

PORT      = 8123
BASE_DIR  = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, 'data.json')
EMPTY     = {"debts": [], "transactions": [], "monthlyIncome": 0}

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    # ── GET /api/data ─────────────────────────────────────────────────────────
    def do_GET(self):
        if self.path == '/api/data':
            try:
                with open(DATA_FILE, 'r') as f:
                    body = f.read().encode()
            except FileNotFoundError:
                body = json.dumps(EMPTY).encode()
            self._json(200, body)
        else:
            super().do_GET()

    # ── POST /api/data ────────────────────────────────────────────────────────
    def do_POST(self):
        if self.path == '/api/data':
            length = int(self.headers.get('Content-Length', 0))
            raw    = self.rfile.read(length)
            try:
                data = json.loads(raw)
                with open(DATA_FILE, 'w') as f:
                    json.dump(data, f, indent=2)
                self._json(200, b'{"ok":true}')
            except Exception as e:
                self._json(500, json.dumps({"error": str(e)}).encode())
        else:
            self.send_response(405); self.end_headers()

    # ── CORS pre-flight ───────────────────────────────────────────────────────
    def do_OPTIONS(self):
        self.send_response(200)
        self._cors(); self.end_headers()

    def _json(self, code, body):
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self._cors()
        self.end_headers()
        self.wfile.write(body)

    def _cors(self):
        self.send_header('Access-Control-Allow-Origin',  '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')

    def log_message(self, *_):
        pass  # keep terminal quiet

if __name__ == '__main__':
    with http.server.HTTPServer(('', PORT), Handler) as s:
        print(f'Debt Tracker running → http://localhost:{PORT}/debt-tracker.html')
        s.serve_forever()
