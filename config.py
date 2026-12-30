"""
File     : config.py
Purpose  : Settings shared by all files: models, voice, thresholds, folders.
Owner    : Mohammed Amine Chaieb
Reviewer : Eya Dhambri
Status   : to do

To do:
  [ ] Set the two thresholds on day 2, on photos that are NOT in the test set
"""

MODEL = "gemma4:e4b"
MODEL_LARGE = "gemma4:26b"
WHISPER_SIZE = "small"
PIPER_VOICE = "fr_FR-siwis-medium"
SHARPNESS_MIN = None    # guardrail G1, to be set by Amine
CONFIDENCE_MIN = None   # question check, to be set by Eya
LOG_FILE = "results/log.csv"
