from pathlib import Path
import sys, shutil, subprocess, os
sys.path.insert(0, str(Path(__file__).resolve().parent))
from site_common import PKG, SITE, APP, DEV, EMAIL, DATE, VER
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION

TUT = PKG / "07_TUTORIAL_PUBLIKASI"
IMG = TUT / "images"
IMG.mkdir(parents=True, exist_ok=True)
# copy app screenshots
for src, dst in [
    (PKG/"03_PLAY_STORE/screenshots/01-drum-play.png", "app-01-drum-play.png"),
    (PKG/"03_PLAY_STORE/screenshots/02-drum-kit.png", "app-02-drum-kit.png"),
    (PKG/"03_PLAY_STORE/screenshots/03-mixer.png", "app-03-mixer.png"),
    (PKG/"03_PLAY_STORE/screenshots/04-trigger-setup.png", "app-04-trigger.png"),
    (PKG/"03_PLAY_STORE/screenshots/05-midi-studio.png", "app-05-midi.png"),
    (PKG/"03_PLAY_STORE/screenshots/06-settings.png", "app-06-settings.png"),
]:
    shutil.copy2(src, IMG/dst)

STEPS = [
{"title":"Buat akun Google Play Developer","paras":[
 "Buka https://play.google.com/console dan masuk dengan akun Google yang akan menjadi pemilik aplikasi. Jika belum punya, daftar akun developer dan bayar biaya pendaftaran satu kali sesuai tarif Google Play yang berlaku.",
 "Selesaikan verifikasi identitas, alamat, dan informasi pembayaran/pajak. Untuk akun organisasi, siapkan dokumen badan usaha dan verifikasi yang diminta Google. Jangan memakai akun pribadi orang lain.",
 "Aktifkan verifikasi dua langkah pada akun Google. Simpan recovery code di tempat aman. Akun developer adalah aset penting; kehilangan akses dapat menghambat rilis dan update."],
 "bullets":["Gunakan email resmi ALTOMEDIA.","Siapkan KTP/dokumen identitas dan alamat.","Aktifkan 2FA.","Catat tanggal/biaya pendaftaran."],
 "image":"tutorial-cover.png","caption":"Cover panduan; bukan screenshot akun."},
{"title":"Buka Google Play Console","paras":[
 "Setelah akun disetujui, buka Play Console. Anda akan melihat daftar aplikasi (kosong jika baru) dan menu utama seperti Dashboard, Statistics, App content, Testing, Production, dan Store presence.",
 "Jika muncul pertanyaan tentang akun, pilih jenis akun yang benar (personal/organisasi). Jangan membuat aplikasi ganda dengan nama sama; satu aplikasi = satu package name.",
 "Gunakan browser desktop (Chrome/Edge/Firefox terbaru). Play Console memerlukan JavaScript dan koneksi stabil."],
 "bullets":["Masuk ke https://play.google.com/console.","Pilih akun developer yang benar.","Siapkan nama aplikasi, deskripsi, ikon, screenshot.","Jangan membuka dua tab yang mengedit data sama."],
 "image":"console-01-create-app.png","caption":"Ilustrasi dashboard/posisi menu; tampilan aktual dapat berubah."},
{"title":"Buat aplikasi baru","paras":[
 "Klik tombol Create app / Buat aplikasi. Isi nama aplikasi, bahasa default, jenis aplikasi (App/Aplikasi), dan pilihan gratis/berbayar. Untuk AltoDrum pilih Gratis.",
 "Nama yang diisi di sini adalah nama awal; nama final dapat diubah di Store listing selama belum melanggar kebijakan. Package name belum ditentukan di layar ini; package name berasal dari AAB.",
 "Setujui deklarasi bahwa aplikasi mematuhi kebijakan Play dan hukum yang berlaku. Jangan mencentang persetujuan yang tidak dipahami."],
 "bullets":["Nama: AltoDrum: Drum Elektronik.","Bahasa default: Indonesia (id).","Jenis: Aplikasi.","Gratis."],
 "image":"console-01-create-app.png","caption":"Ilustrasi form Create app."},
{"title":"Isi informasi aplikasi","paras":[
 "Buka App content. Lengkapi Privacy policy, Ads, Content rating, Target audience, Data safety, App access, dan bagian lain yang diminta. Jawaban harus sesuai perilaku aplikasi sebenarnya.",
 "AltoDrum tidak memakai iklan, tidak membuat akun, dan tidak memakai analytics. Data pengaturan disimpan lokal. Pembaruan dibuka melalui Play Store/browser; pengguna memasang manual.",
 "Jangan mengisi data safety berdasarkan asumsi. Cocokkan dengan manifest, SDK, dan dokumentasi teknis di paket rilis."],
 "bullets":["Privacy policy: URL publik.","Ads: No.","Content rating: isi kuesioner.","Target audience: 13+.","Data safety: tidak mengumpulkan data.","App access: no login."],
 "image":"console-02-store-listing.png","caption":"Ilustrasi App content/store listing."},
{"title":"Atur package name","paras":[
 "Package name AltoDrum adalah com.altomedia.altodrum. Package name ditentukan oleh applicationId di AAB, bukan diketik bebas di Play Console. Setelah AAB pertama diunggah, package name tidak dapat diubah.",
 "Pastikan AAB yang diunggah adalah AltoDrum-0.1.91.aab dan applicationId-nya com.altomedia.altodrum. Jika salah package, buat aplikasi baru; jangan mencoba mengganti package di AAB yang sudah terbit.",
 "Jangan mengganti applicationId saat update. Jika ingin produk baru dengan package berbeda, buat aplikasi Play terpisah."],
 "bullets":["Package: com.altomedia.altodrum.","Version name: 0.1.91.","Version code: 91.","Jangan mengubah package setelah rilis."],
 "image":"console-02-store-listing.png","caption":"Package name berasal dari AAB."},
{"title":"Unggah ikon dan screenshot","paras":[
 "Siapkan ikon 512×512 PNG, feature graphic 1024×500, dan minimal 2 screenshot. Untuk AltoDrum, gunakan 6 screenshot landscape 1920×1080: Drum Play, Drum Kit, Mixer, Trigger Setup, MIDI Studio, dan Pengaturan.",
 "Screenshot di paket ini adalah mockup visual berbasis aset aplikasi. Untuk Play Store, ganti dengan screenshot dari HP nyata agar mewakili aplikasi sebenarnya. Jangan menampilkan data pribadi/notifikasi pribadi.",
 "Ikon tidak boleh mengandung logo Google Play atau elemen yang menyesatkan. Feature graphic tidak boleh menampilkan rating/klaim palsu."],
 "bullets":["Ikon: 03_PLAY_STORE/icon-512.png.","Feature: feature-graphic-1024x500.png.","Screenshot: 6 file 1920×1080.","Ganti mockup dengan capture perangkat."],
 "image":"app-01-drum-play.png","caption":"Contoh tampilan aplikasi; untuk Play Store gunakan capture perangkat."},
{"title":"Isi deskripsi aplikasi","paras":[
 "Buka Store listing. Isi nama aplikasi, deskripsi singkat (≤80 karakter), deskripsi lengkap (≤4000 karakter), kategori Musik & Audio, dan kontak developer.",
 "Gunakan teks di 03_PLAY_STORE/listing/NAMA_DESKRIPSI.md. Jelaskan fitur, persyaratan hardware, audio via jack headphone, dan batasan. Jangan menyalin klaim yang tidak dapat dibuktikan.",
 "Tambahkan kata kunci secara natural: drum elektronik, ESP32, piezo, USB OTG, MIDI. Jangan keyword stuffing."],
 "bullets":["Nama: AltoDrum: Drum Elektronik.","Singkat: Drum elektronik Android dengan trigger piezo ESP32 lewat USB OTG.","Kategori: Musik & Audio.","Kontak: altomediaindonesia@gmail.com."],
 "image":"console-02-store-listing.png","caption":"Ilustrasi Store listing."},
{"title":"Masukkan Privacy Policy","paras":[
 "Play Console mewajibkan URL privacy policy yang publik. Gunakan https://kdsmedia.github.io/ALTODRUM/privacy-policy.html setelah halaman di 08_WEBSITE/privacy-policy.html diaktifkan.",
 "Kebijakan harus menjelaskan data lokal, update GitHub, USB/Bluetooth MIDI, email/Play Store, dan cara menghapus data. Jangan memakai URL yang memerlukan login atau file lokal.",
 "Uji URL di browser incognito. Pastikan halaman dapat dibuka tanpa login dan menampilkan tanggal efektif."],
 "bullets":["Aktifkan GitHub Pages/hosting.","Buka privacy-policy.html tanpa login.","Tempel URL di Play Console.","Perbarui jika fitur/data berubah."],
 "image":"app-06-settings.png","caption":"Menu Pengaturan; privacy tersedia di website/paket."},
{"title":"Isi Data Safety","paras":[
 "Buka App content → Data safety. AltoDrum tidak membuat akun, tidak menampilkan iklan, tidak memakai analytics, dan tidak mengirim data pribadi ke server ALTOMEDIA.",
 "Jawab tidak mengumpulkan/membagikan data. Update memakai HTTPS ke GitHub; GitHub dapat mencatat IP sesuai kebijakannya. Data pengaturan/MIDI tetap lokal.",
 "Jika Play Console menanyakan cara penghapusan, jelaskan Clear data/uninstall dan tidak ada data server."],
 "bullets":["Data collected: No.","Data shared: No.","Encryption: HTTPS untuk update.","Deletion: clear data/uninstall.","Ads/analytics: No."],
 "image":"console-03-data-safety.png","caption":"Ilustrasi Data safety."},
{"title":"Isi Content Rating","paras":[
 "Buka Content rating dan jawab kuesioner IARC. AltoDrum tidak memiliki kekerasan, konten seksual, bahasa kasar, narkoba, perjudian, atau UGC.",
 "Aplikasi memiliki tautan eksternal (email, Play Store, GitHub) dan update APK. Jelaskan bahwa itu bukan toko aplikasi. Rating final ditentukan IARC/Play Console.",
 "Jangan memilih kategori yang tidak sesuai hanya untuk mempercepat review."],
 "bullets":["Violence: No.","Sexual content: No.","Profanity: No.","Gambling: No.","Ads: No.","UGC: No."],
 "image":"console-03-data-safety.png","caption":"Ilustrasi kuesioner; rating final dari IARC."},
{"title":"Isi Target Audience","paras":[
 "Pilih target audience 13–17 dan 18+. Aplikasi melibatkan perakitan elektronik, tegangan piezo, ampli, dan volume audio; tidak dirancang untuk anak di bawah 13 tanpa pendampingan.",
 "Jangan memilih kategori Children/Families kecuali aplikasi memang memenuhi kebijakan Families. Store listing tidak boleh menampilkan maskot/anak yang menarik untuk anak.",
 "Jika Play Console meminta alasan, jelaskan kebutuhan pemahaman hardware dan keselamatan."],
 "bullets":["13–17: Ya.","18+: Ya.","Under 13: Tidak.","Families: Tidak."],
 "image":"console-04-testing.png","caption":"Ilustrasi pengaturan; field aktual dapat berubah."},
{"title":"Atur App Access","paras":[
 "Pilih App access → All functionality is available without special access. AltoDrum tidak memiliki login, langganan, atau konten berbayar.",
 "Fitur trigger membutuhkan hardware ESP32/USB OTG; audio membutuhkan jack headphone/ampli. Reviewer dapat membuka UI tanpa hardware. Tidak ada test account yang perlu diberikan.",
 "Jangan membuat kredensial palsu. Jika Play Console meminta catatan, tuliskan kebutuhan hardware dan bahwa UI dapat diuji tanpa login."],
 "bullets":["Login required: No.","Test account: Tidak perlu.","Hardware: ESP32/USB OTG untuk trigger.","Audio: jack headphone."],
 "image":"console-05-production.png","caption":"Ilustrasi App access/production."},
{"title":"Unggah file AAB","paras":[
 "Buka Testing → Internal testing → Create new release. Unggah 02_BUILD/AltoDrum-0.1.91.aab. Play Console akan membaca package/version dari AAB.",
 "Isi release notes dalam bahasa Indonesia. Tinjau peringatan Play Console (misalnya permission, SDK, signing). Perbaiki jika ada error sebelum menyimpan.",
 "Jangan mengunggah APK ke Play Console untuk produksi; Play memakai AAB. APK hanya untuk pengujian manual."],
 "bullets":["AAB: AltoDrum-0.1.91.aab.","Version: 0.1.91 (91).","Release notes: perubahan utama.","Periksa error/warning."],
 "image":"console-04-testing.png","caption":"Ilustrasi upload AAB/internal testing."},
{"title":"Atur Play App Signing","paras":[
 "Saat AAB pertama diunggah, Play Console menawarkan Play App Signing. Biarkan Google mengelola app signing key; developer memegang upload key.",
 "Upload key paket ini memiliki SHA-256 0A:81:BD:C3:E0:D9:94:C6:1E:E8:5F:E9:7A:EC:05:CF:81:20:50:FA:81:BB:31:AD:C7:77:CA:93:53:9C:E7:2D. Jangan membagikan keystore/password.",
 "Backup upload key di vault aman. Jika upload key hilang, ajukan reset di Play Console. Jangan mengganti package name."],
 "bullets":["Play App Signing: Ya.","Upload key: milik ALTOMEDIA.","Backup keystore: wajib.","Jangan commit keystore."],
 "image":"console-05-production.png","caption":"Ilustrasi Play App Signing/production."},
{"title":"Buat Internal Testing","paras":[
 "Di Internal testing, buat release, tambahkan penguji (email Google), dan bagikan opt-in link. Penguji menginstal dari Play Store, bukan dari APK yang dikirim lewat chat.",
 "Uji minimal: instalasi, splash, USB OTG, 12 pad, audio jack, mixer, trigger, MIDI, update, rotate, background. Catat crash/ANR.",
 "Internal testing cocok untuk tim kecil. Jangan langsung production tanpa uji perangkat."],
 "bullets":["Tambah email penguji.","Bagikan opt-in link.","Uji di HP nyata.","Kumpulkan log/crash."],
 "image":"console-04-testing.png","caption":"Ilustrasi Internal testing."},
{"title":"Buat Closed Testing jika diwajibkan","paras":[
 "Akun developer personal baru mungkin diwajibkan menjalankan closed testing dengan minimal 12 penguji selama 14 hari sebelum mengajukan production access. Ikuti kebijakan yang muncul di akun Anda.",
 "Rekrut penguji yang benar-benar menginstal dan memakai aplikasi. Jangan memakai akun palsu atau menyewa penguji yang tidak menguji. Google dapat menolak production access jika tidak memenuhi syarat.",
 "Kumpulkan umpan balik, perbaiki blocker, lalu naikkan versionCode untuk rilis berikutnya."],
 "bullets":["Cek persyaratan di akun.","Minimal 12 penguji/14 hari jika berlaku.","Uji hardware nyata.","Perbaiki temuan."],
 "image":"console-04-testing.png","caption":"Ilustrasi closed testing; syarat aktual dapat berubah."},
{"title":"Ajukan akses Production","paras":[
 "Setelah testing, buka Production → Apply for production access. Jawab pertanyaan tentang aplikasi, pengujian, pengguna, dan kesiapan.",
 "Jelaskan AltoDrum sebagai aplikasi drum elektronik untuk pengguna 13+, membutuhkan hardware ESP32, tanpa iklan/akun, dan telah diuji pada perangkat nyata. Jangan mengklaim pengujian yang belum dilakukan.",
 "Jika ditolak, baca alasan, perbaiki, dan ajukan ulang. Jangan membuat akun baru untuk menghindari penolakan."],
 "bullets":["Siapkan ringkasan aplikasi.","Jelaskan testing dan penguji.","Jelaskan hardware/audio.","Ajukan hanya setelah siap."],
 "image":"console-05-production.png","caption":"Ilustrasi production access."},
{"title":"Kirim aplikasi untuk ditinjau","paras":[
 "Buat release production, tinjau semua deklarasi, lalu kirim untuk review. Google biasanya meninjau dalam beberapa hari, tetapi dapat lebih lama.",
 "Pastikan privacy URL aktif, screenshot final, data safety konsisten, dan tidak ada deklarasi izin pemasangan paket. Jangan mengubah deklarasi saat review berlangsung tanpa alasan.",
 "Pantau email Play Console dan status rilis. Jangan mengunggah build baru selama review kecuali diminta."],
 "bullets":["Semua deklarasi lengkap.","Screenshot final.","Privacy URL aktif.","Kirim review."],
 "image":"console-05-production.png","caption":"Ilustrasi submit review."},
{"title":"Mengatasi penolakan atau masalah kebijakan","paras":[
 "Jika ditolak, baca email dan policy reference. Perbaiki akar masalah, bukan hanya mengirim ulang. Umumnya terkait privacy, data safety, permission, screenshot, atau konten.",
 "Aplikasi tidak meminta `REQUEST_INSTALL_PACKAGES`. Pembaruan dibuka melalui Play Store atau browser; pengguna memasang APK manual. Tidak ada deklarasi izin pemasangan yang perlu diisi.",
 "Setelah perbaikan, naikkan versionCode, unggah AAB baru, dan ajukan ulang. Simpan catatan komunikasi."],
 "bullets":["Baca policy reference.","Perbaiki akar masalah.","Naikkan versionCode.","Ajukan ulang."],
 "image":"console-06-policy.png","caption":"Ilustrasi penanganan kebijakan."},
{"title":"Menerbitkan aplikasi","paras":[
 "Setelah disetujui, pilih negara, rollout, dan terbitkan. Untuk rilis pertama, pertimbangkan staged rollout kecil (misalnya 10–20%) untuk memantau crash/ANR.",
 "Pastikan harga gratis, tidak ada IAP, dan distribusi sesuai. Jangan mengaktifkan negara yang belum siap dukungan.",
 "Simpan bukti rilis: versionCode, tanggal, negara, catatan rilis."],
 "bullets":["Pilih negara.","Staged rollout.","Terbitkan.","Pantau."],
 "image":"console-05-production.png","caption":"Ilustrasi publish."},
{"title":"Memeriksa aplikasi setelah tayang","paras":[
 "Cari aplikasi di Play Store, instal dari listing, dan uji alur utama. Cek ikon, screenshot, deskripsi, privacy, dan kontak.",
 "Pantau Android vitals (crash/ANR), ulasan, dan email. Tanggapi ulasan secara profesional; jangan meminta rating palsu.",
 "Cek apakah update APK masih berfungsi dan apakah Play Store menampilkan versi terbaru."],
 "bullets":["Instal dari Play.","Uji USB/audio.","Pantau vitals.","Tanggapi ulasan."],
 "image":"app-01-drum-play.png","caption":"Tampilan aplikasi setelah instalasi."},
{"title":"Mengunggah pembaruan aplikasi","paras":[
 "Naikkan versionCode, build AAB baru, unggah ke Internal/Closed testing, uji, lalu promosikan ke production. Jangan menurunkan versionCode.",
 "Isi release notes yang jelas. Jika mengubah permission/data practice, perbarui Data safety dan privacy policy.",
 "Gunakan staged rollout dan pantau crash. Jika bermasalah, hentikan rollout dan unggah perbaikan dengan versionCode lebih tinggi."],
 "bullets":["versionCode naik.","AAB baru.","Uji.","Release notes.","Staged rollout."],
 "image":"app-02-drum-kit.png","caption":"Contoh perubahan yang dapat dicantumkan di release notes."},
]

