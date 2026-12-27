# MIDI Studio

## Fitur

- MIDI Out/In melalui USB MIDI dan Bluetooth MIDI (Android MIDI API).
- Note default per pad (36, 38, 48, 45, 41, 43, 42, 46, 49, 51, 57, 55).
- Learn note per pad.
- Program Change untuk kit.
- MIDI Clock 40–300 BPM.
- Velocity curve.
- Panic (all notes off).
- Monitor perangkat MIDI.

## Izin

- Android 12+: `BLUETOOTH_SCAN` (neverForLocation), `BLUETOOTH_CONNECT`.
- Android 11 ke bawah: `BLUETOOTH`, `BLUETOOTH_ADMIN`, `ACCESS_FINE_LOCATION` untuk scan BLE.
- Fitur MIDI hardware opsional (`android.software.midi` required=false).

## Data lokal

- `MidiStudio` menyimpan pengaturan di `SharedPreferences("alto")`.
- Alamat MAC perangkat Bluetooth MIDI terakhir dapat disimpan lokal sebagai `midiBtMac` untuk reconnect.
- Data MIDI tidak dikirim ke server ALTOMEDIA.

## Batasan

- Perilaku MIDI hardware belum diuji bench pada paket ini.
- Dukungan bergantung pada perangkat Android dan periferal MIDI.
