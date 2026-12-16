from http.server import BaseHTTPRequestHandler
import json
import os
import urllib.request
from urllib.parse import urlparse, parse_qs

class handler(BaseHTTPRequestHandler):

    def reply(self, data, status=200):
        self.send_response(status)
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

    def do_GET(self):
        self.reply({
            "name": "KATHU AI",
            "version": "1.0",
            "status": "online",
            "creator": "Arjun N Asokan",
            "message": "നമസ്കാരം! ഞാൻ കാത്തു."
        })

    def do_POST(self):
        try:
            key = os.environ.get("GEMINI_API_KEY")

            if not key:
                self.reply({"error": "API key missing"}, 500)
                return

            length = int(self.headers.get(
                "Content-Length", 0
            ))

            if length < 1 or length > 8192:
                self.reply({"error": "Invalid request"}, 400)
                return

            body = json.loads(self.rfile.read(length))
            question = body.get("message", "")

            if not isinstance(question, str) or not question.strip():
                self.reply({"error": "Message required"}, 400)
                return

            model = os.environ.get(
                "GEMINI_MODEL", "gemini-2.5-flash"
            )

            url = (
                "https://generativelanguage.googleapis.com"
                "/v1beta/models/" + model + ":generateContent"
            )

            payload = {
                "system_instruction": {
                    "parts": [{
                        "text": "You are KATHU AI, a friendly Malayalam desk assistant created by Arjun N Asokan. Reply naturally in Malayalam. Keep answers short and suitable for voice."
                    }]
                },
                "contents": [{
                    "parts": [{"text": question}]
                }]
            }

            request = urllib.request.Request(
                url,
                data=json.dumps(payload).encode("utf-8"),
                headers={
                    "Content-Type": "application/json",
                    "x-goog-api-key": key
                },
                method="POST"
            )

            with urllib.request.urlopen(
                request, timeout=20
            ) as response:
                result = json.loads(response.read())

            answer = result["candidates"][0]["content"]["parts"][0]["text"]

            self.reply({
                "name": "KATHU AI",
                "reply": answer
            })

                except Exception as e:
            print("KATHU AI error:", type(e).__name__)
            print("HTTP status:", getattr(e, "code", None))
            self.reply({
                "error": "AI request failed",
                "type": type(e).__name__,
                "status": getattr(e, "code", None)
            }, 502)
