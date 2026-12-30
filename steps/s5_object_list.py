"""
File     : steps/s5_object_list.py
Purpose  : Step 5. Lists the visible objects with RAM++, as a hint for Gemma 4.
Owner    : Mohammed Amine Chaieb
Reviewer : Eya Dhambri
Input    : prepared photo path
Output   : list of object names, in English
Status   : to do

To do:
  [ ] Call model_client.objects(image_path)
  [ ] Keep at most about 15 objects, to keep the prompt short
  [ ] Return an empty list if RAM++ is off or fails
  [ ] Measure its time and memory on our computer
"""

def list_objects(image_path):
    """Return a list of object names, or an empty list."""
    raise NotImplementedError("s5_object_list.list_objects")
