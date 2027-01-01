from pathlib import Path
import textwrap

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "PAKET RILIS APLIKASI"
APP = "AltoDrum"
DEV = "ALTOMEDIA INDONESIA"
PKGNAME = "com.altomedia.altodrum"
VER = "0.1.91"
CODE = "91"
MIN = "26"
TARGET = "36"
COMPILE = "36"
APK_SHA = "857249e42357bc00694df1c203941540f108d1ed6de36423e51e9adb6e375a1f"
AAB_SHA = "0fd54ff26ee27c3711048d022b1a96d89da59186f4c1fcc079e929fe438d91b6"
FW_SHA = "da053c7f12200bc528c025bc32c4ef945d2d50512fa4f52c3c79573f3915f54d"
CERT_SHA256 = "0A:81:BD:C3:E0:D9:94:C6:1E:E8:5F:E9:7A:EC:05:CF:81:20:50:FA:81:BB:31:AD:C7:77:CA:93:53:9C:E7:2D"
CERT_SHA1 = "4F:16:A6:FE:00:82:9A:88:38:24:CD:5A:BD:AF:28:37:8C:AB:A4:8D"
DATE = "31 Desember 2026"
EMAIL = "altomediaindonesia@gmail.com"
SITE = "https://kdsmedia.github.io/ALTODRUM/"
PRIVACY = SITE + "privacy-policy.html"


def w(rel, text):
    p = PKG / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(textwrap.dedent(text).lstrip(), encoding="utf-8")
    print("wrote", rel)


w("00_START_HERE/README.md", f"""
# PAKET RILIS APLIKASI — {APP} {VER}

Paket ini disiapkan untuk publikasi, distribusi, dokumentasi, promosi, dan pemeliharaan aplikasi **{APP}** dari **{DEV}**.

- **Tanggal paket:** {DATE}
- **Versi aplikasi:** {VER} (version code {CODE})
- **Package / application ID:** `{PKGNAME}`
- **APK:** `02_BUILD/AltoDrum-{VER}.apk`
- **AAB:** `02_BUILD/AltoDrum-{VER}.aab`
- **Firmware ESP32:** `02_BUILD/AltoDrum-esp32-firmware-{VER}.bin`
- **Sumber:** `01_SOURCE_CODE/ALTODRUM/` dan `01_SOURCE_CODE/ALTODRUM-source-{VER}.zip`

## Mulai dari sini

1. Baca `STATUS_KELENGKAPAN.md` untuk status setiap persyaratan dan batasan yang masih perlu tindakan.
2. Untuk memasang APK, baca `00_START_HERE/QUICK_START.md`.
3. Untuk publikasi Play Store, buka `07_TUTORIAL_PUBLIKASI/TUTORIAL_PUBLIKASI_GOOGLE_PLAY.pdf`.
4. Untuk website/blog, buka `08_WEBSITE/index.html`.
5. Untuk build ulang, buka `01_SOURCE_CODE/ALTODRUM/BUILD_INSTRUCTIONS.md`.
6. Untuk signing dan Play App Signing, buka `02_BUILD/SIGNING.md`.

## Fakta penting

- Aplikasi adalah modul suara drum elektronik Android yang menerima trigger dari ESP32 lewat USB OTG.
- Audio **tidak lewat USB**. Audio keluar dari jack headphone HP ke ampli/speaker aktif.
- Tidak ada akun, iklan, analytics, atau server aplikasi. Pengaturan disimpan lokal di `SharedPreferences`.
- Pembaruan memakai `version.json` di GitHub; aplikasi membuka Play Store/browser, pengguna memasang manual.
- Build APK/AAB 0.1.91 dibuat oleh GitHub Actions dan sudah ditandatangani. Sertifikat APK v2 dan AAB diverifikasi.

## Batas penting paket ini

- **Belum diuji pada HP/ESP32 fisik** di lingkungan pembuatan paket. Uji instalasi, USB OTG, audio, dan MIDI pada perangkat nyata sebelum rilis publik.
- Screenshot di `03_PLAY_STORE/screenshots/` adalah **mockup visual berbasis aset aplikasi**, bukan capture perangkat. Ganti dengan screenshot perangkat nyata untuk Play Store.
- Ilustrasi Play Console adalah **ilustrasi**, bukan screenshot akun Google Play Console. Tampilan aktual dapat berubah.
- URL privacy policy harus diaktifkan di hosting. Paket menyediakan halaman HTML siap unggah; lihat `08_WEBSITE/WEBSITE_DEPLOY.md`.
- **Keystore dan password tidak disertakan** di paket publik. Kunci disimpan di GitHub Secrets dan harus dibackup terpisah di tempat aman.
- `AAB` tidak dapat dipasang langsung ke HP; gunakan APK untuk pengujian manual atau unggah AAB ke Play Console.

## Checksum utama

| Berkas | SHA-256 |
|---|---|
| APK | `{APK_SHA}` |
| AAB | `{AAB_SHA}` |
| Firmware | `{FW_SHA}` |

Checksum lengkap ada di `02_BUILD/CHECKSUMS.sha256`.
""")

