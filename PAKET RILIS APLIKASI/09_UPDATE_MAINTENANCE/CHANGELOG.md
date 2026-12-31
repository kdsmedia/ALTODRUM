# Changelog — AltoDrum

Sumber kanonik: `ALTOMEDIA/changelog.txt`.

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

Changelog ini adalah ringkasan kumulatif build 0.1.90. Untuk riwayat per build, lihat Git history/CI artifacts.
