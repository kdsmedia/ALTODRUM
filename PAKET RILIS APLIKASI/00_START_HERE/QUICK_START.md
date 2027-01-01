# Quick start — AltoDrum 0.1.91

## A. Pasang APK untuk pengujian

1. Aktifkan **Instal aplikasi tidak dikenal** untuk aplikasi pemasang/berkas di HP.
2. Salin `02_BUILD/AltoDrum-0.1.91.apk` ke HP.
3. Buka APK, pilih **Instal**.
4. Jika memakai ADB:
   ```bash
   adb install -r 02_BUILD/AltoDrum-0.1.91.apk
   adb shell dumpsys package com.altomedia.altodrum | grep version
   ```
5. Versi yang benar: **0.1.91** / version code **91**.

## B. Hubungkan ESP32

1. Gunakan kabel USB **data**, bukan kabel charger-only.
2. Hubungkan HP → OTG adapter → ESP32.
3. Buka aplikasi, izinkan akses USB.
4. Status yang benar: **Terhubung (USB OTG) • firmware v2**.
5. ESP32 mendapat daya dari USB OTG; tidak perlu baterai. Jika HP tidak kuat memberi daya, gunakan OTG hub berdaya.

## C. Audio

- Sambungkan **jack headphone HP** ke input ampli/speaker aktif.
- Audio tidak lewat USB. USB hanya membawa trigger serial.
- Mulai dengan volume rendah.

## D. Uji cepat

- Pukul Kick, Snare, Tom, Hi-Hat, Crash, Ride.
- Cek velocity berubah 1–127.
- Cek tidak ada double-hit/pukulan palsu.
- Buka **MIXER**, **TRIGGER SETUP**, **MIDI STUDIO**, **PENGATURAN**.
- Cek pembaruan di **PENGATURAN → Periksa Pembaruan**.

## E. Build ulang

```bash
cd 01_SOURCE_CODE/ALTODRUM
gradle -p android-app testDebugUnitTest assembleRelease bundleRelease
pio run -d esp32-firmware
python3 tools/check_esp32_sync.py
g++ -std=c++17 tests/test_protocol.cpp -o /tmp/test_protocol && /tmp/test_protocol
g++ -std=c++17 tests/test_trigger.cpp -o /tmp/test_trigger && /tmp/test_trigger
```

Lihat `01_SOURCE_CODE/ALTODRUM/BUILD_INSTRUCTIONS.md` untuk detail.
