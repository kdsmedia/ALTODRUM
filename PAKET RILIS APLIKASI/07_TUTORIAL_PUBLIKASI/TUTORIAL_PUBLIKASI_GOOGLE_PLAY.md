# Panduan Publikasi Google Play Store — AltoDrum 0.1.91

Panduan ini disusun untuk **ALTOMEDIA INDONESIA** dan aplikasi **AltoDrum** (`com.altomedia.altodrum`). Isinya mencakup 22 langkah publikasi, dari akun developer sampai update aplikasi.

## Sebelum mulai

- AAB: `02_BUILD/AltoDrum-0.1.91.aab`
- APK uji: `02_BUILD/AltoDrum-0.1.91.apk`
- Ikon: `03_PLAY_STORE/icon-512.png`
- Feature graphic: `03_PLAY_STORE/feature-graphic-1024x500.png`
- Screenshot: `03_PLAY_STORE/screenshots/`
- Privacy: `https://kdsmedia.github.io/ALTODRUM/privacy-policy.html` (aktifkan hosting)
- Kontak: altomediaindonesia@gmail.com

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

## 1. Buat akun Google Play Developer

Buka https://play.google.com/console dan masuk dengan akun Google yang akan menjadi pemilik aplikasi. Jika belum punya, daftar akun developer dan bayar biaya pendaftaran satu kali sesuai tarif Google Play yang berlaku.

Selesaikan verifikasi identitas, alamat, dan informasi pembayaran/pajak. Untuk akun organisasi, siapkan dokumen badan usaha dan verifikasi yang diminta Google. Jangan memakai akun pribadi orang lain.

Aktifkan verifikasi dua langkah pada akun Google. Simpan recovery code di tempat aman. Akun developer adalah aset penting; kehilangan akses dapat menghambat rilis dan update.

- Gunakan email resmi ALTOMEDIA.
- Siapkan KTP/dokumen identitas dan alamat.
- Aktifkan 2FA.
- Catat tanggal/biaya pendaftaran.

![Cover panduan; bukan screenshot akun.](images/tutorial-cover.png)

*Cover panduan; bukan screenshot akun.*

## 2. Buka Google Play Console

Setelah akun disetujui, buka Play Console. Anda akan melihat daftar aplikasi (kosong jika baru) dan menu utama seperti Dashboard, Statistics, App content, Testing, Production, dan Store presence.

Jika muncul pertanyaan tentang akun, pilih jenis akun yang benar (personal/organisasi). Jangan membuat aplikasi ganda dengan nama sama; satu aplikasi = satu package name.

Gunakan browser desktop (Chrome/Edge/Firefox terbaru). Play Console memerlukan JavaScript dan koneksi stabil.

- Masuk ke https://play.google.com/console.
- Pilih akun developer yang benar.
- Siapkan nama aplikasi, deskripsi, ikon, screenshot.
- Jangan membuka dua tab yang mengedit data sama.

![Ilustrasi dashboard/posisi menu; tampilan aktual dapat berubah.](images/console-01-create-app.png)

*Ilustrasi dashboard/posisi menu; tampilan aktual dapat berubah.*

## 3. Buat aplikasi baru

Klik tombol Create app / Buat aplikasi. Isi nama aplikasi, bahasa default, jenis aplikasi (App/Aplikasi), dan pilihan gratis/berbayar. Untuk AltoDrum pilih Gratis.

Nama yang diisi di sini adalah nama awal; nama final dapat diubah di Store listing selama belum melanggar kebijakan. Package name belum ditentukan di layar ini; package name berasal dari AAB.

Setujui deklarasi bahwa aplikasi mematuhi kebijakan Play dan hukum yang berlaku. Jangan mencentang persetujuan yang tidak dipahami.

- Nama: AltoDrum: Drum Elektronik.
- Bahasa default: Indonesia (id).
- Jenis: Aplikasi.
- Gratis.

![Ilustrasi form Create app.](images/console-01-create-app.png)

*Ilustrasi form Create app.*

## 4. Isi informasi aplikasi

