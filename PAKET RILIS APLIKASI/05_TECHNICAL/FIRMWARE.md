# Firmware ESP32

## Target

- Board: ESP32 WROOM-32 DevKit V1 (30/38 pin).
- Framework: Arduino/PlatformIO.
- File: `esp32-firmware/src/main.cpp`, `include/protocol.h`, `include/trigger.h`.
- Firmware version: **2**.
- WiFi/Bluetooth: tidak dinyalakan.

## Pin

| ID | Pad | GPIO | ADC |
|---|---|---|---|
| 0 | Kick | 32 | ADC1 |
| 1 | Snare | 33 | ADC1 |
| 2 | Tom 1 | 34 | ADC1 |
| 3 | Tom 2 | 35 | ADC1 |
| 4 | Tom 3 | 36 (VP) | ADC1 |
| 5 | Floor Tom | 39 (VN) | ADC1 |
| 6 | Hi-Hat 1 | 25 | ADC2 |
| 7 | Hi-Hat 2 | 26 | ADC2 |
| 8 | Crash | 27 | ADC2 |
| 9 | Ride | 14 | ADC2 |
| 10 | Crash 2 | 13 | ADC2 |
| 11 | Splash | 4 | ADC2 |

GPIO 34/35/36/39 input-only; wajib 1M ke GND. GPIO 25/26/27/14/13/4 adalah ADC2; WiFi/BT harus mati.

## Trigger

- `threshold = 120` ADC.
- `window_us = 3000` — mengumpulkan peak 3 ms sebelum mengirim.
- `mask_us = 30000` — anti double-hit 30 ms.
- ADC 12-bit, attenuation 11 dB.

## Loop

`loop()` membaca 12 pin secara berurutan, memanggil `Trigger.update()`, mengirim HIT jika ada, dan STATUS setiap 1 detik. Tidak ada `delay()`.

## Build dan flash

Lihat `01_SOURCE_CODE/ALTODRUM/BUILD_INSTRUCTIONS.md` dan `TUTORIAL_ESP32_PIEZO.txt`.
