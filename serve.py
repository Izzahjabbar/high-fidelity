"""Server lokal untuk memuat plugin ke Penpot. Jalankan: python serve.py
Lalu di Penpot (Ctrl+Alt+P) pasang plugin dari URL: http://localhost:4400/manifest.json"""
import http.server, socketserver, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Private-Network', 'true')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()
    def do_OPTIONS(self):
        self.send_response(204)
        self.end_headers()
socketserver.ThreadingTCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(('127.0.0.1', 4400), Handler) as s:
    print('Plugin disajikan di http://localhost:4400/manifest.json  (Ctrl+C untuk berhenti)')
    s.serve_forever()
