"""
File     : deploy/model_server.py
Purpose  : Small server on Amine's computer. Gives the online app access to our two Gemma 4 models and to RAM++, with a key.
Owner    : Mohammed Amine Chaieb
Reviewer : Eya Dhambri
Status   : written, to be tested on our computer
"""
import argparse
import hmac
import io
import json
import os
import threading
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

OLLAMA = "http://localhost:11434"
MODELS = {"gemma4:e4b", "gemma4:26b"}
MAX_SIZE = 20 * 1024 * 1024
KEY = os.environ.get("APP_KEY", "")
LOCK = threading.Lock()  # one request at a time
tagger = None


def load_ram(weights):
    """Load RAM++ once and return a function: image bytes -> list of objects."""
    import torch
    from PIL import Image
    from ram import get_transform, inference_ram
    from ram.models import ram_plus

    model = ram_plus(pretrained=weights, image_size=384, vit="swin_l").eval()
    transform = get_transform(image_size=384)

    def tag(data):
        image = transform(Image.open(io.BytesIO(data)).convert("RGB")).unsqueeze(0)
        with torch.no_grad():
            tags = inference_ram(image, model)[0]
        return [t.strip() for t in tags.split("|") if t.strip()]

    return tag


def ask_ollama(body):
    """Forward one question to Ollama. Only our two models are accepted."""
    data = json.loads(body)
    if data.get("model") not in MODELS:
        raise ValueError("model not allowed")
    data["stream"] = False
    request = urllib.request.Request(OLLAMA + "/api/chat", json.dumps(data).encode(),
                                     {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=300) as answer:
        return json.loads(answer.read())


class Handler(BaseHTTPRequestHandler):
    def reply(self, code, data):
        body = json.dumps(data).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self.reply(200, {"ok": True, "ram": tagger is not None})
        else:
            self.reply(404, {"error": "unknown address"})

    def do_POST(self):
        size = int(self.headers.get("Content-Length") or 0)
        if not hmac.compare_digest(self.headers.get("X-App-Key", "").encode(), KEY.encode()):
            self.close_connection = True
            return self.reply(401, {"error": "wrong key"})
        if size > MAX_SIZE:
            self.close_connection = True
            return self.reply(413, {"error": "file too large"})
        body = self.rfile.read(size)
        try:
            with LOCK:
                if self.path == "/api/chat":
                    self.reply(200, ask_ollama(body))
                elif self.path == "/objects":
                    self.reply(200, {"objects": tagger(body) if tagger else []})
                else:
                    self.reply(404, {"error": "unknown address"})
        except ValueError as error:
            self.reply(400, {"error": str(error)})
        except urllib.error.URLError:
            self.reply(502, {"error": "Ollama does not answer"})
        except Exception as error:
            self.reply(500, {"error": str(error)})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8600)
    parser.add_argument("--weights", default="models/ram_plus_swin_large_14m.pth")
    parser.add_argument("--no-ram", action="store_true", help="use this with gemma4:26b, to save memory")
    options = parser.parse_args()
    if len(KEY) < 16:
        raise SystemExit("APP_KEY is missing. Use deploy/start_model_server.ps1")
    if not options.no_ram:
        print("Loading RAM++...")
        tagger = load_ram(options.weights)
    print(f"Model server ready on port {options.port}")
    ThreadingHTTPServer(("127.0.0.1", options.port), Handler).serve_forever()
