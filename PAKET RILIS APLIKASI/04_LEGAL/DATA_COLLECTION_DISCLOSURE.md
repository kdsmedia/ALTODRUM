# Data Collection Disclosure

**Aplikasi:** AltoDrum 0.1.85 (`com.altomedia.altodrum`)  
**Tanggal:** 27 Desember 2026

## Ringkasan

Aplikasi **tidak mengumpulkan data pribadi** ke server ALTOMEDIA. Tidak ada akun, iklan, analytics, atau crash reporting.

## Tabel data

| Data | Dikumpulkan? | Disimpan di mana | Dikirim ke siapa | Tujuan |
|---|---|---|---|---|
| Nama/email/telepon | Tidak | — | — | — |
| Kontak/SMS | Tidak | — | — | — |
| Foto/mikrofon | Tidak | — | — | — |
| Lokasi | Tidak untuk fitur lokasi | — | — | Izin lama hanya untuk scan BLE Android ≤11 |
| Pengaturan drum | Ya, lokal | `SharedPreferences` | Tidak dikirim | Menyimpan preferensi |
| MAC MIDI BT terakhir | Ya, lokal | `SharedPreferences` | Tidak dikirim | Reconnect perangkat |
| Trigger USB | Diproses lokal | Memori | Tidak dikirim | Memicu audio |
| MIDI USB/BT | Diproses lokal | Memori | Tidak dikirim | MIDI out/in |
| Alamat IP saat update | Tidak disimpan ALTOMEDIA | Log GitHub | GitHub | Update APK |
| Email dukungan | Hanya jika Anda kirim | Email admin | Admin | Dukungan |

## Pihak ketiga

- **GitHub** — hosting `version.json`/APK; log akses sesuai kebijakan GitHub.
- **Google Play** — distribusi/rating; kebijakan Google.
- **Penyedia email** — jika pengguna mengirim email.

## Tidak ada

- Penjualan data.
- Iklan bertarget.
- Profiling.
- Data biometrik.
- Data pembayaran.

## Kontak

altomediaindonesia@gmail.com
