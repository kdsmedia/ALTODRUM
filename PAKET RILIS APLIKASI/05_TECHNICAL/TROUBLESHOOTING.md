# Troubleshooting teknis

## ESP32 tidak ditemukan

- Kabel harus kabel data, bukan charger-only.
- Aktifkan OTG di HP.
- Cek driver USB serial (CP210x/CH340).
- Coba OTG hub berdaya.
- Cek port USB ESP32.

## Terhubung tetapi tidak ada pukulan

- Firmware v2 terpasang?
- Baud 921600?
- Pin sesuai tabel?
- Piezo menghasilkan sinyal? Ukur AC/oscilloscope.
- 1M/10k/dioda benar?
- Threshold firmware tidak terlalu tinggi?

## Pukulan palsu

- Pasang 1M di semua input kosong.
- Kabel pendek/twisted/shielded.
- Perbaiki grounding.
- Naikkan threshold firmware.
- Jauhkan dari dimmer/motor/charger murah.

## Double-hit

- Naikkan `mask_us` 40000–60000.
- Tambah busa/damping.
- Pastikan piezo tidak memantul.

## Velocity selalu kecil/127

- Kecil: turunkan ceiling, naikkan sensitivity, cek mounting/polaritas.
- 127: naikkan ceiling, turunkan sensitivity, cek clamp/pembagi.

## ADC2 tidak membaca

- WiFi/BT harus mati.
- Jangan menambahkan `WiFi.begin()`/`btStart()`.
- Pindahkan sensor ke ADC1 jika perlu.

## Audio kecil

- Volume media HP.
- MIXER per pad.
- MASTER/DRUM VOL.
- Speaker HP tidak mampu sub-bass; kick sudah diberi midrange.
- Gunakan headphone/ampli.

## Update gagal

- Internet.
- Izin sumber tidak dikenal.
- SHA-256/APK URL.
- GitHub raw dapat diakses.
- Jangan pasang APK dari sumber tidak resmi.
