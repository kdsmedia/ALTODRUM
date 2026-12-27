# Protokol USB serial v1

Sumber: `protocol/README.md`, `esp32-firmware/include/protocol.h`, `android-app/.../PacketParser.java`.

## Parameter

- Baud: **921600**, 8N1, no parity.
- Frame: **12 byte**, big-endian.
- CRC: CRC-8 poly `0x07`, initial 0, atas byte 1–10.
- Sensor: 12 (ID 0–11).
- Tipe: 1 = HIT, 2 = STATUS.

## Layout

| Byte | Isi |
|---|---|
| 0 | SYNC = `0xA5` |
| 1 | Versi protokol = 1 |
| 2 | Tipe: 1 HIT, 2 STATUS |
| 3 | ID sensor 0–11 (STATUS = 0) |
| 4–5 | Peak ADC 12-bit (STATUS = versi firmware) |
| 6–9 | Timestamp mikrodetik ESP32 |
| 10 | Nomor urut 0–255 |
| 11 | CRC-8 byte 1–10 |

## Parser

`PacketParser.feed()` menerima fragmen byte, mencari SYNC, memvalidasi versi/tipe/sensor/CRC, lalu memanggil listener. Byte rusak dibuang satu per satu sampai SYNC berikutnya.

## Status

Firmware mengirim STATUS setiap 1000 ms dengan versi firmware di field peak. Aplikasi menampilkan:

`Terhubung (USB OTG) • firmware v2`

## Aturan

- Jangan mengirim teks debug di port serial; aliran harus biner.
- Jangan mengubah baud/pin/protokol tanpa memperbarui firmware, app, dokumentasi, dan `tools/check_esp32_sync.py`.
- Timestamp adalah `micros()` ESP32, bukan waktu Android; tidak dipakai untuk sinkronisasi jam.
