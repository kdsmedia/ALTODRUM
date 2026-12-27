# Permissions declaration

## `REQUEST_INSTALL_PACKAGES`

**Digunakan?** Ya.

**Tujuan:** memasang APK pembaruan resmi AltoDrum yang diunduh dari GitHub setelah verifikasi SHA-256 dan package name. Pengguna harus mengaktifkan izin “Install unknown apps” dan mengonfirmasi instalasi.

**Bukan:** toko aplikasi, sideloading aplikasi pihak ketiga, atau instalasi otomatis tanpa persetujuan.

**Jika ditolak Play:** hapus alur update APK mandiri dan arahkan pengguna ke Play Store. Perubahan ini memerlukan update aplikasi.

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

- Notifikasi update lokal.
- Tidak ada push/FCM.

## `INTERNET`

- Cek/unduh update GitHub.

## USB host

- `android.hardware.usb.host` required=true; fitur inti.

## Catatan

Sertakan video/screenshot alur update jika Play meminta bukti. Jangan mengklaim izin yang tidak dipakai.
