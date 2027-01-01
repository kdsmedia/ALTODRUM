# PAKET RILIS APLIKASI — AltoDrum 0.1.91

Paket ini disiapkan untuk publikasi, distribusi, dokumentasi, promosi, dan pemeliharaan aplikasi **AltoDrum** dari **ALTOMEDIA INDONESIA**.

- **Tanggal paket:** 31 Desember 2026
- **Versi aplikasi:** 0.1.91 (version code 91)
- **Package / application ID:** `com.altomedia.altodrum`
- **APK:** `02_BUILD/AltoDrum-0.1.91.apk`
- **AAB:** `02_BUILD/AltoDrum-0.1.91.aab`
- **Firmware ESP32:** `02_BUILD/AltoDrum-esp32-firmware-0.1.91.bin`
- **Sumber:** `01_SOURCE_CODE/ALTODRUM/` dan `01_SOURCE_CODE/ALTODRUM-source-0.1.91.zip`

## Mulai dari sini

1. Baca `STATUS_KELENGKAPAN.md` untuk status setiap persyaratan dan batasan yang masih perlu tindakan.
2. Untuk memasang APK, baca `00_START_HERE/QUICK_START.md`.
3. Untuk publikasi Play Store, buka `07_TUTORIAL_PUBLIKASI/TUTORIAL_PUBLIKASI_GOOGLE_PLAY.pdf`.
4. Untuk website/blog, buka `08_WEBSITE/index.html`.
5. Untuk build ulang, buka `01_SOURCE_CODE/ALTODRUM/BUILD_INSTRUCTIONS.md`.
6. Untuk signing dan Play App Signing, buka `02_BUILD/SIGNING.md`.

## Fakta penting

- Aplikasi adalah modul suara drum elektronik Android yang menerima trigger dari ESP32 lewat USB OTG.
- Audio **tidak lewat USB**. Audio keluar dari jack headphone HP ke ampli/speaker aktif.
- Tidak ada akun, iklan, analytics, atau server aplikasi. Pengaturan disimpan lokal di `SharedPreferences`.
- Pembaruan memakai `version.json` di GitHub; aplikasi membuka Play Store/browser, pengguna memasang manual.
- Build APK/AAB 0.1.91 dibuat oleh GitHub Actions dan sudah ditandatangani. Sertifikat APK v2 dan AAB diverifikasi.

## Batas penting paket ini

- **Belum diuji pada HP/ESP32 fisik** di lingkungan pembuatan paket. Uji instalasi, USB OTG, audio, dan MIDI pada perangkat nyata sebelum rilis publik.
- Screenshot di `03_PLAY_STORE/screenshots/` adalah **mockup visual berbasis aset aplikasi**, bukan capture perangkat. Ganti dengan screenshot perangkat nyata untuk Play Store.
- Ilustrasi Play Console adalah **ilustrasi**, bukan screenshot akun Google Play Console. Tampilan aktual dapat berubah.
- URL privacy policy harus diaktifkan di hosting. Paket menyediakan halaman HTML siap unggah; lihat `08_WEBSITE/WEBSITE_DEPLOY.md`.
- **Keystore dan password tidak disertakan** di paket publik. Kunci disimpan di GitHub Secrets dan harus dibackup terpisah di tempat aman.
- `AAB` tidak dapat dipasang langsung ke HP; gunakan APK untuk pengujian manual atau unggah AAB ke Play Console.

## Checksum utama

| Berkas | SHA-256 |
|---|---|
| APK | `857249e42357bc00694df1c203941540f108d1ed6de36423e51e9adb6e375a1f` |
| AAB | `0fd54ff26ee27c3711048d022b1a96d89da59186f4c1fcc079e929fe438d91b6` |
| Firmware | `da053c7f12200bc528c025bc32c4ef945d2d50512fa4f52c3c79573f3915f54d` |

Checksum lengkap ada di `02_BUILD/CHECKSUMS.sha256`.
