# PAKET RILIS APLIKASI — AltoDrum 0.1.87

Paket ini disiapkan untuk publikasi, distribusi, dokumentasi, promosi, dan pemeliharaan aplikasi **AltoDrum** dari **ALTOMEDIA INDONESIA**.

- **Tanggal paket:** 28 Desember 2026
- **Versi aplikasi:** 0.1.87 (version code 87)
- **Package / application ID:** `com.altomedia.altodrum`
- **APK:** `02_BUILD/AltoDrum-0.1.87.apk`
- **AAB:** `02_BUILD/AltoDrum-0.1.87.aab`
- **Firmware ESP32:** `02_BUILD/AltoDrum-esp32-firmware-0.1.87.bin`
- **Sumber:** `01_SOURCE_CODE/ALTODRUM/` dan `01_SOURCE_CODE/ALTODRUM-source-0.1.87.zip`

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
- Pembaruan APK memakai `version.json` di GitHub, HTTPS, dan verifikasi SHA-256 sebelum pemasangan.
- Build APK/AAB 0.1.87 dibuat oleh GitHub Actions dan sudah ditandatangani. Sertifikat APK v2 dan AAB diverifikasi.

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
| APK | `52b88518922c6a50f219dd3bce7195c155f0ea5b9ff0ef88879ce8a53541eb4b` |
| AAB | `d88b32cab0e4516ff72b2b3684606e656696e15201e7fe0c9c429a832d0e37fe` |
| Firmware | `2673ce20014e2e22d11a5c1acc386e25ad29547b19aeaa8b56094a575bd191cf` |

Checksum lengkap ada di `02_BUILD/CHECKSUMS.sha256`.
