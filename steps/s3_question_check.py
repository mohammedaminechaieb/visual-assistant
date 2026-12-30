"""
File     : steps/s3_question_check.py
Purpose  : Step 3. Checks that the question is usable, then picks the task.
Owner    : Eya Dhambri
Reviewer : Mariem Hassine
Input    : text, confidence score
Output   : ok (True or False), task ("describe" or "answer")
Status   : to do

To do:
  [ ] Refuse an empty text or a low confidence
  [ ] Detect "decris", "que vois-tu", and similar words for the task "describe"
  [ ] List the rules in docs/evaluation_protocol.md
"""

def check_question(text, confidence=1.0):
    """Return (ok, task)."""
    raise NotImplementedError("s3_question_check.check_question")
