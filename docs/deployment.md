<!--
File     : docs/deployment.md
Purpose  : How the application is put online, and what to do if the link fails.
Owner    : Mariem Hassine
Reviewer : Mohammed Amine Chaieb
-->

# Deployment

Streamlit Community Cloud shows the page. Gemma 4 and RAM++ stay on Amine's computer, behind `deploy/model_server.py` and an ngrok address.

## Amine, once
1. `powershell -ExecutionPolicy Bypass -File deploy\setup_ram.ps1`
2. Create a free ngrok account, install ngrok, add the authtoken, copy the fixed address (Domains page)

## Amine, each time
1. Start Ollama
2. `powershell -ExecutionPolicy Bypass -File deploy\start_model_server.ps1 -Domain YOUR-NAME.ngrok-free.dev`
3. For gemma4:26b, add `-NoRam` to save memory
4. Turn off the sleep mode of the computer

## Mariem, once
1. On share.streamlit.io: new app, this repository, branch main, file app.py, Python 3.12
2. Settings > Secrets: paste MODEL_URL and APP_KEY, given privately by Amine
3. Settings > Sharing: make the app public

## Rules
- The key is never written in Git, in the report or in the video.
- The link is public: use only example photos.
- If the server is off, the page says so and shows the saved examples.

## Before the demonstration
- [ ] Start the server 30 minutes early and open the page (it sleeps after 12 hours without a visit)
- [ ] Ask one question with each model, from another computer
- [ ] Keep the local version (streamlit run app.py) and the video ready
