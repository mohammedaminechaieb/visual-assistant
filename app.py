"""
File     : app.py
Purpose  : Streamlit interface: photo, microphone, options, spoken and written answer, times.
Owner    : Mariem Hassine
Reviewer : Mohammed Amine Chaieb
Input    : user actions
Output   : calls pipeline.run and shows the result
Status   : to do

To do:
  [ ] Photo: st.file_uploader and st.camera_input
  [ ] Question: st.audio_input, with a text box as backup
  [ ] Options: short or detailed, RAM on or off, model
  [ ] Show the answer, play the audio, show the time of each step
  [ ] If model_client.server_ready() is False, say it clearly and show the saved examples of data/demo_examples/
  [ ] Keep the last answer in st.session_state, so a click does not call the model again
"""

import streamlit as st

st.title("Visual assistant")
st.info("Interface to be built.")
