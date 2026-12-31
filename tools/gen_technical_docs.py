from pathlib import Path
import textwrap

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "PAKET RILIS APLIKASI"
APP = "AltoDrum"
DEV = "ALTOMEDIA INDONESIA"
PKGNAME = "com.altomedia.altodrum"
VER = "0.1.90"
CODE = "90"
MIN = "26"
TARGET = "36"
COMPILE = "36"
APK_SHA = "43bef3df00a47d29da3461d02a0bd466d7f6579409e6303d6404ac8bc7facc78"
AAB_SHA = "dc2dec3107549d68afa70ee263fd4af8c989c3a21fb00fd8923c9913f27fa53d"
FW_SHA = "8de227ca1c89e641bcd0d1f21bcef38dac18aa2eae6d7d1431497d606275d571"
CERT_SHA256 = "0A:81:BD:C3:E0:D9:94:C6:1E:E8:5F:E9:7A:EC:05:CF:81:20:50:FA:81:BB:31:AD:C7:77:CA:93:53:9C:E7:2D"
EMAIL = "altomediaindonesia@gmail.com"
SITE = "https://kdsmedia.github.io/ALTODRUM/"
PRIVACY = SITE + "privacy-policy.html"
DATE = "31 Desember 2026"


def w(rel, text):
    p = PKG / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(textwrap.dedent(text).lstrip(), encoding="utf-8")
    print("wrote", rel)


w("05_TECHNICAL/PACKAGE_AND_VERSION.md", f"""
# Package dan versi

| Item | Nilai |
|---|---|
| Nama aplikasi | {APP} |
| Developer | {DEV} |
| Package name | `{PKGNAME}` |
| Application ID | `{PKGNAME}` |
| Version name | `{VER}` |
| Version code | `{CODE}` |
| Minimum SDK | {MIN} |
| Target SDK | {TARGET} |
| Compile SDK | {COMPILE} |
| Bahasa utama | Indonesia |
| Orientasi | Landscape (`sensorLandscape`) |
| Kategori Play Store | Musik & Audio |
| Harga | Gratis |
| Iklan | Tidak ada |
| In-app purchase | Tidak ada |
| Akun/login | Tidak ada |

## Activity

- `com.altomedia.altodrum.SplashActivity` — launcher, video intro, exported.
- `com.altomedia.altodrum.MainActivity` — layar utama, exported false.
- `androidx.core.content.FileProvider` — untuk instalasi APK pembaruan.

## Build

APK/AAB 0.1.90 dibuat oleh CI run 90. Version code berasal dari `GITHUB_RUN_NUMBER`; version name `0.1.<run>`.
""")

w("05_TECHNICAL/ARCHITECTURE.md", f"""
# Arsitektur sistem

## Alur utama

```
Piezo pad
  → rangkaian proteksi (10k seri, 1M bleeder, BAT54S/TVS)
  → ADC ESP32 12-bit
  → firmware trigger (threshold + peak window + mask)
  → paket USB serial 12 byte, 921600 baud
  → USB OTG HP
  → Android UsbSerial + PacketParser
  → Audio.play (thread serial)
  → AudioTrack low-latency
  → jack headphone HP
  → ampli / speaker aktif
```

## Pembagian tugas

| Komponen | Tugas |
|---|---|
| ESP32 | Membaca 12 piezo, mendeteksi puncak, mengirim HIT/STATUS. Tidak memutar audio. |
| Android | Menerima trigger, memetakan velocity, memutar sampel, UI, mixer, trigger setup, MIDI Studio, update. |
| Ampli/speaker | Menerima audio analog dari jack headphone. Tidak dikontrol aplikasi. |

## Penting

- USB hanya untuk trigger serial dan daya ESP32. **Audio tidak lewat USB.**
- Tidak ada server aplikasi, login, cloud sync, atau database server.
- Tidak ada iklan/analytics SDK.
- Pengaturan disimpan lokal di `SharedPreferences("alto")`.
- Firmware tidak menyalakan WiFi/Bluetooth karena pin ADC2 dipakai untuk 6 input.
""")

w("05_TECHNICAL/USB_PROTOCOL.md", f"""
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
""")

