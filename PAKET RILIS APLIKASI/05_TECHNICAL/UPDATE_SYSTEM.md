# Sistem pembaruan aplikasi

## Alur

1. `Updater.check()` memanggil `version.json` HTTPS.
2. Validasi `apk_url` harus diawali `https://raw.githubusercontent.com/kdsmedia/ALTODRUM/main/ALTOMEDIA/`.
3. Bandingkan `version_code` dengan versi terpasang.
4. Jika lebih baru, tampilkan dialog + changelog.
5. Unduh APK ke `getExternalFilesDir(DOWNLOADS)`.
6. Verifikasi SHA-256 dan package name.
7. Buka pemasang Android (butuh izin sumber tidak dikenal).
8. Pengguna mengonfirmasi instalasi.

## File metadata

- `ALTOMEDIA/version.json` — metadata utama.
- `ALTOMEDIA/update.json` — kompatibilitas versi lama.
- `ALTOMEDIA/apk/AltoDrum.apk` — APK.
- `ALTOMEDIA/release.json` — minimum version/mandatory.

## Keamanan

- HTTPS.
- SHA-256.
- Package name check.
- URL allowlist.
- Tidak ada auto-install tanpa konfirmasi pengguna.

## Risiko

- `REQUEST_INSTALL_PACKAGES` dapat ditinjau Google Play.
- Jika hosting GitHub berubah, `BASE` harus diperbarui.
- Jangan memakai APK dari sumber tidak resmi.
