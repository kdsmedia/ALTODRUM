from pathlib import Path
import textwrap
import zipfile
import shutil
import os
import hashlib

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "PAKET RILIS APLIKASI"
APP = "AltoDrum"
DEV = "ALTOMEDIA INDONESIA"
PKGNAME = "com.altomedia.altodrum"
VER = "0.1.91"
CODE = "91"
DATE = "31 Desember 2026"
EMAIL = "altomediaindonesia@gmail.com"
SITE = "https://kdsmedia.github.io/ALTODRUM/"
PRIVACY = SITE + "privacy-policy.html"


def w(rel, text):
    p = PKG / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(textwrap.dedent(text).lstrip(), encoding="utf-8")
    print("wrote", rel)


w("09_UPDATE_MAINTENANCE/VERSION_HISTORY.md", f"""
# Version history

| Versi | Build | Tanggal | Ringkasan |
|---|---|---|---|
| 0.1.91 | 91 | 31 Des 2026 | Hapus `REQUEST_INSTALL_PACKAGES`/notifikasi; update lewat Play Store/browser; perbaikan warning lint |
| 0.1.90 | 90 | 31 Des 2026 | Audit penuh: back Android 16, izin Bluetooth, receiver USB, verifikasi signature APK, pemulihan audio |
| 0.1.87 | 87 | 28 Des 2026 | **Target Android 16 (API 36)**, AGP 8.13.2, Gradle 8.13; memperbaiki error Play Console |
| 0.1.86 | 86 | 27 Des 2026 | Artefak CI; masih target API 35, tidak dapat dipakai untuk update Play Store |
| 0.1.85 | 85 | 27 Des 2026 | Artefak CI setelah perbaikan tutorial; target API 35 |
| 0.1.84 | 84 | 27 Des 2026 | Trigger USB langsung di thread serial; buffer audio 192 frame; kick lebih terdengar; tutorial wiring dikoreksi |
| 0.1.83 | 83 | 27 Des 2026 | Kick band-pass 90–300 Hz, body/punch/click, level +30% |
| 0.1.82 | 82 | 27 Des 2026 | Volume output 4× + soft limiter |
| 0.1.81 | 81 | 27 Des 2026 | Kick lebih bass, tidak snare-like |
| 0.1.80 | 80 | 27 Des 2026 | FullScreenVideoView; splash video memenuhi layar |
| 0.1.79 | 79 | 27 Des 2026 | Kembali ke VideoView + z-order on top |
| 0.1.78 | 78 | 27 Des 2026 | Splash video intro |
| 0.1.77 | 77 | 27 Des 2026 | Pengaturan/power/knob |
| 0.1.76 | 76 | 27 Des 2026 | MIDI Studio, panel, tutorial |

> Riwayat lengkap ada di `ALTOMEDIA/changelog.txt` dan riwayat Git. Tabel ini hanya merangkum build yang relevan dengan paket 0.1.91.

## Status rilis

- 0.1.91: build CI; tanpa izin pemasangan, update Play Store/browser; APK/AAB siap.
- 0.1.87: targetSdk 36; build Play Console sebelumnya.
- 0.1.86/0.1.85: target API 35; **jangan dipakai** untuk update Play Store.
- Uji perangkat fisik: belum.
- Play Store: unggah AAB 0.1.91.
""")