w("00_START_HERE/DAFTAR_ISI.md", f"""
# Daftar isi paket

```
PAKET RILIS APLIKASI/
├── 00_START_HERE/          Ringkasan, quick start, status, batasan
├── 01_SOURCE_CODE/         Source lengkap + ZIP source
├── 02_BUILD/               APK, AAB, firmware, signing, checksum
├── 03_PLAY_STORE/          Ikon, feature graphic, screenshot, promo, listing
├── 04_LEGAL/               Privacy, terms, disclaimer, copyright, data policies
├── 05_TECHNICAL/           Arsitektur, API, database, server, security, compatibility
├── 06_PLAY_CONSOLE/        Jawaban dan checklist Play Console
├── 07_TUTORIAL_PUBLIKASI/  Tutorial PDF/DOCX/HTML + ilustrasi
├── 08_WEBSITE/             10 artikel HTML + 10 TXT, halaman legal, CSS, sitemap, robots, SEO
├── 09_UPDATE_MAINTENANCE/  Version history, changelog, prosedur update
└── 10_BACKUP/              Backup source, aset, konfigurasi, restore, checksum
```

## Berkas kunci

- `00_START_HERE/STATUS_KELENGKAPAN.md`
- `02_BUILD/BUILD_INFO.md`
- `02_BUILD/SIGNING.md`
- `03_PLAY_STORE/listing/NAMA_DESKRIPSI.md`
- `04_LEGAL/PRIVACY_POLICY.md`
- `05_TECHNICAL/ARCHITECTURE.md`
- `06_PLAY_CONSOLE/README.md`
- `07_TUTORIAL_PUBLIKASI/TUTORIAL_PUBLIKASI_GOOGLE_PLAY.pdf`
- `08_WEBSITE/index.html`
- `08_WEBSITE/SEO_PLAN.md`
- `09_UPDATE_MAINTENANCE/UPDATE_PROCEDURE.md`
- `10_BACKUP/BACKUP_MANIFEST.md`
""")

w("00_START_HERE/QUICK_START.md", f"""
# Quick start — {APP} {VER}

## A. Pasang APK untuk pengujian

1. Aktifkan **Instal aplikasi tidak dikenal** untuk aplikasi pemasang/berkas di HP.
2. Salin `02_BUILD/AltoDrum-{VER}.apk` ke HP.
3. Buka APK, pilih **Instal**.
4. Jika memakai ADB:
   ```bash
   adb install -r 02_BUILD/AltoDrum-{VER}.apk
   adb shell dumpsys package {PKGNAME} | grep version
   ```
5. Versi yang benar: **{VER}** / version code **{CODE}**.

## B. Hubungkan ESP32

1. Gunakan kabel USB **data**, bukan kabel charger-only.
2. Hubungkan HP → OTG adapter → ESP32.
3. Buka aplikasi, izinkan akses USB.
4. Status yang benar: **Terhubung (USB OTG) • firmware v2**.
5. ESP32 mendapat daya dari USB OTG; tidak perlu baterai. Jika HP tidak kuat memberi daya, gunakan OTG hub berdaya.

## C. Audio

- Sambungkan **jack headphone HP** ke input ampli/speaker aktif.
- Audio tidak lewat USB. USB hanya membawa trigger serial.
- Mulai dengan volume rendah.

## D. Uji cepat

- Pukul Kick, Snare, Tom, Hi-Hat, Crash, Ride.
- Cek velocity berubah 1–127.
- Cek tidak ada double-hit/pukulan palsu.
- Buka **MIXER**, **TRIGGER SETUP**, **MIDI STUDIO**, **PENGATURAN**.
- Cek pembaruan di **PENGATURAN → Periksa Pembaruan**.

## E. Build ulang

```bash
cd 01_SOURCE_CODE/ALTODRUM
gradle -p android-app testDebugUnitTest assembleRelease bundleRelease
pio run -d esp32-firmware
python3 tools/check_esp32_sync.py
g++ -std=c++17 tests/test_protocol.cpp -o /tmp/test_protocol && /tmp/test_protocol
g++ -std=c++17 tests/test_trigger.cpp -o /tmp/test_trigger && /tmp/test_trigger
```

Lihat `01_SOURCE_CODE/ALTODRUM/BUILD_INSTRUCTIONS.md` untuk detail.
""")

