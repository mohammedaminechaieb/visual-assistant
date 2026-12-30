"""
File     : steps/s8_rewriting.py
Purpose  : Step 8. Rewrites the answer for listening: one sentence, or three to five.
Owner    : Eya Dhambri
Reviewer : Mariem Hassine
Input    : answer of step 6, question, format
Output   : text to read aloud
Status   : to do

To do:
  [ ] Text only, no image, with model_client.chat
  [ ] Detailed version: may use only the answer and the evidence
  [ ] If a new number appears, keep the original answer
  [ ] If too slow, merge with step 6
"""

def rewrite(analysis, question, answer_format="short", model=None, language="fr"):
    """Return the text to read aloud."""
    raise NotImplementedError("s8_rewriting.rewrite")