w("09_UPDATE_MAINTENANCE/CHANGELOG.md", f"""
# Changelog — {APP}

Sumber kanonik: `ALTOMEDIA/changelog.txt`.

## 0.1.91

- Menghapus `REQUEST_INSTALL_PACKAGES` dan `POST_NOTIFICATIONS`; pembaruan dibuka lewat Play Store/browser.
- Menghapus FileProvider dan alur unduh/pasang APK otomatis.
- Update dialog: Buka Play Store / Unduh APK / Nanti.
- Perbaikan warning lint: accessibility `performClick`, monochrome icon, izin Bluetooth target API, splash.
- Perbaikan race publish CI: menolak artifact dari commit yang sudah tidak menjadi ancestor `main`.

## 0.1.90

- Audit: navigasi back Android 16, izin Bluetooth, receiver USB, dan verifikasi signature APK.
- Pemulihan audio setelah AudioTrack gagal.
- Trigger USB/OTG diproses langsung di thread serial; buffer audio 192 frame, latency turun.
- Kick lebih terdengar di speaker HP: band-pass 90–300 Hz, body 100–180 Hz, punch, click pendek, level +30%.
- Volume output drum dinaikkan (makeup gain 4× + soft limiter), tidak lagi pelan.
- Kick lebih bass: low-pass 240 Hz + sub-bass + body, tidak lagi snare-like.
- Splash video memenuhi seluruh layar (center-crop), tidak menyisakan hitam di kanan.
- Splash memakai VideoView dengan z-order on top agar video tidak tertutup lapisan hitam.
- Splashscreen video intro.mp4 (5 detik) saat aplikasi dibuka.
- Tombol power dan pengaturan diperbesar; posisi knob disesuaikan agar tetap rapi.
- Panduan ESP32 dan kebijakan privasi tidak lagi ditampilkan di popup aplikasi; dipindah ke dokumentasi repo.
- Panel MIXER/EFEK/TRIGGER: subjudul dan nilai real-time di ujung bar.
- Tampilan popup pengaturan baru: kartu menu, ikon, dialog teks konsisten.
- Tutorial perakitan ESP32 + piezo tersedia di repo.
- MIDI Studio: MIDI Out/In USB & Bluetooth, program change, clock, velocity curve.
- Tombol PREV, PENUH, NEXT pindah ke bagian bawah LCD; kembali ke menu lewat gagang di kiri atas.

## Catatan

Changelog ini adalah ringkasan kumulatif build 0.1.91. Untuk riwayat per build, lihat Git history/CI artifacts.
""")

w("09_UPDATE_MAINTENANCE/RELEASE_NOTES_0.1.91.md", f"""
# Release notes — {APP} 0.1.91

## Yang baru

- `REQUEST_INSTALL_PACKAGES` dan `POST_NOTIFICATIONS` dihapus.
- Pembaruan dibuka melalui Play Store atau browser; pengguna memasang APK manual.
- Tidak ada FileProvider, unduhan APK otomatis, atau pemasangan dari dalam aplikasi.

## Perbaikan sebelumnya

- Trigger USB OTG diproses langsung di thread serial; audio tidak menunggu UI.
- Buffer audio 192 frame; latency lebih rendah.
- Kick lebih terdengar di speaker HP: band-pass 90–300 Hz, body 100–180 Hz, punch, click pendek, level +30%.
- Output drum lebih keras dengan makeup gain 4× + soft limiter.
- Splash video 5 detik memenuhi layar.
- MIDI Studio USB/Bluetooth, program change, clock, velocity curve.
- Tutorial wiring ESP32/piezo diperbarui.

## Perbaikan

- Mengurangi delay audio akibat hop UI thread.
- Mengurangi risiko race pada `Audio.play()`.
- Kick tidak lagi didominasi sub-bass yang tidak reproducible di speaker HP.
- Tutorial: polaritas piezo, BAT54S, clamp, dan pembagi tegangan dikoreksi.

## Persyaratan

- Android 8.0+.
- USB OTG + kabel data.
- ESP32 firmware v2.
- Jack headphone + ampli/speaker untuk audio.

## Catatan

- Uji perangkat fisik masih diperlukan.
- Tidak ada iklan/akun/analytics.
- Audio tidak lewat USB.

## Checksum

- APK SHA-256: `52b88518922c6a50f219dd3bce7195c155f0ea5b9ff0ef88879ce8a53541eb4b`
- AAB SHA-256: `d88b32cab0e4516ff72b2b3684606e656696e15201e7fe0c9c429a832d0e37fe`
""")

