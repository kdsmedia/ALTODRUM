# Security Information

## 1. Update

- HTTPS ke `raw.githubusercontent.com`.
- Allowlist URL APK.
- Verifikasi SHA-256.
- Verifikasi package name.
- Pengguna mengonfirmasi instalasi.

## 2. Data

- Tidak ada akun/password.
- Tidak ada analytics/ads.
- Pengaturan lokal di penyimpanan privat aplikasi.
- Tidak ada server data ALTOMEDIA.

## 3. Permission

- Minimal sesuai fitur.
- Bluetooth/lokasi hanya untuk MIDI BT.
- `REQUEST_INSTALL_PACKAGES` hanya untuk update.

## 4. Hardware

- Proteksi piezo wajib.
- Jangan 5V ke GPIO.
- Hindari ground loop.
- Uji dengan volume rendah.

## 5. Supply chain

- Dependensi sedikit: usb-serial-for-android, AndroidX Core, JUnit.
- Build CI dari source.
- Jangan commit keystore/token.

## 6. Pelaporan

Laporkan kerentanan ke altomediaindonesia@gmail.com dengan:

- versi aplikasi;
- langkah reproduksi;
- dampak;
- bukti (tanpa data pribadi orang lain).

Kami akan meninjau dan menindaklanjuti secara wajar.

## 7. Batasan

Tidak ada audit keamanan pihak ketiga. Uji perangkat fisik dan Play Console belum dilakukan.