w("00_START_HERE/STATUS_KELENGKAPAN.md", f"""
# Status kelengkapan paket

Status per {DATE}. Tanda “Selesai dengan catatan” berarti file sudah dibuat dan diperiksa, tetapi ada tindakan di luar lingkungan ini yang tidak dapat diselesaikan tanpa akun/perangkat.

| Persyaratan | Status | Bukti / catatan |
|---|---|---|
| Source code lengkap | Selesai | `01_SOURCE_CODE/ALTODRUM/` (249 file; ZIP 244 tanpa APK/AAB/firmware); termasuk Android, firmware, protokol, tes, tools, aset audio |
| File APK | Selesai | `02_BUILD/AltoDrum-{VER}.apk`; versi 0.1.91/91; APK v2 signed |
| File AAB | Selesai | `02_BUILD/AltoDrum-{VER}.aab`; jarsigner verified |
| Signing config | Selesai dengan catatan | `02_BUILD/SIGNING.md`; tidak ada keystore/password di paket |
| Package/version | Selesai | `{PKGNAME}`, 0.1.91, code 91 |
| Dokumentasi build | Selesai | `01_SOURCE_CODE/ALTODRUM/BUILD_INSTRUCTIONS.md`, `02_BUILD/BUILD_INFO.md` |
| Ikon 512 | Selesai | `03_PLAY_STORE/icon-512.png` (512×512) |
| Feature graphic 1024×500 | Selesai | `03_PLAY_STORE/feature-graphic-1024x500.png` |
| Screenshot | Selesai dengan catatan | 6 mockup 1920×1080; **bukan capture perangkat**; ganti sebelum Play Store |
| Gambar promosi | Selesai | `03_PLAY_STORE/promo/` |
| Nama/deskripsi/kategori/kontak | Selesai | `03_PLAY_STORE/listing/NAMA_DESKRIPSI.md`, `CONTACT.md` |
| Dokumen legal | Selesai | `04_LEGAL/` (Privacy, Terms, Disclaimer, Copyright, Data Collection/Deletion, Permissions, Security, Cookie) |
| Dokumentasi teknis | Selesai | `05_TECHNICAL/` (arsitektur, API, database, server, security, compatibility, notification, update) |
| Testing/QC | Selesai dengan catatan | Unit 17 pass, firmware tests pass, SYNC OK, APK/AAB manifest verified; **uji HP/ESP32 fisik belum** |
| Play Console | Selesai dengan catatan | `06_PLAY_CONSOLE/` berisi jawaban; akun Play Console tidak diakses |
| Tutorial publikasi | Selesai dengan catatan | PDF/DOCX/HTML 22 langkah + ilustrasi; bukan screenshot akun |
| Artikel website/blog | Selesai | 10 artikel HTML di `08_WEBSITE/articles/`; 10 TXT + gabungan di `08_WEBSITE/artikel_txt/` |
| Video izin Play Console | Selesai dengan catatan | `03_PLAY_STORE/promo/video/PERMISSION_DEMO_100s.mp4`; motion-graphics dari screenshot, bukan rekaman perangkat |
| Halaman legal HTML | Selesai | Privacy, Terms, Disclaimer, About, Contact, FAQ, Copyright, Data Deletion, Security, Cookie |
| SEO | Selesai | `08_WEBSITE/SEO_PLAN.md`, sitemap, robots, metadata, schema, OG |
| Update/maintenance | Selesai | `09_UPDATE_MAINTENANCE/` |
| Backup/arsip | Selesai dengan catatan | source ZIP, aset, konfigurasi, manifest, restore; **keystore tidak disertakan** |
| Pemeriksaan akhir | Selesai | `00_START_HERE/PEMERIKSAAN_AKHIR.md` |

## Tindakan wajib sebelum rilis publik

1. **Uji di HP + ESP32 + ampli fisik**: instal APK, USB OTG, 12 piezo, audio, latency, MIDI.
2. **Ambil screenshot perangkat nyata** dan ganti mockup Play Store.
3. **Aktifkan hosting** untuk privacy policy dan halaman legal; isi URL publik di Play Console.
4. **Siapkan akun Google Play Developer** dan selesaikan verifikasi identitas.
5. **Backup keystore** di tempat aman; jangan unggah ke repo.
6. **Jalankan closed testing** dan perbaiki temuan sebelum production.
7. **Tidak ada izin pemasangan aplikasi**: pembaruan dibuka melalui Play Store atau browser; pengguna memasang APK secara manual.

## Batasan yang tidak dapat diselesaikan di lingkungan ini

- Tidak ada perangkat Android/emulator, ESP32, atau ampli untuk uji fisik.
- Tidak ada akses akun Google Play Console untuk screenshot/verifikasi langsung.
- Tidak ada hosting publik yang dapat diaktifkan tanpa kredensial pemilik.
- Keystore produksi hanya tersedia sebagai GitHub Secrets; tidak boleh disalin ke paket publik.
""")

