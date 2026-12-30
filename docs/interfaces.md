<!--
File     : docs/interfaces.md
Purpose  : What each function receives and returns. Tell the group before changing a line.
Owner    : Mohammed Amine Chaieb
Reviewer : Eya Dhambri
-->

# Functions shared by the group

| Step | Call | Returns | Owner |
|---|---|---|---|
| 1 | `steps.s1_preparation.prepare_image(image_path)` | path of the prepared photo, sharpness score | Mariem Hassine |
| 2 | `steps.s2_transcription.transcribe(audio_path)` | text, confidence score | Mariem Hassine |
| 3 | `steps.s3_question_check.check_question(text, confidence=1.0)` | ok (True or False), task ("describe" or "answer") | Eya Dhambri |
| 4 | `steps.s4_guard_sensitive.is_sensitive(image_path, model=None)` | True if the photo must be blocked | Eya Dhambri |
| 5 | `steps.s5_object_list.list_objects(image_path)` | list of object names, in English | Mohammed Amine Chaieb |
| 6 | `steps.s6_image_analysis.analyse_image(image_path, question, task="answer", objects=None, model=None, abstain=True, language="fr")` | dictionary: can_answer, answer, evidence, readable | Mohammed Amine Chaieb |
| 7 | `steps.s7_guard_readable.is_reliable(analysis, sharpness)` | ok (True or False), reason | Mohammed Amine Chaieb |
| 8 | `steps.s8_rewriting.rewrite(analysis, question, answer_format="short", model=None, language="fr")` | text to read aloud | Eya Dhambri |
| 9 | `steps.s9_speech.speak(text)` | path of a WAV file | Mariem Hassine |
| all | `pipeline.run(image_path, audio_path=None, question="", answer_format="short", use_ram=False, model=None)` | dictionary: answer, audio, stop reason, time of each step | Mohammed Amine Chaieb |

## Keys of the dictionary returned by step 6
- `can_answer`: True or False
- `answer`: short text
- `evidence`: what is visible and supports the answer
- `readable`: True or False

## Rule
A step never stops the program: it returns its result, and `pipeline.py` decides what to do.
