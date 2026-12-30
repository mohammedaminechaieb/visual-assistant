# File     : run_v1.py
# Purpose  : First version. Runs the 10 examples of data/questions.csv and saves results/v1_raw.csv.
# Owner    : Mohammed Amine Chaieb
# Reviewer : Eya Dhambri

import csv
from pathlib import Path
import ollama
from analyse import analyser

MODELE = "gemma4:e4b"
with open("data/questions.csv", encoding="utf-8-sig") as f:
    exemples = list(csv.DictReader(f, delimiter=";"))

print("Chargement du modèle (non compté)...")
ollama.generate(model=MODELE, prompt="", keep_alive="30m")

lignes = []
for ex in exemples:
    image = Path("data/images") / ex["image"]
    if not image.exists():
        raise SystemExit(f"Image introuvable : {image}")
    res = analyser(image, ex["question"], MODELE)
    lignes.append({**ex, **res})
    print(ex["id"], "|", ex["question"], "->", res["reponse"], "|", res["temps_s"], "s")

with open("results/v1_raw.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=lignes[0].keys(), delimiter=";")
    w.writeheader()
    w.writerows(lignes)
print("Enregistré : results/v1_raw.csv")
