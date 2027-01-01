# Release notes — AltoDrum 0.1.91

## Yang baru

- `REQUEST_INSTALL_PACKAGES` dan `POST_NOTIFICATIONS` dihapus.
- Pembaruan dibuka melalui Play Store atau browser; pengguna memasang APK manual.
- Tidak ada FileProvider, unduhan APK otomatis, atau pemasangan dari dalam aplikasi.

## Perbaikan sebelumnya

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

- APK SHA-256: `52b88518922c6a50f219dd3bce7195c155f0ea5b9ff0ef88879ce8a53541eb4b`
- AAB SHA-256: `d88b32cab0e4516ff72b2b3684606e656696e15201e7fe0c9c429a832d0e37fe`