w("09_UPDATE_MAINTENANCE/UPDATE_PROCEDURE.md", f"""
# Prosedur update aplikasi

## 1. Siapkan perubahan

- Buat branch.
- Ubah kode/firmware/dokumentasi.
- Jalankan test:
  ```bash
  gradle -p android-app testDebugUnitTest assembleRelease bundleRelease
  pio run -d esp32-firmware
  python3 tools/check_esp32_sync.py
  g++ -std=c++17 tests/test_protocol.cpp -o /tmp/tp && /tmp/tp
  g++ -std=c++17 tests/test_trigger.cpp -o /tmp/tt && /tmp/tt
  ```
- Uji di HP/ESP32 fisik.

## 2. Naikkan versi

CI memakai `GITHUB_RUN_NUMBER` untuk `versionCode` dan `versionName`. Setiap push ke `main` menghasilkan build baru. Jangan menurunkan nomor.

Untuk build lokal:

```bash
GITHUB_RUN_NUMBER=85 gradle -p android-app assembleRelease bundleRelease
```

## 3. Commit dan push

```bash
git add .
git commit -m "Rilis 0.1.91: ..."
git push origin main
```

## 4. Pantau CI

- Workflow Build harus sukses.
- Artifact APK/AAB/firmware dihasilkan.
- Job publish memperbarui `ALTOMEDIA/apk`, `aab`, `firmware`, `version.json`, `update.json`.

## 5. Verifikasi

- Cek `ALTOMEDIA/version.json` (version_code/name/sha256).
- Download APK, cocokkan SHA-256.
- Install APK.
- Uji update dari versi lama.

## 6. Play Store

- Unggah AAB baru ke Internal testing.
- Uji.
- Promosikan ke Closed/Production.
- Isi release notes.

## 7. Rollback

- Jangan menurunkan versionCode di Play.
- Jika build baru bermasalah, hentikan rollout, perbaiki, naikkan versionCode, unggah lagi.
- Simpan APK/AAB lama di arsip.
""")

w("09_UPDATE_MAINTENANCE/VERSION_CODE_PROCEDURE.md", f"""
# Prosedur menaikkan version code

## CI (disarankan)

`android-app/app/build.gradle`:

```gradle
versionCode((System.getenv('GITHUB_RUN_NUMBER') ?: '1') as int)
versionName('0.1.' + (System.getenv('GITHUB_RUN_NUMBER') ?: '0'))
```

Setiap CI run menaikkan version code. Tidak perlu edit manual.

## Build lokal

```bash
GITHUB_RUN_NUMBER=85 gradle -p android-app assembleRelease bundleRelease
```

## Aturan

- versionCode harus **naik** setiap upload Play.
- Jangan pernah menurunkan.
- Jangan memakai versionCode yang sudah dipakai.
- Catat versionCode/versionName di `version.json`.
- AAB dan APK harus memakai versionCode yang sama.

## Verifikasi

```bash
aapt dump badging app-release.apk | grep versionCode
# atau androguard
```
""")

w("09_UPDATE_MAINTENANCE/BUILD_AAB.md", f"""
# Prosedur build AAB baru

1. Pastikan JDK 17, Android SDK 36, Gradle 8.13.
2. Set env signing (jangan tulis password di file):
   ```bash
   export KEYSTORE_PATH=/path/release.jks
   export KEYSTORE_PASSWORD=...
   export KEY_ALIAS=upload
   export KEY_PASSWORD=...
   ```
3. Set `GITHUB_RUN_NUMBER` ke nomor build baru.
4. Build:
   ```bash
   gradle -p android-app clean testDebugUnitTest assembleRelease bundleRelease
   ```
5. Verifikasi:
   ```bash
   jarsigner -verify -verbose -certs android-app/app/build/outputs/bundle/release/app-release.aab
   ```
6. Salin ke `ALTOMEDIA/aab/AltoDrum.aab` (CI melakukan otomatis).
7. Unggah ke Play Console Internal testing.
8. Uji.
9. Naikkan ke track berikutnya.

## Jangan

- Mengunggah AAB yang tidak ditandatangani.
- Mengganti applicationId.
- Menurunkan versionCode.
- Mengunggah keystore ke repo.
""")

