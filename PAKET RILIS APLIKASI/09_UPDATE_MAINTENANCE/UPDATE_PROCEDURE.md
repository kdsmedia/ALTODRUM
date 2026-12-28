# Prosedur update aplikasi

## 1. Siapkan perubahan

- Buat branch.
- Ubah kode/firmware/dokumentasi.
- Jalankan test:
  ```bash
  gradle -p android-app testDebugUnitTest assembleRelease bundleRelease
  pio run -d esp32-firmware
  python3 tools/check_esp32_sync.py
  g++ -std=c++17 tests/test_protocol.cpp -o /tmp/tp && /tmp/tp
  g++ -std=c++17 tests/test_trigger.cpp -o /tmp/tt && /tmp/tt
  ```
- Uji di HP/ESP32 fisik.

## 2. Naikkan versi

CI memakai `GITHUB_RUN_NUMBER` untuk `versionCode` dan `versionName`. Setiap push ke `main` menghasilkan build baru. Jangan menurunkan nomor.

Untuk build lokal:

```bash
GITHUB_RUN_NUMBER=85 gradle -p android-app assembleRelease bundleRelease
```

## 3. Commit dan push

```bash
git add .
git commit -m "Rilis 0.1.87: ..."
git push origin main
```

## 4. Pantau CI

- Workflow Build harus sukses.
- Artifact APK/AAB/firmware dihasilkan.
- Job publish memperbarui `ALTOMEDIA/apk`, `aab`, `firmware`, `version.json`, `update.json`.

## 5. Verifikasi

- Cek `ALTOMEDIA/version.json` (version_code/name/sha256).
- Download APK, cocokkan SHA-256.
- Install APK.
- Uji update dari versi lama.

## 6. Play Store

- Unggah AAB baru ke Internal testing.
- Uji.
- Promosikan ke Closed/Production.
- Isi release notes.

## 7. Rollback

- Jangan menurunkan versionCode di Play.
- Jika build baru bermasalah, hentikan rollout, perbaiki, naikkan versionCode, unggah lagi.
- Simpan APK/AAB lama di arsip.
