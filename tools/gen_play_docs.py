from pathlib import Path
import textwrap

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "PAKET RILIS APLIKASI"
APP = "AltoDrum"
DEV = "ALTOMEDIA INDONESIA"
PKGNAME = "com.altomedia.altodrum"
VER = "0.1.90"
CODE = "90"
DATE = "31 Desember 2026"
EMAIL = "altomediaindonesia@gmail.com"
SITE = "https://kdsmedia.github.io/ALTODRUM/"
PRIVACY = SITE + "privacy-policy.html"
APK_SHA = "43bef3df00a47d29da3461d02a0bd466d7f6579409e6303d6404ac8bc7facc78"
AAB_SHA = "dc2dec3107549d68afa70ee263fd4af8c989c3a21fb00fd8923c9913f27fa53d"


def w(rel, text):
    p = PKG / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(textwrap.dedent(text).lstrip(), encoding="utf-8")
    print("wrote", rel)


w("03_PLAY_STORE/listing/NAMA_DESKRIPSI.md", f"""
# Store listing — {APP}

## Nama aplikasi (≤30 karakter)

**AltoDrum: Drum Elektronik**

## Deskripsi singkat (≤80 karakter)

**Drum elektronik Android dengan trigger piezo ESP32 lewat USB OTG.**

## Deskripsi lengkap (≤4000 karakter)

AltoDrum adalah modul suara drum elektronik Android untuk perangkat drum rakitan berbasis ESP32. Hubungkan ESP32 lewat USB OTG, pasang piezo pada pad, lalu mainkan drum dengan suara dari HP Anda.

Fitur utama:
• 10 drum kit: Acoustic Rock, Hard Rock, Heavy Metal, Jazz, Pop, Funk, Electronic, Latin, Dangdut, Studio Custom.
• 12 pad: Kick, Snare, Tom 1–3, Floor Tom, Close/Open Hi-Hat, Crash, Ride, Crash 2, Splash.
• Mixer volume per pad.
• Efek master, drum, reverb, dan delay.
• Trigger Setup: threshold, ceiling, sensitivity, curve, dan min/max velocity.
• MIDI Studio: MIDI Out/In USB & Bluetooth, note per pad, learn, program change, clock, velocity curve, panic, dan monitor.
• Update aplikasi dari GitHub dengan verifikasi SHA-256.
• Tampilan landscape, splash video, dan kontrol power.

Cara memakai:
1. Pasang APK.
2. Hubungkan HP ke ESP32 memakai kabel USB OTG yang mendukung data.
3. Izinkan akses USB.
4. Sambungkan jack headphone HP ke ampli/speaker aktif.
5. Pukul pad dan atur mixer/trigger sesuai selera.

Penting:
• Audio keluar dari jack headphone HP, bukan dari USB.
• ESP32 mendapat daya dari USB OTG; tidak perlu baterai. Gunakan OTG hub berdaya jika HP membatasi arus.
• Rangkaian piezo/ESP32 adalah rakitan pengguna. Gunakan resistor seri, bleeder, dan clamp/TVS; jangan memberi 5V ke GPIO.
• Latency dan kestabilan berbeda pada tiap HP dan perangkat.
• Aplikasi tidak meminta akun, tidak menampilkan iklan, dan tidak memakai analytics.
• Pengaturan disimpan lokal di perangkat.

Persyaratan:
• Android 8.0 (API 26) atau lebih baru.
• USB OTG dan kabel data.
• ESP32 WROOM-32 DevKit V1 dengan firmware AltoDrum v2 (atau firmware yang kompatibel).
• Jack headphone dan ampli/speaker aktif untuk output audio.
• Untuk MIDI Bluetooth: perangkat MIDI BLE dan izin Bluetooth.

Dukungan: {EMAIL}
Kebijakan privasi: {PRIVACY}

AltoDrum dikembangkan oleh {DEV}. Tidak ada klaim bahwa aplikasi menggantikan drum akustik profesional; hasil bergantung pada pad, piezo, rangkaian, HP, dan ampli yang digunakan.

## Kategori

**Musik & Audio** (Music & Audio). Alternatif yang kurang tepat: Tools. Pilih Musik & Audio karena fungsi utama adalah memutar sampel drum dan MIDI.

## Tag / kata kunci

electronic drum, drum module, drum elektrik, ESP32, piezo trigger, USB OTG, MIDI drum, drum Android, alat musik, ALTOMEDIA.

## Informasi kontak developer

- Nama: {DEV}
- Email: {EMAIL}
- Website: {SITE}
- Lokasi: Karawang, Jawa Barat, Indonesia
- Privacy: {PRIVACY}

## Catatan

- Nama/deskripsi tidak mengklaim peringkat, “terbaik”, atau kompatibilitas universal.
- Jangan menambahkan kata kunci berlebihan.
- Ganti `{SITE}` dan `{PRIVACY}` dengan URL yang benar-benar aktif sebelum publikasi.
""")

