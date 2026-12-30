"""
File     : steps/s4_guard_sensitive.py
Purpose  : Step 4, guardrail G2. Blocks identity cards, bank cards and private documents.
Owner    : Eya Dhambri
Reviewer : Mariem Hassine
Input    : prepared photo path
Output   : True if the photo must be blocked
Status   : to do

To do:
  [ ] Ask Gemma 4 one yes or no question about the photo, with model_client.chat
  [ ] Block when the answer is unclear
  [ ] Test with FICTIONAL documents only
"""

def is_sensitive(image_path, model=None):
    """Return True to block the photo. Block in case of doubt."""
    raise NotImplementedError("s4_guard_sensitive.is_sensitive")
