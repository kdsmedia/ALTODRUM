# Audio dan latency

## Output

- `AudioTrack` mono, sample rate native (biasanya 48 kHz), PCM 16-bit.
- `USAGE_GAME`; Android merutekan ke media route aktif, termasuk jack headphone.
- `PERFORMANCE_MODE_LOW_LATENCY`.
- Block audio **192 frame** (±4 ms pada 48 kHz).
- Buffer minimum `AudioTrack.getMinBufferSize`, minimal 192×4 byte.

## Rantai latency

| Tahap | Perkiraan |
|---|---|
| Scan ADC + trigger firmware | 1–3 ms |
| Peak window firmware | 3 ms |
| USB 12 byte @921600 + USB OTG | 1–3 ms |
| Parser + queue | <1 ms |
| AudioTrack buffer | ±10–20 ms (tergantung HP) |
| **Total** | **±15–25 ms** |

Angka ini perkiraan; latency aktual bergantung pada HP, driver audio, dan beban sistem.

## Penguatan

- Makeup gain 4× + soft limiter `tanh`.
- Ceiling 0.95.
- Kick: band-pass 90–300 Hz, body 100–180 Hz, punch, click pendek, sub 48–90 Hz; level kick +30%.
- Tujuan: kick terdengar di speaker HP, bukan hanya sub-bass yang tidak reproducible.

## Catatan

- Audio tidak lewat USB.
- Tidak ada fitur perekaman audio.
- Volume mengikuti stream media Android.
