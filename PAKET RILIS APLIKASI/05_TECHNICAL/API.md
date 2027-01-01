# API dan integrasi

## API aplikasi

Aplikasi **tidak** menyediakan REST/GraphQL API publik. Tidak ada backend ALTOMEDIA.

## Integrasi 1 — USB serial ESP32

- Protokol biner v1, 12 byte, 921600 8N1.
- Lihat `05_TECHNICAL/USB_PROTOCOL.md`.
- Arah: ESP32 → Android untuk HIT/STATUS.
- Tidak ada perintah Android → ESP32 pada protokol saat ini.

## Integrasi 2 — update statis GitHub

- `GET https://raw.githubusercontent.com/kdsmedia/ALTODRUM/main/ALTOMEDIA/version.json`
- `GET` APK pada `apk_url` (harus diawali base URL yang sama).
- Verifikasi `version_code` > installed dan URL HTTPS.
- Buka Play Store atau browser; pengguna memasang APK manual.
- Tidak ada autentikasi; file publik.

## Integrasi 3 — Android MIDI API

- MIDI Out/In USB dan Bluetooth.
- Tidak memakai API jaringan.

## Integrasi 4 — email/Play Store

- `mailto:altomediaindonesia@gmail.com`
- `market://details?id=com.altomedia.altodrum`
- Dibuka melalui intent Android; tidak ada data yang dikirim otomatis.
