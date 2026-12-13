# One-time setup on Windows: Applio (pinned), its Python packages, the feature/pitch models, and the HL2 voice models.
#   .\install.ps1                     (needs git and Python 3.10-3.12 on PATH)
Set-Location $PSScriptRoot
$ref = "8463492a80132634fb624a880988a5846b18461d"
$voices = if ($env:VOICES) { $env:VOICES -split " " } else { @("ota", "mpf") }

function Invoke-Step($what, [scriptblock]$cmd) {
  Write-Host "== $what"
  & $cmd
  if ($LASTEXITCODE -ne 0) { Write-Host "failed: $what"; exit 1 }
}

if (-not (Test-Path applio)) { Invoke-Step "clone Applio" { git clone --quiet https://github.com/IAHispano/Applio.git applio } }
Invoke-Step "pin Applio" { git -C applio checkout --quiet $ref }
# Applio needs Python 3.10-3.12: take one through the py launcher if there is one, else python on PATH
$base = @("python")
if (Get-Command py -ErrorAction SilentlyContinue) {
  foreach ($v in "3.12", "3.11", "3.10") { py "-$v" -c "1" 2>$null; if ($LASTEXITCODE -eq 0) { $base = @("py", "-$v"); break } }
}
if (-not (Test-Path applio\.venv)) { Invoke-Step "create venv ($base)" { & $base[0] $base[1..9] -m venv applio\.venv } }
$py = "applio\.venv\Scripts\python.exe"
Invoke-Step "install packages (PyTorch with CUDA, a few GB)" {
  & $py -m pip install --quiet --disable-pip-version-check -r applio\requirements-engine.txt --extra-index-url https://download.pytorch.org/whl/cu128
}
Push-Location applio
Invoke-Step "download ContentVec and RMVPE" { & .venv\Scripts\python.exe core.py prerequisites --no-pretraineds-hifigan --models --no-exe }
Pop-Location
New-Item -ItemType Directory -Force models | Out-Null
foreach ($v in $voices) {
  Invoke-Step "download voice model $v" {
    & $py -c "import shutil, sys; from huggingface_hub import hf_hub_download as d; [shutil.copy(d('LPN64/rvc-hl2-' + sys.argv[1], 'rvc-hl2-' + sys.argv[1] + '.' + e), 'models') for e in ('pth', 'index')]" $v
  }
}
Write-Host "ready: applio\.venv\Scripts\python convert.py your_take.wav"
