"""
File     : steps/s6_image_analysis.py
Purpose  : Step 6. Gemma 4 answers and gives the visible evidence (extends analyse.py).
Owner    : Mohammed Amine Chaieb
Reviewer : Eya Dhambri
Input    : prepared photo, question, task, object list
Output   : dictionary: can_answer, answer, evidence, readable, json_ok
Status   : written, to be checked by the reviewer
"""
import json

from config import MODEL
from model_client import chat

TEXTS = {
    "fr": {
        "role": "Tu aides une personne malvoyante à comprendre une photo. Réponds en français, "
                "uniquement avec ce qui est visible sur l'image.",
        "describe": "Tâche : décris la photo. Commence par le plus important, puis les personnes, "
                    "les objets, leur position et le texte lisible.",
        "answer": "Tâche : réponds à cette question en une phrase courte : ",
        "objects": "Un détecteur automatique propose ces objets, en anglais : {}. Cette liste peut "
                   "contenir des erreurs. N'utilise que les objets que tu vois vraiment.",
        "abstain": "N'invente rien. Si l'image ne permet pas de répondre, can_answer vaut false, et answer est "
                   "une phrase complète qui dit à la personne ce qui n'est pas visible. "
                   "readable vaut false si la photo est trop floue ou trop sombre.",
        "json": "Écris answer et evidence en français. Réponds seulement avec un objet JSON contenant : ",
        "retry": "Ta réponse n'est pas un JSON valide. Renvoie seulement l'objet JSON demandé.",
    },
    "en": {
        "role": "You help a visually impaired person understand a photo. Answer in English, "
                "using only what is visible in the image.",
        "describe": "Task: describe the photo. Start with the most important thing, then the people, "
                    "the objects, their position and the readable text.",
        "answer": "Task: answer this question in one short sentence: ",
        "objects": "An automatic detector suggests these objects: {}. This list may contain mistakes. "
                   "Use only the objects that you really see.",
        "abstain": "Do not invent anything. If the image does not allow an answer, can_answer is false, and answer "
                   "is a complete sentence that tells the person what is not visible. "
                   "readable is false if the photo is too blurry or too dark.",
        "json": "Write answer and evidence in English. Reply only with a JSON object containing: ",
        "retry": "Your reply is not valid JSON. Send only the requested JSON object.",
    },
}


def build_prompt(question, task, objects, abstain, language):
    t = TEXTS[language]
    lines = [t["role"], t["describe"] if task == "describe" else t["answer"] + question]
    if objects:
        lines.append(t["objects"].format(", ".join(objects)))
    keys = '"answer" (text), "evidence" (text)'
    if abstain:
        lines.append(t["abstain"])
        keys = '"can_answer" (true/false), ' + keys + ', "readable" (true/false)'
    lines.append(t["json"] + keys)
    return "\n".join(lines)


def read_json(text):
    """Return the JSON object found in the text, or None."""
    try:
        data = json.loads(text[text.index("{"):text.rindex("}") + 1])
    except ValueError:
        return None
    answer = data.get("answer")
    if not isinstance(answer, str) or answer.strip().lower() in ("", "answer", "can_answer", "true", "false"):
        return None  # empty, or the name of a key instead of a sentence
    return data


def is_true(value):
    return str(value).strip().lower() not in ("false", "faux", "non", "no", "0")


def analyse_image(image_path, question, task="answer", objects=None, model=None, abstain=True, language="fr"):
    """Return a dictionary with: can_answer, answer, evidence, readable, json_ok."""
    prompt = build_prompt(question, task, objects, abstain, language)
    messages = [{"role": "user", "content": prompt, "images": [str(image_path)]}]

    data = None
    for attempt in range(2):
        text = chat(messages, model or MODEL)
        data = read_json(text)
        if data:
            break
        # One new attempt, showing the model its invalid reply
        messages += [{"role": "assistant", "content": text},
                     {"role": "user", "content": TEXTS[language]["retry"]}]

    if not data:
        return {"can_answer": False, "answer": "", "evidence": "", "readable": True, "json_ok": False}
    return {
        "can_answer": is_true(data.get("can_answer", True)),
        "answer": data["answer"].strip(),
        "evidence": str(data.get("evidence") or "").strip(),
        "readable": is_true(data.get("readable", True)),
        "json_ok": True,
    }