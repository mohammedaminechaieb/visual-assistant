"""
File     : steps/s6_image_analysis.py
Purpose  : Step 6. Gemma 4 answers and gives the visible evidence (extends analyse.py).
Owner    : Mohammed Amine Chaieb
Reviewer : Eya Dhambri
Input    : prepared photo, question, task, object list
Output   : dictionary: can_answer, answer, evidence, readable
Status   : to do

To do:
  [ ] Reuse the prompt and the JSON reading of analyse.py, with model_client.chat
  [ ] Add the task "describe" and the object list to the prompt
  [ ] Add an option without the abstention instruction, for the comparison
  [ ] Allow French and English (VizWiz is in English)
  [ ] One new attempt if the JSON is invalid, then stop
"""

def analyse_image(image_path, question, task="answer", objects=None, model=None, abstain=True, language="fr"):
    """Return a dictionary with: can_answer, answer, evidence, readable."""
    raise NotImplementedError("s6_image_analysis.analyse_image")
