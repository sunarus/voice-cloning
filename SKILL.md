# Voice Cloning

Clone a person's voice from a short audio sample and make it say any text, with Chatterbox TTS (zero-shot, open-source, runs on CPU). Use this skill whenever the user sends a video or audio and asks to clone the voice in it, to build the voice database, or to generate a voiceover with a cloned voice.

## The tool

- Runner: `clone_voice.py` in this repo. It loads Chatterbox TTS 0.1.7 and synthesizes one line per run:

```bash
~/workspace/audio-venv/bin/python clone_voice.py \
  --reference ~/workspace/voice-library/liam-neeson/reference.wav \
  --text "I will find you, and I will kill you." \
  --output ~/workspace/voice-library/liam-neeson/sample.mp3
```

- Options: `--exaggeration` 0.5 is neutral (raise to 0.7 if the result is too flat, lower to 0.3 if too theatrical), `--cfg-weight` 0.5.
- One short sentence takes ~1–3 minutes on CPU. The model loads fresh on every invocation (~3 minutes), so when several lines are needed, generate them all in ONE Python process (load the model once, synthesize every line) instead of one invocation per line.
- Output is MP3 (via ffmpeg, `-q:a 3`) or WAV. Verify every generated line with `ffprobe` (duration) and `ffmpeg volumedetect` (healthy levels are roughly mean −22 dB, max above −10 dB, no clipping).

## Install (learned the hard way, 2026-12-01)

Use a dedicated venv (here `~/workspace/audio-venv/`, Python 3.12):

```bash
pip install yt-dlp chatterbox-tts
```

That install downgrades torch 2.8.0 → 2.6.0 and leaves torchvision 0.23.0 behind, which breaks `from chatterbox.tts import ChatterboxTTS` with `ModuleNotFoundError: LlamaModel`. Fix it with:

```bash
pip install "torchvision==0.21.0" "transformers==5.2.0"
```

The clone then dies at `PerthImplicitWatermarker()` with `TypeError: 'NoneType' object is not callable`, because perth's own import fails: `pkg_resources` is missing (setuptools ≥82 removed it). Fix it with:

```bash
pip install "setuptools==80.9.0"
```

Side effect: whisperx 3.8.6 is broken in the same venv after this (it needs torch~=2.8.0, huggingface-hub<1.0.0, numpy>=2.1.0, triton>=3.3.0). Give whisperx its own venv if it is needed again.

Model download (~1–2 GB from Hugging Face, once) fails with the default proxy env: `no_proxy` contains bracketed IPv6 entries (`[::1]`, `[fd8b:...]`) which httpx cannot parse (`InvalidURL: Invalid port: ':1]'`). Run every Hugging Face download with a clean list:

```bash
NO_PROXY=localhost,127.0.0.1 no_proxy=localhost,127.0.0.1 <cmd>
```

## The voice library (database suara)

One folder per person under `~/workspace/voice-library/`:

- `reference.wav` — clean voice sample, ONE person speaking alone, no music, noise, or other voices. Ideal 10–30 seconds (minimum ~6). Format: WAV 16-bit, mono, 22050 Hz (Chatterbox native).
- `reference-style2.wav` — optional second sample in a different style (e.g. slow and menacing vs firm and fast). The clone must keep the speaker's style and structure — rhythm, pauses, intonation, emotion — not just timbre, so it does not sound flat.
- `meta.json` — `{"name": "...", "source": "URL or file origin", "language": "en/id", "notes": "..."}` plus `reference`, `style_samples`, and `sample` descriptions (what each file is, its duration and levels).
- `sample.mp3` — a test clone of one sentence, saved after the reference is added, so the voice can be judged before it is used.
- `taken-full.wav` — optional full extracted audio the references were cut from.

How to add a new voice:

1. The user sends a video or audio, or a file is placed in `_incoming/`.
2. Extract the audio with ffmpeg (`-vn -ac 1 -ar 22050`), cut a clean 10–30 second stretch with one person speaking.
3. Save it as `reference.wav` + `meta.json` in a folder named after the person.
4. Test-clone one sentence, save it as `sample.mp3`, and let the user hear it before using the voice anywhere.

First entry (2026-12-01): Liam Neeson, from the 47-second Taken phone-call video the user sent. Reference 25 s (main monologue) + style sample 16 s (slow, menacing ending). Test clones: "I will find you, and I will kill you." (2.48 s), "saya makan" (1.48 s), phonetic "sah-yah mah-kahn" (1.68 s), "I want buy some food for breakfast" (2.08 s).

## Non-English text

Chatterbox is English-trained. Indonesian text comes out with an English accent — the timbre stays, the pronunciation follows English phonetics. The phonetic-spelling trick gets closer: write the Indonesian line the way an English reader would sound it out, e.g. "saya makan" → "sah-yah mah-kahn". Keep on-screen text and captions in correct Indonesian; only the synthesis input is phonetic. English lines are fluent — that is the model's native language.

## Rules that never bend

- A cloned voice is deepfake audio. Label parody clearly, and never use it to fake a statement (politics, money, or anything the person never said).
- Never commit a real person's voice reference audio to a public repo. The reference stays local in the voice library; the repo holds the tool and the format only.
- Never use a cloned voice to impersonate someone to another person, or for scams.
- Never ask for, store, or use a seed phrase or private key. Voice cloning has nothing to do with wallets, and no wallet is ever involved.

## Publish

- Push finished code to GitHub with the snapshot-push procedure in `/opt/hatch/connectors/github/references/snapshot-push.md`. The GitHub App cannot create repos, so the user creates each empty repo first, or the code goes up through the user's device Chrome when the user chooses that route.

## Available connectors

- This skill uses native tools and does not require an account connector.
