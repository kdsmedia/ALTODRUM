# Deklarasi REQUEST_INSTALL_PACKAGES

## Kategori penggunaan di Play Console
Pilih: **Fungsi aplikasi** (fitur inti aplikasi).

## Teks untuk kolom "Approval will be granted..." (di bawah 1000 karakter)

AltoDrum hanya memakai REQUEST_INSTALL_PACKAGES untuk fitur pembaruan APK yang dimulai pengguna. Alurnya: pengguna membuka Pengaturan > Periksa Pembaruan; aplikasi membaca version.json dari repository GitHub resmi ALTOMEDIA; jika ada versi lebih baru, pengguna menekan "Unduh APK". Aplikasi mengunduh APK hanya dari URL resmi yang dibatasi, memverifikasi SHA-256 dan nama paket, lalu pengguna menekan "Pasang Pembaruan". Android menampilkan layar izin "Instal aplikasi tidak dikenal" dan konfirmasi pemasangan. Tidak ada unduhan atau instalasi otomatis/latar belakang; izin tidak dipakai untuk memasang aplikasi lain dan tidak untuk tujuan lain.

## Link video
Upload `03_PLAY_STORE/promo/video/PERMISSION_DEMO_100s.mp4` ke YouTube sebagai **Unlisted**, lalu tempel link di kolom "Petunjuk video". Contoh:

`https://youtu.be/ISI_LINK_UNLISTED`

## Urutan alur yang diperlihatkan video
1. Aplikasi dibuka.
2. Pengguna membuka Pengaturan > Periksa Pembaruan.
3. Dialog pembaruan muncul; pengguna menekan Unduh APK.
4. Unduhan berjalan; SHA-256 diverifikasi.
5. Pengguna menekan Pasang Pembaruan.
6. Pengguna mengaktifkan izin "Instal aplikasi tidak dikenal" hanya untuk AltoDrum.
7. Android menampilkan konfirmasi; pengguna menekan Perbarui.
8. Aplikasi kembali terbuka dengan versi 0.1.90.

## Catatan
- Video adalah demo motion-graphics dari screenshot aplikasi, bukan rekaman perangkat fisik.
- Jika reviewer meminta bukti tambahan, rekam HP Android nyata saat update 0.1.87 -> 0.1.90.
- Jangan mengunggah video sebagai publik jika menampilkan data pribadi.
