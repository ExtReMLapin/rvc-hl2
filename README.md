# rvc-hl2

RVC voice models for two Half-Life 2 Combine voices, the Combine soldier (Overwatch Transhuman Arm) and the Metrocop (Civil Protection), and a small script to use them.

Models on Hugging Face:

- Combine soldier: [LPN64/rvc-hl2-ota](https://huggingface.co/LPN64/rvc-hl2-ota)
- Metrocop: [LPN64/rvc-hl2-mpf](https://huggingface.co/LPN64/rvc-hl2-mpf)

`install.sh` and `install.ps1` download both for you.

Give it any recording of someone speaking (your own voice, a TTS take) and it comes out with the Combine soldier's or the Metrocop's radio voice. The model only changes the voice: the words, the timing and the intonation come from your recording, so say or generate the line the way they would on the radio: flat, clipped, fast.

Two ways to use it:

- **`convert.py`**: you bring the recording (your own voice, any TTS). No account and no key needed, everything runs on your machine.
- **`say`**: you type the text and it does everything. This one **needs an [ElevenLabs](https://elevenlabs.io) API key**, because the spoken take comes from ElevenLabs. See [From text, in one command](#from-text-in-one-command).

## Listen

Each clip plays the input first, then the same line after the model. The inputs are ElevenLabs stock voices, available on any account, made with eleven_v4 and default settings. The prompt is the whole text, nothing else.

### Combine soldier (`--voice ota`)

**Steady. Hold your ground, I'm right here.** This line is not in Half-Life 2: the model never heard it, in training or anywhere else. It comes from the custom lines a soldier AI addon needs.

https://github.com/user-attachments/assets/2ffaef13-3e39-4fed-89f7-08e219040d8f

<details>
<summary><b>6 more examples (click to open)</b></summary>

"Sector four is secure, moving to checkpoint." is made up too. The others are real game lines, kept out of the training data.

**Stabilization team holding in position.**

https://github.com/user-attachments/assets/1929c273-a2aa-493a-a5e3-c76aa65b8b7f

**Target blackout, sweep to resume.**

https://github.com/user-attachments/assets/de7fa140-5755-4747-8e12-6b5487d5e52b

**Ready weapons, possible hostiles inbound.**

https://github.com/user-attachments/assets/53358679-691f-49f4-ae8d-0eac1446387d

**Sector four is secure, moving to checkpoint.**

https://github.com/user-attachments/assets/f71381fe-b110-43e3-a1ce-f900af10bebd

**We have non-tagged viromes. (Brian)**

https://github.com/user-attachments/assets/9b9c19e7-6c38-4b72-825f-4110c15ac7ef

**We have non-tagged viromes. (Harry)**

https://github.com/user-attachments/assets/86ec22d5-bced-48bf-804f-b2715981bea7

</details>

The Brian lines were made with `convert.py --speed 1.5`. The Harry take was sped up to the game line's length first. The last two clips show that the input voice barely matters: two different speakers come out as the same soldier. A deep input voice works best.

### Metrocop (`--voice mpf`)

**I can't hold them! Get me out of here!** Not in Half-Life 2 either: the model never heard it.

https://github.com/user-attachments/assets/422ac796-284f-4d40-afc9-5260f0547fad

<details>
<summary><b>4 more examples (click to open)</b></summary>

These are real game lines, kept out of the training data.

**Officer under fire, taking cover!**

https://github.com/user-attachments/assets/fe14adba-eb78-426e-a5b0-d8a6b859c101

**That's a grenade!**

https://github.com/user-attachments/assets/b7658641-db4c-4fec-9436-3e1b14e8416f

**Alright, you can go.**

https://github.com/user-attachments/assets/fdabd99b-71e5-4bae-bdf8-9713dc3ee15b

**Viscerator deployed.**

https://github.com/user-attachments/assets/f8891210-c876-4377-9d6a-31162f39c49d

</details>

All Metrocop clips use Brian with `--speed 1.5`.

The same clips as MP3 files are in [examples](examples) (Metrocop ones in [examples/mpf](examples/mpf)).

## Install

You need git, Python 3.10 to 3.12, about 6 GB of free disk space, and an NVIDIA GPU (a CPU works too, slowly).

Linux:

```
git clone https://github.com/ExtReMLapin/rvc-hl2
cd rvc-hl2
./install.sh
```

Windows (PowerShell):

```
git clone https://github.com/ExtReMLapin/rvc-hl2
cd rvc-hl2
.\install.ps1
```

This fetches [Applio](https://github.com/IAHispano/Applio) at a fixed commit, its Python packages (about 5 GB with PyTorch), the ContentVec and RMVPE models it needs, and both voice models from Hugging Face ([LPN64/rvc-hl2-ota](https://huggingface.co/LPN64/rvc-hl2-ota), [LPN64/rvc-hl2-mpf](https://huggingface.co/LPN64/rvc-hl2-mpf)). To fetch only one, set `VOICES` first: `VOICES=ota ./install.sh` on Linux, `$env:VOICES="ota"` on Windows.

## Use

```
applio/.venv/bin/python convert.py my_line.wav            # Linux
applio\.venv\Scripts\python convert.py my_line.wav        # Windows
```

The result goes to `out/my_line.wav`. Pass a folder instead of a file to convert everything in it, and `-o` to choose where the results go.

Options worth knowing:

- `--voice` (default `ota`): `ota` for the Combine soldier, `mpf` for the Metrocop.
- `--index-rate` (default 1.0): how much the voice is pulled towards the game recordings. Lower it if words get mushy.
- `--protect` (default 0.33): keeps more of the consonants and breaths of your recording.
- `--pitch` (default 0): semitones up or down, if your voice is much higher or lower than the Combine voice.
- `--speed` (default 1.0): speeds the input up before converting, pitch kept. The Combine in the game talk about 1.7 times faster than a typical TTS take; 1.3 to 1.5 is a good start.

Any voice works as input, but a deep male voice gives the best result.

### From text, in one command

`say` needs an [ElevenLabs](https://elevenlabs.io) API key. It asks ElevenLabs for a take of your text (stock voice Brian, `eleven_v4`), speeds it up 1.5 times, and runs the model on it. Without a key it stops right away with an error; use `convert.py` on your own recording instead.

To get a key: create an ElevenLabs account, then open your profile and create an API key (Developers / API keys). A free account comes with a monthly credit allowance, which is enough to try `say` on a few lines. Check on ElevenLabs that your plan allows API use, and read their terms: the free plan is for non-commercial use and asks for attribution. That is their rule for the take, not ours.

```
.\say "Sector four is secure, moving to checkpoint."               # Windows (PowerShell)
.\say "Viscerator deployed." --voice mpf
./say.sh "Sector four is secure, moving to checkpoint."            # Linux
```

The result goes to `out/<text>_<voice>.wav`, and the ElevenLabs take to `out/tts/`. `-o` chooses the output file; `--speed`, `--eleven-voice` and `--eleven-model` change the take, and `--language fr` (any ISO code) forces the language of the take; by default ElevenLabs guesses it from the text. The models only heard English lines, so other languages come out with an accent.

The key is read from the `ELEVENLABS_API_KEY` environment variable, or from a `.env` file in this folder: copy `.env.example` to `.env` and put the key after the `=`. `.env` is ignored by git. Each line costs ElevenLabs credits (about half a credit per character with eleven_v4; `say` prints the cost), and nothing is retried.

## The models

Combine soldier, `rvc-hl2-ota`:

- RVC v2, 40 kHz, ContentVec features, RMVPE pitch, trained with Applio.
- Data: the 173 short, clean Combine soldier lines of Half-Life 2, about two minutes. The Nova Prospekt radio chatter and the radio on/off beeps were left out: they carry beeps and radio hiss.
- 600 epochs. Checkpoints were compared on 40 game lines kept out of training: 600 had the lowest error, and by ear 300, 600 and 1000 sound the same.

Metrocop, `rvc-hl2-mpf`:

- Same settings.
- Data: 278 of the 318 Metrocop lines of Half-Life 2, about five minutes. The other 40 were kept out to compare checkpoints.
- 800 epochs, the lowest error on those 40 lines (1000 epochs were trained; 400, 800 and 1000 are very close).

## Credits and rights

This is an unofficial fan project, not affiliated with or endorsed by Valve. The voices and the recordings the models learned from belong to Valve Corporation. Use it for mods, fan content and fun, and do not pass anything off as official.

The code in this repository is under the MIT licence. Applio and RVC are MIT too.
