# Permissions declaration

## `REQUEST_INSTALL_PACKAGES`

**Digunakan?** Tidak.

Aplikasi tidak meminta izin pemasangan paket. Pembaruan dibuka melalui Play Store atau browser; pengguna memasang APK secara manual. Tidak ada deklarasi `REQUEST_INSTALL_PACKAGES` yang diperlukan.

## `BLUETOOTH_SCAN`

- `neverForLocation`.
- Hanya saat pengguna mengaktifkan MIDI Bluetooth.
- Tidak untuk lokasi/iklan.

## `BLUETOOTH_CONNECT`

- Hanya untuk MIDI Bluetooth.

## `ACCESS_FINE_LOCATION` (maxSdkVersion 30)

- Hanya untuk scan BLE pada Android 11 ke bawah.
- Tidak disimpan/dikirim.

## `POST_NOTIFICATIONS`

- Tidak diminta.
- Tidak ada notifikasi lokal/push/FCM.

## `INTERNET`

- Cek `version.json` dan membuka tautan unduhan HTTPS.

## USB host

- `android.hardware.usb.host` required=true; fitur inti.

## Catatan

Tidak ada izin kamera, mikrofon, kontak, SMS, telepon, atau penyimpanan luas.
