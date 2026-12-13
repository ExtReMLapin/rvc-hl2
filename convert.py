"""Turn any speech recording into a Half-Life 2 Combine radio voice: Combine soldier or Metrocop (RVC models).

    python convert.py take.wav                    -> out/take.wav
    python convert.py takes/ -o converted/        -> every audio file in the folder
    python convert.py take.wav --speed 1.4        -> speed the take up first (TTS is slower than the game)
    python convert.py take.wav --voice mpf        -> Metrocop instead of Combine soldier

Run install.sh (or install.ps1) once first.
"""
import argparse
import glob
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
APPLIO = os.path.join(HERE, "applio")
AUDIO = (".wav", ".mp3", ".flac", ".ogg", ".m4a")

ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
ap.add_argument("input", help="an audio file or a folder of audio files")
ap.add_argument("-o", "--out", default="out", help="output folder, or a .wav path for a single file (default: out/)")
ap.add_argument("--voice", default="ota", choices=["ota", "mpf"], help="ota = Combine soldier (default), mpf = Metrocop")
ap.add_argument("--speed", type=float, default=1.0, help="speed the input up (>1) or down (<1) before converting, pitch kept (default 1.0)")
ap.add_argument("--index-rate", type=float, default=1.0, help="0..1, how much the voice leans on the game recordings (default 1.0)")
ap.add_argument("--protect", type=float, default=0.33, help="0..0.5, keeps consonants and breaths of the input (default 0.33)")
ap.add_argument("--pitch", type=int, default=0, help="semitones up or down (default 0)")
a = ap.parse_args()

src = os.path.abspath(a.input)
out = os.path.abspath(a.out)
pth = os.path.join(HERE, "models", "rvc-hl2-%s.pth" % a.voice)
index = os.path.join(HERE, "models", "rvc-hl2-%s.index" % a.voice)
for p in (APPLIO, pth, index):
    if not os.path.exists(p):
        sys.exit("missing %s: run install.sh (or install.ps1) first" % p)

if os.path.isdir(src):
    jobs = [(f, os.path.join(out, os.path.splitext(os.path.basename(f))[0] + ".wav"))
            for f in sorted(glob.glob(os.path.join(src, "*"))) if f.lower().endswith(AUDIO)]
else:
    jobs = [(src, out if out.lower().endswith(".wav") else os.path.join(out, os.path.splitext(os.path.basename(src))[0] + ".wav"))]
if not jobs:
    sys.exit("no audio file in %s" % src)

os.chdir(APPLIO)  # Applio finds its own models relative to its folder
sys.path.insert(0, APPLIO)
from rvc.infer.infer import VoiceConverter  # noqa: E402

tmp = tempfile.mkdtemp()


def faster(f):
    """Time-stretch a take without changing its pitch."""
    import librosa
    import soundfile as sf
    y, sr = librosa.load(f, sr=None, mono=True)
    p = os.path.join(tmp, os.path.splitext(os.path.basename(f))[0] + ".wav")
    sf.write(p, librosa.effects.time_stretch(y, rate=a.speed), sr)
    return p


vc = VoiceConverter()
for i, (f, o) in enumerate(jobs, 1):
    os.makedirs(os.path.dirname(o), exist_ok=True)
    vc.convert_audio(audio_input_path=faster(f) if a.speed != 1.0 else f, audio_output_path=o,
                     model_path=pth, index_path=index, index_rate=a.index_rate, protect=a.protect, pitch=a.pitch,
                     f0_method="rmvpe", embedder_model="contentvec", export_format="WAV")
    print("[%d/%d] %s -> %s" % (i, len(jobs), os.path.basename(f), o))
