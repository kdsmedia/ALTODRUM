# Aplikasi Android

## Kelas utama

| Kelas | Fungsi |
|---|---|
| `SplashActivity` | Video intro 5 detik, full-screen, fallback 8 detik |
| `FullScreenVideoView` | VideoView yang memenuhi layar (center-crop) |
| `MainActivity` | USB permission, SerialInputOutputManager, parser, status |
| `DrumView` | UI drum, pad, mixer, efek, trigger setup, MIDI, pengaturan |
| `Audio` | AudioTrack low-latency, 10 kit, mixer, reverb/delay, kick synthesis |
| `Trigger` | Threshold/ceiling/sensitivity/curve → velocity 1–127 |
| `PacketParser` | Parser protokol v1 + CRC-8 |
| `MidiStudio` | MIDI Out/In USB & Bluetooth, clock, program change |
| `Updater` | Cek `version.json`; buka Play Store/browser untuk pembaruan |
| `InfoMenu` | Dialog Tentang, Versi, Update, Kontak, Rating, Disclaimer |
| `KitData` | 10 kit dan warna |

## Fitur

- 10 drum kit: Acoustic Rock, Hard Rock, Heavy Metal, Jazz, Pop, Funk, Electronic, Latin, Dangdut, Studio Custom.
- 12 pad: Kick, Snare, Tom 1–3, Floor Tom, Close/Open Hi-Hat, Crash, Ride, Crash 2, Splash.
- Mixer volume per pad.
- Efek master/drum/reverb/delay.
- Trigger Setup: threshold, ceiling, sensitivity, curve, min/max velocity.
- MIDI Studio: MIDI Out/In USB & Bluetooth, note per pad, learn, program change, clock, velocity curve, panic, monitor.
- Pembaruan melalui Play Store/browser; pengguna memasang manual.
- Splash video, tampilan landscape, kontrol power.

## Threading

- USB callback berjalan di thread `SerialInputOutputManager`.
- HIT memanggil `DrumView.hitNow()` → `Audio.play()` langsung di thread serial.
- Update visual di-`post()` ke UI.
- Audio thread berprioritas `THREAD_PRIORITY_URGENT_AUDIO`.
- `Audio.play()` disinkronkan agar producer serial/UI tidak berebut indeks round-robin.
