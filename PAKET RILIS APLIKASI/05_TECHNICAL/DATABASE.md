# Database

## Aplikasi Android

Tidak ada database relasional. Data disimpan di `SharedPreferences("alto")`; lihat `DATA_STORAGE.md`.

## Firmware

Tidak ada database/flash storage aplikasi. Firmware hanya menyimpan state di RAM (trigger, seq, status timer).

## Server

Tidak ada database server.

## Backup

Karena tidak ada database, backup database tidak berlaku. Yang perlu dibackup:

- source code,
- aset,
- konfigurasi build,
- keystore (terpisah, aman),
- metadata rilis (`version.json`, `release.json`, changelog).
