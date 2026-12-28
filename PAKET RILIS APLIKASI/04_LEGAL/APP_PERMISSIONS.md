# Informasi izin aplikasi

Aplikasi: AltoDrum 0.1.87 (`com.altomedia.altodrum`)

| Izin | Mengapa | Kapan | Data |
|---|---|---|---|
| `INTERNET` | Cek/unduh update GitHub | Saat cek update | IP dikirim ke GitHub |
| `REQUEST_INSTALL_PACKAGES` | Pasang APK update | Saat pengguna menekan Pasang | APK lokal |
| `POST_NOTIFICATIONS` | Notifikasi update | Android 13+ | Lokal |
| `BLUETOOTH_SCAN` | Scan MIDI BLE | Saat MIDI BT | Lokal |
| `BLUETOOTH_CONNECT` | Hubungkan MIDI BLE | Saat MIDI BT | Lokal |
| `BLUETOOTH`/`BLUETOOTH_ADMIN` | MIDI BT Android ≤11 | Saat MIDI BT | Lokal |
| `ACCESS_FINE_LOCATION` | Scan BLE Android ≤11 | Saat MIDI BT | Tidak disimpan |
| USB host feature | ESP32 trigger | Saat colok USB | Lokal |
| MIDI feature | MIDI API | Opsional | Lokal |

## Tidak diminta

Kamera, mikrofon, kontak, SMS, telepon, penyimpanan luas, lokasi untuk iklan.

## Penjelasan izin sensitif

- **REQUEST_INSTALL_PACKAGES**: hanya untuk update resmi dari GitHub setelah verifikasi SHA-256; pengguna tetap mengonfirmasi instalasi.
- **BLUETOOTH_SCAN**: `neverForLocation`; tidak digunakan untuk lokasi.
- **ACCESS_FINE_LOCATION**: hanya Android ≤11 untuk scan BLE; tidak untuk lokasi.
