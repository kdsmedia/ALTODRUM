from pathlib import Path
import sys, json, html
sys.path.insert(0, str(Path(__file__).resolve().parent))
from site_common import WEB, PKG, SITE, APP, DEV, EMAIL, DATE, VER, write_css, render
from gen_articles import ARTICLES
import markdown

write_css()

# JS
(WEB / "js").mkdir(parents=True, exist_ok=True)
(WEB / "js/site.js").write_text("""document.addEventListener('DOMContentLoaded',function(){
  var b=document.querySelector('.nav-toggle'),n=document.querySelector('.nav');
  if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');});}
});
""", encoding="utf-8")

# 404
render("404.html", "Halaman tidak ditemukan | AltoDrum", "Halaman yang Anda cari tidak ditemukan.", "AltoDrum, 404", """<div class="wrap section"><p class="eyebrow">404</p><h1>Halaman tidak ditemukan</h1><p class="lead">Periksa URL atau kembali ke beranda.</p><div class="actions"><a class="btn btn-primary" href="index.html">Beranda</a><a class="btn btn-ghost" href="blog.html">Artikel</a></div></div>""")

# Index
cards = ""
for a in ARTICLES[:6]:
    cards += f'<a class="card" href="articles/{a["slug"]}.html"><img class="card-img" src="assets/images/{a["image"]}" alt="{a["imagealt"]}" loading="lazy"><h3>{a["title"]}</h3><p>{a["desc"]}</p><span class="more">Baca artikel →</span></a>'
