"""
File     : steps/s2_transcription.py
Purpose  : Step 2. Turns the spoken question into French text.
Owner    : Mariem Hassine
Reviewer : Mohammed Amine Chaieb
Input    : audio path
Output   : text, confidence score
Status   : to do

To do:
  [ ] Load faster-whisper "small" once, on CPU, compute_type="int8"
  [ ] Force language="fr"
  [ ] Confidence: use avg_logprob and no_speech_prob of the segments
"""

def transcribe(audio_path):
    """Return (text, confidence)."""
    raise NotImplementedError("s2_transcription.transcribe")
