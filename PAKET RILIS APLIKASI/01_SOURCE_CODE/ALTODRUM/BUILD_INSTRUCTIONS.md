# Build instructions — AltoDrum 0.1.91

## Prasyarat

- JDK 17
- Android SDK dengan platform 36 dan build-tools
- Gradle 8.13 (CI memakai `gradle/actions/setup-gradle`)
- Python 3.12 (untuk tools/check)
- PlatformIO 6.1.16 (untuk firmware)
- g++ dengan C++17

## Android

```bash
cd android-app
gradle testDebugUnitTest assembleRelease bundleRelease
```

Output:

- `app/build/outputs/apk/release/app-release.apk`
- `app/build/outputs/bundle/release/app-release.aab`

`versionCode` dan `versionName` mengambil `GITHUB_RUN_NUMBER`:

```gradle
versionCode((System.getenv('GITHUB_RUN_NUMBER') ?: '1') as int)
versionName('0.1.' + (System.getenv('GITHUB_RUN_NUMBER') ?: '0'))
```

Build lokal tanpa env akan menjadi versi `0.1.0`/code 1. Untuk build rilis, set `GITHUB_RUN_NUMBER` ke nomor build yang diinginkan, misalnya `87`.

Signing release membaca env:

- `KEYSTORE_PATH`
- `KEYSTORE_PASSWORD`
- `KEY_ALIAS`
- `KEY_PASSWORD`

Tanpa env tersebut, APK/AAB release tidak ditandatangani dengan upload key.

## Firmware

```bash
pip install platformio==6.1.16
pio run -d esp32-firmware
```

Merged binary:

```bash
B=esp32-firmware/.pio/build/esp32dev
esptool.py --chip esp32 merge_bin -o esp32-firmware/AltoDrum-esp32.bin   0x1000 $B/bootloader.bin 0x8000 $B/partitions.bin   0xe000 ~/.platformio/packages/framework-arduinoespressif32/tools/partitions/boot_app0.bin   0x10000 $B/firmware.bin
```

## Verifikasi

```bash
python3 tools/check_esp32_sync.py
g++ -std=c++17 tests/test_protocol.cpp -o /tmp/test_protocol && /tmp/test_protocol
g++ -std=c++17 tests/test_trigger.cpp -o /tmp/test_trigger && /tmp/test_trigger
```

## Catatan

- Jangan menambahkan `Serial.print()` teks pada firmware produksi; port serial dipakai untuk paket biner.
- Jangan menambahkan WiFi/BT pada firmware; pin ADC2 membutuhkannya mati.
- Jangan commit keystore/password.
