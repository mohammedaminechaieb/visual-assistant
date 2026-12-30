# File     : deploy/setup_ram.ps1
# Purpose  : Installs RAM++ in a separate Python 3.12 environment and downloads its model (3 GB).
# Owner    : Mohammed Amine Chaieb
# Reviewer : Eya Dhambri
# Status   : written, to be tested on our computer

$ErrorActionPreference = "Stop"
Set-Location (Split-Path -Parent $PSScriptRoot)

function Invoke-Step([string]$Text, [scriptblock]$Action) {
    Write-Host $Text -ForegroundColor Cyan
    & $Action
    if ($LASTEXITCODE -ne 0) { throw "Failed: $Text" }
}

Invoke-Step "1/4 uv, which installs Python 3.12 next to Python 3.14" { .\.venv\Scripts\python.exe -m pip install -q uv }
$uv = ".\.venv\Scripts\uv.exe"
if (-not (Test-Path ".venv-ram")) {
    Invoke-Step "2/4 separate environment" { & $uv venv --python 3.12 .venv-ram }
}
$env:VIRTUAL_ENV = Join-Path (Get-Location).Path ".venv-ram"
Invoke-Step "3/4 libraries" { & $uv pip install -r requirements-ram.txt }
Invoke-Step "3/4 CLIP and RAM++" {
    & $uv pip install --no-build-isolation "git+https://github.com/openai/CLIP.git"
    if ($LASTEXITCODE -eq 0) {
        & $uv pip install --no-build-isolation --no-deps "git+https://github.com/xinyu1205/recognize-anything.git"
    }
}
Invoke-Step "4/4 model file (3 GB)" {
    .\.venv-ram\Scripts\python.exe -c "from huggingface_hub import hf_hub_download; hf_hub_download('xinyu1205/recognize-anything-plus-model', 'ram_plus_swin_large_14m.pth', local_dir='models')"
}
Write-Host "RAM++ is ready." -ForegroundColor Green
