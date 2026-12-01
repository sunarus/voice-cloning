# Voice Cloning

Clone a person's voice from a short audio sample and make it say any text, with Chatterbox TTS (zero-shot, open-source, runs on CPU). Keep a reusable voice database of reference clips, styles, and test samples.

## Install

```bash
cp -r voice-cloning ~/workspace/custom-skills/
```

Then read `SKILL.md` — it documents the install pitfalls (torch/torchvision/transformers pins, the `setuptools==80.9.0` fix for the perth watermarker, the proxy quirk for Hugging Face downloads).

## Quickstart

```bash
~/workspace/audio-venv/bin/python clone_voice.py \
  --reference ~/workspace/voice-library/liam-neeson/reference.wav \
  --text "I will find you, and I will kill you." \
  --output ~/workspace/voice-library/liam-neeson/sample.mp3
```

One short sentence takes ~1–3 minutes on CPU. Batch several lines in one process when you can — the model loads fresh on every invocation.

## What it covers

- Zero-shot voice cloning with Chatterbox TTS 0.1.7 (no training, just a reference clip).
- Voice library format: one folder per person with `reference.wav`, optional `reference-style2.wav`, `meta.json`, and test `sample.mp3` files.
- Style matters: rhythm, pauses, intonation, and emotion, not just timbre.
- Phonetic spelling trick for non-English text (the model is English-trained).
- Rules that never bend: label parody clearly, never fake statements, never commit a real person's voice reference to a public repo, never impersonate.

## Owner

Built for the owner of the public mint wallet `0xbb7ae3f19aafe374eecedec0d65611d445921826` (OpenSea profile `defisniper`).

## License

MIT — see `LICENSE`.
