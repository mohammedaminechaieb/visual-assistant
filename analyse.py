# File     : analyse.py
# Purpose  : First version. Sends one photo and one typed question to Gemma 4, returns a dictionary.
# Owner    : Mohammed Amine Chaieb
# Reviewer : Eya Dhambri

import json, re, time
import ollama

CONSIGNE = """Tu aides une personne malvoyante à comprendre une image.
Réponds seulement avec ce qui est visible sur l'image.
Si l'objet demandé est absent ou si l'image est illisible, ne devine pas :
mets "peut_repondre" à false et explique pourquoi dans "reponse".
Donne uniquement ce JSON, en français :
{"peut_repondre": true, "reponse": "une phrase courte", "indice": "ce que tu vois qui le prouve"}

Question : """

def analyser(image, question, modele="gemma4:e4b"):
    debut = time.perf_counter()
    r = ollama.chat(
        model=modele,
        messages=[{"role": "user", "content": CONSIGNE + question, "images": [str(image)]}],
        think=False,
        options={"temperature": 0, "num_predict": 400},
        keep_alive="30m")
    duree = round(time.perf_counter() - debut, 1)
    texte = r.message.content
    trouve = re.search(r"\{.*\}", texte, re.DOTALL)
    try:
        d = json.loads(trouve.group())
        json_ok = True
    except (AttributeError, json.JSONDecodeError):
        d = {"reponse": texte}
        json_ok = False
    return {"peut_repondre": d.get("peut_repondre", ""), "reponse": d.get("reponse", ""),
            "indice": d.get("indice", ""), "json_ok": json_ok, "temps_s": duree}
