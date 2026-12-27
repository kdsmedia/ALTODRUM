# Kebijakan Privasi — AltoDrum

**Berlaku efektif:** 27 Desember 2026  
**Pengendali data:** ALTOMEDIA INDONESIA  
**Aplikasi:** AltoDrum (`com.altomedia.altodrum`), versi 0.1.85  
**Kontak privasi:** altomediaindonesia@gmail.com  
**URL publik:** https://kdsmedia.github.io/ALTODRUM/privacy-policy.html

## 1. Ringkasan

AltoDrum adalah aplikasi drum elektronik Android yang menerima trigger dari perangkat ESP32 rakitan melalui USB OTG. Aplikasi **tidak membuat akun**, **tidak menampilkan iklan**, **tidak memakai analytics**, dan **tidak mengirim data pribadi ke server ALTOMEDIA**.

Kami tidak menjual, menyewakan, atau membagikan data pribadi kepada pihak ketiga untuk pemasaran.

## 2. Data yang tidak kami kumpulkan

Kami tidak mengumpulkan:

- nama, email, nomor telepon, atau alamat;
- kontak, SMS, riwayat panggilan;
- foto, video, atau mikrofon;
- lokasi presisi untuk fitur lokasi;
- data kesehatan;
- riwayat penelusuran;
- ID iklan;
- data pembayaran;
- data akun Google.

## 3. Data yang diproses di perangkat

Aplikasi menyimpan pengaturan secara lokal di `SharedPreferences("alto")`:

- kit aktif, volume per pad, master/drum/reverb/delay;
- threshold, ceiling, sensitivity, curve, min/max velocity;
- pengaturan MIDI (out/in, channel, clock, BPM, note, velocity curve);
- nama/alamat MAC perangkat Bluetooth MIDI terakhir, jika pengguna memilih Bluetooth MIDI;
- status power dan preferensi tampilan.

Data ini **tidak dikirim** ke ALTOMEDIA. Data dapat dihapus dengan:

`Settings → Apps → AltoDrum → Storage → Clear data`

atau dengan uninstal aplikasi.

## 4. USB dan perangkat ESP32

Aplikasi meminta izin USB untuk membuka port serial ESP32. Data yang dibaca adalah paket trigger biner (12 byte) dan status firmware. Aplikasi juga dapat mengirim/menerima MIDI ke perangkat MIDI USB jika MIDI Studio diaktifkan.

Data USB/MIDI diproses secara lokal dan tidak dikirim ke server ALTOMEDIA.

## 5. Bluetooth MIDI

Jika pengguna mengaktifkan MIDI Bluetooth, aplikasi dapat memindai dan menyambung perangkat MIDI Bluetooth. Pada Android 12+, izin `BLUETOOTH_SCAN` dan `BLUETOOTH_CONNECT` digunakan. Pada Android 11 ke bawah, pemindaian BLE memerlukan `ACCESS_FINE_LOCATION`; aplikasi tidak menggunakan lokasi untuk keperluan lain.

Alamat MAC perangkat MIDI terakhir dapat disimpan lokal untuk menyambung ulang. Data ini tidak dikirim ke ALTOMEDIA.

## 6. Internet dan pembaruan

Aplikasi memakai `INTERNET` untuk:

- memeriksa `version.json` di GitHub;
- mengunduh APK pembaruan dari URL GitHub yang diizinkan;
- memverifikasi SHA-256 sebelum pemasangan.

Permintaan HTTPS tersebut mengirim alamat IP dan user-agent standar ke GitHub. GitHub adalah pihak ketiga independen dan dapat mencatat akses sesuai [Kebijakan Privasi GitHub](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement). ALTOMEDIA tidak menerima atau menyimpan log tersebut.

Aplikasi tidak memakai Firebase, crash reporting, analytics, atau server API ALTOMEDIA.

## 7. Email, Play Store, dan tautan eksternal

Tombol **Hubungi Admin** membuka aplikasi email. Tombol **Beri Rating** membuka Google Play Store. Email/Play Store memiliki kebijakan privasi masing-masing. Kami hanya menerima informasi yang pengguna kirim secara sukarela melalui email dukungan.

## 8. Anak-anak

Aplikasi tidak dirancang untuk anak di bawah 13 tahun. Aplikasi tidak mengumpulkan data pribadi dan tidak menampilkan iklan. Orang tua/wali harus mendampingi penggunaan perangkat keras dan audio.

## 9. Keamanan

- Update APK diverifikasi SHA-256 dan package name.
- URL APK dibatasi pada host GitHub yang diizinkan.
- Tidak ada password/akun di aplikasi.
- Tidak ada keystore/password di aplikasi.
- Data pengaturan disimpan di penyimpanan privat aplikasi.

Tidak ada sistem yang 100% aman. Laporkan masalah keamanan ke altomediaindonesia@gmail.com.

## 10. Perubahan kebijakan

Kebijakan dapat diperbarui jika fitur/data berubah. Versi baru akan diberi tanggal efektif baru dan dipublikasikan di URL ini. Perubahan material akan diumumkan melalui catatan rilis.

## 11. Kontak

ALTOMEDIA INDONESIA  
Email: altomediaindonesia@gmail.com  
Lokasi: Karawang, Jawa Barat, Indonesia

## Ringkasan Bahasa Inggris

AltoDrum does not create accounts, show ads, use analytics, or send personal data to ALTOMEDIA servers. Settings are stored locally. Internet is used only to check/download updates from GitHub over HTTPS; GitHub may log IP addresses under its own policy. USB/Bluetooth MIDI data stays on the device. Clear app data or uninstall to delete local data. Contact: altomediaindonesia@gmail.com.
