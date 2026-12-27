# Storyboard video promosi (opsional)

Video belum disertakan karena lingkungan paket tidak memiliki perangkat fisik untuk merekam demo. Storyboard ini dapat dipakai saat merekam dengan HP + ESP32.

## Versi 15 detik (YouTube Shorts/Reels)

| Detik | Visual | Teks overlay | Audio |
|---|---|---|---|
| 0–2 | Ikon AltoDrum + feature graphic | “Drum elektronik Android + ESP32” | Beat ringan |
| 2–5 | Tangan memukul kick/snare | “10 kit • 12 pad” | Kick/snare |
| 5–8 | Layar Mixer | “Mixer per pad” | Suara drum |
| 8–11 | Layar Trigger Setup | “Atur velocity” | Pukulan pelan/keras |
| 11–13 | Layar MIDI Studio | “MIDI USB/Bluetooth” | Note MIDI |
| 13–15 | Feature graphic + URL | “Panduan: kdsmedia.github.io/ALTODRUM” | CTA |

## Versi 30 detik

1. 0–3: masalah ruang/volume drum akustik (b-roll singkat).
2. 3–7: ESP32 + piezo + HP; teks “USB untuk trigger, jack untuk audio”.
3. 7–12: Drum Play; 10 kit/12 pad.
4. 12–17: Mixer + Trigger Setup; tunjukkan perubahan velocity.
5. 17–22: MIDI Studio; tampilkan note/clock.
6. 22–26: Update APK + SHA-256 (layar Pengaturan).
7. 26–30: CTA website/email; disclaimer hardware.

## Aturan rekaman

- Rekam layar HP dalam landscape 1920×1080.
- Rekam audio dari ampli/speaker, bukan dari kamera yang terlalu dekat.
- Jangan menampilkan notifikasi/data pribadi.
- Tampilkan wiring yang aman; jangan memperlihatkan 5V ke GPIO.
- Cantumkan “butuh ESP32 + piezo + ampli” di deskripsi.
- Jangan mengklaim latency/kompatibilitas universal.

## Aset yang tersedia

- `og-image-1200x630.png`
- `thumbnail-800x450.png`
- `feature-graphic-1024x500.png`
- Screenshot 1920×1080 di `../screenshots/`
