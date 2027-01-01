# Laporan testing dan quality control

Tanggal: 31 Desember 2026. Build: 0.1.91 (91).

## Yang diuji

| Uji | Metode | Hasil |
|---|---|---|
| Kompilasi Android | `javac` API 36 + AAR | Lulus (`MAIN_EXIT=0`) |
| Unit test | JUnit `CoreTest` | **17 tes lulus** |
| Protokol firmware | `tests/test_protocol.cpp` | `protocol OK` |
| Trigger firmware | `tests/test_trigger.cpp` | `trigger OK` |
| Sinkronisasi | `tools/check_esp32_sync.py` | `SYNC OK` |
| APK package/version | androguard | `com.altomedia.altodrum`, 0.1.91, 90 |
| APK signature | androguard v2 | Signed v2; cert `0A:81:BD:C3:E0:D9:94:C6:1E:E8:5F:E9:7A:EC:05:CF:81:20:50:FA:81:BB:31:AD:C7:77:CA:93:53:9C:E7:2D` |
| AAB signature | jarsigner | `jar verified` |
| Checksum | SHA-256 | Cocok dengan metadata |
| Manifest permission | androguard | Sesuai daftar |
| Splash class | DEX string | Ada; TextureView tidak ada |
| Audio direct path | DEX string `hitNow` | Ada |

## Yang belum diuji

- Instalasi pada HP fisik (tidak ada ADB/device).
- USB OTG + ESP32 + 12 piezo.
- Audio ke ampli via jack headphone.
- MIDI USB/Bluetooth fisik.
- Berbagai ukuran layar/perangkat.
- Update APK end-to-end.
- Play Console upload/review.
- Performance/memory pada perangkat nyata.

## Risiko yang perlu diuji

1. HP tertentu tidak memberi cukup daya OTG → reset ESP32.
2. Latency audio berbeda per HP.
3. ADC2 noise/ground loop.
4. Tidak ada izin pemasangan aplikasi; alur update memakai Play Store/browser.
5. Bluetooth MIDI bergantung periferal.

## Kesimpulan

Build layak untuk **internal testing**. Belum layak dinyatakan production-ready tanpa uji perangkat fisik dan closed testing.