Buka App content. Lengkapi Privacy policy, Ads, Content rating, Target audience, Data safety, App access, dan bagian lain yang diminta. Jawaban harus sesuai perilaku aplikasi sebenarnya.

AltoDrum tidak memakai iklan, tidak membuat akun, dan tidak memakai analytics. Data pengaturan disimpan lokal. Pembaruan dibuka melalui Play Store/browser; pengguna memasang manual.

Jangan mengisi data safety berdasarkan asumsi. Cocokkan dengan manifest, SDK, dan dokumentasi teknis di paket rilis.

- Privacy policy: URL publik.
- Ads: No.
- Content rating: isi kuesioner.
- Target audience: 13+.
- Data safety: tidak mengumpulkan data.
- App access: no login.

![Ilustrasi App content/store listing.](images/console-02-store-listing.png)

*Ilustrasi App content/store listing.*

## 5. Atur package name

Package name AltoDrum adalah com.altomedia.altodrum. Package name ditentukan oleh applicationId di AAB, bukan diketik bebas di Play Console. Setelah AAB pertama diunggah, package name tidak dapat diubah.

Pastikan AAB yang diunggah adalah AltoDrum-0.1.91.aab dan applicationId-nya com.altomedia.altodrum. Jika salah package, buat aplikasi baru; jangan mencoba mengganti package di AAB yang sudah terbit.

Jangan mengganti applicationId saat update. Jika ingin produk baru dengan package berbeda, buat aplikasi Play terpisah.

- Package: com.altomedia.altodrum.
- Version name: 0.1.91.
- Version code: 91.
- Jangan mengubah package setelah rilis.

![Package name berasal dari AAB.](images/console-02-store-listing.png)

*Package name berasal dari AAB.*

## 6. Unggah ikon dan screenshot

Siapkan ikon 512×512 PNG, feature graphic 1024×500, dan minimal 2 screenshot. Untuk AltoDrum, gunakan 6 screenshot landscape 1920×1080: Drum Play, Drum Kit, Mixer, Trigger Setup, MIDI Studio, dan Pengaturan.

Screenshot di paket ini adalah mockup visual berbasis aset aplikasi. Untuk Play Store, ganti dengan screenshot dari HP nyata agar mewakili aplikasi sebenarnya. Jangan menampilkan data pribadi/notifikasi pribadi.

Ikon tidak boleh mengandung logo Google Play atau elemen yang menyesatkan. Feature graphic tidak boleh menampilkan rating/klaim palsu.

- Ikon: 03_PLAY_STORE/icon-512.png.
- Feature: feature-graphic-1024x500.png.
- Screenshot: 6 file 1920×1080.
- Ganti mockup dengan capture perangkat.

![Contoh tampilan aplikasi; untuk Play Store gunakan capture perangkat.](images/app-01-drum-play.png)

*Contoh tampilan aplikasi; untuk Play Store gunakan capture perangkat.*

## 7. Isi deskripsi aplikasi

Buka Store listing. Isi nama aplikasi, deskripsi singkat (≤80 karakter), deskripsi lengkap (≤4000 karakter), kategori Musik & Audio, dan kontak developer.

Gunakan teks di 03_PLAY_STORE/listing/NAMA_DESKRIPSI.md. Jelaskan fitur, persyaratan hardware, audio via jack headphone, dan batasan. Jangan menyalin klaim yang tidak dapat dibuktikan.

Tambahkan kata kunci secara natural: drum elektronik, ESP32, piezo, USB OTG, MIDI. Jangan keyword stuffing.

- Nama: AltoDrum: Drum Elektronik.
- Singkat: Drum elektronik Android dengan trigger piezo ESP32 lewat USB OTG.
- Kategori: Musik & Audio.
- Kontak: altomediaindonesia@gmail.com.

![Ilustrasi Store listing.](images/console-02-store-listing.png)

*Ilustrasi Store listing.*

## 8. Masukkan Privacy Policy

Play Console mewajibkan URL privacy policy yang publik. Gunakan https://kdsmedia.github.io/ALTODRUM/privacy-policy.html setelah halaman di 08_WEBSITE/privacy-policy.html diaktifkan.

