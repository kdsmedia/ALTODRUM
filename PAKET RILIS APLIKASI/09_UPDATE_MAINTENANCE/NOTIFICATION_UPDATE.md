# Pemberitahuan pembaruan

## In-app

- `Updater.check()` saat aplikasi dibuka dan manual dari PENGATURAN.
- Dialog menampilkan versi, tanggal, changelog, dan tombol Play Store/Unduh APK/Nanti.
- Jika `mandatory`/di bawah minimum, tombol Nanti tidak ditampilkan.

## Tanpa notifikasi Android

- Aplikasi tidak meminta `POST_NOTIFICATIONS`.
- Tidak ada channel, push, FCM, atau token perangkat.
- Pengguna membuka aplikasi untuk melihat pembaruan.

## Metadata

`ALTOMEDIA/version.json`:

```json
{
  "version_code": 91,
  "version_name": "0.1.91",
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
- Tekan Buka Play Store atau Unduh APK; browser terbuka.
- Pastikan tidak ada permintaan izin pemasangan dari aplikasi.
