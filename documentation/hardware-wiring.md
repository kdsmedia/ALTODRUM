# Sambungan ESP32 WROOM-32 DevKit V1 (30/38 pin)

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

## Rangkaian per piezo (prototipe awal, wajib diukur)

    Piezo (+) --+---[10k]---+---> GPIO
                |           |
              [1M]          +--|>|-- 3V3   (Schottky, mis. BAT54)
                |           +--|<|-- GND   (Schottky)
    Piezo (-) --+-----------+---> GND

Anoda dioda atas di sisi GPIO; katoda dioda bawah di sisi GPIO.
Jangan sambungkan piezo langsung ke GPIO. Uji satu pad dulu: ukur dengan multimeter/osiloskop
pada pukulan paling keras, pastikan tegangan di GPIO tetap aman sebelum memasang sisanya.

Pin sensor yang belum dipasangi piezo tetap diberi resistor 1M ke GND, supaya tidak memicu pukulan palsu.
