#!/usr/bin/env bash
# Linux launcher for say.py with the Applio venv: ./say.sh "Sector four is secure." [--voice mpf]
here="$(cd "$(dirname "$0")" && pwd)"
exec "$here/applio/.venv/bin/python" "$here/say.py" "$@"
