VIDEO DEMO IZIN PEMASANGAN PAKET
================================

File video : PERMISSION_DEMO_100s.mp4
Durasi     : 100 detik
Resolusi   : 1920x1080, 30 fps, H.264
Audio      : tanpa audio; narasi ditulis sebagai teks di layar
Thumbnail  : PERMISSION_DEMO_100s_thumbnail.png

TUJUAN
Video ini menjelaskan penggunaan izin REQUEST_INSTALL_PACKAGES di AltoDrum
untuk reviewer Google Play Console.

ALUR YANG DITUNJUKKAN
1. Aplikasi AltoDrum dibuka.
2. Pengguna membuka Pengaturan > Periksa Pembaruan.
3. Dialog pembaruan muncul; pengguna menekan Unduh APK.
4. Unduhan berjalan dan SHA-256 diverifikasi.
5. Pengguna menekan Pasang Pembaruan.
6. Pengguna mengaktifkan izin "Instal aplikasi tidak dikenal" hanya untuk AltoDrum.
7. Android menampilkan konfirmasi; pengguna menekan Perbarui.
8. Aplikasi kembali terbuka dengan versi 0.1.87.
9. Penjelasan: tidak ada instalasi otomatis; URL APK dibatasi ke GitHub resmi.

CARA MENGGUNAKAN DI PLAY CONSOLE
1. Unggah PERMISSION_DEMO_100s.mp4 ke YouTube sebagai Unlisted.
2. Salin link video YouTube.
3. Tempel link di kolom "Petunjuk video" pada deklarasi
   REQUEST_INSTALL_PACKAGES.
4. Jangan jadikan video publik jika memuat data/akun pribadi.

CATATAN PENTING
Video ini adalah demo motion-graphics dari screenshot aplikasi dan tampilan
alur yang sesuai dengan implementasi Updater.java. Video ini BUKAN rekaman
layar perangkat fisik. Untuk bukti final, sebaiknya tetap rekam di HP Android
nyata saat melakukan pembaruan 0.1.86 -> 0.1.87 jika reviewer memintanya.

Judul YouTube yang disarankan:
"AltoDrum - Demo Izin Pemasangan Paket (REQUEST_INSTALL_PACKAGES)"

Deskripsi singkat:
"Demo alur pembaruan APK AltoDrum 0.1.87. Izin pemasangan hanya dipakai
setelah pengguna menekan Periksa Pembaruan > Unduh APK > Pasang Pembaruan.
Tidak ada instalasi otomatis. APK berasal dari GitHub resmi dan diverifikasi
SHA-256."
