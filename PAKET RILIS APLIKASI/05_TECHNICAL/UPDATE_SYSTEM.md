# Sistem pembaruan aplikasi

## Alur

1. `Updater.check()` memanggil `version.json` HTTPS.
2. Validasi `apk_url` harus diawali `https://`.
3. Bandingkan `version_code` dengan versi terpasang.
4. Jika lebih baru, tampilkan dialog + changelog.
5. Tombol **Buka Play Store** membuka halaman Play; tombol **Unduh APK** membuka browser.
6. Pengguna mengunduh dan memasang APK secara manual.
7. Aplikasi tidak meminta `REQUEST_INSTALL_PACKAGES` dan tidak menjalankan pemasang.

## File metadata

- `ALTOMEDIA/version.json` — metadata utama.
- `ALTOMEDIA/update.json` — kompatibilitas versi lama.
- `ALTOMEDIA/apk/AltoDrum.apk` — APK.
- `ALTOMEDIA/release.json` — minimum version/mandatory.

## Keamanan

- HTTPS.
- URL HTTPS allowlist.
- Tidak ada unduhan/pemasangan otomatis dari aplikasi.
- Pengguna memverifikasi sumber sebelum memasang APK.

## Risiko

- Jika hosting GitHub berubah, `BASE` harus diperbarui.
- Jangan memakai APK dari sumber tidak resmi.
