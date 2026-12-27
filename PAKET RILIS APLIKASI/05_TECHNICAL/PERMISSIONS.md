# Permissions dan fitur hardware

Sumber: `android-app/app/src/main/AndroidManifest.xml`.

| Permission / feature | Tujuan | Catatan |
|---|---|---|
| `INTERNET` | Cek update `version.json` dan unduh APK dari GitHub | HTTPS |
| `REQUEST_INSTALL_PACKAGES` | Memasang APK pembaruan setelah SHA-256 cocok | Sensitive; perlu deklarasi Play |
| `POST_NOTIFICATIONS` | Notifikasi pembaruan (Android 13+) | Opsional |
| `BLUETOOTH` (maxSdk 30) | MIDI Bluetooth lama | Hanya saat MIDI BT |
| `BLUETOOTH_ADMIN` (maxSdk 30) | Scan/pair MIDI BT lama | Hanya saat MIDI BT |
| `ACCESS_FINE_LOCATION` (maxSdk 30) | Scan BLE pada Android 11 ke bawah | Tidak dipakai untuk lokasi |
| `BLUETOOTH_SCAN` | Scan MIDI BLE Android 12+ | `neverForLocation` |
| `BLUETOOTH_CONNECT` | Hubungkan MIDI BLE | Hanya saat MIDI BT |
| `android.hardware.usb.host` | USB OTG ESP32 | **required=true** |
| `android.software.midi` | MIDI API | required=false |
| `android.hardware.bluetooth_le` | MIDI BLE | required=false |

## Tidak diminta

- Kamera
- Mikrofon
- Kontak
- Lokasi saat runtime untuk fitur selain scan BLE lama
- Penyimpanan luas / MANAGE_EXTERNAL_STORAGE
- SMS/telepon

## Catatan Play Store

`REQUEST_INSTALL_PACKAGES` dan `BLUETOOTH_SCAN` memerlukan perhatian kebijakan. Aplikasi tidak berfungsi sebagai toko aplikasi; izin instalasi hanya untuk update resmi AltoDrum dari URL GitHub yang diizinkan.
