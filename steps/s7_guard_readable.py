"""
File     : steps/s7_guard_readable.py
Purpose  : Step 7, guardrail G1. Decides whether the answer is reliable enough to be read.
Owner    : Mohammed Amine Chaieb
Reviewer : Eya Dhambri
Input    : analysis of step 6, sharpness score
Output   : ok (True or False), reason
Status   : to do

To do:
  [ ] Check the sharpness threshold and the "readable" field
  [ ] Keep "the object is absent" as a valid answer, not as a failure
"""

def is_reliable(analysis, sharpness):
    """Return (ok, reason)."""
    raise NotImplementedError("s7_guard_readable.is_reliable")