w("05_TECHNICAL/FIRMWARE.md", f"""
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
""")

w("05_TECHNICAL/ANDROID_APP.md", f"""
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
| `Updater` | Cek `version.json`, unduh APK, SHA-256, install |
| `InfoMenu` | Dialog Tentang, Versi, Update, Kontak, Rating, Disclaimer |
| `KitData` | 10 kit dan warna |

## Fitur

- 10 drum kit: Acoustic Rock, Hard Rock, Heavy Metal, Jazz, Pop, Funk, Electronic, Latin, Dangdut, Studio Custom.
- 12 pad: Kick, Snare, Tom 1–3, Floor Tom, Close/Open Hi-Hat, Crash, Ride, Crash 2, Splash.
- Mixer volume per pad.
- Efek master/drum/reverb/delay.
- Trigger Setup: threshold, ceiling, sensitivity, curve, min/max velocity.
- MIDI Studio: MIDI Out/In USB & Bluetooth, note per pad, learn, program change, clock, velocity curve, panic, monitor.
- Update APK dari GitHub dengan verifikasi SHA-256.
- Splash video, tampilan landscape, kontrol power.

## Threading

- USB callback berjalan di thread `SerialInputOutputManager`.
- HIT memanggil `DrumView.hitNow()` → `Audio.play()` langsung di thread serial.
- Update visual di-`post()` ke UI.
- Audio thread berprioritas `THREAD_PRIORITY_URGENT_AUDIO`.
- `Audio.play()` disinkronkan agar producer serial/UI tidak berebut indeks round-robin.
""")

w("05_TECHNICAL/AUDIO_LATENCY.md", f"""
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
""")

w("05_TECHNICAL/MIDI.md", f"""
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
""")

w("05_TECHNICAL/PERMISSIONS.md", f"""
# Permissions dan fitur hardware

Sumber: `android-app/app/src/main/AndroidManifest.xml`.

| Permission / feature | Tujuan | Catatan |
|---|---|---|
| `INTERNET` | Cek update `version.json` dan unduh APK dari GitHub | HTTPS |
| `REQUEST_INSTALL_PACKAGES` | Memasang APK pembaruan setelah SHA-256 cocok | Sensitive; perlu deklarasi Play |
| `POST_NOTIFICATIONS` | Notifikasi pembaruan (Android 13+) | Opsional |
| `BLUETOOTH` (maxSdk 30) | MIDI Bluetooth lama | Hanya saat MIDI BT |
| `BLUETOOTH_ADMIN` (maxSdk 30) | Scan/pair MIDI BT lama | Hanya saat MIDI BT |
| `ACCESS_FINE_LOCATION` (maxSdk 30) | Scan BLE pada Android 11 ke bawah | Tidak dipakai untuk lokasi |
| `BLUETOOTH_SCAN` | Scan MIDI BLE Android 12+ | `neverForLocation` |
| `BLUETOOTH_CONNECT` | Hubungkan MIDI BLE | Hanya saat MIDI BT |
| `android.hardware.usb.host` | USB OTG ESP32 | **required=true** |
| `android.software.midi` | MIDI API | required=false |
| `android.hardware.bluetooth_le` | MIDI BLE | required=false |

## Tidak diminta

- Kamera
- Mikrofon
- Kontak
- Lokasi saat runtime untuk fitur selain scan BLE lama
- Penyimpanan luas / MANAGE_EXTERNAL_STORAGE
- SMS/telepon

## Catatan Play Store

`REQUEST_INSTALL_PACKAGES` dan `BLUETOOTH_SCAN` memerlukan perhatian kebijakan. Aplikasi tidak berfungsi sebagai toko aplikasi; izin instalasi hanya untuk update resmi AltoDrum dari URL GitHub yang diizinkan.
""")

