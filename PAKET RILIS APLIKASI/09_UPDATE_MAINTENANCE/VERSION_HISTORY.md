# Version history

| Versi | Build | Tanggal | Ringkasan |
|---|---|---|---|
| 0.1.91 | 91 | 31 Des 2026 | Hapus `REQUEST_INSTALL_PACKAGES`/notifikasi; update lewat Play Store/browser; perbaikan warning lint |
| 0.1.90 | 90 | 31 Des 2026 | Audit penuh: back Android 16, izin Bluetooth, receiver USB, verifikasi signature APK, pemulihan audio |
| 0.1.87 | 87 | 28 Des 2026 | **Target Android 16 (API 36)**, AGP 8.13.2, Gradle 8.13; memperbaiki error Play Console |
| 0.1.86 | 86 | 27 Des 2026 | Artefak CI; masih target API 35, tidak dapat dipakai untuk update Play Store |
| 0.1.85 | 85 | 27 Des 2026 | Artefak CI setelah perbaikan tutorial; target API 35 |
| 0.1.84 | 84 | 27 Des 2026 | Trigger USB langsung di thread serial; buffer audio 192 frame; kick lebih terdengar; tutorial wiring dikoreksi |
| 0.1.83 | 83 | 27 Des 2026 | Kick band-pass 90–300 Hz, body/punch/click, level +30% |
| 0.1.82 | 82 | 27 Des 2026 | Volume output 4× + soft limiter |
| 0.1.81 | 81 | 27 Des 2026 | Kick lebih bass, tidak snare-like |
| 0.1.80 | 80 | 27 Des 2026 | FullScreenVideoView; splash video memenuhi layar |
| 0.1.79 | 79 | 27 Des 2026 | Kembali ke VideoView + z-order on top |
| 0.1.78 | 78 | 27 Des 2026 | Splash video intro |
| 0.1.77 | 77 | 27 Des 2026 | Pengaturan/power/knob |
| 0.1.76 | 76 | 27 Des 2026 | MIDI Studio, panel, tutorial |

> Riwayat lengkap ada di `ALTOMEDIA/changelog.txt` dan riwayat Git. Tabel ini hanya merangkum build yang relevan dengan paket 0.1.91.

## Status rilis

- 0.1.91: build CI; tanpa izin pemasangan, update Play Store/browser; APK/AAB siap.
- 0.1.87: targetSdk 36; build Play Console sebelumnya.
- 0.1.86/0.1.85: target API 35; **jangan dipakai** untuk update Play Store.
- Uji perangkat fisik: belum.
- Play Store: unggah AAB 0.1.91.
