# Notifikasi

## Status

- Aplikasi **tidak memakai notifikasi Android**.
- Tidak ada izin `POST_NOTIFICATIONS`, channel, FCM, push, atau token perangkat.
- Pembaruan ditampilkan sebagai dialog saat aplikasi dibuka atau saat pengguna memilih Periksa Pembaruan.

## Pemeriksaan pembaruan

- `Updater.check()` membaca `version.json` melalui HTTPS.
- Jika versi baru, dialog menampilkan changelog dan tombol Play Store/Unduh APK/Nanti.
- Pengguna memasang APK manual; aplikasi tidak memasang sendiri.

## Catatan Play

- Data safety: tidak ada token push yang dikumpulkan.
- Tidak ada deklarasi izin notifikasi.