INTRO = f"""# Panduan Publikasi Google Play Store — {APP} {VER}

Panduan ini disusun untuk **{DEV}** dan aplikasi **{APP}** (`com.altomedia.altodrum`). Isinya mencakup 22 langkah publikasi, dari akun developer sampai update aplikasi.

## Sebelum mulai

- AAB: `02_BUILD/AltoDrum-{VER}.aab`
- APK uji: `02_BUILD/AltoDrum-{VER}.apk`
- Ikon: `03_PLAY_STORE/icon-512.png`
- Feature graphic: `03_PLAY_STORE/feature-graphic-1024x500.png`
- Screenshot: `03_PLAY_STORE/screenshots/`
- Privacy: `{SITE}privacy-policy.html` (aktifkan hosting)
- Kontak: {EMAIL}

## Peringatan

- Screenshot di paket adalah **mockup**; ganti dengan capture perangkat nyata.
- Ilustrasi Play Console bukan screenshot akun; tampilan dapat berubah.
- Jangan mengunggah keystore/password.
- Uji perangkat fisik dan closed testing sebelum production.
- Jawaban Play Console harus sesuai perilaku aplikasi sebenarnya.

## Daftar langkah

1. Membuat akun Google Play Developer
2. Membuka Google Play Console
3. Membuat aplikasi baru
4. Mengisi informasi aplikasi
5. Mengatur package name
6. Mengunggah ikon dan screenshot
7. Mengisi deskripsi aplikasi
8. Memasukkan Privacy Policy
9. Mengisi Data Safety
10. Mengisi Content Rating
11. Mengisi Target Audience
12. Mengatur App Access
13. Mengunggah file AAB
14. Mengatur Play App Signing
15. Membuat Internal Testing
16. Membuat Closed Testing jika diwajibkan
17. Mengajukan akses Production
18. Mengirim aplikasi untuk ditinjau
19. Mengatasi penolakan atau masalah kebijakan
20. Menerbitkan aplikasi
21. Memeriksa aplikasi setelah tayang
22. Mengunggah pembaruan aplikasi
"""