w("09_UPDATE_MAINTENANCE/BUG_CRASH.md", f"""
# Penanganan bug dan crash

## 1. Reproduksi

- Catat versi aplikasi (0.1.91/91), HP, Android, firmware.
- Catat langkah, input, dan hasil.
- Cek apakah terjadi tanpa ESP32.

## 2. Log

```bash
adb logcat -c
adb logcat -s AltoSplash:V AndroidRuntime:E
```

Untuk crash:
```bash
adb logcat -b crash
```

## 3. Klasifikasi

- Blocker: crash saat buka, USB tidak terdeteksi, audio tidak keluar.
- Major: fitur utama gagal.
- Minor: UI/teks.

## 4. Perbaiki

- Buat test regresi jika logika.
- Uji di perangkat.
- Naikkan versionCode.
- Update changelog.

## 5. Pantau Play

- Android vitals: crash/ANR.
- Ulasan.
- Email dukungan.

## 6. Rollback

Hentikan rollout, perbaiki, unggah versionCode baru. Jangan menurunkan versionCode.
""")

w("09_UPDATE_MAINTENANCE/NOTIFICATION_UPDATE.md", """
# Pemberitahuan pembaruan

## In-app

- `Updater.check()` saat aplikasi dibuka dan manual dari PENGATURAN.
- Dialog menampilkan versi, tanggal, changelog, dan tombol Play Store/Unduh APK/Nanti.
- Jika `mandatory`/di bawah minimum, tombol Nanti tidak ditampilkan.

## Tanpa notifikasi Android

- Aplikasi tidak meminta `POST_NOTIFICATIONS`.
- Tidak ada channel, push, FCM, atau token perangkat.
- Pengguna membuka aplikasi untuk melihat pembaruan.

## Metadata

`ALTOMEDIA/version.json`:

```json
{
  "version_code": 91,
  "version_name": "0.1.91",
  "minimum_version_code": 1,
  "mandatory": false,
  "apk_url": "https://raw.githubusercontent.com/.../AltoDrum.apk",
  "sha256": "...",
  "changelog": ["..."]
}
```

## Uji

- Ubah version_code lebih tinggi di server uji.
- Pastikan dialog muncul.
- Tekan Buka Play Store atau Unduh APK; browser terbuka.
- Pastikan tidak ada permintaan izin pemasangan dari aplikasi.
""")

w("09_UPDATE_MAINTENANCE/MAINTENANCE_CALENDAR.md", f"""
# Kalender pemeliharaan

| Frekuensi | Tugas |
|---|---|
| Setiap rilis | Test unit/firmware/sync, build AAB/APK, checksum, changelog |
| Mingguan | Cek crash/ANR Play, ulasan, email dukungan |
| Bulanan | Cek dependensi/keamanan, backup source/aset, cek link privacy |
| Kuartalan | Uji perangkat Android baru, review permission/data safety |
| Tahunan | Review legal, copyright, sertifikat, roadmap |

## Checklist rilis

- [ ] versionCode naik.
- [ ] AAB signed.
- [ ] APK tested.
- [ ] changelog.
- [ ] privacy/data safety konsisten.
- [ ] screenshot actual.
- [ ] backup.
""")

w("09_UPDATE_MAINTENANCE/BACKUP_DATABASE.md", f"""
# Backup database

Aplikasi **tidak memakai database**. Data lokal ada di `SharedPreferences("alto")` dan cache/APK.

## Yang perlu dibackup

- Source code.
- Aset audio/gambar.
- Konfigurasi build.
- Metadata rilis.
- Keystore (terpisah, aman).

## Tidak ada

- SQL dump.
- Server database.
- Cloud backup pengguna.

## Reset data

`Settings → Apps → AltoDrum → Storage → Clear data`.
""")

# Backup zips
bak = PKG / "10_BACKUP"
bak.mkdir(parents=True, exist_ok=True)
source_zip = PKG / "01_SOURCE_CODE" / f"ALTODRUM-source-{VER}.zip"
backup_source = bak / f"ALTODRUM-source-{VER}.zip"
if backup_source.exists():
    backup_source.unlink()
