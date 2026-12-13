# rvc-hl2

RVC voice models for the Half-Life 2 Combine soldier radio voice (Overwatch Transhuman Arm), and a small script to use them.

Give it any recording of someone speaking (your own voice, a TTS take) and it comes out with the Combine soldier's radio voice. The model only changes the voice: the words, the timing and the intonation come from your recording, so say or generate the line the way a soldier would on the radio: flat, clipped, fast.

## Listen

Each clip plays the input first, then the same line after the model. The inputs are ElevenLabs stock voices, available on any account, made with eleven_v4 and default settings. The prompt is the whole text, nothing else.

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

The same clips as MP3 files are in [examples](examples).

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

This fetches [Applio](https://github.com/IAHispano/Applio) at a fixed commit, its Python packages (about 5 GB with PyTorch), the ContentVec and RMVPE models it needs, and the voice model from Hugging Face ([LPN64/rvc-hl2-ota](https://huggingface.co/LPN64/rvc-hl2-ota)).

## Use

```
applio/.venv/bin/python convert.py my_line.wav            # Linux
applio\.venv\Scripts\python convert.py my_line.wav        # Windows
```

The result goes to `out/my_line.wav`. Pass a folder instead of a file to convert everything in it, and `-o` to choose where the results go.

Options worth knowing:

- `--index-rate` (default 1.0): how much the voice is pulled towards the game recordings. Lower it if words get mushy.
- `--protect` (default 0.33): keeps more of the consonants and breaths of your recording.
- `--pitch` (default 0): semitones up or down, if your voice is much higher or lower than the soldier's.
- `--speed` (default 1.0): speeds the input up before converting, pitch kept. The soldiers in the game talk about 1.7 times faster than a typical TTS take; 1.3 to 1.5 is a good start.

Any voice works as input, but a deep male voice gives the best result.

## The model

- RVC v2, 40 kHz, ContentVec features, RMVPE pitch, trained with Applio.
- Data: the 173 short, clean Combine soldier lines of Half-Life 2, about two minutes. The Nova Prospekt radio chatter and the radio on/off beeps were left out: they carry beeps and radio hiss.
- 600 epochs. Checkpoints were compared on 40 game lines kept out of training: 600 had the lowest error, and by ear 300, 600 and 1000 sound the same.
- A Metrocop (Civil Protection) model will follow as `rvc-hl2-mpf`.

## Credits and rights

This is an unofficial fan project, not affiliated with or endorsed by Valve. The voice and the recordings the model learned from belong to Valve Corporation. Use it for mods, fan content and fun, and do not pass anything off as official.

The code in this repository is under the MIT licence. Applio and RVC are MIT too.