def md_for_step(i, s):
    out = [f"## {i}. {s['title']}", ""]
    for p in s["paras"]:
        out.append(p)
        out.append("")
    if s.get("bullets"):
        for b in s["bullets"]:
            out.append(f"- {b}")
        out.append("")
    if s.get("image"):
        out.append(f"![{s['caption']}](images/{s['image']})")
        out.append("")
        out.append(f"*{s['caption']}*")
        out.append("")
    return "\n".join(out)


md = INTRO + "\n" + "\n".join(md_for_step(i+1, s) for i, s in enumerate(STEPS))
md += "\n## Lampiran A — Checklist rilis\n\n"
for b in ["AAB 0.1.91 siap", "APK diuji di HP", "USB OTG/ESP32 diuji", "Audio jack/ampli diuji", "Screenshot perangkat nyata", "Privacy URL aktif", "Data safety diisi", "Content rating diisi", "Target audience 13+", "App access no login", "Ads no", "Tanpa izin pemasangan paket", "Kontak aktif", "Internal testing selesai", "Closed testing selesai (jika wajib)", "Production access disetujui"]:
    md += f"- [ ] {b}\n"
md += "\n## Lampiran B — Kontak\n\n- Developer: " + DEV + "\n- Email: " + EMAIL + "\n- Website: " + SITE + "\n"
(TUT / "TUTORIAL_PUBLIKASI_GOOGLE_PLAY.md").write_text(md, encoding="utf-8")

