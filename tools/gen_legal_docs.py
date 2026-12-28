from pathlib import Path
import textwrap

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "PAKET RILIS APLIKASI"
APP = "AltoDrum"
DEV = "ALTOMEDIA INDONESIA"
PKGNAME = "com.altomedia.altodrum"
VER = "0.1.87"
DATE = "28 Desember 2026"
EMAIL = "altomediaindonesia@gmail.com"
SITE = "https://kdsmedia.github.io/ALTODRUM/"
PRIVACY = SITE + "privacy-policy.html"


def w(rel, text):
    p = PKG / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(textwrap.dedent(text).lstrip(), encoding="utf-8")
    print("wrote", rel)


w("04_LEGAL/PRIVACY_POLICY.md", f"""
# Kebijakan Privasi — {APP}

**Berlaku efektif:** {DATE}  
**Pengendali data:** {DEV}  
**Aplikasi:** {APP} (`{PKGNAME}`), versi {VER}  
**Kontak privasi:** {EMAIL}  
**URL publik:** {PRIVACY}

## 1. Ringkasan

{APP} adalah aplikasi drum elektronik Android yang menerima trigger dari perangkat ESP32 rakitan melalui USB OTG. Aplikasi **tidak membuat akun**, **tidak menampilkan iklan**, **tidak memakai analytics**, dan **tidak mengirim data pribadi ke server ALTOMEDIA**.

Kami tidak menjual, menyewakan, atau membagikan data pribadi kepada pihak ketiga untuk pemasaran.

## 2. Data yang tidak kami kumpulkan

Kami tidak mengumpulkan:

- nama, email, nomor telepon, atau alamat;
- kontak, SMS, riwayat panggilan;
- foto, video, atau mikrofon;
- lokasi presisi untuk fitur lokasi;
- data kesehatan;
- riwayat penelusuran;
- ID iklan;
- data pembayaran;
- data akun Google.

## 3. Data yang diproses di perangkat

Aplikasi menyimpan pengaturan secara lokal di `SharedPreferences("alto")`:

- kit aktif, volume per pad, master/drum/reverb/delay;
- threshold, ceiling, sensitivity, curve, min/max velocity;
- pengaturan MIDI (out/in, channel, clock, BPM, note, velocity curve);
- nama/alamat MAC perangkat Bluetooth MIDI terakhir, jika pengguna memilih Bluetooth MIDI;
- status power dan preferensi tampilan.

Data ini **tidak dikirim** ke ALTOMEDIA. Data dapat dihapus dengan:

`Settings → Apps → AltoDrum → Storage → Clear data`

atau dengan uninstal aplikasi.

## 4. USB dan perangkat ESP32

Aplikasi meminta izin USB untuk membuka port serial ESP32. Data yang dibaca adalah paket trigger biner (12 byte) dan status firmware. Aplikasi juga dapat mengirim/menerima MIDI ke perangkat MIDI USB jika MIDI Studio diaktifkan.

Data USB/MIDI diproses secara lokal dan tidak dikirim ke server ALTOMEDIA.

## 5. Bluetooth MIDI

Jika pengguna mengaktifkan MIDI Bluetooth, aplikasi dapat memindai dan menyambung perangkat MIDI Bluetooth. Pada Android 12+, izin `BLUETOOTH_SCAN` dan `BLUETOOTH_CONNECT` digunakan. Pada Android 11 ke bawah, pemindaian BLE memerlukan `ACCESS_FINE_LOCATION`; aplikasi tidak menggunakan lokasi untuk keperluan lain.

Alamat MAC perangkat MIDI terakhir dapat disimpan lokal untuk menyambung ulang. Data ini tidak dikirim ke ALTOMEDIA.

## 6. Internet dan pembaruan

Aplikasi memakai `INTERNET` untuk:

- memeriksa `version.json` di GitHub;
- mengunduh APK pembaruan dari URL GitHub yang diizinkan;
- memverifikasi SHA-256 sebelum pemasangan.

Permintaan HTTPS tersebut mengirim alamat IP dan user-agent standar ke GitHub. GitHub adalah pihak ketiga independen dan dapat mencatat akses sesuai [Kebijakan Privasi GitHub](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement). ALTOMEDIA tidak menerima atau menyimpan log tersebut.

Aplikasi tidak memakai Firebase, crash reporting, analytics, atau server API ALTOMEDIA.

## 7. Email, Play Store, dan tautan eksternal

Tombol **Hubungi Admin** membuka aplikasi email. Tombol **Beri Rating** membuka Google Play Store. Email/Play Store memiliki kebijakan privasi masing-masing. Kami hanya menerima informasi yang pengguna kirim secara sukarela melalui email dukungan.

## 8. Anak-anak

Aplikasi tidak dirancang untuk anak di bawah 13 tahun. Aplikasi tidak mengumpulkan data pribadi dan tidak menampilkan iklan. Orang tua/wali harus mendampingi penggunaan perangkat keras dan audio.

## 9. Keamanan

- Update APK diverifikasi SHA-256 dan package name.
- URL APK dibatasi pada host GitHub yang diizinkan.
- Tidak ada password/akun di aplikasi.
- Tidak ada keystore/password di aplikasi.
- Data pengaturan disimpan di penyimpanan privat aplikasi.

Tidak ada sistem yang 100% aman. Laporkan masalah keamanan ke {EMAIL}.

## 10. Perubahan kebijakan

Kebijakan dapat diperbarui jika fitur/data berubah. Versi baru akan diberi tanggal efektif baru dan dipublikasikan di URL ini. Perubahan material akan diumumkan melalui catatan rilis.

## 11. Kontak

{DEV}  
Email: {EMAIL}  
Lokasi: Karawang, Jawa Barat, Indonesia

## Ringkasan Bahasa Inggris

AltoDrum does not create accounts, show ads, use analytics, or send personal data to ALTOMEDIA servers. Settings are stored locally. Internet is used only to check/download updates from GitHub over HTTPS; GitHub may log IP addresses under its own policy. USB/Bluetooth MIDI data stays on the device. Clear app data or uninstall to delete local data. Contact: {EMAIL}.
""")

