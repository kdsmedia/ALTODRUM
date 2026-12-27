# Data storage

## SharedPreferences

Nama file: `alto` (`Context.getSharedPreferences("alto", 0)`).

| Key | Isi |
|---|---|
| `kit` | Kit aktif 0–9 |
| `power` | Status power UI |
| `mix0..mix11` | Volume per pad |
| `knob0..knob3` | Master, drum, reverb, delay |
| `trigsens0..11` | Sensitivitas trigger |
| `trigthr0..11` | Threshold aplikasi |
| `trigceil0..11` | Ceiling |
| `trigcurve0..11` | Curve |
| `trigminv0..11`, `trigmaxv0..11` | Min/max velocity |
| `midi*` | Pengaturan MIDI (out/in, channel, clock, BPM, note, curve, device) |
| `midiBtMac` | MAC perangkat Bluetooth MIDI terakhir (lokal) |

## File cache

- `cacheDir/intro.mp4` — salinan video splash untuk pemutaran.
- `getExternalFilesDir(DOWNLOADS)/altodrum-<code>.apk` — APK pembaruan yang diunduh.
- File APK dihapus/diverifikasi sebelum dipasang.

## Tidak ada

- SQLite/Room.
- Database server.
- Cloud sync.
- Akun pengguna.
- Analytics/crash reporting.
- Iklan.

## Penghapusan

Pengguna dapat menghapus data lokal dengan:

`Settings → Apps → AltoDrum → Storage → Clear data`

atau uninstall aplikasi. Tidak ada data server yang perlu dihapus.
