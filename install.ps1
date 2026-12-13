# One-time setup on Windows: Applio (pinned), its Python packages, the feature/pitch models, and the HL2 voice models.
#   .\install.ps1                     (needs git and Python 3.10-3.12 on PATH)
#   $env:HF_TOKEN="hf_xxx"; .\install.ps1   while the model repos are private
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
$ref = "8463492a80132634fb624a880988a5846b18461d"
$voices = if ($env:VOICES) { $env:VOICES -split " " } else { @("ota") }
if (-not (Test-Path applio)) { git clone --quiet https://github.com/IAHispano/Applio.git applio }
git -C applio checkout --quiet $ref
python -m venv applio\.venv
applio\.venv\Scripts\pip install --quiet -r applio\requirements-engine.txt
Push-Location applio; .venv\Scripts\python core.py prerequisites --no-pretraineds-hifigan --models --no-exe; Pop-Location
New-Item -ItemType Directory -Force models | Out-Null
foreach ($v in $voices) {
  applio\.venv\Scripts\python -c "import shutil; from huggingface_hub import hf_hub_download as d; [shutil.copy(d(`"LPN64/rvc-hl2-$v`", `"rvc-hl2-$v.`" + e), `"models/`") for e in (`"pth`", `"index`")]"
}
Write-Host "ready: applio\.venv\Scripts\python convert.py your_take.wav"
