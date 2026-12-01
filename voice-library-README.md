# Voice Library — database suara kita

Tiap suara = satu folder berisi file referensi audio + metadata.
Dipakai buat voice cloning (Chatterbox TTS, zero-shot): teks apa pun bisa
dibacakan dengan suara referensi ini.

## Format per suara
- `reference.wav` — sampel suara bersih, SATU orang bicara sendiri, tanpa
  musik / noise / suara lain. Ideal 10–30 detik (minimal ~6 detik).
  Format: WAV 16-bit, mono, 22050 Hz (Chatterbox native) atau 44100 Hz.
- `meta.json` — {"name": "...", "source": "URL atau file asal", "language": "en/id", "notes": "..."}

## Cara menambah suara baru
1. Kirim video / audio ke Muse, atau taruh file di `_incoming/`.
2. Ekstrak audio (ffmpeg), potong bagian bersih 10–30 detik.
3. Simpan sebagai `reference.wav` + `meta.json` di folder nama orangnya.
4. Tes kloning dengan satu kalimat, simpan hasilnya sebagai `sample.mp3`.

## Suara yang sudah ada
- (belum ada — Liam Neeson sedang disiapkan)