w("05_TECHNICAL/DATA_STORAGE.md", f"""
# Data storage

## SharedPreferences

Nama file: `alto` (`Context.getSharedPreferences("alto", 0)`).

| Key | Isi |
|---|---|
| `kit` | Kit aktif 0–9 |
| `power` | Status power UI |
| `mix0..mix11` | Volume per pad |
| `knob0..knob3` | Master, drum, reverb, delay |
| `trigsens0..11` | Sensitivitas trigger |
| `trigthr0..11` | Threshold aplikasi |
| `trigceil0..11` | Ceiling |
| `trigcurve0..11` | Curve |
| `trigminv0..11`, `trigmaxv0..11` | Min/max velocity |
| `midi*` | Pengaturan MIDI (out/in, channel, clock, BPM, note, curve, device) |
| `midiBtMac` | MAC perangkat Bluetooth MIDI terakhir (lokal) |

## File cache

- `cacheDir/intro.mp4` — salinan video splash untuk pemutaran.
- `getExternalFilesDir(DOWNLOADS)/altodrum-<code>.apk` — APK pembaruan yang diunduh.
- File APK dihapus/diverifikasi sebelum dipasang.

## Tidak ada

- SQLite/Room.
- Database server.
- Cloud sync.
- Akun pengguna.
- Analytics/crash reporting.
- Iklan.

## Penghapusan

Pengguna dapat menghapus data lokal dengan:

`Settings → Apps → AltoDrum → Storage → Clear data`

atau uninstall aplikasi. Tidak ada data server yang perlu dihapus.
""")

w("05_TECHNICAL/API.md", f"""
# API dan integrasi

## API aplikasi

Aplikasi **tidak** menyediakan REST/GraphQL API publik. Tidak ada backend ALTOMEDIA.

## Integrasi 1 — USB serial ESP32

- Protokol biner v1, 12 byte, 921600 8N1.
- Lihat `05_TECHNICAL/USB_PROTOCOL.md`.
- Arah: ESP32 → Android untuk HIT/STATUS.
- Tidak ada perintah Android → ESP32 pada protokol saat ini.

## Integrasi 2 — update statis GitHub

- `GET https://raw.githubusercontent.com/kdsmedia/ALTODRUM/main/ALTOMEDIA/version.json`
- `GET` APK pada `apk_url` (harus diawali base URL yang sama).
- Verifikasi `version_code` > installed, `sha256` APK, package name.
- Tidak ada autentikasi; file publik.

## Integrasi 3 — Android MIDI API

- MIDI Out/In USB dan Bluetooth.
- Tidak memakai API jaringan.

## Integrasi 4 — email/Play Store

- `mailto:{EMAIL}`
- `market://details?id={PKGNAME}`
- Dibuka melalui intent Android; tidak ada data yang dikirim otomatis.
""")

w("05_TECHNICAL/SERVER.md", f"""
# Server dan hosting

## Server aplikasi

**Tidak ada server aplikasi.** Tidak ada backend, API login, database cloud, atau push server.

## Update

- File statis di GitHub:
  - `ALTOMEDIA/version.json`
  - `ALTOMEDIA/update.json` (kompatibilitas)
  - `ALTOMEDIA/apk/AltoDrum.apk`
- Host: `raw.githubusercontent.com` (HTTPS).
- Aplikasi memeriksa update saat dibuka dan setiap 6 jam; juga manual dari PENGATURAN.
- APK diverifikasi SHA-256 dan package name sebelum dipasang.

## Website/legal

- Halaman HTML disediakan di `08_WEBSITE/`.
- Rekomendasi hosting: GitHub Pages repo `kdsmedia/ALTODRUM`, folder root atau `docs/`.
- URL yang dituju: `{SITE}`.
- Privacy policy: `{PRIVACY}`.
- Tidak ada cookie/analytics di halaman yang disediakan.

## Catatan

- GitHub dapat mencatat IP/akses sesuai kebijakan GitHub.
- Tidak ada data pengguna yang disimpan oleh ALTOMEDIA.
""")

w("05_TECHNICAL/DATABASE.md", f"""
# Database

## Aplikasi Android

Tidak ada database relasional. Data disimpan di `SharedPreferences("alto")`; lihat `DATA_STORAGE.md`.

## Firmware

Tidak ada database/flash storage aplikasi. Firmware hanya menyimpan state di RAM (trigger, seq, status timer).

## Server

Tidak ada database server.

## Backup

Karena tidak ada database, backup database tidak berlaku. Yang perlu dibackup:

- source code,
- aset,
- konfigurasi build,
- keystore (terpisah, aman),
- metadata rilis (`version.json`, `release.json`, changelog).
""")