index_schema = {
    "@context": "https://schema.org",
    "@type": "SoftwareApplication",
    "name": APP,
    "applicationCategory": "MusicApplication",
    "operatingSystem": "Android 8.0+",
    "softwareVersion": VER,
    "description": "Aplikasi drum elektronik Android dengan trigger piezo ESP32 lewat USB OTG. Audio keluar dari jack headphone ke ampli/speaker.",
    "offers": {"@type": "Offer", "price": "0", "priceCurrency": "IDR"},
    "publisher": {"@type": "Organization", "name": DEV, "email": EMAIL},
    "url": SITE,
    "image": SITE + "assets/images/og-image.png",
}
index_extra = '<script type="application/ld+json">' + json.dumps(index_schema, ensure_ascii=False) + '</script>'
index_body = f"""<section class="hero wrap">
<div>
<p class="eyebrow">Drum elektronik Android + ESP32</p>
<h1>Drum yang dapat dirakit, dipelajari, dan dimainkan.</h1>
<p class="lead">AltoDrum menerima trigger piezo dari ESP32 lewat USB OTG, memutar 10 kit drum di Android, dan mengeluarkan audio lewat jack headphone ke ampli/speaker aktif. Tanpa akun, tanpa iklan, pengaturan lokal.</p>
<div class="chips"><span class="chip">10 drum kit</span><span class="chip">12 pad</span><span class="chip">USB OTG</span><span class="chip">MIDI Studio</span><span class="chip">Tanpa iklan</span></div>
<div class="actions"><a class="btn btn-primary" href="articles/05-tutorial-instalasi.html">Mulai instalasi</a><a class="btn btn-ghost" href="articles/01-pengenalan-alto-drum.html">Kenali AltoDrum</a></div>
</div>
<div class="hero-art"><img src="assets/images/screenshot-drum-play.png" alt="Layar Drum Play AltoDrum dengan pad drum dan LCD" width="1920" height="1080"></div>
</section>
<section class="wrap section">
<div class="section-head"><div><p class="eyebrow">Fitur</p><h2>Dirancang untuk latihan dan eksperimen</h2></div><p>Fitur yang benar-benar ada di build {VER}.</p></div>
<div class="grid">
<div class="card"><div class="feature"><div class="icon">10</div><div><h3>10 kit drum</h3><p>Acoustic Rock sampai Studio Custom, dengan warna visual berbeda.</p></div></div></div>
<div class="card"><div class="feature"><div class="icon">12</div><div><h3>12 pad</h3><p>Kick, snare, tom, floor tom, hi-hat, crash, ride, splash.</p></div></div></div>
<div class="card"><div class="feature"><div class="icon">M</div><div><h3>Mixer &amp; efek</h3><p>Volume per pad, master, drum, reverb, delay.</p></div></div></div>
<div class="card"><div class="feature"><div class="icon">T</div><div><h3>Trigger Setup</h3><p>Threshold, ceiling, sensitivity, curve, min/max velocity.</p></div></div></div>
<div class="card"><div class="feature"><div class="icon">♪</div><div><h3>MIDI Studio</h3><p>USB/Bluetooth MIDI, learn, program change, clock.</p></div></div></div>
<div class="card"><div class="feature"><div class="icon">✓</div><div><h3>Privasi</h3><p>Tanpa akun, iklan, analytics, atau server data ALTOMEDIA.</p></div></div></div>
</div>
</section>
<section class="wrap section">
<div class="split">
<div><p class="eyebrow">Cara kerja</p><h2>USB untuk trigger, jack headphone untuk audio.</h2>
<p>ESP32 membaca piezo dan mengirim paket serial 12 byte. Android mem-parsing trigger dan memutar sampel. Audio tidak lewat USB; audio keluar dari jack headphone ke ampli/speaker aktif.</p>
<ul><li>Firmware v2, 12 input, 921600 baud.</li><li>HIT diproses langsung di thread serial.</li><li>Buffer audio 192 frame untuk latency lebih rendah.</li><li>Pengaturan tersimpan lokal.</li></ul>
<div class="actions"><a class="btn btn-primary" href="articles/02-latar-belakang-tujuan.html">Baca latar belakang</a></div></div>
<img class="shot" src="assets/images/screenshot-trigger.png" alt="Layar Trigger Setup AltoDrum" loading="lazy">
</div>
</section>
<section class="wrap section">
<div class="section-head"><div><p class="eyebrow">Artikel</p><h2>Panduan dan catatan pengembangan</h2></div><a class="btn btn-ghost" href="blog.html">Semua artikel</a></div>
<div class="grid">{cards}</div>
</section>
<section class="wrap section">
<div class="notice"><strong>Penting:</strong> AltoDrum membutuhkan perangkat keras rakitan ESP32 + piezo. Baca tutorial wiring, gunakan proteksi, ukur tegangan, dan mulai volume rendah. Screenshot di situs ini adalah visual aplikasi; hasil perangkat dapat berbeda.</div>
</section>"""
render("index.html", "AltoDrum — Drum Elektronik Android + Trigger ESP32", "AltoDrum: aplikasi drum elektronik Android dengan trigger piezo ESP32 via USB OTG. 10 kit, 12 pad, mixer, trigger setup, MIDI Studio. Audio via jack headphone.", "AltoDrum, drum elektronik Android, trigger ESP32, piezo, USB OTG, MIDI drum, ALTOMEDIA", index_body, extra=index_extra)

# Blog
blog_cards = ""
for a in ARTICLES:
    blog_cards += f'<a class="card" href="articles/{a["slug"]}.html"><img class="card-img" src="assets/images/{a["image"]}" alt="{a["imagealt"]}" loading="lazy"><h3>{a["title"]}</h3><p>{a["desc"]}</p><span class="more">Baca →</span></a>'
render("blog.html", "Artikel AltoDrum — Panduan, Fitur, dan Troubleshooting", "Kumpulan artikel AltoDrum: pengenalan, latar belakang, fitur, cara pakai, instalasi, FAQ, update, troubleshooting, dan pengumuman rilis.", "artikel AltoDrum, panduan drum elektronik, ESP32, piezo", f"""<div class="wrap section"><p class="eyebrow">Artikel</p><h1>Panduan AltoDrum</h1><p class="lead">10 artikel long-form tentang aplikasi, hardware, dan pemeliharaan.</p><div class="grid">{blog_cards}</div></div>""")

