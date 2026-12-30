"""
File     : evaluation/prepare_vizwiz.py
Purpose  : Builds the English test sample: 50 images to describe and 50 questions.
Owner    : Eya Dhambri
Reviewer : Mariem Hassine
Input    : VizWiz captions and VizWiz-LF files
Output   : data/vizwiz_sample.csv, images in data/vizwiz/ (not saved in Git)
Status   : to do

To do:
  [ ] 50 images with 5 human captions each
  [ ] 50 questions of VizWiz-LF: 30 answerable, 20 unanswerable
  [ ] Fixed random seed, so the sample never changes
  [ ] The VizWiz-LF files already hold the 10 short answers, the expert answer and the image address
  [ ] Try the complete path on 5 images first
"""
