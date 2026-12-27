# ALTODRUM

Aplikasi drum elektronik Android + firmware ESP32, terhubung lewat USB OTG.

## Panduan
- **Tutorial perakitan ESP32 + piezo (TXT):** [TUTORIAL_ESP32_PIEZO.txt](TUTORIAL_ESP32_PIEZO.txt)
- Wiring ringkas: [documentation/hardware-wiring.md](documentation/hardware-wiring.md)
- Protokol USB serial: [protocol/README.md](protocol/README.md)
- Kebijakan privasi: [PRIVACY.md](PRIVACY.md)
- Progres: [documentation/progres.md](documentation/progres.md)

> Panduan hardware dan kebijakan privasi sengaja tidak ditampilkan di aplikasi;
> keduanya tersedia sebagai dokumen repo.

## Struktur
- `android-app/` - aplikasi Android (Java, Gradle)
- `esp32-firmware/` - firmware ESP32 (PlatformIO/Arduino)
- `ALTOMEDIA/` - APK, AAB, firmware binary, metadata update
- `tools/` - generator artwork + pemeriksa sinkronisasi firmware/app

## Splashscreen
Video pembuka berdurasi 5 detik diputar memenuhi seluruh layar (center-crop) oleh `SplashActivity`.
File video: `android-app/app/src/main/res/raw/intro.mp4`.
Video diputar apa adanya, termasuk audio, lalu aplikasi masuk ke layar drum.

## Koneksi ESP32 dan audio
ESP32 terhubung lewat USB OTG dan hanya mengirim trigger serial (921600 baud, protokol v1 12 byte + CRC).
Audio tidak lewat USB: aplikasi memutar sampel lewat `AudioTrack` ke jack headphone, lalu ke ampli/speaker aktif.
Event HIT diproses langsung di thread serial; update visual dilakukan di UI. Buffer audio 192 frame.

## Build dan verifikasi
```bash
# Android (butuh Android SDK)
gradle -p android-app testDebugUnitTest assembleRelease bundleRelease

# Firmware ESP32
pio run -d esp32-firmware

# Cek sinkronisasi protokol/pin/baud firmware <-> Android
python3 tools/check_esp32_sync.py

# Test logika firmware
g++ -std=c++17 tests/test_protocol.cpp -o /tmp/test_protocol && /tmp/test_protocol
g++ -std=c++17 tests/test_trigger.cpp  -o /tmp/test_trigger  && /tmp/test_trigger
```

## Status
- Build APK/AAB dan firmware dijalankan otomatis oleh GitHub Actions.
- Sinkronisasi protokol, pin, dan baud diperiksa otomatis.
- Uji di hardware nyata (12 piezo + ESP32 + HP) masih perlu dilakukan;
  ikuti checklist di `TUTORIAL_ESP32_PIEZO.txt`.
