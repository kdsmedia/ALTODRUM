# Prosedur restore proyek

## 1. Ekstrak source

```bash
unzip ALTODRUM-source-0.1.91.zip
cd ALTODRUM
```

## 2. Siapkan tools

- JDK 17
- Android SDK 36
- Gradle 8.13
- PlatformIO 6.1.16
- Python 3.12
- g++ C++17

## 3. Build

```bash
gradle -p android-app testDebugUnitTest assembleRelease bundleRelease
pio run -d esp32-firmware
python3 tools/check_esp32_sync.py
g++ -std=c++17 tests/test_protocol.cpp -o /tmp/tp && /tmp/tp
g++ -std=c++17 tests/test_trigger.cpp -o /tmp/tt && /tmp/tt
```

## 4. Signing

- Pulihkan keystore dari vault aman.
- Set `KEYSTORE_PATH`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD`.
- Jangan commit.

## 5. Verifikasi

- APK version 0.1.91/91.
- Package `com.altomedia.altodrum`.
- SHA-256 APK `d811e2...`.
- AAB `d30eb4...`.

## 6. Database

Tidak ada database. Tidak ada restore SQL.

## 7. Aset

Ekstrak `ALTODRUM-assets-0.1.91.zip` ke folder paket jika hilang.
