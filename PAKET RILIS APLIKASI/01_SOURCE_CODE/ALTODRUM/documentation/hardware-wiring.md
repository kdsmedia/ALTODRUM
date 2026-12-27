# Sambungan ESP32 WROOM-32 DevKit V1 (30/38 pin)

> Tutorial teks lengkap (perakitan, upload firmware, kalibrasi,
> troubleshooting): [../TUTORIAL_ESP32_PIEZO.txt](../TUTORIAL_ESP32_PIEZO.txt)

Firmware v2, protokol v1, baud 921600, 12 input. Pin di bawah harus sama
dengan `esp32-firmware/src/main.cpp`; cek dengan
`python3 tools/check_esp32_sync.py`.

Audio keluar dari jack headphone HP ke ampli/speaker aktif; USB hanya
mengirim trigger, bukan audio.

| ID | Pad | GPIO |
|---|---|---|
| 0 | Kick | 32 |
| 1 | Snare | 33 |
| 2 | Tom 1 | 34 |
| 3 | Tom 2 | 35 |
| 4 | Tom 3 | 36 (VP) |
| 5 | Floor Tom | 39 (VN) |
| 6 | Hi-Hat 1 | 25 |
| 7 | Hi-Hat 2 | 26 |
| 8 | Crash | 27 |
| 9 | Ride | 14 |
| 10 | Crash 2 | 13 |
| 11 | Splash | 4 |

Catatan:
- GPIO 34, 35, 36, 39 input-only dan tidak punya pull-up/pull-down
  internal; resistor 1M ke GND wajib.
- GPIO 25, 26, 27, 14, 13, 4 adalah ADC2; WiFi/BT ESP32 harus mati.
  Firmware ALTO DRUM tidak menyalakan WiFi/BT.
- Jangan memakai GPIO 0, 2, 5, 12, 15 (strapping), GPIO 6..11 (flash),
  atau GPIO 1/3 (UART0) untuk sensor.

## Rangkaian per piezo (prototipe awal, wajib diukur)

    Piezo (+) --+---[10k]---+---> GPIO
                |           |
              [1M]          +--|>|-- 3V3   (Schottky, mis. BAT54)
                |           +--|<|-- GND   (Schottky)
    Piezo (-) --+-----------+---> GND

Anoda dioda atas di sisi GPIO; katoda dioda bawah di sisi GPIO.
BAT54S standar SOT-23: pin 1 GND, pin 2 3V3, pin 3 sinyal/GPIO.
Jangan sambungkan piezo langsung ke GPIO. Uji satu pad dulu: ukur dengan multimeter/osiloskop
pada pukulan paling keras, pastikan tegangan di GPIO tetap aman sebelum memasang sisanya.
BAT54 mengklaim ke 3V3 + sekitar 0.3V; untuk margin lebih aman tambahkan TVS/Zener 3.3V
dari GPIO ke GND atau pembagi tegangan. Nilai komponen adalah titik awal prototipe,
bukan angka final.

Pin sensor yang belum dipasangi piezo tetap diberi resistor 1M ke GND, supaya tidak memicu pukulan palsu.