w("00_START_HERE/PEMERIKSAAN_AKHIR.md", f"""
# Pemeriksaan akhir paket

Dijalankan pada {DATE}.

| Pemeriksaan | Hasil |
|---|---|
| Source code ada dan dapat dibuka | Lulus — 249 file di folder; ZIP 244 file diuji dengan Python `zipfile` |
| APK ada | Lulus — 17.686.644 byte |
| AAB ada | Lulus — 13.784.384 byte |
| APK signature | Lulus — APK v2 signature terdeteksi; sertifikat sama dengan AAB |
| AAB signature | Lulus — `jarsigner -verify` menyatakan `jar verified` |
| Package/version | Lulus — `{PKGNAME}`, 0.1.91, code 91 |
| Min/target SDK | Lulus — min 26, target/compile 36 |
| Unit test Android | Lulus — 17 tes |
| Test protokol/trigger firmware | Lulus — `protocol OK`, `trigger OK` |
| Sinkronisasi firmware/app | Lulus — `SYNC OK` |
| Ikon 512×512 | Lulus |
| Feature graphic 1024×500 | Lulus |
| Screenshot | Ada 6 gambar 1920×1080; **mockup**, bukan capture |
| Dokumen legal | Ada dan terisi |
| Artikel website | Ada 10 artikel HTML + 10 TXT siap copas |
| Halaman HTML | Ada; link internal diperiksa |
| PDF tutorial | Ada; dibuat dari HTML |
| DOCX tutorial | Ada; dapat dibuka |
| Sitemap/robots | Ada |
| Backup source/aset/config | Ada; checksum tersedia |
| File kosong/rusak | Tidak ditemukan pada pemeriksaan otomatis |
| Uji instalasi di HP | **Belum** — tidak ada perangkat |
| Uji Play Console | **Belum** — tidak ada akun |

## Kesimpulan

Paket **siap diserahkan** sebagai paket rilis kerja. Publikasi Play Store belum dapat dinyatakan selesai karena membutuhkan akun, hosting, dan pengujian perangkat fisik.
""")