w("04_LEGAL/TERMS_AND_CONDITIONS.md", f"""
# Syarat dan Ketentuan — {APP}

**Berlaku:** {DATE}  
**Penyedia:** {DEV}  
**Aplikasi:** {APP} (`{PKGNAME}`)

## 1. Penerimaan

Dengan mengunduh, memasang, atau menggunakan {APP}, Anda menyetujui syarat ini. Jika tidak setuju, jangan gunakan aplikasi.

## 2. Lisensi penggunaan

Kami memberikan lisensi terbatas, non-eksklusif, tidak dapat dipindahtangankan, dan dapat dicabut untuk menggunakan aplikasi pada perangkat yang Anda miliki/kendalikan, sesuai hukum yang berlaku.

Anda tidak boleh:

- menjual kembali aplikasi sebagai produk utuh tanpa izin;
- menghapus notice hak cipta;
- menggunakan aplikasi untuk melanggar hukum;
- menyebarkan malware atau memodifikasi aplikasi untuk menipu pengguna lain.

## 3. Perangkat keras dan risiko

Aplikasi ini berpasangan dengan ESP32, piezo, catu daya, dan ampli rakitan. Rangkaian elektronik adalah tanggung jawab pengguna. Kesalahan polaritas, tegangan, grounding, atau soldering dapat merusak ESP32, HP, ampli, atau melukai pengguna.

Selalu:

- gunakan resistor seri/bleeder dan clamp/TVS;
- ukur tegangan sebelum diberi daya;
- mulai volume rendah;
- jangan menyentuh rangkaian saat daya terhubung.

## 4. Audio dan volume

Suara drum dapat keras. Gunakan volume rendah saat pengujian. Jangan memakai earphone pada volume tinggi dalam waktu lama. Risiko gangguan pendengaran adalah tanggung jawab pengguna.

## 5. Ketersediaan dan perubahan

Kami dapat memperbarui, mengubah, atau menghentikan fitur. Pembaruan dapat mengubah kompatibilitas firmware/hardware. Kami tidak menjamin aplikasi bebas bug atau berjalan di semua perangkat.

## 6. Konten dan kekayaan intelektual

Nama, ikon, UI, kode, audio, dan dokumentasi {APP} dimiliki {DEV} atau pemberi lisensi. Hak cipta dilindungi. Lihat `COPYRIGHT_NOTICE.md`.

## 7. Layanan pihak ketiga

Aplikasi dapat membuka GitHub, email, Play Store, atau MIDI/perangkat USB pihak ketiga. Penggunaan layanan tersebut tunduk pada syarat masing-masing.

## 8. Penafian dan batasan tanggung jawab

Aplikasi disediakan **“AS IS”** dan **“AS AVAILABLE”**. Sejauh diizinkan hukum, {DEV} tidak bertanggung jawab atas kerusakan tidak langsung, kehilangan data, kerusakan hardware, atau kerugian akibat penggunaan. Tanggung jawab total tidak melebihi jumlah yang Anda bayarkan untuk aplikasi (aplikasi gratis: nol), sejauh diizinkan hukum.

## 9. Hukum yang berlaku

Syarat ini tunduk pada hukum Republik Indonesia. Sengketa diselesaikan secara musyawarah; jika gagal, melalui pengadilan yang berwenang di Indonesia.

## 10. Kontak

{DEV}  
Email: {EMAIL}
""")