w("03_PLAY_STORE/listing/ASSET_SPECS.md", f"""
# Spesifikasi aset Play Store

| Aset | Berkas | Ukuran | Status |
|---|---|---|---|
| Ikon aplikasi | `03_PLAY_STORE/icon-512.png` | 512×512 PNG | Siap |
| Feature graphic | `03_PLAY_STORE/feature-graphic-1024x500.png` | 1024×500 PNG | Siap |
| Screenshot 1 | `screenshots/01-drum-play.png` | 1920×1080 PNG | Mockup |
| Screenshot 2 | `screenshots/02-drum-kit.png` | 1920×1080 PNG | Mockup |
| Screenshot 3 | `screenshots/03-mixer.png` | 1920×1080 PNG | Mockup |
| Screenshot 4 | `screenshots/04-trigger-setup.png` | 1920×1080 PNG | Mockup |
| Screenshot 5 | `screenshots/05-midi-studio.png` | 1920×1080 PNG | Mockup |
| Screenshot 6 | `screenshots/06-settings.png` | 1920×1080 PNG | Mockup |
| Banner promosi | `promo/og-image-1200x630.png` | 1200×630 PNG | Siap |
| Thumbnail | `promo/thumbnail-800x450.png` | 800×450 PNG | Siap |

## Syarat Google Play

- Ikon: 512×512 PNG 32-bit.
- Feature graphic: 1024×500 PNG/JPEG, tanpa alpha.
- Screenshot: minimal 2, maksimal 8; sisi terpendek 320 px, sisi terpanjang 3840 px; rasio maksimal 2:1. 1920×1080 memenuhi.
- Tidak boleh menampilkan perangkat palsu, rating palsu, atau klaim yang menyesatkan.
- Screenshot harus mewakili aplikasi.

## Catatan penting

Screenshot di paket ini adalah **mockup** yang dibuat dari aset aplikasi, bukan capture perangkat. Sebelum unggah Play Store:

1. Ambil screenshot dari HP nyata pada layar Drum Play, Drum Kit, Mixer, Trigger Setup, MIDI Studio, dan Pengaturan.
2. Gunakan resolusi minimal 1080×1920 (landscape 1920×1080).
3. Ganti file dengan nama yang sama agar tautan tidak berubah.
4. Periksa tidak ada data pribadi/notifikasi pribadi di screenshot.
""")

w("03_PLAY_STORE/listing/CONTACT.md", f"""
# Kontak developer

- **Developer:** {DEV}
- **Email:** {EMAIL}
- **Website:** {SITE}
- **Privacy Policy:** {PRIVACY}
- **Lokasi:** Karawang, Jawa Barat, Indonesia
- **Bahasa dukungan:** Indonesia (utama), Inggris (terbatas)

## Waktu respons

Dukungan diberikan secara wajar melalui email. Sertakan:

- versi aplikasi (0.1.90),
- tipe HP dan versi Android,
- board ESP32/firmware,
- langkah reproduksi,
- screenshot/logcat jika ada.

## Jangan kirim

- password/keystore,
- data pribadi orang lain,
- file APK dari sumber tidak resmi.
""")