w("00_START_HERE/LIMITATIONS.md", f"""
# Batasan dan tindakan lanjutan

## 1. Pengujian perangkat fisik belum dilakukan

Lingkungan ini tidak memiliki HP Android, ESP32, 12 piezo, ampli, atau koneksi USB OTG fisik. Yang sudah diuji:

- kompilasi Android dan unit test (17 tes),
- test protokol dan trigger firmware,
- pemeriksaan sinkronisasi pin/baud/protokol,
- validasi manifest/package/version APK,
- verifikasi checksum dan signature AAB/APK.

Yang **wajib** diuji sebelum rilis:

- instalasi APK di Android 8–15,
- izin USB dan koneksi ESP32,
- audio via jack headphone ke ampli,
- latency dan kestabilan trigger 12 pad,
- MIDI USB/Bluetooth,
- pembukaan Play Store/browser dan pemasangan manual,
- berbagai ukuran layar landscape.

## 2. Screenshot Play Store adalah mockup

`03_PLAY_STORE/screenshots/` dibuat dari aset visual aplikasi (ikon, kit drum, frame LCD, knob). Ini bukan capture perangkat. Google Play meminta screenshot yang mewakili aplikasi; ganti dengan capture perangkat nyata sebelum unggah.

## 3. Ilustrasi Play Console

`07_TUTORIAL_PUBLIKASI/images/console-*.png` adalah ilustrasi alur dan field, bukan screenshot akun. Tampilan Google Play Console berubah dari waktu ke waktu. Ikuti label dan field yang dijelaskan di tutorial, bukan posisi piksel ilustrasi.

## 4. Privacy policy URL belum aktif

Halaman privacy policy tersedia di `08_WEBSITE/privacy-policy.html`. URL yang direkomendasikan: `{PRIVACY}`. URL ini baru berfungsi setelah GitHub Pages/hosting diaktifkan oleh pemilik repo. Google Play memerlukan URL publik yang dapat diakses tanpa login.

## 5. Keystore tidak disertakan

Keystore produksi dan password tidak boleh berada di paket publik. Build CI menggunakan GitHub Secrets `KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD`. Backup keystore harus dilakukan terpisah di tempat aman.

## 6. Pembaruan tanpa izin pemasangan

Aplikasi **tidak meminta `REQUEST_INSTALL_PACKAGES`**. Pemeriksa pembaruan hanya menampilkan versi baru dan membuka Play Store atau browser untuk mengunduh APK. Pengguna memasang APK secara manual melalui pemasang Android. Tidak ada unduhan atau pemasangan otomatis dari dalam aplikasi.

## 7. Tidak ada server/database aplikasi

Tidak ada backend, login, database server, atau cloud sync. Pembaruan memakai file statis `version.json` di GitHub. Tidak ada data pengguna yang disimpan di server ALTOMEDIA.
""")

w("01_SOURCE_CODE/README.md", f"""
# Source code

Source lengkap ada di `ALTODRUM/` dan arsip `ALTODRUM-source-{VER}.zip`.

Isi utama:

- `android-app/` — aplikasi Android Java, Gradle, aset audio, splash video.
- `esp32-firmware/` — firmware PlatformIO/Arduino untuk ESP32 WROOM-32 DevKit V1.
- `protocol/` — spesifikasi protokol USB serial v1.
- `tests/` — test C++ untuk protokol dan trigger.
- `tools/` — generator kit, checker sinkronisasi, generator aset rilis.
- `documentation/` — wiring, progres, catatan teknis.
- `AUDIO/` — sampel audio sumber.
- `TUTORIAL_ESP32_PIEZO.txt` — tutorial perakitan hardware.
- `README.md`, `AGENTS.md`, `BRIEF_MASTER_ALTO_DRUM.txt` — dokumentasi proyek.

Tidak disertakan: `.git`, build output, APK/AAB, `.pio`, `android-app/app/build`, file keystore/password. Build output ada di `02_BUILD/`.

## Build

Lihat `ALTODRUM/BUILD_INSTRUCTIONS.md`.
""")