# HTML
def esc(s):
    return (s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;"))

step_html = ""
for i, s in enumerate(STEPS, 1):
    step_html += f'<section class="step"><div class="stepnum">LANGKAH {i:02d}</div><h2>{i}. {s["title"]}</h2>'
    for p in s["paras"]:
        step_html += f"<p>{p}</p>"
    if s.get("bullets"):
        step_html += "<ul>" + "".join(f"<li>{b}</li>" for b in s["bullets"]) + "</ul>"
    if s.get("image"):
        step_html += f'<figure><img src="images/{s["image"]}" alt="{s["caption"]}"><figcaption>{s["caption"]}</figcaption></figure>'
    step_html += "</section>"

html_doc = f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><title>Panduan Publikasi Google Play — {APP}</title>
<style>
@page{{size:A4;margin:17mm 15mm 17mm 15mm}}
*{{box-sizing:border-box}}
body{{font-family:DejaVu Sans,Arial,sans-serif;color:#18212b;line-height:1.62;font-size:10.4pt;margin:0}}
.cover{{page-break-after:always;text-align:center;padding-top:22mm}}
.cover img{{width:100%;max-width:165mm;border-radius:6mm;border:1px solid #ccd6e0}}
.cover h1{{font-size:26pt;margin:10mm 0 3mm;color:#0b5f73}}
.cover p{{color:#4d5b69;font-size:11pt}}
.toc{{page-break-after:always}}
h1{{font-size:22pt;color:#0b5f73;margin:0 0 4mm}}
h2{{font-size:15pt;color:#0b5f73;margin:0 0 3mm;border-bottom:1px solid #d8e1e8;padding-bottom:2mm}}
h3{{font-size:12pt;color:#253746}}
.step{{page-break-before:always}}
.stepnum{{font-size:8pt;letter-spacing:.14em;color:#0b8ca8;font-weight:bold}}
p{{margin:0 0 3mm}}
ul{{margin:0 0 4mm 5mm;padding:0}}
li{{margin:1mm 0}}
figure{{margin:5mm 0;page-break-inside:avoid}}
figure img{{width:100%;border:1px solid #c8d3dd;border-radius:3mm}}
figcaption{{font-size:8.5pt;color:#5b6875;margin-top:1.5mm;text-align:center}}
.note{{background:#fff6e8;border:1px solid #f0c27a;padding:3mm;border-radius:2mm;font-size:9.5pt}}
.toc ol{{margin-left:6mm}} .toc li{{margin:1.2mm 0}}
.meta{{font-size:9pt;color:#5b6875}}
.footer{{margin-top:8mm;font-size:8.5pt;color:#6b7783;border-top:1px solid #d8e1e8;padding-top:2mm}}
</style></head><body>
<div class="cover"><img src="images/tutorial-cover.png" alt="Cover panduan"><h1>Panduan Publikasi<br>Google Play Store</h1><p><strong>{APP} {VER}</strong><br>{DEV}<br>{DATE}</p></div>
<div class="toc"><h1>Daftar isi</h1><ol>{''.join(f'<li>{s["title"]}</li>' for s in STEPS)}</ol><p class="meta">Dokumen ini memakai ilustrasi. Tampilan Google Play Console dapat berubah. Screenshot aplikasi di paket adalah mockup; ganti dengan capture perangkat nyata sebelum unggah.</p><div class="note"><strong>Penting:</strong> Jangan mengunggah keystore/password. Jawaban Play Console harus sesuai perilaku aplikasi. Uji perangkat fisik dan closed testing sebelum production.</div></div>
{step_html}
<section class="step"><div class="stepnum">LAMPIRAN</div><h2>Checklist rilis</h2><ul>{''.join(f'<li>☐ {b}</li>' for b in ["AAB 0.1.91 siap","APK diuji di HP","USB OTG/ESP32 diuji","Audio jack/ampli diuji","Screenshot perangkat nyata","Privacy URL aktif","Data safety diisi","Content rating diisi","Target audience 13+","App access no login","Ads no","Tanpa izin pemasangan paket","Kontak aktif","Internal testing selesai","Closed testing selesai (jika wajib)","Production access disetujui"])}</ul>
<h2>Kontak</h2><p>{DEV}<br>{EMAIL}<br>{SITE}</p>
<p class="footer">Dokumen dibuat untuk paket rilis {APP} {VER}. Ilustrasi bukan screenshot akun Google Play Console. Kebijakan/tampilan Google Play dapat berubah.</p></section>
</body></html>"""
(TUT / "TUTORIAL_PUBLIKASI_GOOGLE_PLAY.html").write_text(html_doc, encoding="utf-8")

# PDF via chromium
pdf = TUT / "TUTORIAL_PUBLIKASI_GOOGLE_PLAY.pdf"
cmd = ["chromium","--headless","--no-sandbox","--disable-gpu","--no-pdf-header-footer",
       f"--print-to-pdf={pdf}", (TUT/"TUTORIAL_PUBLIKASI_GOOGLE_PLAY.html").resolve().as_uri()]
print("pdf cmd", " ".join(cmd))
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
print("pdf rc", r.returncode, r.stderr[-1000:])
if not pdf.exists() or pdf.stat().st_size < 10000:
    raise SystemExit("PDF failed")

# DOCX
doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(.65); sec.bottom_margin = Inches(.65)
sec.left_margin = Inches(.7); sec.right_margin = Inches(.7)
styles = doc.styles
styles["Normal"].font.name = "DejaVu Sans"; styles["Normal"].font.size = Pt(10.5)
for style_name, size, color in [("Title", 26, RGBColor(11,95,115)), ("Heading 1", 20, RGBColor(11,95,115)), ("Heading 2", 14, RGBColor(11,95,115))]:
    st = styles[style_name]; st.font.name = "DejaVu Sans"; st.font.size = Pt(size); st.font.color.rgb = color
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run().add_picture(str(IMG/"tutorial-cover.png"), width=Inches(6.0))
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run(f"Panduan Publikasi Google Play Store\n{APP} {VER}\n{DEV}\n{DATE}"); r.bold = True; r.font.size = Pt(15)
doc.add_page_break()
doc.add_heading("Sebelum mulai", level=1)
for line in ["AAB: 02_BUILD/AltoDrum-0.1.91.aab", "APK uji: 02_BUILD/AltoDrum-0.1.91.apk", "Ikon: 03_PLAY_STORE/icon-512.png", "Feature graphic: 03_PLAY_STORE/feature-graphic-1024x500.png", "Screenshot: 03_PLAY_STORE/screenshots/", "Privacy: " + SITE + "privacy-policy.html", "Kontak: " + EMAIL]:
    doc.add_paragraph(line, style="List Bullet")
doc.add_paragraph("Screenshot di paket adalah mockup; ganti dengan capture perangkat nyata. Ilustrasi Play Console bukan screenshot akun. Jangan mengunggah keystore/password.")
doc.add_page_break()
doc.add_heading("Daftar langkah", level=1)
for i,s in enumerate(STEPS,1): doc.add_paragraph(f"{i}. {s['title']}", style="List Number")
for i, s in enumerate(STEPS, 1):
    doc.add_page_break()
    doc.add_heading(f"{i}. {s['title']}", level=1)
    for para in s["paras"]:
        doc.add_paragraph(para)
    for b in s.get("bullets", []):
        doc.add_paragraph(b, style="List Bullet")
    if s.get("image"):
        try:
            doc.add_picture(str(IMG/s["image"]), width=Inches(6.4))
            cap = doc.add_paragraph(s["caption"]); cap.alignment = WD_ALIGN_PARAGRAPH.CENTER; cap.runs[0].italic = True; cap.runs[0].font.size = Pt(8.5)
        except Exception as e:
            print("docx image", s["image"], e)
doc.add_page_break()
doc.add_heading("Checklist rilis", level=1)
for b in ["AAB 0.1.91 siap","APK diuji di HP","USB OTG/ESP32 diuji","Audio jack/ampli diuji","Screenshot perangkat nyata","Privacy URL aktif","Data safety diisi","Content rating diisi","Target audience 13+","App access no login","Ads no","Tanpa izin pemasangan paket","Kontak aktif","Internal testing selesai","Closed testing selesai (jika wajib)","Production access disetujui"]:
    doc.add_paragraph("☐ " + b)
doc.add_heading("Kontak", level=1)
doc.add_paragraph(f"{DEV}\n{EMAIL}\n{SITE}")
doc.save(TUT/"TUTORIAL_PUBLIKASI_GOOGLE_PLAY.docx")
print("tutorial done", pdf.stat().st_size)
