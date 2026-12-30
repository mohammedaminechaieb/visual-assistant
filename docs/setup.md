<!--
File     : docs/setup.md
Purpose  : How to install and configure the project on a computer, and the daily Git routine.
Owner    : Mohammed Amine Chaieb
Reviewer : Eya Dhambri
-->

# Setup

All commands are for PowerShell, from the project folder. The online version is explained in `docs/deployment.md`.

## 1. What each person needs

| Tool | Amine | Eya | Mariem |
|---|---|---|---|
| Git, Python 3.11 or newer | yes | yes | yes |
| `requirements.txt` | yes | yes | yes |
| `requirements-eval.txt` | no | yes | yes (word error rate) |
| Java (CIDEr, METEOR) | no | yes | no |
| French voice of Piper | yes | no | yes |
| Ollama, Gemma 4 E4B and 26B | yes | no, uses Amine's server | no, uses Amine's server |
| RAM++ (`.venv-ram`), ngrok | yes | no | no |

## 2. Install the project

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
```

Scores (Eya, Mariem):

```powershell
.\.venv\Scripts\python -m pip install -r requirements-eval.txt
```

Java (Eya). Close and reopen PowerShell after the installation:

```powershell
winget install EclipseAdoptium.Temurin.21.JRE
java -version
```

French voice (Amine, Mariem). It is saved in `models/`, which Git ignores:

```powershell
New-Item -ItemType Directory -Force models | Out-Null
.\.venv\Scripts\python -m piper.download_voices fr_FR-siwis-medium --data-dir models
```

Whisper downloads its model by itself the first time it is used.

## 3. Models (Amine only)

```powershell
ollama pull gemma4:e4b
ollama pull gemma4:26b
powershell -ExecutionPolicy Bypass -File deploy\setup_ram.ps1
```

## 4. Use Amine's models from another computer

Amine starts the server (see `docs/deployment.md`) and sends the address and the key **privately**. In each new PowerShell window:

```powershell
$env:MODEL_URL = "https://ADDRESS-FROM-AMINE"
$env:APP_KEY = "KEY-FROM-AMINE"
.\.venv\Scripts\python -c "import model_client; print(model_client.server_ready())"
.\.venv\Scripts\python -c "import model_client; print(model_client.chat([{'role': 'user', 'content': 'Dis bonjour'}], 'gemma4:e4b'))"
```

The first test prints `True`, the second prints a short answer. Without `MODEL_URL`, the project uses Ollama on the same computer.

## 5. Settings

| Setting | Where | Rule |
|---|---|---|
| Models, voice, thresholds | `config.py` | Tell the group before changing it |
| Address and key, local | `$env:MODEL_URL`, `$env:APP_KEY` | Never in Git |
| Address and key, online | Streamlit Cloud, Settings > Secrets | Never in Git |
| Key created by the server | `.env` on Amine's computer | Ignored by Git |

## 6. Start the application

```powershell
.\.venv\Scripts\python -m streamlit run app.py
```

## 7. Git, every day

Before working:

```powershell
git pull
git fetch origin
git merge origin/main --no-edit
```

After working:

```powershell
git add .
git commit -m "Describe what you did"
git push
```

When a file works, open a pull request on GitHub, from your branch to `main`. The reviewer named in the header checks and merges it.

## 8. Common problems

| Message | What to do |
|---|---|
| `Repository not found` | Accept the GitHub invitation, and log in with the invited account |
| `python` is not recognised | Install Python, tick "Add to PATH", reopen PowerShell |
| `CONFLICT` during a merge | Stop and call the owner of the file |
| `server_ready()` prints `False` | Amine's server is off, or the address is wrong |
| `wrong key` | Copy the key again, without spaces |
| `java` is not recognised | Close and reopen PowerShell |
