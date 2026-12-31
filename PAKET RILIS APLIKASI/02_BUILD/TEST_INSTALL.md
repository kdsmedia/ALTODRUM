# Panduan instalasi dan uji build

## APK (manual)

```bash
adb install -r AltoDrum-0.1.90.apk
adb shell dumpsys package com.altomedia.altodrum | grep -E 'versionName|versionCode'
```

Di HP:

1. Aktifkan izin instal dari sumber tidak dikenal untuk aplikasi pemasang.
2. Buka APK → Instal.
3. Buka aplikasi → izinkan USB → hubungkan ESP32.
4. Cek status **Terhubung (USB OTG) • firmware v2**.

## AAB

AAB **tidak** dapat dipasang langsung. Gunakan:

- Play Console → Internal testing → unggah AAB → tambahkan email penguji → install dari link.
- Atau `bundletool` untuk membuat APK set dari AAB (membutuhkan tools tambahan).

## Checklist uji minimum

- [ ] APK terpasang dan versi 0.1.90/90.
- [ ] Splash video 5 detik tampil penuh.
- [ ] Layar drum landscape tampil.
- [ ] USB permission muncul dan status firmware v2.
- [ ] 12 pad memicu suara.
- [ ] Audio keluar dari jack headphone ke ampli.
- [ ] MIXER mengubah volume per pad.
- [ ] TRIGGER SETUP mengubah velocity.
- [ ] MIDI Studio USB/Bluetooth.
- [ ] PENGATURAN, Tentang, Versi, Disclaimer.
- [ ] Periksa Pembaruan.
- [ ] Tidak crash saat rotate/background.

## Catatan lingkungan

Lingkungan pembuatan paket tidak memiliki ADB/HP/ESP32. Langkah di atas belum dijalankan pada perangkat fisik; status ada di `05_TECHNICAL/TESTING_REPORT.md`.
