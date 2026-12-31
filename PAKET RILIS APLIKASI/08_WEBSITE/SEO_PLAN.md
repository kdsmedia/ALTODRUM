# Rencana SEO — AltoDrum

## Identitas situs

- Nama situs: **AltoDrum — ALTOMEDIA INDONESIA**
- Base URL: `https://kdsmedia.github.io/ALTODRUM/`
- Bahasa: Indonesia (`id-ID`)
- Fokus: drum elektronik Android, trigger piezo ESP32, USB OTG, MIDI drum.
- Nada: teknis, jujur, tidak mengklaim peringkat.

## SEO title & meta

| Halaman | Title | Meta description | Fokus |
|---|---|---|---|
| index.html | AltoDrum — Drum Elektronik Android + Trigger ESP32 | Aplikasi drum elektronik Android dengan trigger piezo ESP32 via USB OTG. 10 kit, 12 pad, mixer, trigger, MIDI. | drum elektronik Android |
| blog.html | Artikel AltoDrum — Panduan, Fitur, Troubleshooting | Kumpulan artikel AltoDrum... | artikel AltoDrum |
| about.html | Tentang AltoDrum — ALTOMEDIA INDONESIA | Tentang aplikasi, fitur, arsitektur, privasi, batasan. | tentang AltoDrum |
| contact.html | Kontak AltoDrum — ALTOMEDIA INDONESIA | Hubungi ALTOMEDIA untuk dukungan. | kontak AltoDrum |
| faq.html | FAQ AltoDrum — Pertanyaan Umum | Jawaban baterai, USB, audio, latency, firmware, MIDI. | FAQ AltoDrum |
| privacy-policy.html | Privacy Policy | Kebijakan privasi. | privacy AltoDrum |
| terms.html | Terms & Conditions | Syarat dan ketentuan. | terms AltoDrum |
| disclaimer.html | Disclaimer | Disclaimer hardware/audio. | disclaimer AltoDrum |

## Artikel

| No | URL slug | SEO title | Fokus keyword | Meta description |
|---|---|---|---|---|
| 1 | [01-pengenalan-alto-drum.html](articles/01-pengenalan-alto-drum.html) | AltoDrum: Drum Elektronik Android + Trigger ESP32 | drum elektronik Android | Mengenal AltoDrum, aplikasi drum elektronik Android yang menerima trigger piezo dari ESP32 lewat USB OTG dan memutar audio lewat jack headphone. || 2 | [02-latar-belakang-tujuan.html](articles/02-latar-belakang-tujuan.html) | Latar Belakang dan Tujuan Pembuatan AltoDrum | drum elektronik rakitan | Alasan di balik AltoDrum: drum elektronik yang dapat dirakit, memakai ESP32 untuk trigger piezo, dan memanfaatkan HP sebagai sumber suara. || 3 | [03-fitur-keunggulan.html](articles/03-fitur-keunggulan.html) | Fitur dan Keunggulan AltoDrum | fitur AltoDrum | 10 kit drum, 12 pad, mixer, efek, trigger setup, MIDI Studio, update SHA-256, dan privasi lokal dalam satu aplikasi drum Android. || 4 | [04-cara-menggunakan.html](articles/04-cara-menggunakan.html) | Cara Menggunakan AltoDrum: Panduan Lengkap | cara menggunakan AltoDrum | Panduan menggunakan AltoDrum: instal APK, hubungkan ESP32 USB OTG, atur audio jack headphone, mainkan pad, mixer, trigger, dan MIDI. || 5 | [05-tutorial-instalasi.html](articles/05-tutorial-instalasi.html) | Tutorial Instalasi AltoDrum APK + Firmware ESP32 | tutorial instalasi AltoDrum | Langkah instalasi APK AltoDrum, upload firmware ESP32, wiring piezo yang aman, kalibrasi, dan uji pertama. || 6 | [06-panduan-fitur.html](articles/06-panduan-fitur.html) | Panduan Fitur AltoDrum: Drum Play, Mixer, Trigger, MIDI | panduan fitur AltoDrum | Penjelasan setiap fitur AltoDrum: Drum Play, Drum Kit, Mixer, Efek, Trigger Setup, MIDI Studio, Pengaturan, power, splash, dan update. || 7 | [07-faq.html](articles/07-faq.html) | FAQ AltoDrum: Pertanyaan Umum Drum Elektronik ESP32 | FAQ AltoDrum | Jawaban pertanyaan umum AltoDrum: baterai, USB OTG, audio, latency, firmware, kit, MIDI, update, dan keamanan. || 8 | [08-pembaruan-riwayat-versi.html](articles/08-pembaruan-riwayat-versi.html) | Riwayat Versi dan Pembaruan AltoDrum 0.1.90 | pembaruan AltoDrum | Riwayat versi AltoDrum, perubahan 0.1.90, cara update APK, verifikasi SHA-256, dan kompatibilitas. || 9 | [09-troubleshooting.html](articles/09-troubleshooting.html) | Troubleshooting AltoDrum: ESP32, Audio, Latency, Update | troubleshooting AltoDrum | Solusi masalah AltoDrum: ESP32 tidak terdeteksi, tidak ada suara, delay, kick kecil, double-hit, ADC2, update, dan MIDI. || 10 | [10-pengumuman-resmi.html](articles/10-pengumuman-resmi.html) | Pengumuman Rilis AltoDrum 0.1.90 | rilis AltoDrum 0.1.90 | Pengumuman resmi AltoDrum 0.1.90: trigger USB lebih responsif, kick lebih terdengar, volume output, splash, MIDI Studio, dan tutorial wiring. |

