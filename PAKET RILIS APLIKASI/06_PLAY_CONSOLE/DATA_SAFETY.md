# Data safety

## Ringkasan

Aplikasi **tidak mengumpulkan atau membagikan data pengguna** ke ALTOMEDIA. Tidak ada akun, analytics, iklan, atau crash reporting.

## Jawaban utama

| Pertanyaan | Jawaban |
|---|---|
| Apakah aplikasi mengumpulkan data? | **Tidak** |
| Apakah aplikasi membagikan data? | **Tidak** |
| Apakah data dienkripsi saat transit? | Tidak berlaku untuk data yang dikumpulkan; update memakai HTTPS |
| Apakah pengguna dapat meminta penghapusan? | **Ya** — clear data/uninstall; tidak ada data server |
| Apakah aplikasi memakai cookie? | Tidak |
| Apakah aplikasi memakai ID iklan? | Tidak |
| Apakah aplikasi memakai analytics? | Tidak |
| Apakah aplikasi memakai crash reporting? | Tidak |

## Data lokal (tidak dianggap “collected” oleh developer)

- pengaturan kit/mixer/trigger/MIDI;
- MAC MIDI Bluetooth terakhir;
- cache video;
- APK update.

Data ini tidak dikirim ke ALTOMEDIA.

## Pihak ketiga

- GitHub: hosting update; dapat mencatat IP.
- Google Play: distribusi/rating.
- Email: hanya jika pengguna menghubungi.

## Penjelasan untuk reviewer

- Tidak ada login.
- Tidak ada iklan.
- Tidak ada layanan analytics.
- Izin Bluetooth/lokasi hanya untuk MIDI BLE.
- Izin instalasi hanya untuk update resmi.

## Catatan

Jika Play Console menanyakan “data collected”, jawab **No** untuk semua kategori. Jika kebijakan internal menganggap IP address yang dikirim ke GitHub sebagai “collection”, konsultasikan dengan reviewer; namun aplikasi tidak menyimpan/menjual data tersebut.