w("06_PLAY_CONSOLE/README.md", f"""
# Panduan pengisian Google Play Console

Dokumen ini berisi jawaban yang sesuai kondisi aplikasi **{APP} {VER}**. Tampilan Play Console dapat berubah; gunakan nama field/menu sebagai panduan.

## Urutan

1. Buat akun developer dan verifikasi identitas.
2. Buat aplikasi baru.
3. Isi App content: privacy, ads, content rating, target audience, data safety, app access.
4. Isi Store listing: nama, deskripsi, ikon, feature graphic, screenshot.
5. Unggah AAB ke Internal testing.
6. Uji dengan penguji internal.
7. Closed testing jika diwajibkan.
8. Ajukan production access.
9. Kirim untuk review.
10. Tangani penolakan jika ada.
11. Terbitkan dan pantau.

## Berkas

- `STORE_LISTING.md`
- `APP_ACCESS.md`
- `ADS_DECLARATION.md`
- `CONTENT_RATING.md`
- `TARGET_AUDIENCE.md`
- `DATA_SAFETY.md`
- `PERMISSIONS_DECLARATION.md`
- `PRICING_DISTRIBUTION.md`
- `PRIVACY_URL.md`
- `REVIEW_CHECKLIST.md`

## Catatan

- Jangan mengisi “ya” untuk iklan/analytics jika tidak ada.
- Jangan mengunggah screenshot mockup ke production; ganti dengan capture perangkat.
- `REQUEST_INSTALL_PACKAGES` harus dijelaskan sebagai update resmi, bukan toko aplikasi.
""")

w("06_PLAY_CONSOLE/STORE_LISTING.md", f"""
# Store listing Play Console

## Nama aplikasi

`AltoDrum: Drum Elektronik`

## Deskripsi singkat

`Drum elektronik Android dengan trigger piezo ESP32 lewat USB OTG.`

## Deskripsi lengkap

Gunakan teks di `03_PLAY_STORE/listing/NAMA_DESKRIPSI.md` (bagian “Deskripsi lengkap”). Panjang di bawah 4000 karakter.

## Kategori

`Musik & Audio`

## Tag

`electronic drum`, `drum module`, `ESP32`, `piezo`, `USB OTG`, `MIDI`.

## Kontak

- Email: {EMAIL}
- Website: {SITE}
- Privacy: {PRIVACY}

## Grafik

- Ikon 512: `03_PLAY_STORE/icon-512.png`
- Feature graphic: `03_PLAY_STORE/feature-graphic-1024x500.png`
- Screenshot: `03_PLAY_STORE/screenshots/` (ganti mockup dengan capture perangkat)
- Video: opsional; jika ada, unggah ke YouTube dan masukkan URL.

## Catatan

- Jangan mencantumkan “download APK” di luar Play Store.
- Jangan memakai kata “terbaik”, “nomor 1”, atau klaim kompatibilitas semua HP.
""")

w("06_PLAY_CONSOLE/APP_ACCESS.md", f"""
# App access

## Pertanyaan

“Apakah aplikasi memiliki bagian yang dibatasi dan memerlukan kredensial?”

## Jawaban

**Tidak ada login/kredensial.** Semua fitur aplikasi dapat dibuka tanpa akun.

## Penjelasan untuk reviewer

- Aplikasi tidak memiliki akun, langganan, atau konten berbayar.
- Fitur utama membutuhkan hardware ESP32 melalui USB OTG. Reviewer dapat membuka aplikasi dan melihat UI tanpa hardware; fitur trigger memerlukan hardware.
- Audio output memerlukan jack headphone/ampli; UI tetap dapat diuji tanpa audio.
- MIDI Studio memerlukan periferal MIDI; fitur opsional.
- Tidak ada test account yang perlu diberikan.

## Catatan

Jika Play Console menanyakan “login required”, pilih **No**. Jangan membuat kredensial palsu.
""")

w("06_PLAY_CONSOLE/ADS_DECLARATION.md", f"""
# Ads declaration

## Jawaban

**Aplikasi tidak menampilkan iklan.**

- Tidak ada SDK iklan.
- Tidak ada banner/interstitial/rewarded.
- Tidak ada pembelian dalam aplikasi.
- Tidak ada penawaran berbayar.

## Catatan

Jika di masa depan menambahkan iklan, deklarasi ini harus diubah dan privacy policy diperbarui.
""")

