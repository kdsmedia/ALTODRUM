# Informasi izin aplikasi

Aplikasi: AltoDrum 0.1.91 (`com.altomedia.altodrum`)

| Izin | Mengapa | Kapan | Data |
|---|---|---|---|
| `INTERNET` | Cek update dan membuka tautan unduhan | Saat cek update | IP dikirim ke GitHub |
| `BLUETOOTH_SCAN` | Scan MIDI BLE | Saat MIDI BT | Lokal |
| `BLUETOOTH_CONNECT` | Hubungkan MIDI BLE | Saat MIDI BT | Lokal |
| `BLUETOOTH`/`BLUETOOTH_ADMIN` | MIDI BT Android ≤11 | Saat MIDI BT | Lokal |
| `ACCESS_FINE_LOCATION` | Scan BLE Android ≤11 | Saat MIDI BT | Tidak disimpan |
| USB host feature | ESP32 trigger | Saat colok USB | Lokal |
| MIDI feature | MIDI API | Opsional | Lokal |

## Tidak diminta

Kamera, mikrofon, kontak, SMS, telepon, penyimpanan luas, lokasi untuk iklan, izin pemasangan paket, dan izin notifikasi.

## Penjelasan izin sensitif

- **BLUETOOTH_SCAN**: `neverForLocation`; tidak digunakan untuk lokasi.
- **ACCESS_FINE_LOCATION**: hanya Android ≤11 untuk scan BLE; tidak untuk lokasi.
- **REQUEST_INSTALL_PACKAGES**: tidak diminta; pembaruan melalui Play Store/browser.
