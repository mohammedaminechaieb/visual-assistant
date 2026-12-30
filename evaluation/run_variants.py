"""
File     : evaluation/run_variants.py
Purpose  : Runs every variant on the test sets and saves the raw answers.
Owner    : Mohammed Amine Chaieb
Reviewer : Eya Dhambri
Input    : test CSV files, list of variants
Output   : results/raw_<variant>.csv
Status   : to do

To do:
  [ ] Change only one element at a time
  [ ] Do not count the first call, which loads the model
  [ ] Save after each line and skip the lines already done
  [ ] Reuse the output of step 6 for the short and the detailed format
  [ ] Save the object lists first, then stop RAM++ before gemma4:26b (32 GB of memory)
  [ ] Run at night
"""
