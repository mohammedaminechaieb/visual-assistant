<!--
File     : README.md
Purpose  : Presents the project and explains how to install and use the application.
Owner    : Mariem Hassine
Reviewer : Mohammed Amine Chaieb
-->

# Visual assistant for blind and low-vision users

First version: one photo and one typed question, answered by Gemma 4 E4B with Ollama.

## Run
1. Install Ollama, then: ollama pull gemma4:e4b
2. python -m venv .venv
3. .\.venv\Scripts\python -m pip install -r requirements.txt
4. .\.venv\Scripts\python run_v1.py
5. .\.venv\Scripts\python grade_v1.py