## Heading

- Setiap artikel memakai satu H1 (judul artikel).
- H2 untuk bagian utama; H3 untuk subbagian/FAQ.
- Tidak menumpuk keyword; keyword muncul natural di judul, lead, H2, dan body.
- Panjang artikel 500–900 kata; FAQ 12 pertanyaan.

## Internal linking

- Home → artikel pengenalan, instalasi, fitur, FAQ.
- Artikel → minimal 2 artikel terkait + halaman legal.
- Blog → semua artikel.
- Footer → About, FAQ, riwayat, kontak, legal.
- Artikel instalasi → troubleshooting, fitur.
- Artikel fitur → cara pakai, panduan fitur.
- FAQ → troubleshooting, update.

## Alt text

- Screenshot: deskripsi layar (Drum Play, Drum Kit, Mixer, Trigger Setup, MIDI Studio, Pengaturan).
- Ikon: “Ikon aplikasi AltoDrum”.
- Feature graphic: “Feature graphic AltoDrum”.
- Tidak memakai alt “gambar” atau keyword stuffing.

## Open Graph & Twitter

- `og:type` website/article.
- `og:title`, `og:description`, `og:image` (1200×630), `og:url`, `og:locale=id_ID`.
- `twitter:card=summary_large_image`.
- Gambar: `assets/images/og-image.png`.

## Schema

- Home: `SoftwareApplication` + `Organization`.
- Artikel: `Article` (headline, description, image, datePublished, dateModified, author, publisher).
- FAQ: `FAQPage`.
- Halaman legal: `WebPage` (template dasar).
- Tidak memakai `AggregateRating` karena belum ada rating nyata.

## Sitemap & robots

- `sitemap.xml` memuat home, blog, about, contact, FAQ, legal, 10 artikel.
- `robots.txt` mengizinkan crawl dan menunjuk sitemap.
- `lastmod`: 2026-12-28.

## Thumbnail/banner

- Thumbnail 800×450: `assets/images/thumbnail.png`.
- OG 1200×630: `assets/images/og-image.png`.
- Feature 1024×500: `assets/images/feature-graphic.png`.

## Larangan

- Tidak membeli backlink.
- Tidak membuat klaim “nomor 1”, “terbaik”, atau rating palsu.
- Tidak keyword stuffing.
- Tidak menyalin deskripsi Play Store mentah.
- Tidak menampilkan screenshot palsu sebagai hasil perangkat.

## Pengukuran

- Gunakan Google Search Console setelah domain aktif.
- Pantau query “AltoDrum”, “drum elektronik ESP32”, “piezo trigger Android”.
- Perbarui artikel saat fitur berubah.