w("05_TECHNICAL/SECURITY.md", f"""
# Keamanan

## Prinsip

- Tidak ada akun/password di aplikasi.
- Tidak ada analytics/ads SDK.
- Tidak ada data pengguna yang dikirim ke server ALTOMEDIA.
- Update APK memakai HTTPS dan verifikasi SHA-256.
- URL APK dibatasi harus diawali base URL GitHub yang diizinkan.
- Package APK diverifikasi sebelum instalasi.

## Permission berisiko

- `REQUEST_INSTALL_PACKAGES`: hanya untuk update resmi; pengguna harus mengaktifkan izin sumber tidak dikenal.
- `BLUETOOTH_SCAN`/`CONNECT`: hanya saat MIDI Studio Bluetooth digunakan.
- `ACCESS_FINE_LOCATION` maxSdk30: hanya untuk scan BLE lama; tidak untuk lokasi.

## Hardware

- Piezo menghasilkan transient tinggi; wajib 10k seri, 1M bleeder, BAT54S/TVS.
- Jangan beri 5V ke GPIO ESP32.
- Jangan sambung piezo langsung ke GPIO.
- Jangan mencampur ground audio/ampli sembarangan; hindari ground loop.

## Supply chain

- Dependensi: `usb-serial-for-android 3.8.1`, `androidx.core 1.15.0`, JUnit 4.13.2.
- CI build dari source repo; artifact di-commit.
- Jangan commit keystore/password/token.

## Batasan

- APK v2 signed; tidak ada v1 (minSdk 26).
- Sertifikat upload key self-signed; normal untuk upload key.
- Uji keamanan perangkat fisik dan Play Console belum dilakukan.
""")

w("05_TECHNICAL/COMPATIBILITY.md", f"""
# Kompatibilitas

## Android

| Item | Nilai |
|---|---|
| Minimum | Android 8.0 (API 26) |
| Target | Android 16 (API 36) |
| Orientasi | Landscape |
| ABI | Tidak ada native lib khusus; Java/Kotlin runtime |
| USB host | Wajib untuk trigger ESP32 |
| Jack headphone | Diperlukan untuk output ke ampli |
| Bluetooth MIDI | Opsional |
| USB MIDI | Opsional |

## Perangkat yang disarankan

- HP Android dengan USB OTG dan jack headphone (atau adapter audio).
- ESP32 WROOM-32 DevKit V1.
- 12 piezo + rangkaian proteksi.
- Ampli/speaker aktif.
- OTG hub berdaya jika HP membatasi arus.

## Layar

- UI dirancang untuk landscape; mendukung berbagai rasio.
- Screenshot Play Store memakai 1920×1080.
- Uji perangkat lipat/tablet tetap diperlukan.

## Batasan

- Belum diuji pada Android 8–15 fisik.
- Beberapa HP tidak mendukung OTG atau membatasi arus.
- Perilaku audio/latency berbeda per HP.
- MIDI Bluetooth bergantung pada stack Android/periferal.
""")

w("05_TECHNICAL/NOTIFICATIONS.md", f"""
# Notifikasi

## Jenis

- Notifikasi pembaruan lokal saat `version.json` lebih baru.
- Channel: `update`, importance default.
- Ikon: `android.R.drawable.stat_sys_download_done`.

## Izin

- Android 13+: `POST_NOTIFICATIONS`.
- Jika ditolak, notifikasi tidak tampil; dialog update tetap bisa muncul saat aplikasi dibuka.

## Bukan push notification

- Tidak ada FCM, OneSignal, atau push server.
- Tidak ada token perangkat.
- Pemeriksaan update dilakukan lokal setiap 6 jam saat aplikasi berjalan dan saat manual.

## Catatan Play

- Data safety: tidak ada token push yang dikumpulkan.
- Notification permission harus dijelaskan di listing jika relevan.
""")

