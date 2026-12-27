# Progres

- [x] Protokol USB v1 dan codec (diuji di komputer)
- [x] Sinkronisasi protokol/pin/baud firmware <-> Android (`tools/check_esp32_sync.py`)
- [x] Logika peak detection dan retrigger (diuji di komputer)
- [x] Board: ESP32 WROOM-32 DevKit V1
- [ ] Rangkaian proteksi piezo (pin dipetakan, rangkaian belum diukur)
- [x] Firmware berhasil dikompilasi (GitHub Actions)
- [ ] Firmware diuji di hardware
- [ ] Firmware pembacaan ADC dan pengiriman USB, diuji di hardware
- [x] Android: USB serial, parser paket, velocity, 12 pad, audio, kit, mixer, trigger, MIDI Studio (build + unit test lulus)
- [ ] Android diuji di HP dengan ESP32
- [x] Tutorial perakitan ESP32 + piezo (`TUTORIAL_ESP32_PIEZO.txt`)
- [ ] Uji hardware lengkap: 12 piezo, kalibrasi, crosstalk, stabilitas USB

Status singkat:
- Sinkronisasi kode/protokol: PASS (otomatis dicek).
- Uji hardware nyata: BELUM tercatat; ikuti checklist di tutorial.
