# Arsitektur sistem

## Alur utama

```
Piezo pad
  → rangkaian proteksi (10k seri, 1M bleeder, BAT54S/TVS)
  → ADC ESP32 12-bit
  → firmware trigger (threshold + peak window + mask)
  → paket USB serial 12 byte, 921600 baud
  → USB OTG HP
  → Android UsbSerial + PacketParser
  → Audio.play (thread serial)
  → AudioTrack low-latency
  → jack headphone HP
  → ampli / speaker aktif
```

## Pembagian tugas

| Komponen | Tugas |
|---|---|
| ESP32 | Membaca 12 piezo, mendeteksi puncak, mengirim HIT/STATUS. Tidak memutar audio. |
| Android | Menerima trigger, memetakan velocity, memutar sampel, UI, mixer, trigger setup, MIDI Studio, update. |
| Ampli/speaker | Menerima audio analog dari jack headphone. Tidak dikontrol aplikasi. |

## Penting

- USB hanya untuk trigger serial dan daya ESP32. **Audio tidak lewat USB.**
- Tidak ada server aplikasi, login, cloud sync, atau database server.
- Tidak ada iklan/analytics SDK.
- Pengaturan disimpan lokal di `SharedPreferences("alto")`.
- Firmware tidak menyalakan WiFi/Bluetooth karena pin ADC2 dipakai untuk 6 input.
