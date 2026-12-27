# Backup database

Aplikasi **tidak memakai database**. Data lokal ada di `SharedPreferences("alto")` dan cache/APK.

## Yang perlu dibackup

- Source code.
- Aset audio/gambar.
- Konfigurasi build.
- Metadata rilis.
- Keystore (terpisah, aman).

## Tidak ada

- SQL dump.
- Server database.
- Cloud backup pengguna.

## Reset data

`Settings → Apps → AltoDrum → Storage → Clear data`.