Kebijakan harus menjelaskan data lokal, update GitHub, USB/Bluetooth MIDI, email/Play Store, dan cara menghapus data. Jangan memakai URL yang memerlukan login atau file lokal.

Uji URL di browser incognito. Pastikan halaman dapat dibuka tanpa login dan menampilkan tanggal efektif.

- Aktifkan GitHub Pages/hosting.
- Buka privacy-policy.html tanpa login.
- Tempel URL di Play Console.
- Perbarui jika fitur/data berubah.

![Menu Pengaturan; privacy tersedia di website/paket.](images/app-06-settings.png)

*Menu Pengaturan; privacy tersedia di website/paket.*

## 9. Isi Data Safety

Buka App content → Data safety. AltoDrum tidak membuat akun, tidak menampilkan iklan, tidak memakai analytics, dan tidak mengirim data pribadi ke server ALTOMEDIA.

Jawab tidak mengumpulkan/membagikan data. Update memakai HTTPS ke GitHub; GitHub dapat mencatat IP sesuai kebijakannya. Data pengaturan/MIDI tetap lokal.

Jika Play Console menanyakan cara penghapusan, jelaskan Clear data/uninstall dan tidak ada data server.

- Data collected: No.
- Data shared: No.
- Encryption: HTTPS untuk update.
- Deletion: clear data/uninstall.
- Ads/analytics: No.

![Ilustrasi Data safety.](images/console-03-data-safety.png)

*Ilustrasi Data safety.*

## 10. Isi Content Rating

Buka Content rating dan jawab kuesioner IARC. AltoDrum tidak memiliki kekerasan, konten seksual, bahasa kasar, narkoba, perjudian, atau UGC.

Aplikasi memiliki tautan eksternal (email, Play Store, GitHub) dan update APK. Jelaskan bahwa itu bukan toko aplikasi. Rating final ditentukan IARC/Play Console.

Jangan memilih kategori yang tidak sesuai hanya untuk mempercepat review.

- Violence: No.
- Sexual content: No.
- Profanity: No.
- Gambling: No.
- Ads: No.
- UGC: No.

![Ilustrasi kuesioner; rating final dari IARC.](images/console-03-data-safety.png)

*Ilustrasi kuesioner; rating final dari IARC.*

## 11. Isi Target Audience

Pilih target audience 13–17 dan 18+. Aplikasi melibatkan perakitan elektronik, tegangan piezo, ampli, dan volume audio; tidak dirancang untuk anak di bawah 13 tanpa pendampingan.

Jangan memilih kategori Children/Families kecuali aplikasi memang memenuhi kebijakan Families. Store listing tidak boleh menampilkan maskot/anak yang menarik untuk anak.

Jika Play Console meminta alasan, jelaskan kebutuhan pemahaman hardware dan keselamatan.

- 13–17: Ya.
- 18+: Ya.
- Under 13: Tidak.
- Families: Tidak.

![Ilustrasi pengaturan; field aktual dapat berubah.](images/console-04-testing.png)

*Ilustrasi pengaturan; field aktual dapat berubah.*

## 12. Atur App Access

Pilih App access → All functionality is available without special access. AltoDrum tidak memiliki login, langganan, atau konten berbayar.

Fitur trigger membutuhkan hardware ESP32/USB OTG; audio membutuhkan jack headphone/ampli. Reviewer dapat membuka UI tanpa hardware. Tidak ada test account yang perlu diberikan.

Jangan membuat kredensial palsu. Jika Play Console meminta catatan, tuliskan kebutuhan hardware dan bahwa UI dapat diuji tanpa login.

- Login required: No.
- Test account: Tidak perlu.
- Hardware: ESP32/USB OTG untuk trigger.
- Audio: jack headphone.

![Ilustrasi App access/production.](images/console-05-production.png)

*Ilustrasi App access/production.*

## 13. Unggah file AAB

Buka Testing → Internal testing → Create new release. Unggah 02_BUILD/AltoDrum-0.1.91.aab. Play Console akan membaca package/version dari AAB.

Isi release notes dalam bahasa Indonesia. Tinjau peringatan Play Console (misalnya permission, SDK, signing). Perbaiki jika ada error sebelum menyimpan.