w("01_SOURCE_CODE/ALTODRUM/BUILD_INSTRUCTIONS.md", f"""
# Build instructions — {APP} {VER}

## Prasyarat

- JDK 17
- Android SDK dengan platform 36 dan build-tools
- Gradle 8.13 (CI memakai `gradle/actions/setup-gradle`)
- Python 3.12 (untuk tools/check)
- PlatformIO 6.1.16 (untuk firmware)
- g++ dengan C++17

## Android

```bash
cd android-app
gradle testDebugUnitTest assembleRelease bundleRelease
```

Output:

- `app/build/outputs/apk/release/app-release.apk`
- `app/build/outputs/bundle/release/app-release.aab`

`versionCode` dan `versionName` mengambil `GITHUB_RUN_NUMBER`:

```gradle
versionCode((System.getenv('GITHUB_RUN_NUMBER') ?: '1') as int)
versionName('0.1.' + (System.getenv('GITHUB_RUN_NUMBER') ?: '0'))
```

Build lokal tanpa env akan menjadi versi `0.1.0`/code 1. Untuk build rilis, set `GITHUB_RUN_NUMBER` ke nomor build yang diinginkan, misalnya `87`.

Signing release membaca env:

- `KEYSTORE_PATH`
- `KEYSTORE_PASSWORD`
- `KEY_ALIAS`
- `KEY_PASSWORD`

Tanpa env tersebut, APK/AAB release tidak ditandatangani dengan upload key.

## Firmware

```bash
pip install platformio==6.1.16
pio run -d esp32-firmware
```

Merged binary:

```bash
B=esp32-firmware/.pio/build/esp32dev
esptool.py --chip esp32 merge_bin -o esp32-firmware/AltoDrum-esp32.bin \
  0x1000 $B/bootloader.bin 0x8000 $B/partitions.bin \
  0xe000 ~/.platformio/packages/framework-arduinoespressif32/tools/partitions/boot_app0.bin \
  0x10000 $B/firmware.bin
```

## Verifikasi

```bash
python3 tools/check_esp32_sync.py
g++ -std=c++17 tests/test_protocol.cpp -o /tmp/test_protocol && /tmp/test_protocol
g++ -std=c++17 tests/test_trigger.cpp -o /tmp/test_trigger && /tmp/test_trigger
```

## Catatan

- Jangan menambahkan `Serial.print()` teks pada firmware produksi; port serial dipakai untuk paket biner.
- Jangan menambahkan WiFi/BT pada firmware; pin ADC2 membutuhkannya mati.
- Jangan commit keystore/password.
""")

w("02_BUILD/BUILD_INFO.md", f"""
# Build information — {APP} {VER}

| Item | Nilai |
|---|---|
| Nama aplikasi | {APP} |
| Developer | {DEV} |
| Package / application ID | `{PKGNAME}` |
| Version name | `{VER}` |
| Version code | `{CODE}` |
| Minimum SDK | {MIN} (Android 8.0) |
| Target SDK | {TARGET} |
| Compile SDK | {COMPILE} |
| APK | `AltoDrum-{VER}.apk` — 17.686.644 byte |
| AAB | `AltoDrum-{VER}.aab` — 13.784.384 byte |
| Firmware | `AltoDrum-esp32-firmware-{VER}.bin` — 363.536 byte |
| APK SHA-256 | `{APK_SHA}` |
| AAB SHA-256 | `{AAB_SHA}` |
| Firmware SHA-256 | `{FW_SHA}` |
| Build | GitHub Actions run 91 |
| Tanggal build | 31 Desember 2026 |
| CI | success |

## Signature

- APK: **v2 signature** terdeteksi; v1 tidak ada (tidak diperlukan untuk minSdk 26).
- AAB: `jarsigner -verify` → `jar verified`.
- Sertifikat upload/self-signed:
  - Owner: `CN=ALTOMEDIA, OU=Developer, O=ALTOMEDIA, L=Karawang, ST=Jawa Barat, C=ID`
  - SHA-256: `{CERT_SHA256}`
  - SHA-1: `{CERT_SHA1}`
  - Valid: 27 Des 2026 – 14 Mei 2054
- Google Play akan memakai **Play App Signing**; sertifikat di atas adalah upload key.

## Catatan konsistensi

Build 0.1.91 dibuat dari source aplikasi yang sama dengan yang disalin ke paket ini. Build ini mencakup audit Android 16, perbaikan izin Bluetooth/receiver, verifikasi signature APK, dan pemulihan audio. APK/AAB 0.1.91 mewakili kode aplikasi di source.

## Verifikasi cepat

```bash
sha256sum -c CHECKSUMS.sha256
python3 - <<'PY'
from androguard.core.apk import APK
a=APK('AltoDrum-{VER}.apk')
print(a.get_package(), a.get_androidversion_name(), a.get_androidversion_code())
PY
```
""")