w("04_LEGAL/DISCLAIMER.md", f"""
# Disclaimer — {APP}

## 1. Aplikasi dan hardware

{APP} adalah modul suara drum elektronik dan pengontrol untuk perangkat drum rakitan berbasis ESP32. Aplikasi tidak memproduksi, menjual, atau menjamin keamanan rangkaian hardware yang Anda rakit.

## 2. Risiko listrik dan audio

- Piezo dapat menghasilkan lonjakan tegangan.
- Sambungan langsung ke GPIO, polaritas salah, atau 5V ke GPIO dapat merusak ESP32/HP.
- Ground loop dapat menimbulkan noise.
- Volume tinggi dapat merusak pendengaran dan speaker.

Selalu gunakan proteksi yang dijelaskan di `TUTORIAL_ESP32_PIEZO.txt`, ukur dengan multimeter/osiloskop, dan mulai volume rendah.

## 3. Kinerja

Latency, kestabilan, dan kualitas audio berbeda pada setiap HP, kabel OTG, daya, dan ampli. Angka latency di dokumentasi adalah perkiraan, bukan jaminan.

## 4. Tidak ada jaminan

Aplikasi dan dokumentasi disediakan “AS IS”. Tidak ada jaminan cocok untuk tujuan tertentu, bebas bug, atau kompatibel dengan semua perangkat.

## 5. Bukan perangkat medis

Aplikasi bukan alat medis, terapi, atau alat keselamatan. Jangan menggunakannya untuk diagnosis/pengobatan.

## 6. Tautan eksternal

Tautan GitHub, email, Play Store, dan pihak ketiga bukan kendali ALTOMEDIA. Kami tidak bertanggung jawab atas konten/kebijakan mereka.

## 7. Kontak

{EMAIL}
""")

w("04_LEGAL/COPYRIGHT_NOTICE.md", f"""
# Copyright Notice

Copyright © 2026 **{DEV}**. All rights reserved.

## Aplikasi

- Nama: **{APP}**
- Package: `{PKGNAME}`
- Kode, UI, ikon, dokumentasi, dan aset visual: {DEV}, kecuali dinyatakan lain.
- Sampel audio: aset proyek {APP}; digunakan sesuai lisensi proyek.

## Merek

“ALTOMEDIA”, “ALTO DRUM”, dan logo terkait adalah identitas {DEV}. Penggunaan tanpa izin tertulis tidak diizinkan.

## Komponen pihak ketiga

- `usb-serial-for-android` (mik3y) — lisensi proyek open source; lihat repo asal.
- AndroidX Core — Apache License 2.0.
- JUnit — Eclipse Public License 1.0 (hanya test).
- Android MIDI API — bagian dari Android SDK.

Semua merek pihak ketiga adalah milik pemiliknya.

## Penggunaan yang diizinkan

- Menggunakan aplikasi pada perangkat sendiri.
- Menyertakan kutipan singkat dokumentasi dengan atribusi.
- Fork/modifikasi source sesuai lisensi yang berlaku.

## Penggunaan yang tidak diizinkan

- Menjual ulang aplikasi sebagai produk utuh tanpa izin.
- Menghapus notice hak cipta.
- Mengklaim aplikasi sebagai karya sendiri.
- Menggunakan merek/logo untuk menyesatkan.

## Kontak

{EMAIL}
""")

