# Release notes — AltoDrum 0.1.85

## Yang baru

- Trigger USB OTG diproses langsung di thread serial; audio tidak menunggu UI.
- Buffer audio 192 frame; latency lebih rendah.
- Kick lebih terdengar di speaker HP: band-pass 90–300 Hz, body 100–180 Hz, punch, click pendek, level +30%.
- Output drum lebih keras dengan makeup gain 4× + soft limiter.
- Splash video 5 detik memenuhi layar.
- MIDI Studio USB/Bluetooth, program change, clock, velocity curve.
- Tutorial wiring ESP32/piezo diperbarui.

## Perbaikan

- Mengurangi delay audio akibat hop UI thread.
- Mengurangi risiko race pada `Audio.play()`.
- Kick tidak lagi didominasi sub-bass yang tidak reproducible di speaker HP.
- Tutorial: polaritas piezo, BAT54S, clamp, dan pembagi tegangan dikoreksi.

## Persyaratan

- Android 8.0+.
- USB OTG + kabel data.
- ESP32 firmware v2.
- Jack headphone + ampli/speaker untuk audio.

## Catatan

- Uji perangkat fisik masih diperlukan.
- Tidak ada iklan/akun/analytics.
- Audio tidak lewat USB.

## Checksum

- APK SHA-256: `e6ef934e62ea930152f2a34c7d4482873f3722390a71345dfe119a8ec0f1eaf9`
- AAB SHA-256: `a4e320204b1a6429c2a5322c86163e23d0694de98f0bcb77029552869b4db6a5`
