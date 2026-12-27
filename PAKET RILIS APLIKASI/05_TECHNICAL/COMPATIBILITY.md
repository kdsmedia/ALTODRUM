# Kompatibilitas

## Android

| Item | Nilai |
|---|---|
| Minimum | Android 8.0 (API 26) |
| Target | Android 15 (API 35) |
| Orientasi | Landscape |
| ABI | Tidak ada native lib khusus; Java/Kotlin runtime |
| USB host | Wajib untuk trigger ESP32 |
| Jack headphone | Diperlukan untuk output ke ampli |
| Bluetooth MIDI | Opsional |
| USB MIDI | Opsional |

## Perangkat yang disarankan

- HP Android dengan USB OTG dan jack headphone (atau adapter audio).
- ESP32 WROOM-32 DevKit V1.
- 12 piezo + rangkaian proteksi.
- Ampli/speaker aktif.
- OTG hub berdaya jika HP membatasi arus.

## Layar

- UI dirancang untuk landscape; mendukung berbagai rasio.
- Screenshot Play Store memakai 1920×1080.
- Uji perangkat lipat/tablet tetap diperlukan.

## Batasan

- Belum diuji pada Android 8–15 fisik.
- Beberapa HP tidak mendukung OTG atau membatasi arus.
- Perilaku audio/latency berbeda per HP.
- MIDI Bluetooth bergantung pada stack Android/periferal.