Jangan mengunggah APK ke Play Console untuk produksi; Play memakai AAB. APK hanya untuk pengujian manual.

- AAB: AltoDrum-0.1.91.aab.
- Version: 0.1.91 (91).
- Release notes: perubahan utama.
- Periksa error/warning.

![Ilustrasi upload AAB/internal testing.](images/console-04-testing.png)

*Ilustrasi upload AAB/internal testing.*

## 14. Atur Play App Signing

Saat AAB pertama diunggah, Play Console menawarkan Play App Signing. Biarkan Google mengelola app signing key; developer memegang upload key.

Upload key paket ini memiliki SHA-256 0A:81:BD:C3:E0:D9:94:C6:1E:E8:5F:E9:7A:EC:05:CF:81:20:50:FA:81:BB:31:AD:C7:77:CA:93:53:9C:E7:2D. Jangan membagikan keystore/password.

Backup upload key di vault aman. Jika upload key hilang, ajukan reset di Play Console. Jangan mengganti package name.

- Play App Signing: Ya.
- Upload key: milik ALTOMEDIA.
- Backup keystore: wajib.
- Jangan commit keystore.

![Ilustrasi Play App Signing/production.](images/console-05-production.png)

*Ilustrasi Play App Signing/production.*

## 15. Buat Internal Testing

Di Internal testing, buat release, tambahkan penguji (email Google), dan bagikan opt-in link. Penguji menginstal dari Play Store, bukan dari APK yang dikirim lewat chat.

Uji minimal: instalasi, splash, USB OTG, 12 pad, audio jack, mixer, trigger, MIDI, update, rotate, background. Catat crash/ANR.

Internal testing cocok untuk tim kecil. Jangan langsung production tanpa uji perangkat.

- Tambah email penguji.
- Bagikan opt-in link.
- Uji di HP nyata.
- Kumpulkan log/crash.

![Ilustrasi Internal testing.](images/console-04-testing.png)

*Ilustrasi Internal testing.*

## 16. Buat Closed Testing jika diwajibkan

Akun developer personal baru mungkin diwajibkan menjalankan closed testing dengan minimal 12 penguji selama 14 hari sebelum mengajukan production access. Ikuti kebijakan yang muncul di akun Anda.

Rekrut penguji yang benar-benar menginstal dan memakai aplikasi. Jangan memakai akun palsu atau menyewa penguji yang tidak menguji. Google dapat menolak production access jika tidak memenuhi syarat.

Kumpulkan umpan balik, perbaiki blocker, lalu naikkan versionCode untuk rilis berikutnya.

- Cek persyaratan di akun.
- Minimal 12 penguji/14 hari jika berlaku.
- Uji hardware nyata.
- Perbaiki temuan.

![Ilustrasi closed testing; syarat aktual dapat berubah.](images/console-04-testing.png)

*Ilustrasi closed testing; syarat aktual dapat berubah.*

## 17. Ajukan akses Production

Setelah testing, buka Production → Apply for production access. Jawab pertanyaan tentang aplikasi, pengujian, pengguna, dan kesiapan.

Jelaskan AltoDrum sebagai aplikasi drum elektronik untuk pengguna 13+, membutuhkan hardware ESP32, tanpa iklan/akun, dan telah diuji pada perangkat nyata. Jangan mengklaim pengujian yang belum dilakukan.

Jika ditolak, baca alasan, perbaiki, dan ajukan ulang. Jangan membuat akun baru untuk menghindari penolakan.

- Siapkan ringkasan aplikasi.
- Jelaskan testing dan penguji.
- Jelaskan hardware/audio.
- Ajukan hanya setelah siap.

![Ilustrasi production access.](images/console-05-production.png)

*Ilustrasi production access.*

## 18. Kirim aplikasi untuk ditinjau

Buat release production, tinjau semua deklarasi, lalu kirim untuk review. Google biasanya meninjau dalam beberapa hari, tetapi dapat lebih lama.

Pastikan privacy URL aktif, screenshot final, data safety konsisten, dan tidak ada deklarasi izin pemasangan paket. Jangan mengubah deklarasi saat review berlangsung tanpa alasan.

