#!/usr/bin/env bash
# One-time setup: Applio (pinned), its Python packages, the feature/pitch models, and the HL2 voice models.
#   ./install.sh            (needs git and Python 3.10-3.12; uses uv if it is installed)
#   HF_TOKEN=hf_xxx ./install.sh   while the model repos are private
set -euo pipefail
cd "$(dirname "$0")"
APPLIO_REF=8463492a80132634fb624a880988a5846b18461d
VOICES="${VOICES:-ota mpf}"

[ -d applio ] || git clone --quiet https://github.com/IAHispano/Applio.git applio
git -C applio checkout --quiet "$APPLIO_REF"

if command -v uv >/dev/null; then
  uv venv --quiet -p 3.12 applio/.venv
  uv pip install --quiet -p applio/.venv/bin/python -r applio/requirements-engine.txt --extra-index-url https://download.pytorch.org/whl/cu128 --index-strategy unsafe-best-match
else
  python3 -m venv applio/.venv
  applio/.venv/bin/pip install --quiet -r applio/requirements-engine.txt --extra-index-url https://download.pytorch.org/whl/cu128
fi

(cd applio && .venv/bin/python core.py prerequisites --no-pretraineds-hifigan --models --no-exe)

mkdir -p models
for v in $VOICES; do
  applio/.venv/bin/python - "$v" <<PY
import sys, shutil
from huggingface_hub import hf_hub_download
v = sys.argv[1]
for ext in ("pth", "index"):
    shutil.copy(hf_hub_download("LPN64/rvc-hl2-%s" % v, "rvc-hl2-%s.%s" % (v, ext)), "models/")
PY
done
echo "ready: applio/.venv/bin/python convert.py your_take.wav"
