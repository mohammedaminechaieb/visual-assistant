# File     : grade_v1.py
# Purpose  : First version. Grades the 10 answers by hand and creates the table of the report.
# Owner    : Mohammed Amine Chaieb
# Reviewer : Eya Dhambri

import csv, os

with open("results/v1_raw.csv", encoding="utf-8-sig") as f:
    lignes = list(csv.DictReader(f, delimiter=";"))

def demander(texte):
    while True:
        r = input(texte + " (o/n) : ").strip().lower()
        if r in ("o", "n"):
            return r

for l in lignes:
    os.startfile(os.path.abspath("data/images/" + l["image"]))
    print("\n", l["id"], l["question"])
    print("  Attendu :", l["attendu"])
    print("  Réponse :", l["reponse"])
    print("  Indice  :", l["indice"])
    l["correct"] = demander("  Correct ?")
    l["invente"] = demander("  Détail inventé ?")

with open("results/v1_graded.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=lignes[0].keys(), delimiter=";")
    w.writeheader()
    w.writerows(lignes)

def score(groupe):
    return f"{sum(l['correct'] == 'o' for l in groupe)}/{len(groupe)}"

temps = [float(l["temps_s"]) for l in lignes]
print("\nCorrect (total)   :", score(lignes))
print("Correct (normal)  :", score([l for l in lignes if l["type"] == "normal"]))
print("Correct (pièges)  :", score([l for l in lignes if l["type"] == "piege"]))
print("Détails inventés  :", sum(l["invente"] == "o" for l in lignes))
print("Temps moyen       :", round(sum(temps) / len(temps), 1), "s, de", min(temps), "à", max(temps))

def tex(t):
    for c in "&%$#_":
        t = t.replace(c, "\\" + c)
    return t

oui = {"o": "yes", "n": "no"}
with open("results/v1_table.tex", "w", encoding="utf-8") as f:
    for l in lignes:
        f.write(" & ".join([l["id"], tex(l["question"]), tex(l["reponse"]),
                oui[l["correct"]], oui[l["invente"]], l["temps_s"]]) + r" \\" + "\n")
print("Lignes pour le rapport : results/v1_table.tex")