Pantau email Play Console dan status rilis. Jangan mengunggah build baru selama review kecuali diminta.

- Semua deklarasi lengkap.
- Screenshot final.
- Privacy URL aktif.
- Kirim review.

![Ilustrasi submit review.](images/console-05-production.png)

*Ilustrasi submit review.*

## 19. Mengatasi penolakan atau masalah kebijakan

Jika ditolak, baca email dan policy reference. Perbaiki akar masalah, bukan hanya mengirim ulang. Umumnya terkait privacy, data safety, permission, screenshot, atau konten.

Aplikasi tidak meminta `REQUEST_INSTALL_PACKAGES`. Pembaruan dibuka melalui Play Store atau browser; pengguna memasang APK manual. Tidak ada deklarasi izin pemasangan yang perlu diisi.

Setelah perbaikan, naikkan versionCode, unggah AAB baru, dan ajukan ulang. Simpan catatan komunikasi.

- Baca policy reference.
- Perbaiki akar masalah.
- Naikkan versionCode.
- Ajukan ulang.

![Ilustrasi penanganan kebijakan.](images/console-06-policy.png)

*Ilustrasi penanganan kebijakan.*

## 20. Menerbitkan aplikasi

Setelah disetujui, pilih negara, rollout, dan terbitkan. Untuk rilis pertama, pertimbangkan staged rollout kecil (misalnya 10–20%) untuk memantau crash/ANR.

Pastikan harga gratis, tidak ada IAP, dan distribusi sesuai. Jangan mengaktifkan negara yang belum siap dukungan.

Simpan bukti rilis: versionCode, tanggal, negara, catatan rilis.

- Pilih negara.
- Staged rollout.
- Terbitkan.
- Pantau.

![Ilustrasi publish.](images/console-05-production.png)

*Ilustrasi publish.*

## 21. Memeriksa aplikasi setelah tayang

Cari aplikasi di Play Store, instal dari listing, dan uji alur utama. Cek ikon, screenshot, deskripsi, privacy, dan kontak.

Pantau Android vitals (crash/ANR), ulasan, dan email. Tanggapi ulasan secara profesional; jangan meminta rating palsu.

Cek apakah update APK masih berfungsi dan apakah Play Store menampilkan versi terbaru.

- Instal dari Play.
- Uji USB/audio.
- Pantau vitals.
- Tanggapi ulasan.

![Tampilan aplikasi setelah instalasi.](images/app-01-drum-play.png)

*Tampilan aplikasi setelah instalasi.*

## 22. Mengunggah pembaruan aplikasi

Naikkan versionCode, build AAB baru, unggah ke Internal/Closed testing, uji, lalu promosikan ke production. Jangan menurunkan versionCode.

Isi release notes yang jelas. Jika mengubah permission/data practice, perbarui Data safety dan privacy policy.

Gunakan staged rollout dan pantau crash. Jika bermasalah, hentikan rollout dan unggah perbaikan dengan versionCode lebih tinggi.

- versionCode naik.
- AAB baru.
- Uji.
- Release notes.
- Staged rollout.

![Contoh perubahan yang dapat dicantumkan di release notes.](images/app-02-drum-kit.png)

*Contoh perubahan yang dapat dicantumkan di release notes.*

## Lampiran A — Checklist rilis

- [ ] AAB 0.1.91 siap
- [ ] APK diuji di HP
- [ ] USB OTG/ESP32 diuji
- [ ] Audio jack/ampli diuji
- [ ] Screenshot perangkat nyata
- [ ] Privacy URL aktif
- [ ] Data safety diisi
- [ ] Content rating diisi
- [ ] Target audience 13+
- [ ] App access no login
- [ ] Ads no
- [ ] Tanpa izin pemasangan paket
- [ ] Kontak aktif
- [ ] Internal testing selesai
- [ ] Closed testing selesai (jika wajib)
- [ ] Production access disetujui

## Lampiran B — Kontak

- Developer: ALTOMEDIA INDONESIA
- Email: altomediaindonesia@gmail.com
- Website: https://kdsmedia.github.io/ALTODRUM/