# About
render("about.html", "Tentang AltoDrum — ALTOMEDIA INDONESIA", "Tentang aplikasi AltoDrum: drum elektronik Android + ESP32, fitur, arsitektur, privasi, dan batasan.", "tentang AltoDrum, ALTOMEDIA INDONESIA, drum elektronik", f"""<div class="wrap section"><p class="eyebrow">Tentang</p><h1>Tentang AltoDrum</h1>
<div class="prose">
<p>AltoDrum adalah modul suara drum elektronik Android dan pengontrol untuk perangkat drum rakitan berbasis ESP32. Aplikasi menerima trigger piezo dari ESP32 melalui USB OTG, memutar sampel drum, dan mengeluarkan audio melalui jack headphone ke ampli/speaker aktif.</p>
<h2>Pengembang</h2><p>{DEV}, Karawang, Jawa Barat, Indonesia. Kontak: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Versi</h2><p>Build {VER} (version code 90). Minimum Android 8.0, target Android 16.</p>
<h2>Fitur</h2><p>10 kit, 12 pad, mixer per pad, efek, trigger setup, MIDI Studio USB/Bluetooth, update APK dengan SHA-256, splash video, dan pengaturan lokal.</p>
<h2>Privasi</h2><p>Tidak ada akun, iklan, analytics, atau server data ALTOMEDIA. Internet hanya untuk update GitHub. Baca <a href="privacy-policy.html">Privacy Policy</a>.</p>
<h2>Batasan</h2><p>Hasil audio/latency bergantung pada HP, kabel OTG, daya, piezo, mounting, dan ampli. Perakitan hardware adalah tanggung jawab pengguna. Uji perangkat fisik dan baca tutorial sebelum merakit.</p>
<h2>Kontak</h2><p>Email: <a href="mailto:{EMAIL}">{EMAIL}</a>. Untuk dukungan, sertakan versi, HP, Android, board/firmware, dan langkah reproduksi.</p>
</div></div>""")

# Contact
render("contact.html", "Kontak AltoDrum — ALTOMEDIA INDONESIA", "Hubungi ALTOMEDIA INDONESIA untuk dukungan AltoDrum, pertanyaan hardware, atau laporan bug.", "kontak AltoDrum, dukungan, ALTOMEDIA", f"""<div class="wrap section"><p class="eyebrow">Kontak</p><h1>Hubungi kami</h1><p class="lead">Dukungan melalui email. Kami tidak meminta password, keystore, atau data pribadi orang lain.</p>
<div class="contact-box">
<div class="card"><h3>Email</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p><p>Subjek: Dukungan AltoDrum {VER}</p><p>Sertakan versi aplikasi, tipe HP, versi Android, board/firmware, dan langkah reproduksi.</p></div>
<div class="card"><h3>Informasi</h3><p>Developer: {DEV}<br>Lokasi: Karawang, Jawa Barat, Indonesia<br>Website: <a href="{SITE}">{SITE}</a></p><p><a href="privacy-policy.html">Privacy Policy</a> • <a href="faq.html">FAQ</a></p></div>
</div>
<div class="notice"><strong>Jangan kirim:</strong> password, keystore, token, atau data pribadi orang lain. Untuk masalah keamanan, gunakan subjek “Security”.</div>
</div>""")

