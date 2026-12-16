from http.server import BaseHTTPRequestHandler
import json

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        data = {
            "name": "KATHU AI",
            "version": "1.0",
            "status": "online",
            "language": "Malayalam",
            "creator": "Arjun N Asokan",
            "message": "നമസ്കാരം! ഞാൻ കാത്തു."
        }

        self.send_response(200)
        self.send_header(
            "Content-Type",
            "application/json; charset=utf-8"
        )
        self.end_headers()
        self.wfile.write(
            json.dumps(
                data, ensure_ascii=False
            ).encode("utf-8")
        )
