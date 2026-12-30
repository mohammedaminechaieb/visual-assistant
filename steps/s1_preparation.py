"""
File     : steps/s1_preparation.py
Purpose  : Step 1. Rotates and resizes the photo, and scores its sharpness.
Owner    : Mariem Hassine
Reviewer : Mohammed Amine Chaieb
Input    : photo path
Output   : path of the prepared photo, sharpness score
Status   : to do

To do:
  [ ] Fix the rotation with ImageOps.exif_transpose (Pillow)
  [ ] Limit the longest side, for example to 1024 pixels
  [ ] Sharpness: variance of the Laplacian (OpenCV), after resizing
  [ ] Clear error for an unreadable file
"""

def prepare_image(image_path):
    """Return (prepared_path, sharpness)."""
    raise NotImplementedError("s1_preparation.prepare_image")