try:
    os.link(source_zip, backup_source)
    print("hardlinked source backup")
except Exception:
    shutil.copy2(source_zip, backup_source)
    print("copied source backup")

# assets zip
assets_zip = bak / "ALTODRUM-assets-0.1.91.zip"
with zipfile.ZipFile(assets_zip, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for base in [PKG / "03_PLAY_STORE", PKG / "07_TUTORIAL_PUBLIKASI" / "images", PKG / "08_WEBSITE" / "assets"]:
        for p in sorted(base.rglob("*")):
            if p.is_file():
                z.write(p, p.relative_to(PKG))
print("assets zip", assets_zip.stat().st_size)

# config zip
config_zip = bak / "ALTODRUM-config-0.1.91.zip"
configs = [
    ROOT / "android-app/app/build.gradle",
    ROOT / "android-app/build.gradle",
    ROOT / "android-app/settings.gradle",
    ROOT / "android-app/gradle.properties",
    ROOT / "android-app/app/src/main/AndroidManifest.xml",
    ROOT / ".github/workflows/build.yml",
    ROOT / "ALTOMEDIA/version.json",
    ROOT / "ALTOMEDIA/update.json",
    ROOT / "ALTOMEDIA/release.json",
    ROOT / "ALTOMEDIA/changelog.txt",
    ROOT / "esp32-firmware/platformio.ini",
    ROOT / "protocol/README.md",
]
with zipfile.ZipFile(config_zip, "w", zipfile.ZIP_DEFLATED) as z:
    for p in configs:
        if p.exists():
            z.write(p, p.relative_to(ROOT))
print("config zip", config_zip.stat().st_size)

# no database / signing docs
w("10_BACKUP/NO_DATABASE.md", f"""
# Database backup

Tidak ada database aplikasi/server. Tidak ada SQL dump yang perlu dibackup. Data lokal ada di `SharedPreferences("alto")`; lihat `05_TECHNICAL/DATA_STORAGE.md`.

Jika pengguna ingin menyimpan pengaturan, gunakan fitur backup Android atau catat manual; aplikasi tidak menyediakan ekspor/impor database.
""")

w("10_BACKUP/SIGNING_KEY.md", f"""
# Backup signing key

**Keystore tidak disertakan di paket ini.** Ini disengaja.

## Yang harus disimpan

- `release.jks` (upload key).
- `KEYSTORE_PASSWORD`.
- `KEY_ALIAS`.
- `KEY_PASSWORD`.
- SHA-256 keystore.
- Sertifikat SHA-256: `0A:81:BD:C3:E0:D9:94:C6:1E:E8:5F:E9:7A:EC:05:CF:81:20:50:FA:81:BB:31:AD:C7:77:CA:93:53:9C:E7:2D`.

## Lokasi

- Password manager / vault offline.
- Salinan fisik di tempat aman.
- Jangan GitHub, folder publik, atau paket rilis.

## Jika hilang

- Dengan Play App Signing, ajukan reset upload key di Play Console.
- Tanpa Play App Signing, kehilangan signing key dapat membuat update tidak mungkin; hubungi Google Play support.

## Backup CI

Secret GitHub: `KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD`. Ekspor secret ke vault secara aman, jangan lewat chat/email biasa.
""")

w("10_BACKUP/ARCHIVE_VERSIONS.md", f"""
# Arsip versi

## Tersedia di paket

- 0.1.91 APK/AAB/firmware.

## Riwayat

Build 0.1.76–0.1.91 tercatat di Git history dan CI artifacts. Build lama tidak disalin ke paket ini untuk menghindari duplikasi besar.

## Rekomendasi arsip

- Simpan setiap APK/AAB rilis di penyimpanan objek/offline.
- Simpan checksum.
- Simpan metadata `version.json`.
- Jangan menyimpan keystore di arsip publik.
""")

w("10_BACKUP/BACKUP_MANIFEST.md", f"""
# Backup manifest

| Item | Berkas | Keterangan |
|---|---|---|
| Source code | `ALTODRUM-source-0.1.91.zip` | 249 file di folder (ZIP 244 file, tanpa APK/AAB/firmware); termasuk Android, firmware, AUDIO, docs |
| Aset | `ALTODRUM-assets-0.1.91.zip` | Play Store, tutorial images, website images |
| Konfigurasi | `ALTODRUM-config-0.1.91.zip` | Gradle, manifest, workflow, metadata |
| Database | `NO_DATABASE.md` | Tidak ada database |
| Signing | `SIGNING_KEY.md` | Tidak ada keystore di paket |
| Checksum | `CHECKSUMS.sha256` | SHA-256 semua arsip |
| Restore | `RESTORE.md` | Prosedur pemulihan |

## Lokasi

`10_BACKUP/`.

## Catatan

- Source backup adalah hardlink/salinan dari `01_SOURCE_CODE/ALTODRUM-source-0.1.91.zip`.
- Jangan menghapus salah satu tanpa memeriksa yang lain.
- Backup ini tidak menggantikan backup Git/offsite.
""")

w("10_BACKUP/RESTORE.md", f"""
# Prosedur restore proyek

## 1. Ekstrak source

```bash
unzip ALTODRUM-source-0.1.91.zip
cd ALTODRUM
```

## 2. Siapkan tools

- JDK 17
- Android SDK 36
- Gradle 8.13
- PlatformIO 6.1.16
- Python 3.12
- g++ C++17

## 3. Build

```bash
gradle -p android-app testDebugUnitTest assembleRelease bundleRelease
pio run -d esp32-firmware
python3 tools/check_esp32_sync.py
g++ -std=c++17 tests/test_protocol.cpp -o /tmp/tp && /tmp/tp
g++ -std=c++17 tests/test_trigger.cpp -o /tmp/tt && /tmp/tt
```

## 4. Signing

- Pulihkan keystore dari vault aman.
- Set `KEYSTORE_PATH`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD`.
- Jangan commit.

## 5. Verifikasi

- APK version 0.1.91/91.
- Package `com.altomedia.altodrum`.
- SHA-256 APK `d811e2...`.
- AAB `d30eb4...`.

## 6. Database

Tidak ada database. Tidak ada restore SQL.

## 7. Aset

Ekstrak `ALTODRUM-assets-0.1.91.zip` ke folder paket jika hilang.
""")

# checksums
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

lines = []
for p in [PKG / "02_BUILD" / f"AltoDrum-{VER}.apk", PKG / "02_BUILD" / f"AltoDrum-{VER}.aab",
          PKG / "02_BUILD" / f"AltoDrum-esp32-firmware-{VER}.bin", source_zip, assets_zip, config_zip]:
    lines.append(f"{sha(p)}  {p.relative_to(PKG)}")
(PKG / "02_BUILD" / "CHECKSUMS.sha256").write_text("\n".join(lines[:3]) + "\n", encoding="utf-8")
(bak / "CHECKSUMS.sha256").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("checksums written")

w("10_BACKUP/README.md", f"""
# Backup dan arsip

Folder ini berisi:

- `ALTODRUM-source-{VER}.zip` — source lengkap.
- `ALTODRUM-assets-{VER}.zip` — aset Play Store, tutorial, website.
- `ALTODRUM-config-{VER}.zip` — Gradle, manifest, workflow, metadata.
- `NO_DATABASE.md` — tidak ada database.
- `SIGNING_KEY.md` — panduan backup keystore (tanpa key).
- `BACKUP_MANIFEST.md` — daftar isi.
- `RESTORE.md` — cara memulihkan.
- `ARCHIVE_VERSIONS.md` — arsip versi.
- `CHECKSUMS.sha256` — checksum.

## Peringatan

Jangan menyimpan password, API key, token, atau keystore di folder ini. Backup keystore harus di vault aman terpisah.
""")

print("update/backup docs done")