w("06_PLAY_CONSOLE/CONTENT_RATING.md", f"""
# Content rating

## Kategori aplikasi

Musik & Audio; utilitas/hardware.

## Jawaban kuesioner (ringkasan)

- Kekerasan: tidak.
- Konten seksual/nuditas: tidak.
- Bahasa kasar: tidak.
- Narkoba/alkohol/tembakau: tidak.
- Perjudian: tidak.
- Konten menakutkan: tidak.
- UGC/chat/sharing: tidak.
- Iklan: tidak.
- Pembelian: tidak.
- Lokasi: tidak untuk iklan.
- Tautan eksternal: email, Play Store, GitHub (update).

## Perkiraan rating

IARC/Google Play biasanya memberikan **Everyone / PEGI 3 / rated for all** untuk aplikasi tanpa konten sensitif. Rating final ditentukan oleh IARC/Play Console, bukan oleh dokumen ini.

## Catatan

- Aplikasi memiliki tautan eksternal dan update APK; pastikan reviewer dapat memahami bahwa itu bukan toko aplikasi.
- Jangan memilih kategori “Children” kecuali aplikasi memang dirancang untuk anak dan memenuhi Families Policy.
""")

w("06_PLAY_CONSOLE/TARGET_AUDIENCE.md", f"""
# Target audience

## Jawaban

- **Kelompok usia:** 13–17 dan 18+.
- **Bukan untuk anak di bawah 13.**
- **Tidak mengikuti Families Policy.**
- **Tidak menampilkan iklan.**

## Alasan

- Aplikasi melibatkan perakitan elektronik, tegangan piezo, ampli, dan volume audio.
- Membutuhkan pemahaman hardware dan keselamatan listrik.
- Tidak ada konten anak, karakter, atau gameplay anak.

## Catatan

Jika memilih 13+, Play Console mungkin meminta konfirmasi bahwa aplikasi tidak menarik untuk anak. Pastikan store listing tidak menampilkan maskot/anak.
""")

w("06_PLAY_CONSOLE/DATA_SAFETY.md", f"""
# Data safety

## Ringkasan

Aplikasi **tidak mengumpulkan atau membagikan data pengguna** ke ALTOMEDIA. Tidak ada akun, analytics, iklan, atau crash reporting.

## Jawaban utama

| Pertanyaan | Jawaban |
|---|---|
| Apakah aplikasi mengumpulkan data? | **Tidak** |
| Apakah aplikasi membagikan data? | **Tidak** |
| Apakah data dienkripsi saat transit? | Tidak berlaku untuk data yang dikumpulkan; update memakai HTTPS |
| Apakah pengguna dapat meminta penghapusan? | **Ya** — clear data/uninstall; tidak ada data server |
| Apakah aplikasi memakai cookie? | Tidak |
| Apakah aplikasi memakai ID iklan? | Tidak |
| Apakah aplikasi memakai analytics? | Tidak |
| Apakah aplikasi memakai crash reporting? | Tidak |

## Data lokal (tidak dianggap “collected” oleh developer)

- pengaturan kit/mixer/trigger/MIDI;
- MAC MIDI Bluetooth terakhir;
- cache video;
- APK update.

Data ini tidak dikirim ke ALTOMEDIA.

## Pihak ketiga

- GitHub: hosting update; dapat mencatat IP.
- Google Play: distribusi/rating.
- Email: hanya jika pengguna menghubungi.

## Penjelasan untuk reviewer

- Tidak ada login.
- Tidak ada iklan.
- Tidak ada layanan analytics.
- Izin Bluetooth/lokasi hanya untuk MIDI BLE.
- Izin instalasi hanya untuk update resmi.

## Catatan

Jika Play Console menanyakan “data collected”, jawab **No** untuk semua kategori. Jika kebijakan internal menganggap IP address yang dikirim ke GitHub sebagai “collection”, konsultasikan dengan reviewer; namun aplikasi tidak menyimpan/menjual data tersebut.
""")

w("06_PLAY_CONSOLE/PERMISSIONS_DECLARATION.md", f"""
# Permissions declaration

## `REQUEST_INSTALL_PACKAGES`

**Digunakan?** Ya.

**Tujuan:** memasang APK pembaruan resmi AltoDrum yang diunduh dari GitHub setelah verifikasi SHA-256 dan package name. Pengguna harus mengaktifkan izin “Install unknown apps” dan mengonfirmasi instalasi.

**Bukan:** toko aplikasi, sideloading aplikasi pihak ketiga, atau instalasi otomatis tanpa persetujuan.

**Jika ditolak Play:** hapus alur update APK mandiri dan arahkan pengguna ke Play Store. Perubahan ini memerlukan update aplikasi.

## `BLUETOOTH_SCAN`

- `neverForLocation`.
- Hanya saat pengguna mengaktifkan MIDI Bluetooth.
- Tidak untuk lokasi/iklan.

## `BLUETOOTH_CONNECT`

- Hanya untuk MIDI Bluetooth.

## `ACCESS_FINE_LOCATION` (maxSdkVersion 30)

- Hanya untuk scan BLE pada Android 11 ke bawah.
- Tidak disimpan/dikirim.

## `POST_NOTIFICATIONS`

- Notifikasi update lokal.
- Tidak ada push/FCM.

## `INTERNET`

- Cek/unduh update GitHub.

## USB host

- `android.hardware.usb.host` required=true; fitur inti.

## Catatan

Sertakan video/screenshot alur update jika Play meminta bukti. Jangan mengklaim izin yang tidak dipakai.
""")

