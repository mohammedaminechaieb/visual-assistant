"""
File     : model_client.py
Purpose  : Sends the requests to Gemma 4 and RAM++, on this computer or through the online address.
Owner    : Mohammed Amine Chaieb
Reviewer : Eya Dhambri
Status   : written, to be tested on our computer
"""
import json
import os
import urllib.request

import ollama


def settings():
    """Online: MODEL_URL and APP_KEY come from the Streamlit secrets. Local: nothing to set."""
    url = os.environ.get("MODEL_URL", "").rstrip("/")
    headers = {"X-App-Key": os.environ.get("APP_KEY", ""), "ngrok-skip-browser-warning": "1"}
    return url, headers


def chat(messages, model, num_predict=400):
    """Send messages to Gemma 4 and return its text."""
    url, headers = settings()
    client = ollama.Client(host=url or "http://localhost:11434", headers=headers, timeout=300)
    answer = client.chat(model=model, messages=messages, think=False,
                         options={"temperature": 0, "num_predict": num_predict}, keep_alive="30m")
    return answer.message.content


def objects(image_path):
    """Return the objects found by RAM++, or an empty list if RAM++ is not available."""
    url, headers = settings()
    with open(image_path, "rb") as file:
        request = urllib.request.Request((url or "http://localhost:8600") + "/objects", file.read(), headers)
    try:
        with urllib.request.urlopen(request, timeout=60) as answer:
            return json.loads(answer.read())["objects"]
    except OSError:
        return []


def server_ready():
    """Online: is the model server on? Used by app.py to show the saved examples instead."""
    url, headers = settings()
    address = url + "/health" if url else "http://localhost:11434/api/version"
    try:
        with urllib.request.urlopen(urllib.request.Request(address, headers=headers), timeout=8) as answer:
            return answer.status == 200
    except OSError:
        return False
