# Batasan dan tindakan lanjutan

## 1. Pengujian perangkat fisik belum dilakukan

Lingkungan ini tidak memiliki HP Android, ESP32, 12 piezo, ampli, atau koneksi USB OTG fisik. Yang sudah diuji:

- kompilasi Android dan unit test (17 tes),
- test protokol dan trigger firmware,
- pemeriksaan sinkronisasi pin/baud/protokol,
- validasi manifest/package/version APK,
- verifikasi checksum dan signature AAB/APK.

Yang **wajib** diuji sebelum rilis:

- instalasi APK di Android 8–15,
- izin USB dan koneksi ESP32,
- audio via jack headphone ke ampli,
- latency dan kestabilan trigger 12 pad,
- MIDI USB/Bluetooth,
- update APK dan verifikasi SHA-256,
- berbagai ukuran layar landscape.

## 2. Screenshot Play Store adalah mockup

`03_PLAY_STORE/screenshots/` dibuat dari aset visual aplikasi (ikon, kit drum, frame LCD, knob). Ini bukan capture perangkat. Google Play meminta screenshot yang mewakili aplikasi; ganti dengan capture perangkat nyata sebelum unggah.

## 3. Ilustrasi Play Console

`07_TUTORIAL_PUBLIKASI/images/console-*.png` adalah ilustrasi alur dan field, bukan screenshot akun. Tampilan Google Play Console berubah dari waktu ke waktu. Ikuti label dan field yang dijelaskan di tutorial, bukan posisi piksel ilustrasi.

## 4. Privacy policy URL belum aktif

Halaman privacy policy tersedia di `08_WEBSITE/privacy-policy.html`. URL yang direkomendasikan: `https://kdsmedia.github.io/ALTODRUM/privacy-policy.html`. URL ini baru berfungsi setelah GitHub Pages/hosting diaktifkan oleh pemilik repo. Google Play memerlukan URL publik yang dapat diakses tanpa login.

## 5. Keystore tidak disertakan

Keystore produksi dan password tidak boleh berada di paket publik. Build CI menggunakan GitHub Secrets `KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD`. Backup keystore harus dilakukan terpisah di tempat aman.

## 6. `REQUEST_INSTALL_PACKAGES`

Aplikasi memakai izin ini untuk memasang APK pembaruan yang diunduh dari GitHub setelah verifikasi SHA-256. Google Play dapat meminta penjelasan/declaration. Jika kebijakan menolak self-update, hapus alur unduh APK dan arahkan pembaruan ke Play Store.

## 7. Tidak ada server/database aplikasi

Tidak ada backend, login, database server, atau cloud sync. Pembaruan memakai file statis `version.json` di GitHub. Tidak ada data pengguna yang disimpan di server ALTOMEDIA.