w("04_LEGAL/DATA_COLLECTION_DISCLOSURE.md", f"""
# Data Collection Disclosure

**Aplikasi:** {APP} {VER} (`{PKGNAME}`)  
**Tanggal:** {DATE}

## Ringkasan

Aplikasi **tidak mengumpulkan data pribadi** ke server ALTOMEDIA. Tidak ada akun, iklan, analytics, atau crash reporting.

## Tabel data

| Data | Dikumpulkan? | Disimpan di mana | Dikirim ke siapa | Tujuan |
|---|---|---|---|---|
| Nama/email/telepon | Tidak | — | — | — |
| Kontak/SMS | Tidak | — | — | — |
| Foto/mikrofon | Tidak | — | — | — |
| Lokasi | Tidak untuk fitur lokasi | — | — | Izin lama hanya untuk scan BLE Android ≤11 |
| Pengaturan drum | Ya, lokal | `SharedPreferences` | Tidak dikirim | Menyimpan preferensi |
| MAC MIDI BT terakhir | Ya, lokal | `SharedPreferences` | Tidak dikirim | Reconnect perangkat |
| Trigger USB | Diproses lokal | Memori | Tidak dikirim | Memicu audio |
| MIDI USB/BT | Diproses lokal | Memori | Tidak dikirim | MIDI out/in |
| Alamat IP saat update | Tidak disimpan ALTOMEDIA | Log GitHub | GitHub | Update APK |
| Email dukungan | Hanya jika Anda kirim | Email admin | Admin | Dukungan |

## Pihak ketiga

- **GitHub** — hosting `version.json`/APK; log akses sesuai kebijakan GitHub.
- **Google Play** — distribusi/rating; kebijakan Google.
- **Penyedia email** — jika pengguna mengirim email.

## Tidak ada

- Penjualan data.
- Iklan bertarget.
- Profiling.
- Data biometrik.
- Data pembayaran.

## Kontak

{EMAIL}
""")

w("04_LEGAL/DATA_DELETION_POLICY.md", f"""
# Data Deletion Policy

**Aplikasi:** {APP} (`{PKGNAME}`)

## 1. Tidak ada akun/server

Aplikasi tidak memiliki akun atau database server ALTOMEDIA. Karena itu tidak ada data akun yang perlu dihapus di server.

## 2. Data lokal

Data berikut tersimpan di perangkat:

- pengaturan kit/mixer/trigger/MIDI;
- alamat MAC MIDI Bluetooth terakhir;
- cache video splash;
- APK pembaruan yang diunduh.

### Cara menghapus

1. **Clear data**: `Settings → Apps → AltoDrum → Storage → Clear data`.
2. **Uninstall**: hapus aplikasi; data aplikasi ikut terhapus.
3. **Hapus cache/APK**: dari pengaturan penyimpanan aplikasi atau file manager.

## 3. Email dukungan

Jika Anda pernah mengirim email ke {EMAIL}, Anda dapat meminta penghapusan email tersebut. Kami akan menghapus sesuai kebutuhan operasional/legal. Sertakan alamat email yang digunakan.

## 4. Data pihak ketiga

GitHub/Google Play menyimpan log/akun sesuai kebijakan mereka. Permintaan penghapusan untuk data tersebut harus diajukan ke pihak terkait.

## 5. Waktu

Penghapusan lokal terjadi segera setelah clear data/uninstall. Permintaan penghapusan email diproses dalam waktu wajar (biasanya ≤30 hari), kecuali ada kewajiban hukum menyimpan.

## 6. Kontak

{EMAIL}
""")

