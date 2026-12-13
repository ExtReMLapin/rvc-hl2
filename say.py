"""Text in, Combine radio line out: ElevenLabs text-to-speech, then the RVC model, in one command.

    say "Sector four is secure."                    -> out/sector_four_is_secure_ota.wav
    say "Viscerator deployed." --voice mpf          -> Metrocop
    say "Hold the line." -o hold.wav                -> choose the output file

Needs an ElevenLabs API key (the spoken take comes from ElevenLabs; a free account can create one).
Set ELEVENLABS_API_KEY in the environment, or put the line
ELEVENLABS_API_KEY=... in a .env file next to this script (see .env.example; .env is never committed).
Each call costs ElevenLabs credits (about half a credit per character with eleven_v4). Nothing is retried.
Without a key, record the line yourself and use convert.py.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
BRIAN = "nPczCjzI2devNBz1zQrb"  # ElevenLabs stock voice, available on any account; the one the README examples use

ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
ap.add_argument("text", help="the line to say, in English")
ap.add_argument("--voice", default="ota", choices=["ota", "mpf"], help="ota = Combine soldier (default), mpf = Metrocop")
ap.add_argument("-o", "--out", help="output .wav (default: out/<text>_<voice>.wav)")
ap.add_argument("--speed", type=float, default=1.5, help="speed-up of the TTS take before conversion (default 1.5)")
ap.add_argument("--eleven-voice", default=BRIAN, help="ElevenLabs voice id of the input take (default: Brian)")
ap.add_argument("--eleven-model", default="eleven_v4", help="ElevenLabs model (default eleven_v4)")
ap.add_argument("--language", help="force the TTS language, ISO code such as en, fr, de (default: guessed from the text). The models learned English lines only: other languages keep an accent")
ap.add_argument("--index-rate", default="1.0", help="passed to convert.py (default 1.0)")
ap.add_argument("--protect", default="0.33", help="passed to convert.py (default 0.33)")
a = ap.parse_args()


def api_key():
    """ELEVENLABS_API_KEY from the environment first, else from .env next to this script."""
    if os.environ.get("ELEVENLABS_API_KEY"):
        return os.environ["ELEVENLABS_API_KEY"].strip()
    env = os.path.join(HERE, ".env")
    if os.path.exists(env):
        for line in open(env, encoding="utf-8-sig"):
            k, sep, v = line.strip().partition("=")
            if sep and k.strip() == "ELEVENLABS_API_KEY" and v.strip():
                return v.strip().strip("\"'")
    sys.exit("no ElevenLabs API key found. `say` needs one, because the spoken take comes from ElevenLabs.\n"
             "  1. Create an account at https://elevenlabs.io (a free account is enough to try it)\n"
             "  2. Create an API key in your profile (Developers / API keys)\n"
             "  3. Set it: ELEVENLABS_API_KEY in your environment, or copy .env.example to .env and put the key after the =\n"
             "No account? Record the line yourself and run convert.py on it: that needs no key.")


slug = re.sub(r"[^a-z0-9]+", "_", a.text.lower()).strip("_")[:48] or "line"
out = os.path.abspath(a.out) if a.out else os.path.join(HERE, "out", "%s_%s.wav" % (slug, a.voice))
if not out.lower().endswith(".wav"):
    out += ".wav"
tts = os.path.join(os.path.dirname(out), "tts", os.path.splitext(os.path.basename(out))[0] + ".mp3")
os.makedirs(os.path.dirname(tts), exist_ok=True)

req = urllib.request.Request(
    "https://api.elevenlabs.io/v1/text-to-speech/%s?output_format=mp3_44100_128" % a.eleven_voice,
    data=json.dumps(dict({"text": a.text, "model_id": a.eleven_model}, **({"language_code": a.language} if a.language else {}))).encode(),
    headers={"xi-api-key": api_key(), "Content-Type": "application/json", "Accept": "audio/mpeg"})
try:
    with urllib.request.urlopen(req, timeout=120) as r:
        open(tts, "wb").write(r.read())
        cost = r.headers.get("character-cost") or r.headers.get("x-character-count")
except urllib.error.HTTPError as e:
    hint = {401: "\nThe key was rejected: check ELEVENLABS_API_KEY / .env.",
            402: "\nYour plan does not allow this request (model, voice or API use): check your ElevenLabs plan.",
            429: "\nOut of credits or too many requests: check your ElevenLabs usage."}.get(e.code, "")
    sys.exit("ElevenLabs refused the request (HTTP %d): %s%s" % (e.code, e.read().decode(errors="replace")[:500], hint))
print("TTS take: %s%s" % (tts, " (%s credits)" % cost if cost else ""))

r = subprocess.run([sys.executable, os.path.join(HERE, "convert.py"), tts, "-o", out, "--voice", a.voice,
                    "--speed", str(a.speed), "--index-rate", a.index_rate, "--protect", a.protect])
if r.returncode:
    sys.exit(r.returncode)
print("done: %s" % out)