w("05_TECHNICAL/UPDATE_SYSTEM.md", f"""
# Sistem pembaruan aplikasi

## Alur

1. `Updater.check()` memanggil `version.json` HTTPS.
2. Validasi `apk_url` harus diawali `https://raw.githubusercontent.com/kdsmedia/ALTODRUM/main/ALTOMEDIA/`.
3. Bandingkan `version_code` dengan versi terpasang.
4. Jika lebih baru, tampilkan dialog + changelog.
5. Unduh APK ke `getExternalFilesDir(DOWNLOADS)`.
6. Verifikasi SHA-256 dan package name.
7. Buka pemasang Android (butuh izin sumber tidak dikenal).
8. Pengguna mengonfirmasi instalasi.

## File metadata

- `ALTOMEDIA/version.json` — metadata utama.
- `ALTOMEDIA/update.json` — kompatibilitas versi lama.
- `ALTOMEDIA/apk/AltoDrum.apk` — APK.
- `ALTOMEDIA/release.json` — minimum version/mandatory.

## Keamanan

- HTTPS.
- SHA-256.
- Package name check.
- URL allowlist.
- Tidak ada auto-install tanpa konfirmasi pengguna.

## Risiko

- `REQUEST_INSTALL_PACKAGES` dapat ditinjau Google Play.
- Jika hosting GitHub berubah, `BASE` harus diperbarui.
- Jangan memakai APK dari sumber tidak resmi.
""")

w("05_TECHNICAL/TESTING_REPORT.md", f"""
# Laporan testing dan quality control

Tanggal: {DATE}. Build: {VER} ({CODE}).

## Yang diuji

| Uji | Metode | Hasil |
|---|---|---|
| Kompilasi Android | `javac` API 36 + AAR | Lulus (`MAIN_EXIT=0`) |
| Unit test | JUnit `CoreTest` | **17 tes lulus** |
| Protokol firmware | `tests/test_protocol.cpp` | `protocol OK` |
| Trigger firmware | `tests/test_trigger.cpp` | `trigger OK` |
| Sinkronisasi | `tools/check_esp32_sync.py` | `SYNC OK` |
| APK package/version | androguard | `{PKGNAME}`, 0.1.90, 90 |
| APK signature | androguard v2 | Signed v2; cert `{CERT_SHA256}` |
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
4. Izin `REQUEST_INSTALL_PACKAGES` ditinjau Google.
5. Bluetooth MIDI bergantung periferal.

## Kesimpulan

Build layak untuk **internal testing**. Belum layak dinyatakan production-ready tanpa uji perangkat fisik dan closed testing.
""")

w("05_TECHNICAL/TROUBLESHOOTING.md", f"""
# Troubleshooting teknis

## ESP32 tidak ditemukan

- Kabel harus kabel data, bukan charger-only.
- Aktifkan OTG di HP.
- Cek driver USB serial (CP210x/CH340).
- Coba OTG hub berdaya.
- Cek port USB ESP32.

## Terhubung tetapi tidak ada pukulan

- Firmware v2 terpasang?
- Baud 921600?
- Pin sesuai tabel?
- Piezo menghasilkan sinyal? Ukur AC/oscilloscope.
- 1M/10k/dioda benar?
- Threshold firmware tidak terlalu tinggi?

## Pukulan palsu

- Pasang 1M di semua input kosong.
- Kabel pendek/twisted/shielded.
- Perbaiki grounding.
- Naikkan threshold firmware.
- Jauhkan dari dimmer/motor/charger murah.

## Double-hit

- Naikkan `mask_us` 40000–60000.
- Tambah busa/damping.
- Pastikan piezo tidak memantul.

## Velocity selalu kecil/127

- Kecil: turunkan ceiling, naikkan sensitivity, cek mounting/polaritas.
- 127: naikkan ceiling, turunkan sensitivity, cek clamp/pembagi.

## ADC2 tidak membaca

- WiFi/BT harus mati.
- Jangan menambahkan `WiFi.begin()`/`btStart()`.
- Pindahkan sensor ke ADC1 jika perlu.

## Audio kecil

- Volume media HP.
- MIXER per pad.
- MASTER/DRUM VOL.
- Speaker HP tidak mampu sub-bass; kick sudah diberi midrange.
- Gunakan headphone/ampli.

## Update gagal

- Internet.
- Izin sumber tidak dikenal.
- SHA-256/APK URL.
- GitHub raw dapat diakses.
- Jangan pasang APK dari sumber tidak resmi.
""")

print("technical docs done")