# FAQ
faqs = [
 ("Apakah ESP32 memerlukan baterai?", "Tidak. ESP32 DevKit V1 mendapat daya dari USB OTG HP. Baterai hanya diperlukan jika ingin standalone tanpa HP; untuk AltoDrum tidak perlu. Jika HP membatasi arus, gunakan OTG hub berdaya."),
 ("Apakah audio lewat USB?", "Tidak. USB hanya untuk trigger serial dan daya. Audio keluar dari jack headphone HP ke ampli/speaker aktif."),
 ("Apakah harus punya 12 piezo?", "Firmware mendukung 12 input. Jika hanya punya 10 piezo fisik, input Crash 2/Splash dapat dibiarkan dengan 1M ke GND. Aplikasi tetap menampilkan 12 pad."),
 ("Kenapa kick kecil?", "Speaker HP tidak mampu sub-bass. Build 0.1.91 memberi kick midrange 100–180 Hz dan level +30%. Jika masih kecil, naikkan fader KICK, MASTER, dan volume media; gunakan headphone/ampli."),
 ("Kenapa ada delay?", "Rantai latency: scan ADC + 3 ms peak window + USB + buffer AudioTrack. Build 0.1.91 memutar audio langsung di thread serial dan memakai buffer 192 frame. Latency aktual tergantung HP."),
 ("Kenapa ESP32 tidak terdeteksi?", "Kabel charger-only, OTG tidak aktif, driver USB serial, atau daya kurang. Coba kabel data, OTG hub berdaya, dan port lain."),
 ("Apakah perlu WiFi/Bluetooth?", "Tidak untuk trigger. Firmware tidak menyalakan WiFi/BT karena ADC2 dipakai. Bluetooth hanya untuk MIDI Studio jika diaktifkan."),
 ("Apakah ada iklan/akun?", "Tidak ada iklan, akun, analytics, atau server data. Pengaturan lokal."),
 ("Apakah data saya dikirim?", "Tidak ke ALTOMEDIA. Update memakai GitHub; GitHub dapat mencatat IP. Lihat Privacy Policy."),
 ("Bagaimana update?", "PENGATURAN → Periksa Pembaruan. Aplikasi membuka Play Store atau tautan APK resmi; pengguna memasang manual. Tidak ada izin pemasangan dari aplikasi."),
 ("Apakah MIDI didukung?", "Ya, MIDI Out/In USB & Bluetooth, learn, program change, clock, velocity curve. Perilaku hardware perlu diuji pada periferal Anda."),
 ("Apakah aman untuk anak?", "Aplikasi tidak dirancang untuk anak di bawah 13 tanpa pendampingan. Perakitan elektronik dan volume audio memerlukan pengawasan orang dewasa."),
]
faq_html = "".join(f'<div class="faq-item"><h3>{q}</h3><p>{a}</p></div>' for q,a in faqs)
faq_schema = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}
render("faq.html", "FAQ AltoDrum — Pertanyaan Umum", "Jawaban pertanyaan umum AltoDrum: baterai, USB OTG, audio, latency, firmware, kit, MIDI, update, dan keamanan.", "FAQ AltoDrum, baterai ESP32, USB OTG, latency, firmware", f"""<div class="wrap section"><p class="eyebrow">FAQ</p><h1>Pertanyaan yang sering diajukan</h1><p class="lead">Jawaban singkat dan praktis. Untuk detail, buka artikel terkait.</p><div class="prose">{faq_html}</div></div>""", extra='<script type="application/ld+json">'+json.dumps(faq_schema,ensure_ascii=False)+'</script>')

# Legal pages from Markdown
legal = [
 ("privacy-policy.html", "Privacy Policy", "04_LEGAL/PRIVACY_POLICY.md", "Kebijakan privasi AltoDrum"),
 ("terms.html", "Terms & Conditions", "04_LEGAL/TERMS_AND_CONDITIONS.md", "Syarat dan ketentuan AltoDrum"),
 ("disclaimer.html", "Disclaimer", "04_LEGAL/DISCLAIMER.md", "Disclaimer AltoDrum"),
 ("copyright.html", "Copyright Notice", "04_LEGAL/COPYRIGHT_NOTICE.md", "Hak cipta AltoDrum"),
 ("data-deletion.html", "Data Deletion Policy", "04_LEGAL/DATA_DELETION_POLICY.md", "Kebijakan penghapusan data AltoDrum"),
 ("security.html", "Security Information", "04_LEGAL/SECURITY_INFORMATION.md", "Informasi keamanan AltoDrum"),
 ("cookie-policy.html", "Cookie Policy", "04_LEGAL/COOKIE_POLICY.md", "Kebijakan cookie AltoDrum"),
]
for slug, title, mdrel, desc in legal:
    md = (PKG / mdrel).read_text(encoding="utf-8")
    body = markdown.markdown(md, extensions=["tables","fenced_code","sane_lists"])
    render(slug, f"{title} | AltoDrum", desc, "AltoDrum legal, privacy, terms, disclaimer, copyright", f'<div class="wrap section"><div class="prose">{body}</div></div>')