w("06_PLAY_CONSOLE/PRICING_DISTRIBUTION.md", f"""
# Pricing dan distribusi

- **Harga:** Gratis.
- **In-app purchases:** Tidak.
- **Langganan:** Tidak.
- **Iklan:** Tidak.
- **Negara:** Semua negara yang didukung Google Play; prioritas Indonesia.
- **Perangkat:** Android 8.0+; USB host wajib.
- **Tablet/lipat:** didukung secara UI landscape; uji perangkat.
- **Program:** tidak mengikuti Families, tidak mengikuti Play Pass.

## Catatan

- Jika ingin membatasi ke Indonesia terlebih dahulu, pilih negara Indonesia; perbarui saat siap global.
- AAB 0.1.90 siap untuk internal testing.
- Jangan mengaktifkan production sebelum uji perangkat dan privacy URL aktif.
""")

w("06_PLAY_CONSOLE/PRIVACY_URL.md", f"""
# Privacy policy URL

## URL yang direkomendasikan

`{PRIVACY}`

## Status

Halaman privacy policy sudah dibuat di `08_WEBSITE/privacy-policy.html`. URL di atas baru aktif setelah GitHub Pages/hosting diaktifkan oleh pemilik repo.

## Cara mengaktifkan GitHub Pages

1. Buka repo `kdsmedia/ALTODRUM` → Settings → Pages.
2. Source: branch `main`, folder `/` atau `/docs`.
3. Salin isi `08_WEBSITE/` ke root/`docs` repo.
4. Tunggu deployment; buka URL.
5. Pastikan halaman dapat diakses tanpa login dan menampilkan kebijakan terbaru.

## Alternatif hosting

- Netlify/Vercel/Cloudflare Pages.
- Hosting web biasa.
- Jangan memakai URL `file://`, Google Drive, atau halaman yang memerlukan login.

## Catatan

- Play Console memerlukan URL publik yang valid.
- Perbarui URL di store listing dan Data safety setelah hosting aktif.
""")

w("06_PLAY_CONSOLE/REVIEW_CHECKLIST.md", f"""
# Checklist review Play Console

## Sebelum unggah

- [ ] AAB 0.1.90 siap.
- [ ] Nama/deskripsi final.
- [ ] Ikon 512 dan feature graphic 1024×500.
- [ ] Screenshot perangkat nyata (bukan mockup).
- [ ] Privacy policy URL aktif.
- [ ] Data safety diisi.
- [ ] Content rating diisi.
- [ ] Target audience 13+.
- [ ] App access “No login”.
- [ ] Ads “No”.
- [ ] Permissions declaration `REQUEST_INSTALL_PACKAGES`.
- [ ] Kontak developer aktif.

## Internal testing

- [ ] AAB diunggah.
- [ ] Catatan rilis diisi.
- [ ] Penguji ditambahkan.
- [ ] Link opt-in dibagikan.
- [ ] Uji instalasi dari Play.
- [ ] Uji USB/ESP32/audio/MIDI.
- [ ] Tidak ada crash blocker.

## Sebelum production

- [ ] Closed testing selesai (jika diwajibkan).
- [ ] Semua temuan blocker diperbaiki.
- [ ] Privacy/Data safety konsisten.
- [ ] Screenshot final.
- [ ] Kebijakan `REQUEST_INSTALL_PACKAGES` diterima.
- [ ] Review checklist internal selesai.

## Setelah tayang

- [ ] Pantau crash/ANR.
- [ ] Pantau ulasan.
- [ ] Siapkan update berikutnya.
""")

print("play docs done")
