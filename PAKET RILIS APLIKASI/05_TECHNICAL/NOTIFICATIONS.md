# Notifikasi

## Jenis

- Notifikasi pembaruan lokal saat `version.json` lebih baru.
- Channel: `update`, importance default.
- Ikon: `android.R.drawable.stat_sys_download_done`.

## Izin

- Android 13+: `POST_NOTIFICATIONS`.
- Jika ditolak, notifikasi tidak tampil; dialog update tetap bisa muncul saat aplikasi dibuka.

## Bukan push notification

- Tidak ada FCM, OneSignal, atau push server.
- Tidak ada token perangkat.
- Pemeriksaan update dilakukan lokal setiap 6 jam saat aplikasi berjalan dan saat manual.

## Catatan Play

- Data safety: tidak ada token push yang dikumpulkan.
- Notification permission harus dijelaskan di listing jika relevan.
