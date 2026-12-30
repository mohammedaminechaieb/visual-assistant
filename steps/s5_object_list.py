"""
File     : steps/s5_object_list.py
Purpose  : Step 5. Lists the visible objects with RAM++, as a hint for Gemma 4.
Owner    : Mohammed Amine Chaieb
Reviewer : Eya Dhambri
Input    : prepared photo path
Output   : list of object names, in English
Status   : written, to be checked by the reviewer
"""
from model_client import objects

MAX_OBJECTS = 15


def list_objects(image_path):
    """Return at most 15 object names, or an empty list if RAM++ is off."""
    return objects(image_path)[:MAX_OBJECTS]