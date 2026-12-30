# File     : deploy/start_model_server.ps1
# Purpose  : Starts the model server and opens it to the online app through ngrok.
# Owner    : Mohammed Amine Chaieb
# Reviewer : Eya Dhambri
# Status   : written, to be tested on our computer

param(
    [Parameter(Mandatory = $true)][string]$Domain,   # your ngrok address, for example my-name.ngrok-free.dev
    [switch]$NoRam                                   # use it with gemma4:26b, to save memory
)

$ErrorActionPreference = "Stop"
Set-Location (Split-Path -Parent $PSScriptRoot)
$Domain = $Domain -replace "^https?://", "" -replace "/$", ""

# Create the key once and keep it in .env, which Git ignores
if (-not (Test-Path ".env") -or -not (Select-String -Path ".env" -Pattern "^APP_KEY=" -Quiet)) {
    $key = [guid]::NewGuid().ToString("N") + [guid]::NewGuid().ToString("N")
    Add-Content -Path ".env" -Value "APP_KEY=$key" -Encoding ascii
}
$env:APP_KEY = (Select-String -Path ".env" -Pattern "^APP_KEY=(.+)$").Matches[0].Groups[1].Value.Trim()

try { Invoke-RestMethod "http://localhost:11434/api/version" | Out-Null }
catch { Write-Host "Ollama is not running. Start it first." -ForegroundColor Red; exit 1 }

$python = ".venv-ram\Scripts\python.exe"
$options = @("deploy/model_server.py")
if ($NoRam) { $python = ".venv\Scripts\python.exe"; $options += "--no-ram" }
$server = Start-Process $python -ArgumentList $options -PassThru -NoNewWindow

try {
    $ready = $false
    for ($i = 0; $i -lt 90 -and -not $ready; $i++) {
        if ($server.HasExited) { throw "The model server stopped. Read the message above." }
        Start-Sleep -Seconds 2
        try { $ready = (Invoke-RestMethod "http://localhost:8600/health").ok } catch { }
    }
    if (-not $ready) { throw "The model server did not start in 3 minutes." }
    Write-Host ""
    Write-Host "Paste these two lines in Streamlit Cloud (Settings > Secrets). Never put them in Git:" -ForegroundColor Yellow
    Write-Host "MODEL_URL = `"https://$Domain`""
    Write-Host "APP_KEY = `"$env:APP_KEY`""
    Write-Host ""
    Write-Host "Keep this window open. Ctrl+C stops the online model."
    ngrok http 8600 --url "https://$Domain" --log stdout --log-level warn
}
finally {
    if (-not $server.HasExited) { Stop-Process -Id $server.Id }
}
