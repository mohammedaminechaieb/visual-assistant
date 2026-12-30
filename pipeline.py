"""
File     : pipeline.py
Purpose  : Runs the nine steps in order, stops when a guardrail blocks, and times each step.
Owner    : Mohammed Amine Chaieb
Reviewer : Eya Dhambri
Input    : photo, spoken or typed question, options
Output   : dictionary: answer, audio, stop reason, time of each step
Status   : to do

To do:
  [ ] Call steps 1 to 9 in order
  [ ] Return a stop message, also spoken, when step 3, 4 or 7 blocks
  [ ] Measure each step with time.perf_counter()
  [ ] Continue without the list if RAM++ fails
"""

def run(image_path, audio_path=None, question="", answer_format="short", use_ram=False, model=None):
    """Return a dictionary with: answer, audio_path, stopped, reason, times."""
    raise NotImplementedError("pipeline.run")
