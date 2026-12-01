#!/usr/bin/env python3
"""Voice clone dengan Chatterbox TTS (zero-shot, open-source).

Pemakaian:
  ~/workspace/audio-venv/bin/python clone_voice.py \
      --reference ~/workspace/voice-library/liam-neeson/reference.wav \
      --text "I will find you, and I will kill you." \
      --output ~/workspace/voice-library/liam-neeson/sample.mp3

Catatan:
- Model diunduh sekali saat pertama jalan (~1-2 GB dari Hugging Face).
- Dijalankan di CPU; satu kalimat pendek butuh ~1-3 menit.
- Chatterbox native: WAV 16-bit mono 22050 Hz untuk reference.
- Exaggeration 0.5 = netral; naikkan (0.7) kalau hasil terlalu datar,
  turunkan (0.3) kalau terlalu teatrikal.
"""
import argparse
import os
import sys

import torch
import torchaudio


def main() -> int:
    p = argparse.ArgumentParser(description="Clone a voice with Chatterbox TTS")
    p.add_argument("--reference", required=True, help="WAV referensi suara")
    p.add_argument("--text", required=True, help="Teks yang dibacakan")
    p.add_argument("--output", required=True, help="File output (.wav/.mp3)")
    p.add_argument("--exaggeration", type=float, default=0.5)
    p.add_argument("--cfg-weight", type=float, default=0.5)
    args = p.parse_args()

    if not os.path.exists(args.reference):
        print(f"reference tidak ada: {args.reference}", file=sys.stderr)
        return 1

    from chatterbox.tts import ChatterboxTTS

    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"device: {device}; memuat model ...", flush=True)
    model = ChatterboxTTS.from_pretrained(device=device)

    print(f"generate: {args.text!r}", flush=True)
    wav = model.generate(
        args.text,
        audio_prompt_path=args.reference,
        exaggeration=args.exaggeration,
        cfg_weight=args.cfg_weight,
    )

    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    if args.output.lower().endswith(".mp3"):
        tmp_wav = args.output + ".tmp.wav"
        torchaudio.save(tmp_wav, wav, model.sr)
        os.system(
            f'ffmpeg -y -v error -i "{tmp_wav}" -codec:a libmp3lame -q:a 3 '
            f'"{args.output}"'
        )
        os.remove(tmp_wav)
    else:
        torchaudio.save(args.output, wav, model.sr)

    print(f"tersimpan: {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
