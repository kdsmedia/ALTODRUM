# Protokol ALTO DRUM v1 (USB Serial)

Paket tetap 12 byte, big-endian.

| Byte | Isi |
|---|---|
| 0 | SYNC = 0xA5 |
| 1 | Versi = 1 |
| 2 | Tipe: 1 = HIT, 2 = STATUS |
| 3 | ID sensor 0-11 (STATUS: 0) |
| 4-5 | Peak ADC (STATUS: versi firmware) |
| 6-9 | Timestamp mikrodetik |
| 10 | Nomor urut (0-255, berputar) |
| 11 | CRC-8 (poly 0x07, awal 0) atas byte 1-10 |

Penerima yang menemukan CRC, versi, tipe, atau ID salah membuang 1 byte lalu mencari SYNC lagi.
Jangan kirim teks debug pada port ini.

Catatan: jika board yang dipakai mendukung USB MIDI native, jalur MIDI dapat dipilih sebagai gantinya.
