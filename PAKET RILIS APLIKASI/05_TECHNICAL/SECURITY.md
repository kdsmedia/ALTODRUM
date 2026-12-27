# Keamanan

## Prinsip

- Tidak ada akun/password di aplikasi.
- Tidak ada analytics/ads SDK.
- Tidak ada data pengguna yang dikirim ke server ALTOMEDIA.
- Update APK memakai HTTPS dan verifikasi SHA-256.
- URL APK dibatasi harus diawali base URL GitHub yang diizinkan.
- Package APK diverifikasi sebelum instalasi.

## Permission berisiko

- `REQUEST_INSTALL_PACKAGES`: hanya untuk update resmi; pengguna harus mengaktifkan izin sumber tidak dikenal.
- `BLUETOOTH_SCAN`/`CONNECT`: hanya saat MIDI Studio Bluetooth digunakan.
- `ACCESS_FINE_LOCATION` maxSdk30: hanya untuk scan BLE lama; tidak untuk lokasi.

## Hardware

- Piezo menghasilkan transient tinggi; wajib 10k seri, 1M bleeder, BAT54S/TVS.
- Jangan beri 5V ke GPIO ESP32.
- Jangan sambung piezo langsung ke GPIO.
- Jangan mencampur ground audio/ampli sembarangan; hindari ground loop.

## Supply chain

- Dependensi: `usb-serial-for-android 3.8.1`, `androidx.core 1.15.0`, JUnit 4.13.2.
- CI build dari source repo; artifact di-commit.
- Jangan commit keystore/password/token.

## Batasan

- APK v2 signed; tidak ada v1 (minSdk 26).
- Sertifikat upload key self-signed; normal untuk upload key.
- Uji keamanan perangkat fisik dan Play Console belum dilakukan.