# SEO plan
seo_rows = "".join(f"| {i+1} | [{a['slug']}.html](articles/{a['slug']}.html) | {a['seo']} | {a['focus']} | {a['desc']} |" for i,a in enumerate(ARTICLES))
(PKG / "08_WEBSITE/SEO_PLAN.md").write_text(f"""# Rencana SEO — {APP}

## Identitas situs

- Nama situs: **{APP} — {DEV}**
- Base URL: `{SITE}`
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
{seo_rows}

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
""", encoding="utf-8")

# sitemap
pages = ["index.html","blog.html","about.html","contact.html","faq.html","privacy-policy.html","terms.html","disclaimer.html","copyright.html","data-deletion.html","security.html","cookie-policy.html"]
urls = [(SITE+p, "1.0" if p=="index.html" else "0.7") for p in pages]
urls += [(SITE+"articles/"+a["slug"]+".html", "0.8") for a in ARTICLES]
sm = ['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u,p in urls:
    sm.append(f"<url><loc>{u}</loc><lastmod>{DATE}</lastmod><changefreq>monthly</changefreq><priority>{p}</priority></url>")
sm.append("</urlset>")
(WEB / "sitemap.xml").write_text("\n".join(sm), encoding="utf-8")
(WEB / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")

# Deploy/readme
(WEB / "WEBSITE_DEPLOY.md").write_text(f"""# Cara menerbitkan website

## Opsi 1 — GitHub Pages (disarankan)

1. Salin seluruh isi `08_WEBSITE/` ke root repo `kdsmedia/ALTODRUM` atau folder `docs/`.
2. Buka repo → Settings → Pages.
3. Source: branch `main`, folder `/` atau `/docs`.
4. Tunggu deployment.
5. Buka `{SITE}`.
6. Pastikan `privacy-policy.html` dapat diakses tanpa login.
7. Perbarui URL privacy di Play Console.

## Opsi 2 — hosting biasa

Unggah isi folder ini ke `public_html`/root web. Tidak ada backend, database, atau build step. File statis: HTML, CSS, JS, PNG.

## Opsi 3 — Blogger

- Buat halaman/post baru.
- Salin bagian `<main>...</main>` dari halaman/artikel ke editor HTML Blogger.
- Salin `css/style.css` ke tema atau tambahkan `<style>` di template.
- Ganti tautan relatif (`../`) sesuai struktur Blogger.
- Untuk halaman legal, buat halaman terpisah dan tautkan di menu.
- Jangan menyalin `<head>` penuh ke post; gunakan setelan SEO Blogger untuk title/description.

## Checklist

- [ ] Semua tautan internal berfungsi.
- [ ] Privacy policy publik.
- [ ] Gambar OG 1200×630 dapat diakses.
- [ ] Sitemap/robots.
- [ ] Tidak ada cookie/analytics yang tidak dijelaskan.
- [ ] Kontak email aktif.
""", encoding="utf-8")

(WEB / "README.md").write_text(f"""# Website/blog {APP}

Isi:

- `index.html` — landing.
- `blog.html` — indeks 10 artikel.
- `articles/` — 10 artikel long-form.
- Halaman legal: privacy, terms, disclaimer, copyright, data deletion, security, cookie.
- `about.html`, `contact.html`, `faq.html`.
- `css/style.css`, `js/site.js`.
- `assets/images/` — ikon, screenshot, OG, feature graphic, thumbnail.
- `sitemap.xml`, `robots.txt`.
- `SEO_PLAN.md`, `WEBSITE_DEPLOY.md`.

## Catatan

- Tidak ada cookie/analytics.
- URL kanonis memakai `{SITE}`; ganti jika domain berbeda.
- Screenshot adalah visual aplikasi/mockup; ganti dengan capture perangkat untuk Play Store.
- Halaman legal disalin dari `04_LEGAL/`.
""", encoding="utf-8")

print("site pages done")
