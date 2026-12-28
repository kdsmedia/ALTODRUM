# Notifikasi pembaruan

## In-app

- `Updater.check()` saat aplikasi dibuka dan setiap 6 jam.
- Manual: PENGATURAN → Periksa Pembaruan.
- Dialog menampilkan versi, tanggal, changelog, tombol Unduh/Nanti.
- Jika `mandatory`/di bawah minimum, tombol Nanti tidak ditampilkan.

## Android notification

- Channel `update`.
- Ikon download.
- Izin `POST_NOTIFICATIONS` Android 13+.
- Bukan push notification; tidak ada token/FCM.

## Metadata

`ALTOMEDIA/version.json`:

```json
{
  "version_code": 84,
  "version_name": "0.1.87",
  "minimum_version_code": 1,
  "mandatory": false,
  "apk_url": "https://raw.githubusercontent.com/.../AltoDrum.apk",
  "sha256": "...",
  "changelog": ["..."]
}
```

## Uji

- Ubah version_code lebih tinggi di server uji.
- Pastikan dialog muncul.
- Unduh, verifikasi SHA, install.
- Pastikan package name cocok.
