# Penanganan bug dan crash

## 1. Reproduksi

- Catat versi aplikasi (0.1.90/90), HP, Android, firmware.
- Catat langkah, input, dan hasil.
- Cek apakah terjadi tanpa ESP32.

## 2. Log

```bash
adb logcat -c
adb logcat -s AltoSplash:V AndroidRuntime:E
```

Untuk crash:
```bash
adb logcat -b crash
```

## 3. Klasifikasi

- Blocker: crash saat buka, USB tidak terdeteksi, audio tidak keluar.
- Major: fitur utama gagal.
- Minor: UI/teks.

## 4. Perbaiki

- Buat test regresi jika logika.
- Uji di perangkat.
- Naikkan versionCode.
- Update changelog.

## 5. Pantau Play

- Android vitals: crash/ANR.
- Ulasan.
- Email dukungan.

## 6. Rollback

Hentikan rollout, perbaiki, unggah versionCode baru. Jangan menurunkan versionCode.