w("02_BUILD/SIGNING.md", f"""
# Signing dan Play App Signing

## Prinsip

- **Jangan** menyimpan keystore, password, atau token di repo/paket publik.
- Gunakan **Google Play App Signing**. Google menyimpan app signing key; developer memegang **upload key**.
- Backup upload key di dua tempat aman offline. Jika upload key hilang, ajukan reset ke Google Play.
- Jika memakai Play App Signing, kehilangan upload key tidak otomatis menghilangkan aplikasi; reset upload key dapat dilakukan.

## CI saat ini

Workflow `.github/workflows/build.yml`:

```yaml
- run: echo "$KS" | base64 -d > "$RUNNER_TEMP/release.jks"
  env: {{ KS: '${{ secrets.KEYSTORE_BASE64 }}' }}
- run: gradle -p android-app testDebugUnitTest assembleRelease bundleRelease
  env:
    KEYSTORE_PATH: ${{ runner.temp }}/release.jks
    KEYSTORE_PASSWORD: ${{ secrets.KEYSTORE_PASSWORD }}
    KEY_ALIAS: ${{ secrets.KEY_ALIAS }}
    KEY_PASSWORD: ${{ secrets.KEY_PASSWORD }}
```

Secret yang diperlukan:

- `KEYSTORE_BASE64` — isi keystore yang di-base64 satu baris.
- `KEYSTORE_PASSWORD`
- `KEY_ALIAS`
- `KEY_PASSWORD`

## Membuat upload key baru (jika belum ada)

```bash
keytool -genkeypair -v -keystore release.jks -alias upload \
  -keyalg RSA -keysize 2048 -validity 10000 \
  -dname "CN=ALTOMEDIA, OU=Developer, O=ALTOMEDIA, L=Karawang, ST=Jawa Barat, C=ID"
base64 -w0 release.jks > release.jks.b64
```

Jangan menjalankan ini jika sudah memiliki upload key produksi. Jangan menimpa keystore lama.

## Backup

- Simpan `release.jks` + password di password manager/offline vault.
- Simpan salinan di lokasi fisik aman terpisah.
- Jangan unggah ke GitHub, Google Drive publik, atau folder `PAKET RILIS APLIKASI`.
- Catat SHA-256 keystore dan tanggal pembuatan.

## Verifikasi sertifikat

```bash
/tmp/jdk/bin/keytool -printcert -jarfile AltoDrum-{VER}.aab
```

Sertifikat upload key paket ini:

- SHA-256: `{CERT_SHA256}`
- SHA-1: `{CERT_SHA1}`

## Jika pindah ke Play App Signing

1. Buat app di Play Console.
2. Unggah AAB pertama; ikuti alur Play App Signing.
3. Simpan sertifikat app signing yang diberikan Google.
4. Gunakan upload key yang sama untuk build berikutnya.
5. Jangan mengganti applicationId.
""")

w("02_BUILD/TEST_INSTALL.md", f"""
# Panduan instalasi dan uji build

## APK (manual)

```bash
adb install -r AltoDrum-{VER}.apk
adb shell dumpsys package {PKGNAME} | grep -E 'versionName|versionCode'
```

Di HP:

1. Aktifkan izin instal dari sumber tidak dikenal untuk aplikasi pemasang.
2. Buka APK → Instal.
3. Buka aplikasi → izinkan USB → hubungkan ESP32.
4. Cek status **Terhubung (USB OTG) • firmware v2**.

## AAB

AAB **tidak** dapat dipasang langsung. Gunakan:

- Play Console → Internal testing → unggah AAB → tambahkan email penguji → install dari link.
- Atau `bundletool` untuk membuat APK set dari AAB (membutuhkan tools tambahan).

## Checklist uji minimum

- [ ] APK terpasang dan versi 0.1.91/91.
- [ ] Splash video 5 detik tampil penuh.
- [ ] Layar drum landscape tampil.
- [ ] USB permission muncul dan status firmware v2.
- [ ] 12 pad memicu suara.
- [ ] Audio keluar dari jack headphone ke ampli.
- [ ] MIXER mengubah volume per pad.
- [ ] TRIGGER SETUP mengubah velocity.
- [ ] MIDI Studio USB/Bluetooth.
- [ ] PENGATURAN, Tentang, Versi, Disclaimer.
- [ ] Periksa Pembaruan.
- [ ] Tidak crash saat rotate/background.

## Catatan lingkungan

Lingkungan pembuatan paket tidak memiliki ADB/HP/ESP32. Langkah di atas belum dijalankan pada perangkat fisik; status ada di `05_TECHNICAL/TESTING_REPORT.md`.
""")

print("core docs done")