w("04_LEGAL/APP_PERMISSIONS.md", f"""
# Informasi izin aplikasi

Aplikasi: {APP} {VER} (`{PKGNAME}`)

| Izin | Mengapa | Kapan | Data |
|---|---|---|---|
| `INTERNET` | Cek/unduh update GitHub | Saat cek update | IP dikirim ke GitHub |
| `REQUEST_INSTALL_PACKAGES` | Pasang APK update | Saat pengguna menekan Pasang | APK lokal |
| `POST_NOTIFICATIONS` | Notifikasi update | Android 13+ | Lokal |
| `BLUETOOTH_SCAN` | Scan MIDI BLE | Saat MIDI BT | Lokal |
| `BLUETOOTH_CONNECT` | Hubungkan MIDI BLE | Saat MIDI BT | Lokal |
| `BLUETOOTH`/`BLUETOOTH_ADMIN` | MIDI BT Android ≤11 | Saat MIDI BT | Lokal |
| `ACCESS_FINE_LOCATION` | Scan BLE Android ≤11 | Saat MIDI BT | Tidak disimpan |
| USB host feature | ESP32 trigger | Saat colok USB | Lokal |
| MIDI feature | MIDI API | Opsional | Lokal |

## Tidak diminta

Kamera, mikrofon, kontak, SMS, telepon, penyimpanan luas, lokasi untuk iklan.

## Penjelasan izin sensitif

- **REQUEST_INSTALL_PACKAGES**: hanya untuk update resmi dari GitHub setelah verifikasi SHA-256; pengguna tetap mengonfirmasi instalasi.
- **BLUETOOTH_SCAN**: `neverForLocation`; tidak digunakan untuk lokasi.
- **ACCESS_FINE_LOCATION**: hanya Android ≤11 untuk scan BLE; tidak untuk lokasi.
""")

w("04_LEGAL/SECURITY_INFORMATION.md", f"""
# Security Information

## 1. Update

- HTTPS ke `raw.githubusercontent.com`.
- Allowlist URL APK.
- Verifikasi SHA-256.
- Verifikasi package name.
- Pengguna mengonfirmasi instalasi.

## 2. Data

- Tidak ada akun/password.
- Tidak ada analytics/ads.
- Pengaturan lokal di penyimpanan privat aplikasi.
- Tidak ada server data ALTOMEDIA.

## 3. Permission

- Minimal sesuai fitur.
- Bluetooth/lokasi hanya untuk MIDI BT.
- `REQUEST_INSTALL_PACKAGES` hanya untuk update.

## 4. Hardware

- Proteksi piezo wajib.
- Jangan 5V ke GPIO.
- Hindari ground loop.
- Uji dengan volume rendah.

## 5. Supply chain

- Dependensi sedikit: usb-serial-for-android, AndroidX Core, JUnit.
- Build CI dari source.
- Jangan commit keystore/token.

## 6. Pelaporan

Laporkan kerentanan ke {EMAIL} dengan:

- versi aplikasi;
- langkah reproduksi;
- dampak;
- bukti (tanpa data pribadi orang lain).

Kami akan meninjau dan menindaklanjuti secara wajar.

## 7. Batasan

Tidak ada audit keamanan pihak ketiga. Uji perangkat fisik dan Play Console belum dilakukan.
""")

w("04_LEGAL/COOKIE_POLICY.md", f"""
# Cookie Policy

**Berlaku:** {DATE}

## Aplikasi Android

Aplikasi {APP} **tidak memakai cookie**, webview, atau pelacakan iklan. Tidak ada cookie yang disimpan oleh aplikasi.

## Website yang disediakan

Halaman HTML di `08_WEBSITE/` tidak menyertakan cookie, analytics, atau script iklan. Jika pemilik website menambahkan layanan pihak ketiga (misalnya analytics, komentar, atau iklan), kebijakan ini harus diperbarui dan consent diberlakukan sesuai hukum.

## Hosting

Penyedia hosting (misalnya GitHub Pages) dapat mencatat alamat IP dan user-agent dalam log server sesuai kebijakan penyedia. ALTOMEDIA tidak mengontrol log tersebut.

## Perubahan

Jika cookie/analytics ditambahkan, halaman ini akan diperbarui dengan kategori cookie, tujuan, durasi, dan cara menolak.

## Kontak

{EMAIL}
""")

print("legal docs done")
