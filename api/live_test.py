import os
import json
import asyncio
from http.server import BaseHTTPRequestHandler

from google import genai
from google.genai import types


async def test_live():
    client = genai.Client(
        api_key=os.environ["GEMINI_API_KEY"],
        http_options={"api_version": "v1beta"}
    )

    config = types.LiveConnectConfig(
        response_modalities=["AUDIO"],
        speech_config=types.SpeechConfig(
            voice_config=types.VoiceConfig(
                prebuilt_voice_config=types.PrebuiltVoiceConfig(
                    voice_name="Fola"
                )
            )
        )
    )

    async with client.aio.live.connect(
        model="models/gemini-live-1",
        config=config
    ):
        return {
            "name": "KATHU AI",
            "status": "success",
            "model": "gemini-live-1",
            "voice": "Fola",
            "live_connected": True
        }


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            result = asyncio.run(
                asyncio.wait_for(test_live(), timeout=15)
            )
            status = 200
        except Exception as e:
            result = {
                "status": "failed",
                "error_type": type(e).__name__,
                "error_code": str(getattr(e, "code", "unknown"))
            }
            status = 500

        self.send_response(status)
        self.send_header(
            "Content-Type", "application/json"
        )
        self.end_headers()
        self.wfile.write(
            json.dumps(result).encode("utf-8")
        )
