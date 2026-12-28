from pathlib import Path
from html.parser import HTMLParser
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from site_common import WEB, SITE, DEV, EMAIL, DATE, VER, write_css, render, article_schema

ARTICLES = [
{
 "slug": "01-pengenalan-alto-drum",
 "title": "AltoDrum: Modul Drum Elektronik Android dengan Trigger ESP32",
 "seo": "AltoDrum: Drum Elektronik Android + Trigger ESP32",
 "desc": "Mengenal AltoDrum, aplikasi drum elektronik Android yang menerima trigger piezo dari ESP32 lewat USB OTG dan memutar audio lewat jack headphone.",
 "keywords": "AltoDrum, drum elektronik Android, trigger ESP32, piezo, USB OTG, modul drum, ALTOMEDIA",
 "focus": "drum elektronik Android",
 "image": "screenshot-drum-play.png",
 "imagealt": "Tampilan layar Drum Play AltoDrum dengan pad kick, snare, tom, hi-hat, crash, dan ride",
 "lead": "AltoDrum adalah aplikasi drum elektronik Android yang bekerja bersama perangkat drum rakitan berbasis ESP32. Piezo pada pad mengirim sinyal ke ESP32, ESP32 mengirim trigger lewat USB OTG, dan aplikasi memutar sampel drum dari HP. Audio keluar dari jack headphone ke ampli atau speaker aktif, bukan lewat USB.",
 "sections": [
  ("Apa itu AltoDrum?", [
   "<p>AltoDrum menggabungkan dua bagian: aplikasi Android untuk memutar suara dan firmware ESP32 untuk membaca piezo. Aplikasi menyediakan 10 kit drum, 12 pad, mixer per pad, efek, pengaturan trigger, MIDI Studio, dan pembaruan aplikasi. Firmware membaca 12 input ADC, mendeteksi puncak pukulan, lalu mengirim paket biner 12 byte melalui serial USB.</p>",
   "<p>Pendekatan ini membuat biaya perangkat lebih rendah: HP menjadi sumber suara dan layar, sementara ESP32 hanya menjadi antarmuka sensor. Pengguna dapat memakai ampli, speaker aktif, atau headphone yang sudah dimiliki. Karena audio tidak melewati USB, kualitas dan latency audio ditentukan oleh HP dan jalur headphone, bukan oleh kecepatan serial ESP32.</p>"
  ]),
  ("Mengapa modul drum elektronik?", [
   "<p>Drum akustik membutuhkan ruang, biaya, dan toleransi suara yang tidak selalu tersedia. Modul drum elektronik memungkinkan latihan dengan volume terkontrol, pilihan suara yang beragam, dan pemetaan pad yang fleksibel. Namun banyak modul komersial mahal dan tertutup. AltoDrum mencoba memberi alternatif yang dapat dirakit, dipelajari, dan dikembangkan sendiri.</p>",
   "<p>Aplikasi ini tidak menggantikan drum akustik profesional. Hasil suara dan respons bergantung pada kualitas piezo, mounting pad, rangkaian proteksi, kestabilan daya USB, dan latency HP. Karena itu dokumentasi menekankan pengujian satu kanal terlebih dahulu dan pengukuran tegangan sebelum semua pad dipasang.</p>"
  ]),
  ("Fitur inti", [
   "<ul><li><strong>10 kit drum:</strong> Acoustic Rock, Hard Rock, Heavy Metal, Jazz, Pop, Funk, Electronic, Latin, Dangdut, dan Studio Custom.</li><li><strong>12 pad:</strong> Kick, Snare, Tom 1–3, Floor Tom, Close/Open Hi-Hat, Crash, Ride, Crash 2, dan Splash.</li><li><strong>Mixer per pad</strong> dan efek master, drum, reverb, delay.</li><li><strong>Trigger Setup</strong> untuk threshold, ceiling, sensitivity, curve, dan batas velocity.</li><li><strong>MIDI Studio</strong> untuk MIDI Out/In USB dan Bluetooth, learn, program change, clock, velocity curve, panic, dan monitor.</li><li><strong>Update APK</strong> dari GitHub dengan verifikasi SHA-256.</li></ul>",
   "<p>Fitur-fitur tersebut dijelaskan lebih rinci di <a href=\"__BASE__articles/03-fitur-keunggulan.html\">artikel fitur dan keunggulan</a> serta <a href=\"__BASE__articles/06-panduan-fitur.html\">panduan setiap fitur</a>.</p>"
  ]),
  ("Cara kerja singkat", [
   "<ol><li>Piezo dipukul dan menghasilkan transient tegangan.</li><li>Rangkaian proteksi membatasi tegangan dan membuang muatan sisa.</li><li>ADC ESP32 membaca sinyal 12-bit.</li><li>Firmware mendeteksi puncak dengan threshold, jendela 3 ms, dan mask 30 ms.</li><li>Paket HIT 12 byte dikirim lewat USB serial 921600 baud.</li><li>Android mem-parsing paket, menghitung velocity, dan memanggil audio di thread serial.</li><li>AudioTrack memutar sampel ke jack headphone.</li><li>Ampli/speaker aktif mengeluarkan suara.</li></ol>",
   "<p>Alur teknis lengkap ada di <a href=\"__BASE__articles/05-tutorial-instalasi.html\">tutorial instalasi</a> dan dokumentasi teknis di paket rilis.</p>"
  ]),
  ("Siapa yang cocok memakai AltoDrum?", [
   "<p>AltoDrum cocok untuk pengguna yang ingin belajar drum elektronik, bereksperimen dengan piezo dan ESP32, atau membuat modul latihan dengan biaya terkendali. Aplikasi juga cocok untuk pengguna MIDI yang ingin menghubungkan pad ke DAW atau perangkat MIDI lain.</p>",
   "<p>Aplikasi ini bukan untuk anak di bawah 13 tahun tanpa pendampingan, karena melibatkan perakitan elektronik, tegangan piezo, dan volume audio. Pengguna yang tidak nyaman dengan soldering, pengukuran multimeter, atau grounding sebaiknya meminta bantuan teknisi.</p>"
  ]),
  ("Persyaratan", [
   "<ul><li>Android 8.0 (API 26) atau lebih baru.</li><li>HP dengan USB OTG dan kabel data.</li><li>ESP32 WROOM-32 DevKit V1 dengan firmware AltoDrum v2.</li><li>12 piezo (atau 10 piezo fisik; dua input dapat dibiarkan dengan resistor 1M ke GND).</li><li>Rangkaian proteksi: 10k seri, 1M bleeder, BAT54S/TVS.</li><li>Jack headphone dan ampli/speaker aktif.</li><li>Opsional: OTG hub berdaya, periferal MIDI USB/Bluetooth.</li></ul>"
  ]),
  ("Privasi dan keamanan", [
   "<p>Aplikasi tidak membuat akun, tidak menampilkan iklan, dan tidak memakai analytics. Pengaturan disimpan lokal. Internet hanya dipakai untuk memeriksa dan mengunduh pembaruan dari GitHub. Detailnya ada di <a href=\"__BASE__privacy-policy.html\">Kebijakan Privasi</a> dan <a href=\"__BASE__security.html\">Security Information</a>.</p>",
   "<p>Pada perangkat keras, jangan menyambungkan piezo langsung ke GPIO, jangan memberi 5V ke GPIO, dan selalu ukur tegangan sebelum memberi daya. Tutorial perakitan menekankan satu kanal percobaan dan volume audio rendah.</p>"
  ]),
  ("Kesimpulan", [
   "<p>AltoDrum adalah proyek drum elektronik yang terbuka untuk dipelajari: aplikasi Android, firmware ESP32, protokol USB serial, dan dokumentasi perakitan tersedia dalam satu paket. Untuk hasil terbaik, uji perangkat fisik, gunakan proteksi piezo yang benar, dan sesuaikan trigger dengan karakter pad Anda.</p>"
  ])
 ],
 "related": ["02-latar-belakang-tujuan", "03-fitur-keunggulan", "05-tutorial-instalasi"]
},
{
 "slug": "02-latar-belakang-tujuan",
 "title": "Latar Belakang dan Tujuan Pembuatan AltoDrum",
 "seo": "Latar Belakang dan Tujuan Pembuatan AltoDrum",
 "desc": "Alasan di balik AltoDrum: drum elektronik yang dapat dirakit, memakai ESP32 untuk trigger piezo, dan memanfaatkan HP sebagai sumber suara.",
 "keywords": "latar belakang AltoDrum, drum elektronik rakitan, ESP32 piezo, modul drum murah, ALTOMEDIA",
 "focus": "drum elektronik rakitan",
 "image": "screenshot-drum-kit.png",
 "imagealt": "Pemilih 10 drum kit AltoDrum",
 "lead": "AltoDrum lahir dari kebutuhan praktis: membuat drum elektronik yang dapat dirakit, dipelajari, dan disesuaikan tanpa harus membeli modul komersial tertutup. ESP32 dipilih karena murah, memiliki ADC dan USB serial, serta banyak tersedia. Android dipilih karena sudah ada di tangan pengguna dan mampu memutar sampel dengan latency rendah.",
 "sections": [
  ("Drum akustik dan batas ruang", [
   "<p>Drum akustik memberikan respons dan dinamika yang sulit ditiru, tetapi membutuhkan ruang, peredaman suara, dan biaya yang tidak kecil. Di rumah, apartemen, atau studio kecil, volume drum sering menjadi masalah. Drum elektronik menawarkan jalan tengah: pad tetap dipukul secara fisik, tetapi suara dihasilkan dari sampel dan dapat diatur volumenya.</p>",
   "<p>Modul drum komersial menawarkan kemudahan, tetapi harganya bisa jauh di atas anggaran pengguna rumahan. Banyak modul juga tertutup, sehingga pengguna tidak dapat mempelajari cara kerja trigger, memetakan ulang pad, atau mengintegrasikan MIDI sesuai kebutuhan.</p>"
  ]),
  ("Mengapa ESP32?", [
   "<p>ESP32 WROOM-32 memiliki 12-bit ADC, banyak GPIO, USB serial melalui chip CP2102/CH340 pada DevKit V1, dan harga yang terjangkau. Untuk 12 piezo, kebutuhan utamanya adalah membaca tegangan analog dengan cepat dan mengirim hasilnya. ESP32 tidak perlu memutar audio; tugas itu diserahkan ke Android.</p>",
   "<p>Keterbatasan penting: enam input memakai ADC2, yang tidak dapat dipakai saat WiFi/Bluetooth aktif. Karena itu firmware AltoDrum tidak menyalakan WiFi/BT. Ini adalah trade-off yang disengaja: komunikasi ke Android memakai USB serial, bukan WiFi.</p>"
  ]),
  ("Mengapa audio di HP?", [
   "<p>HP Android sudah memiliki DAC, amplifier headphone, dan sistem audio yang mendukung low-latency AudioTrack. Dengan memakai HP sebagai sumber suara, pengguna tidak perlu menambahkan DAC/amplifier khusus ke ESP32. Audio keluar dari jack headphone ke ampli/speaker aktif, sehingga kualitas audio dapat disesuaikan dengan perangkat yang tersedia.</p>",
   "<p>Konsekuensinya, audio tidak lewat USB. USB hanya membawa trigger serial dan daya. Ini penting dipahami saat merakit: kabel USB bukan jalur audio, dan volume audio diatur oleh HP/ampli, bukan oleh ESP32.</p>"
  ]),
  ("Tujuan desain", [
   "<ul><li>Trigger 12 pad dengan threshold, peak window, dan mask yang dapat dijelaskan.</li><li>Latency rendah: audio diputar langsung dari thread serial, bukan menunggu UI.</li><li>Pengaturan lokal tanpa akun/cloud.</li><li>10 kit dan mixer yang cukup untuk latihan dan eksperimen.</li><li>MIDI Studio untuk integrasi dengan perangkat lain.</li><li>Dokumentasi perakitan yang menekankan keselamatan.</li><li>Pembaruan APK yang dapat diverifikasi checksum-nya.</li></ul>"
  ]),
  ("Batasan yang diakui", [
   "<p>AltoDrum bukan produk drum akustik profesional dan tidak menjamin latency yang sama di semua HP. Piezo murah, mounting yang longgar, kabel panjang, dan grounding yang buruk dapat menimbulkan noise atau crosstalk. Firmware memakai threshold awal 120 dan perlu dikalibrasi. MIDI Bluetooth bergantung pada stack Android dan periferal.</p>",
   "<p>Karena itu paket rilis menekankan pengujian perangkat fisik, closed testing, dan dokumentasi batasan. Klaim hasil terbaik tidak boleh menggantikan pengukuran nyata.</p>"
  ]),
  ("Arah pengembangan", [
   "<p>Ke depan, pengembangan dapat diarahkan pada kalibrasi otomatis, ekspor/impor pengaturan, profil kit, dukungan perangkat MIDI yang lebih luas, dan peningkatan dokumentasi hardware. Semua perubahan harus menjaga kompatibilitas protokol atau menaikkan versi protokol dengan jelas.</p>"
  ])
 ],
 "related": ["01-pengenalan-alto-drum", "03-fitur-keunggulan", "09-troubleshooting"]
},
{
 "slug": "03-fitur-keunggulan",
 "title": "Fitur dan Keunggulan AltoDrum",
 "seo": "Fitur dan Keunggulan AltoDrum",
 "desc": "10 kit drum, 12 pad, mixer, efek, trigger setup, MIDI Studio, update SHA-256, dan privasi lokal dalam satu aplikasi drum Android.",
 "keywords": "fitur AltoDrum, 10 drum kit, mixer drum, trigger setup, MIDI Studio, drum Android",
 "focus": "fitur AltoDrum",
 "image": "screenshot-mixer.png",
 "imagealt": "Layar mixer AltoDrum dengan volume per pad",
 "lead": "AltoDrum tidak hanya memutar satu suara drum. Aplikasi ini menyediakan kit, mixer, efek, pengaturan trigger, MIDI, dan pembaruan. Berikut fitur yang benar-benar ada di build 0.1.87 dan penjelasan kegunaannya.",
 "sections": [
  ("10 drum kit", [
   "<p>Kit yang tersedia: Acoustic Rock, Hard Rock, Heavy Metal, Jazz, Pop, Funk, Electronic, Latin, Dangdut, dan Studio Custom. Setiap kit memiliki sampel dan warna visual sendiri. Pengguna dapat berpindah kit tanpa mengubah pengaturan trigger atau mixer secara keseluruhan.</p>",
   "<p>Kit bukan sekadar nama; karakter sampel berbeda. Acoustic Rock cocok untuk latihan umum, Heavy Metal untuk kick/snare yang lebih tegas, Jazz untuk dinamika yang lebih ringan, dan Electronic untuk suara sintetis. Studio Custom memberi ruang eksperimen.</p>"
  ]),
  ("12 pad dan pemetaan", [
   "<p>Pad yang dipetakan: Kick, Snare, Tom 1, Tom 2, Tom 3, Floor Tom, Close Hi-Hat, Open Hi-Hat, Crash, Ride, Crash 2, dan Splash. Firmware memakai 12 input ADC; aplikasi memetakan ID sensor ke pad dan sampel.</p>",
   "<p>Jika hanya memiliki 10 piezo fisik, input Crash 2 dan Splash dapat dibiarkan dengan resistor 1M ke GND. Aplikasi tetap menampilkan 12 pad; dua pad tidak akan berbunyi sampai piezo dipasang.</p>"
  ]),
  ("Mixer dan efek", [
   "<p>Mixer mengatur volume setiap pad. Ini penting karena piezo dan mounting yang berbeda menghasilkan level tidak seragam. Efek menyediakan master, drum, reverb, dan delay. Pengaturan disimpan otomatis di perangkat.</p>",
   "<p>Volume output juga dinaikkan dengan makeup gain dan soft limiter. Kick diberi midrange agar terdengar di speaker HP, bukan hanya sub-bass yang tidak reproducible. Tetap gunakan ampli/headphone untuk hasil terbaik.</p>"
  ]),
  ("Trigger Setup", [
   "<p>Trigger Setup memetakan peak ADC menjadi velocity 1–127. Parameter aplikasi: threshold, ceiling, sensitivity, curve, min velocity, dan max velocity. Threshold firmware (120) tetap terpisah; aplikasi tidak mengubah deteksi firmware.</p>",
   "<p>Kalibrasi dilakukan per pad: ukur noise floor, pukul pelan/sedang/keras, lalu atur threshold dan ceiling. Curve membantu menyesuaikan dinamika. Detail ada di <a href=\"__BASE__articles/06-panduan-fitur.html\">panduan fitur</a>.</p>"
  ]),
  ("MIDI Studio", [
   "<p>MIDI Studio mendukung MIDI Out/In USB dan Bluetooth, note per pad, learn, program change, clock 40–300 BPM, velocity curve, panic, dan monitor. Ini memungkinkan AltoDrum mengontrol DAW, sound module, atau perangkat MIDI lain.</p>",
   "<p>MIDI bukan fitur wajib untuk bermain drum. Jika tidak digunakan, pengguna tidak perlu mengaktifkan Bluetooth atau memberikan izin MIDI.</p>"
  ]),
  ("Update dan privasi", [
   "<p>Pembaruan APK memakai `version.json` di GitHub, HTTPS, dan verifikasi SHA-256. Aplikasi tidak memakai akun, iklan, analytics, atau server data. Pengaturan disimpan lokal. Ini mengurangi permukaan privasi dan biaya operasional.</p>",
   "<p>Keterbatasan: update APK memerlukan izin sumber tidak dikenal dan dapat ditinjau Google Play. Jika kebijakan berubah, alur update dapat diarahkan ke Play Store.</p>"
  ]),
  ("Ringkasan keunggulan", [
   "<ul><li>Fitur lengkap untuk latihan dan eksperimen.</li><li>Hardware dapat dirakit dan dipelajari.</li><li>Audio memakai HP yang sudah dimiliki.</li><li>Tidak ada langganan/iklan.</li><li>Dokumentasi dan source tersedia.</li><li>Pengaturan lokal dan update terverifikasi.</li></ul>"
  ])
 ],
 "related": ["01-pengenalan-alto-drum", "04-cara-menggunakan", "06-panduan-fitur"]
},
{
 "slug": "04-cara-menggunakan",
 "title": "Cara Menggunakan AltoDrum dari Instalasi sampai Bermain",
 "seo": "Cara Menggunakan AltoDrum: Panduan Lengkap",
 "desc": "Panduan menggunakan AltoDrum: instal APK, hubungkan ESP32 USB OTG, atur audio jack headphone, mainkan pad, mixer, trigger, dan MIDI.",
 "keywords": "cara menggunakan AltoDrum, instal AltoDrum, USB OTG ESP32, drum Android, mixer drum",
 "focus": "cara menggunakan AltoDrum",
 "image": "screenshot-trigger.png",
 "imagealt": "Layar Trigger Setup AltoDrum",
 "lead": "Panduan ini mengikuti alur pemakaian nyata: siapkan HP dan ESP32, pasang APK, sambungkan USB OTG, atur audio, mainkan pad, lalu sesuaikan mixer dan trigger. Langkah hardware yang lebih rinci ada di artikel instalasi.",
 "sections": [
  ("Persiapan", [
   "<p>Siapkan HP Android 8.0+, kabel USB OTG data, ESP32 dengan firmware v2, rangkaian piezo yang sudah diuji, dan ampli/speaker aktif. Pastikan volume HP rendah sebelum mencolokkan audio. Jika HP membatasi arus OTG, siapkan hub berdaya.</p>",
   "<p>Jangan menyalakan ampli pada volume tinggi saat pengujian pertama. Piezo dapat menghasilkan transient; kesalahan wiring dapat merusak GPIO. Uji satu kanal lebih dulu.</p>"
  ]),
  ("Instal aplikasi", [
   "<p>Pasang APK dari paket rilis atau Play Store (jika sudah tersedia). Aktifkan izin instal dari sumber tidak dikenal hanya untuk aplikasi pemasang/berkas. Setelah terpasang, buka AltoDrum. Video splash 5 detik akan tampil, lalu layar drum.</p>",
   "<p>Jika memakai ADB: <code>adb install -r AltoDrum-0.1.87.apk</code>. Versi yang benar adalah 0.1.87/87.</p>"
  ]),
  ("Hubungkan ESP32", [
   "<p>Hubungkan HP ke ESP32 memakai OTG adapter dan kabel data. Aplikasi akan meminta izin USB; pilih Izinkan. Status yang benar: <strong>Terhubung (USB OTG) • firmware v2</strong>. ESP32 mendapat daya dari USB OTG; tidak perlu baterai.</p>",
   "<p>Jika status tidak muncul, periksa kabel data, OTG, driver USB serial, dan daya. Coba hub berdaya jika ESP32 reset.</p>"
  ]),
  ("Atur audio", [
   "<p>Sambungkan jack headphone HP ke input ampli/speaker aktif. Audio tidak lewat USB. Naikkan volume HP dan ampli perlahan. Jika memakai speaker HP, kick sudah diberi midrange, tetapi bass dalam tetap terbatas secara fisik.</p>"
  ]),
  ("Mainkan pad", [
   "<p>Pukul Kick, Snare, Tom, Hi-Hat, Crash, dan Ride. Perhatikan velocity dan grafik. Pukulan pelan harus menghasilkan velocity rendah, pukulan keras mendekati 127. Jika semua 127, turunkan sensitivity atau naikkan ceiling. Jika terlalu kecil, naikkan sensitivity atau turunkan ceiling.</p>"
  ]),
  ("Mixer dan efek", [
   "<p>Buka MIXER untuk mengatur volume per pad. Buka EFEK untuk master/drum/reverb/delay. Perubahan langsung terdengar. Jangan menaikkan semua fader ke 100% jika output sudah mendekati limiter; sesuaikan bertahap.</p>"
  ]),
  ("Trigger Setup", [
   "<p>Buka TRIGGER SETUP, pilih pad, dan atur threshold/ceiling/sensitivity/curve. Diamkan pad untuk melihat noise floor. Pukul pelan, sedang, keras; catat peak. Set threshold di atas noise, ceiling mendekati peak terkeras. Uji crosstalk: pukul satu pad, pastikan pad lain tidak ikut.</p>"
  ]),
  ("MIDI Studio", [
   "<p>Jika memakai MIDI, buka MIDI STUDIO, aktifkan MIDI Out/In, pilih port USB/Bluetooth, atur channel, note, clock, dan velocity curve. Gunakan learn untuk memetakan note. Jika tidak memakai MIDI, biarkan nonaktif.</p>"
  ]),
  ("Pengaturan dan update", [
   "<p>Menu PENGATURAN berisi Tentang, Versi, Periksa Pembaruan, Hubungi Admin, Beri Rating, dan Disclaimer. Periksa Pembaruan membandingkan `version.json`; unduhan diverifikasi SHA-256. Jangan pasang APK dari sumber tidak resmi.</p>"
  ]),
  ("Tips", [
   "<ul><li>Mulai volume rendah.</li><li>Uji satu pad sebelum 12 pad.</li><li>Gunakan kabel pendek/twisted untuk piezo.</li><li>Hindari ground loop.</li><li>Catat pengaturan yang cocok per pad.</li><li>Uji ulang setelah mengganti piezo/mounting.</li></ul>"
  ])
 ],
 "related": ["05-tutorial-instalasi", "06-panduan-fitur", "09-troubleshooting"]
},
{
 "slug": "05-tutorial-instalasi",
 "title": "Tutorial Instalasi APK dan Firmware ESP32 AltoDrum",
 "seo": "Tutorial Instalasi AltoDrum APK + Firmware ESP32",
 "desc": "Langkah instalasi APK AltoDrum, upload firmware ESP32, wiring piezo yang aman, kalibrasi, dan uji pertama.",
 "keywords": "instalasi AltoDrum, firmware ESP32, wiring piezo, upload firmware, USB OTG",
 "focus": "tutorial instalasi AltoDrum",
 "image": "screenshot-drum-play.png",
 "imagealt": "Layar drum AltoDrum setelah instalasi",
 "lead": "Instalasi terdiri dari dua bagian: APK di HP dan firmware di ESP32. Jangan melewati pengujian hardware. Tutorial ini merangkum langkah minimum yang aman; detail wiring ada di TUTORIAL_ESP32_PIEZO.txt.",
 "sections": [
  ("1. Pasang APK", [
   "<p>Salin APK ke HP atau gunakan ADB. Aktifkan izin instal dari sumber tidak dikenal untuk aplikasi pemasang. Buka APK, pilih Instal, lalu buka AltoDrum. Pastikan versi 0.1.87/87. Jika muncul peringatan Play Protect, periksa sumber file; gunakan APK dari paket resmi.</p>"
  ]),
  ("2. Upload firmware", [
   "<p>Firmware v2 ada di <code>ALTOMEDIA/firmware/AltoDrum-esp32.bin</code>. Cara termudah: flash binary gabungan di alamat 0x0 memakai esptool. Alternatif: build dari source dengan PlatformIO. Tutup serial monitor sebelum membuka aplikasi; dua program tidak boleh membaca port yang sama.</p>",
   "<pre><code>esptool.py --chip esp32 --port COM5 --baud 921600 write_flash 0x0 AltoDrum-esp32.bin</code></pre>"
  ]),
  ("3. Wiring piezo", [
   "<p>Gunakan 10k seri, 1M bleeder, dan BAT54S/TVS. Piezo tidak boleh langsung ke GPIO. Solder satu kabel ke lapisan keramik dan satu ke piringan kuningan; jangan kedua kabel ke sisi yang sama. BAT54S standar: pin 1 GND, pin 2 3V3, pin 3 sinyal/GPIO. Periksa datasheet.</p>",
   "<p>Semua piezo negatif dan 1M ke GND. Katoda clamp positif ke 3V3; anoda clamp negatif ke GND. Jangan memberi 5V ke GPIO. Uji short 3V3-GND sebelum daya.</p>"
  ]),
  ("4. Pin", [
   "<p>Kick 32, Snare 33, Tom 1 34, Tom 2 35, Tom 3 36, Floor Tom 39, Hi-Hat 1 25, Hi-Hat 2 26, Crash 27, Ride 14, Crash 2 13, Splash 4. GPIO 34/35/36/39 input-only; 25/26/27/14/13/4 ADC2; WiFi/BT harus mati.</p>"
  ]),
  ("5. Kalibrasi", [
   "<p>Buka TRIGGER SETUP. Diamkan pad untuk noise floor. Pukul pelan/sedang/keras. Set threshold di atas noise, ceiling mendekati peak terkeras, sensitivity/curve sesuai dinamika. Uji crosstalk dan double-hit.</p>"
  ]),
  ("6. Uji pertama", [
   "<p>Mulai volume rendah. Hubungkan USB OTG, izinkan akses, sambungkan jack headphone ke ampli. Pukul satu pad. Cek status firmware v2 dan velocity. Jika tidak ada data, lihat troubleshooting.</p>"
  ]),
  ("7. Keamanan", [
   "<p>Jangan menyentuh rangkaian saat daya terhubung. Jangan memberi 5V ke GPIO. Gunakan TVS/Zener 3.3V untuk margin. Jika ragu, minta bantuan teknisi dan ukur dengan osiloskop.</p>"
  ]),
  ("Checklist", [
   "<ul><li>APK 0.1.87 terpasang.</li><li>Firmware v2 terpasang.</li><li>3V3-GND tidak short.</li><li>Semua 1M/10k/dioda benar.</li><li>Tegangan GPIO ≤3.3V.</li><li>Status firmware v2.</li><li>12 pad merespons.</li><li>Tidak ada double-hit/crosstalk berlebihan.</li></ul>"
  ])
 ],
 "related": ["04-cara-menggunakan", "06-panduan-fitur", "09-troubleshooting"]
},
{
 "slug": "06-panduan-fitur",
 "title": "Panduan Setiap Fitur AltoDrum",
 "seo": "Panduan Fitur AltoDrum: Drum Play, Mixer, Trigger, MIDI",
 "desc": "Penjelasan setiap fitur AltoDrum: Drum Play, Drum Kit, Mixer, Efek, Trigger Setup, MIDI Studio, Pengaturan, power, splash, dan update.",
 "keywords": "panduan fitur AltoDrum, drum play, drum kit, mixer, trigger setup, MIDI Studio",
 "focus": "panduan fitur AltoDrum",
 "image": "screenshot-midi.png",
 "imagealt": "Layar MIDI Studio AltoDrum",
 "lead": "Setiap layar AltoDrum memiliki fungsi spesifik. Panduan ini menjelaskan apa yang dapat diubah, apa yang tersimpan, dan batasannya.",
 "sections": [
  ("Drum Play", [
   "<p>Layar utama menampilkan pad dan LCD. Pukul pad atau tekan area pad untuk memicu suara. LCD menampilkan kit, peak, velocity, dan status. Tombol PREV/PENUH/NEXT berada di bawah LCD; gagang kiri atas kembali ke menu.</p>"
  ]),
  ("Drum Kit", [
   "<p>Pilih dari 10 kit. Kit mengubah sampel dan warna visual. Pengaturan mixer/trigger tetap; kit disimpan di `SharedPreferences` sebagai `kit`. Gunakan kit yang sesuai genre atau eksperimen.</p>"
  ]),
  ("Mixer", [
   "<p>12 fader volume per pad. Nilai ditampilkan real-time. Mixer tidak mengubah threshold; hanya level audio. Jika kick terlalu kecil, naikkan fader kick dan/atau master, bukan hanya menaikkan semua.</p>"
  ]),
  ("Efek", [
   "<p>Master, drum, reverb, delay. Efek dapat membuat suara lebih besar, tetapi juga menambah noise. Mulai dari nilai default; ubah satu parameter pada satu waktu.</p>"
  ]),
  ("Trigger Setup", [
   "<p>Parameter: threshold, ceiling, sensitivity, curve, min/max velocity. Threshold aplikasi berbeda dari threshold firmware. Firmware mendeteksi HIT; aplikasi memetakan peak ke velocity. Reset mengembalikan default.</p>"
  ]),
  ("MIDI Studio", [
   "<p>MIDI Out/In USB/Bluetooth, note per pad, learn, program change, clock, velocity curve, panic, monitor. Aktifkan hanya jika diperlukan. Bluetooth memerlukan izin; USB MIDI memerlukan periferal.</p>"
  ]),
  ("Pengaturan", [
   "<p>Tentang, Versi, Periksa Pembaruan, Hubungi Admin, Beri Rating, Disclaimer. Panduan hardware/privacy tidak ditampilkan di popup; tersedia di dokumentasi/website.</p>"
  ]),
  ("Power, splash, update", [
   "<p>Power menyalakan/mematikan audio dan MIDI. Splash video 5 detik diputar saat aplikasi dibuka. Update memeriksa `version.json`, mengunduh APK, verifikasi SHA-256, lalu membuka pemasang.</p>"
  ]),
  ("Penyimpanan", [
   "<p>Pengaturan disimpan lokal di `SharedPreferences(&quot;alto&quot;)`. Clear data/uninstall menghapus pengaturan. Tidak ada cloud sync.</p>"
  ])
 ],
 "related": ["03-fitur-keunggulan", "04-cara-menggunakan", "07-faq"]
},
{
 "slug": "07-faq",
 "title": "FAQ AltoDrum: Pertanyaan yang Sering Diajukan",
 "seo": "FAQ AltoDrum: Pertanyaan Umum Drum Elektronik ESP32",
 "desc": "Jawaban pertanyaan umum AltoDrum: baterai, USB OTG, audio, latency, firmware, kit, MIDI, update, dan keamanan.",
 "keywords": "FAQ AltoDrum, apakah perlu baterai, USB OTG, latency, firmware ESP32",
 "focus": "FAQ AltoDrum",
 "image": "screenshot-settings.png",
 "imagealt": "Menu Pengaturan AltoDrum",
 "lead": "Berikut pertanyaan yang paling sering muncul saat memasang dan memakai AltoDrum.",
 "sections": [
  ("Apakah ESP32 memerlukan baterai?", [
   "<p>Tidak. ESP32 DevKit V1 mendapat daya dari USB OTG HP. Baterai hanya diperlukan jika ingin standalone tanpa HP; untuk AltoDrum tidak perlu. Jika HP membatasi arus, gunakan OTG hub berdaya.</p>"
  ]),
  ("Apakah audio lewat USB?", [
   "<p>Tidak. USB hanya untuk trigger serial dan daya. Audio keluar dari jack headphone HP ke ampli/speaker aktif.</p>"
  ]),
  ("Apakah harus punya 12 piezo?", [
   "<p>Firmware mendukung 12 input. Jika hanya punya 10 piezo fisik, input Crash 2/Splash dapat dibiarkan dengan 1M ke GND. Aplikasi tetap menampilkan 12 pad.</p>"
  ]),
  ("Kenapa kick kecil?", [
   "<p>Speaker HP tidak mampu sub-bass. Build 0.1.87 memberi kick midrange 100–180 Hz dan level +30%. Jika masih kecil, naikkan fader KICK, MASTER, dan volume media; gunakan headphone/ampli.</p>"
  ]),
  ("Kenapa ada delay?", [
   "<p>Rantai latency: scan ADC + 3 ms peak window + USB + buffer AudioTrack. Build 0.1.87 memutar audio langsung di thread serial dan memakai buffer 192 frame. Latency aktual tergantung HP.</p>"
  ]),
  ("Kenapa ESP32 tidak terdeteksi?", [
   "<p>Kabel charger-only, OTG tidak aktif, driver USB serial, atau daya kurang. Coba kabel data, OTG hub berdaya, dan port lain.</p>"
  ]),
  ("Apakah perlu WiFi/Bluetooth?", [
   "<p>Tidak untuk trigger. Firmware tidak menyalakan WiFi/BT karena ADC2 dipakai. Bluetooth hanya untuk MIDI Studio jika diaktifkan.</p>"
  ]),
  ("Apakah ada iklan/akun?", [
   "<p>Tidak ada iklan, akun, analytics, atau server data. Pengaturan lokal.</p>"
  ]),
  ("Apakah data saya dikirim?", [
   "<p>Tidak ke ALTOMEDIA. Update memakai GitHub; GitHub dapat mencatat IP. Lihat Privacy Policy.</p>"
  ]),
  ("Bagaimana update?", [
   "<p>PENGATURAN → Periksa Pembaruan. APK diunduh dari GitHub dan diverifikasi SHA-256. Izinkan sumber tidak dikenal untuk pemasang.</p>"
  ]),
  ("Apakah MIDI didukung?", [
   "<p>Ya, MIDI Out/In USB & Bluetooth, learn, program change, clock, velocity curve. Perilaku hardware perlu diuji pada periferal Anda.</p>"
  ]),
  ("Apakah aman untuk anak?", [
   "<p>Aplikasi tidak dirancang untuk anak di bawah 13 tanpa pendampingan. Perakitan elektronik dan volume audio memerlukan pengawasan orang dewasa.</p>"
  ])
 ],
 "related": ["01-pengenalan-alto-drum", "09-troubleshooting", "08-pembaruan-riwayat-versi"]
},
{
 "slug": "08-pembaruan-riwayat-versi",
 "title": "Pembaruan dan Riwayat Versi AltoDrum",
 "seo": "Riwayat Versi dan Pembaruan AltoDrum 0.1.87",
 "desc": "Riwayat versi AltoDrum, perubahan 0.1.87, cara update APK, verifikasi SHA-256, dan kompatibilitas.",
 "keywords": "update AltoDrum, riwayat versi, changelog, 0.1.87, SHA-256",
 "focus": "pembaruan AltoDrum",
 "image": "screenshot-drum-kit.png",
 "imagealt": "Pemilih kit AltoDrum",
 "lead": "AltoDrum 0.1.87 adalah build terbaru dalam paket ini. Pembaruan berfokus pada latency trigger, karakter kick, volume output, splash video, dan MIDI Studio.",
 "sections": [
  ("Perubahan 0.1.87", [
   "<ul><li>HIT USB diproses langsung di thread serial; audio tidak menunggu UI.</li><li>Buffer audio 192 frame; latency lebih rendah.</li><li>Kick band-pass 90–300 Hz, body 100–180 Hz, punch, click, level +30%.</li><li>Output drum 4× + soft limiter.</li><li>Splash video memenuhi layar.</li><li>MIDI Studio USB/Bluetooth, program change, clock, velocity curve.</li><li>Tutorial wiring piezo/BAT54S dikoreksi.</li></ul>"
  ]),
  ("Riwayat ringkas", [
   "<table><thead><tr><th>Versi</th><th>Fokus</th></tr></thead><tbody><tr><td>0.1.87</td><td>Latency, kick, volume, splash, MIDI</td></tr><tr><td>0.1.83</td><td>Kick band-pass/body</td></tr><tr><td>0.1.82</td><td>Volume output</td></tr><tr><td>0.1.81</td><td>Kick lebih bass</td></tr><tr><td>0.1.80</td><td>Full-screen splash</td></tr></tbody></table>"
  ]),
  ("Cara update", [
   "<p>Buka PENGATURAN → Periksa Pembaruan. Aplikasi membandingkan `version_code`, menampilkan changelog, mengunduh APK, memverifikasi SHA-256, lalu membuka pemasang. Pengguna harus mengizinkan sumber tidak dikenal.</p>",
   "<p>Jangan memasang APK dari sumber tidak resmi. Jika update gagal, periksa internet, izin, dan URL GitHub.</p>"
  ]),
  ("Version code", [
   "<p>CI memakai nomor build untuk versionCode/versionName. Jangan menurunkan versionCode. AAB/APK harus memakai nomor yang sama. Play Store menolak versionCode yang sudah dipakai.</p>"
  ]),
  ("Kompatibilitas", [
   "<p>Minimum Android 8.0 (API 26), target 36. USB host wajib. Audio via jack headphone. Perangkat MIDI opsional. Uji perangkat fisik sebelum rilis.</p>"
  ]),
  ("Checksum", [
   "<p>APK 0.1.87: <span class=\"mono\">52b88518922c6a50f219dd3bce7195c155f0ea5b9ff0ef88879ce8a53541eb4b</span>. AAB: <span class=\"mono\">d88b32cab0e4516ff72b2b3684606e656696e15201e7fe0c9c429a832d0e37fe</span>.</p>"
  ])
 ],
 "related": ["09-troubleshooting", "01-pengenalan-alto-drum", "03-fitur-keunggulan"]
},
{
 "slug": "09-troubleshooting",
 "title": "Troubleshooting AltoDrum: Solusi Masalah Umum",
 "seo": "Troubleshooting AltoDrum: ESP32, Audio, Latency, Update",
 "desc": "Solusi masalah AltoDrum: ESP32 tidak terdeteksi, tidak ada suara, delay, kick kecil, double-hit, ADC2, update, dan MIDI.",
 "keywords": "troubleshooting AltoDrum, ESP32 tidak terdeteksi, audio tidak keluar, delay, double hit",
 "focus": "troubleshooting AltoDrum",
 "image": "screenshot-trigger.png",
 "imagealt": "Layar Trigger Setup untuk kalibrasi",
 "lead": "Sebagian besar masalah berasal dari kabel/daya, wiring piezo, atau pengaturan trigger. Ikuti urutan dari yang paling sederhana.",
 "sections": [
  ("ESP32 tidak ditemukan", [
   "<p>Gunakan kabel data, bukan charger-only. Aktifkan OTG. Cek driver CP210x/CH340. Coba hub berdaya dan port lain. Jika tetap gagal, cek board di komputer.</p>"
  ]),
  ("Terhubung tetapi tidak ada pukulan", [
   "<p>Pastikan firmware v2, baud 921600, pin sesuai tabel, piezo menghasilkan sinyal, dan 1M/10k/dioda benar. Ukur piezo dengan multimeter AC/oscilloscope. Threshold firmware mungkin terlalu tinggi.</p>"
  ]),
  ("Tidak ada suara", [
   "<p>Audio harus dari jack headphone ke ampli, bukan USB. Cek volume media, fader KICK/MASTER, power, dan kabel audio. Coba headphone langsung.</p>"
  ]),
  ("Delay", [
   "<p>Build 0.1.87 memutar audio di thread serial dan buffer 192 frame. Delay aktual tergantung HP. Tutup aplikasi berat, gunakan mode audio normal, dan uji dengan headphone. Jika masih, catat latency dan perangkat.</p>"
  ]),
  ("Kick kecil", [
   "<p>Speaker HP tidak mampu sub-bass. Naikkan fader KICK/MASTER; gunakan headphone/ampli. Kick 0.1.87 sudah diberi midrange dan level +30%.</p>"
  ]),
  ("Double-hit", [
   "<p>Naikkan `mask_us` firmware 40000–60000, tambah busa/damping, dan pastikan piezo tidak memantul.</p>"
  ]),
  ("Pukulan palsu", [
   "<p>Pasang 1M di input kosong, pendekkan kabel, gunakan shielded/twisted, perbaiki grounding, naikkan threshold, jauhkan dari dimmer/motor/charger murah.</p>"
  ]),
  ("ADC2 tidak membaca", [
   "<p>WiFi/BT harus mati. Firmware tidak menyalakan WiFi/BT. Jangan menambahkan `WiFi.begin()`/`btStart()`. Pindahkan sensor ke ADC1 jika perlu.</p>"
  ]),
  ("Update gagal", [
   "<p>Cek internet, izin sumber tidak dikenal, URL GitHub, dan SHA-256. Jangan pasang APK dari sumber tidak resmi. Jika tetap gagal, unduh APK resmi secara manual.</p>"
  ]),
  ("MIDI tidak bekerja", [
   "<p>Cek izin Bluetooth, periferal MIDI, channel, note, dan port. Coba USB MIDI. Perilaku MIDI hardware perlu diuji pada perangkat Anda.</p>"
  ]),
  ("ESP32 reset saat dipukul", [
   "<p>Lonjakan piezo mengganggu suplai/GPIO. Periksa clamp/grounding, gunakan TVS, dan OTG hub berdaya. Pastikan tidak ada short 3V3-GND.</p>"
  ])
 ],
 "related": ["05-tutorial-instalasi", "07-faq", "08-pembaruan-riwayat-versi"]
},
{
 "slug": "10-pengumuman-resmi",
 "title": "Pengumuman Resmi Rilis AltoDrum 0.1.87",
 "seo": "Pengumuman Rilis AltoDrum 0.1.87",
 "desc": "Pengumuman resmi AltoDrum 0.1.87: trigger USB lebih responsif, kick lebih terdengar, volume output, splash, MIDI Studio, dan tutorial wiring.",
 "keywords": "rilis AltoDrum, 0.1.87, pengumuman, drum elektronik Android, ESP32",
 "focus": "rilis AltoDrum 0.1.87",
 "image": "screenshot-drum-play.png",
 "imagealt": "Layar drum AltoDrum 0.1.87",
 "lead": "ALTOMEDIA INDONESIA mengumumkan AltoDrum 0.1.87, pembaruan yang berfokus pada respons trigger, karakter kick, volume output, dan pengalaman bermain.",
 "sections": [
  ("Ringkasan rilis", [
   "<p>AltoDrum 0.1.87 membawa perbaikan pada jalur trigger USB: event HIT kini diproses langsung di thread serial, sementara update visual tetap di UI. Buffer audio diperkecil menjadi 192 frame. Kick diberi band-pass 90–300 Hz, body 100–180 Hz, punch, click pendek, dan level +30%. Output drum memakai makeup gain 4× + soft limiter.</p>"
  ]),
  ("Fitur yang disorot", [
   "<ul><li>10 kit, 12 pad, mixer, efek, trigger setup.</li><li>MIDI Studio USB/Bluetooth.</li><li>Splash video 5 detik full-screen.</li><li>Update APK dengan SHA-256.</li><li>Tidak ada iklan/akun/analytics.</li></ul>"
  ]),
  ("Cara mendapatkan", [
   "<p>APK tersedia di paket rilis/Play Store setelah publikasi. AAB disiapkan untuk Play Console. Baca tutorial instalasi dan wiring sebelum memasang hardware.</p>"
  ]),
  ("Dukungan", [
   "<p>Email: " + EMAIL + ". Sertakan versi, HP, Android, board/firmware, dan langkah reproduksi. Jangan kirim password/keystore.</p>"
  ]),
  ("Batasan", [
   "<p>Build ini belum diuji pada semua HP/ESP32. Uji perangkat fisik dan closed testing tetap diperlukan. Audio tidak lewat USB; gunakan jack headphone. Perakitan hardware adalah tanggung jawab pengguna.</p>"
  ]),
  ("Ajakan", [
   "<p>Unduh, uji satu pad, ukur tegangan, lalu mainkan. Masukan dari pengguna akan membantu rilis berikutnya.</p>"
  ])
 ],
 "related": ["08-pembaruan-riwayat-versi", "05-tutorial-instalasi", "07-faq"]
}
]


EXTRA = {
 "05-tutorial-instalasi": [
  ("Kesalahan wiring yang sering terjadi", [
   "<p>Kesalahan paling umum adalah menyolder kedua kabel piezo ke sisi kuningan yang sama, memberi 5V ke GPIO, atau membalik dioda clamp. Gejalanya bisa berupa tidak ada sinyal, sinyal selalu 4095, atau ESP32 reset. Periksa dengan multimeter mode dioda dan pastikan tidak ada short antara 3V3, GPIO, dan GND.</p>",
   "<p>Kesalahan lain adalah memasang 1M pada sisi yang salah atau melupakan resistor seri 10k. Tanpa 10k, transient piezo dapat membebani GPIO. Tanpa 1M, input dapat mengambang dan memicu pukulan palsu. Uji satu kanal sebelum memasang 12 kanal.</p>"
  ]),
  ("Urutan uji yang disarankan", [
   "<p>Uji rangkaian tanpa piezo terpasang: pastikan GPIO membaca nilai rendah stabil. Pasang piezo, pukul pelan, dan lihat peak. Jika peak terlalu tinggi, tambahkan pembagi/TVS. Jika terlalu rendah, periksa mounting dan nilai komponen. Setelah satu kanal stabil, pasang kanal lain satu per satu.</p>"
  ])
 ],
 "06-panduan-fitur": [
  ("Alur latihan yang disarankan", [
   "<p>Mulai dengan satu kit dan satu pad. Atur volume kick/snare, lalu tambahkan hi-hat dan tom. Gunakan metronom MIDI jika perlu. Setelah nyaman, pindah kit dan sesuaikan mixer. Jangan mengubah semua parameter sekaligus; perubahan satu per satu lebih mudah dilacak.</p>",
   "<p>Untuk latihan dinamika, atur curve agar pukulan pelan tetap menghasilkan suara, tetapi pukulan keras tidak selalu 127. Rekam catatan peak untuk setiap pad. Jika pindah ruangan atau mengganti ampli, periksa kembali volume dan noise.</p>"
  ]),
  ("Kesalahan umum", [
   "<p>Jangan menaikkan semua fader ke 100% untuk mengejar volume; limiter akan menekan puncak dan suara bisa terdengar padat. Naikkan gain bertahap dan kurangi efek yang menambah noise. Jangan mengatur threshold aplikasi terlalu tinggi hingga pukulan ringan hilang.</p>",
   "<p>Jika MIDI tidak dipakai, matikan MIDI Out/In dan Bluetooth untuk mengurangi beban/izin. Jika memakai Bluetooth, ingat bahwa latency MIDI dapat lebih tinggi daripada audio lokal.</p>"
  ])
 ],
 "07-faq": [
  ("Pertanyaan hardware tambahan", [
   "<p><strong>Apakah bisa memakai 10 piezo?</strong> Bisa. Firmware tetap memindai 12 input; dua input kosong diberi 1M ke GND. Pad yang tidak terpasang tidak akan berbunyi.</p>",
   "<p><strong>Apakah piezo perlu polaritas?</strong> Untuk sensor, polaritas tidak kritis. Yang penting satu kabel ke keramik dan satu ke kuningan; jangan kedua kabel ke sisi yang sama.</p>",
   "<p><strong>Apakah perlu resistor 1M di semua input?</strong> Ya, terutama GPIO 34/35/36/39 yang tidak punya pull-down internal. Input kosong juga perlu 1M agar tidak mengambang.</p>"
  ]),
  ("Pertanyaan update dan dukungan", [
   "<p><strong>Apakah update otomatis?</strong> Tidak. Aplikasi memeriksa versi dan menampilkan dialog; pengguna harus menyetujui unduhan dan instalasi.</p>",
   "<p><strong>Apakah data hilang saat update?</strong> Update APK normalnya mempertahankan data aplikasi. Tetap lakukan backup pengaturan penting secara manual. Clear data/uninstall akan menghapus pengaturan.</p>"
  ])
 ],
 "08-pembaruan-riwayat-versi": [
  ("Dampak perubahan ke pengguna", [
   "<p>Perubahan latency paling terasa saat bermain cepat: audio tidak lagi menunggu antrean UI. Perubahan kick membuat suara lebih jelas di speaker HP, tetapi pengguna yang menginginkan sub-bass dalam tetap disarankan memakai headphone/ampli. Volume output yang lebih tinggi juga berarti pengguna perlu menurunkan volume awal agar tidak terkejut.</p>",
   "<p>Pengguna yang menyimpan pengaturan trigger/mixer tidak perlu mengatur ulang setelah update normal. Namun, jika melakukan clear data/uninstall, pengaturan akan hilang. Catat nilai penting sebelum melakukan reset.</p>"
  ]),
  ("Kompatibilitas firmware", [
   "<p>Protokol tetap v1 dan firmware v2. Aplikasi 0.1.87 tetap memakai 12 sensor, baud 921600, dan pin yang sama. Jika firmware diubah, jalankan <code>tools/check_esp32_sync.py</code> dan uji ulang semua pad. Jangan mencampur firmware lama dengan aplikasi yang mengharapkan field baru tanpa dokumentasi.</p>"
  ]),
  ("Cara memeriksa versi terpasang", [
   "<p>Buka PENGATURAN → Versi Aplikasi. Versi yang benar untuk paket ini adalah 0.1.87 (build 87). Di Play Store, buka halaman aplikasi → Tentang aplikasi/versi. Di APK, gunakan <code>adb shell dumpsys package com.altomedia.altodrum</code>.</p>",
   "<p>Jika versi berbeda, jangan memaksa memasang APK dari sumber tidak resmi. Periksa checksum APK dan pastikan package name sama.</p>"
  ]),
  ("Rencana pembaruan", [
   "<p>Pembaruan berikutnya harus menaikkan versionCode, menguji di perangkat fisik, memperbarui changelog, dan mengunggah AAB baru. Perubahan protokol/pin harus disertai pembaruan firmware, aplikasi, dan <code>tools/check_esp32_sync.py</code>.</p>",
   "<p>Jika ada perubahan permission/data practice, privacy policy dan Data safety harus diperbarui sebelum rilis.</p>"
  ])
 ],
 "09-troubleshooting": [
  ("Urutan diagnosis yang efisien", [
   "<p>Mulai dari daya dan kabel: apakah ESP32 menyala, apakah kabel data, apakah OTG aktif. Lalu cek status firmware di aplikasi. Setelah itu cek satu kanal piezo dengan peak yang terlihat. Baru setelah itu cek audio (headphone/ampli) dan pengaturan mixer.</p>",
   "<p>Jangan mengubah firmware dan aplikasi sekaligus. Catat satu variabel per percobaan agar penyebabnya jelas.</p>"
  ]),
  ("Kapan menghubungi dukungan", [
   "<p>Hubungi {EMAIL} jika sudah mencoba kabel/OTG/hub berdaya, firmware v2, dan satu kanal piezo masih tidak terbaca. Sertakan versi aplikasi, HP/Android, board, foto wiring, dan logcat. Jangan kirim password/keystore.</p>"
  ]),
  ("Pencegahan", [
   "<p>Gunakan kabel pendek/twisted, grounding satu titik, proteksi TVS, dan mounting piezo yang kencang. Uji setelah mengganti komponen. Hindari charger murah/dimmer di dekat kabel sinyal.</p>"
  ])
 ],
 "10-pengumuman-resmi": [
  ("Detail teknis rilis", [
   "<p>Pada jalur trigger, callback USB memanggil audio langsung di thread serial; hanya update visual yang di-post ke UI. Buffer audio 192 frame mengurangi waktu tunggu blok. AudioTrack tetap memakai mode low-latency dan output mono ke rute media aktif, termasuk jack headphone.</p>",
   "<p>Kick memakai band-pass 90–300 Hz, body 120–165 Hz, punch 200–255 Hz, click pendek, dan sub 48–90 Hz. Level kick dinaikkan 30% sebelum limiter. Output memakai makeup gain 4× dan tanh untuk menjaga puncak di bawah full scale.</p>"
  ]),
  ("Verifikasi unduhan", [
   "<p>APK 0.1.87 memiliki SHA-256 52b88518922c6a50f219dd3bce7195c155f0ea5b9ff0ef88879ce8a53541eb4b. AAB memiliki SHA-256 d88b32cab0e4516ff72b2b3684606e656696e15201e7fe0c9c429a832d0e37fe. Periksa checksum sebelum memasang/mengunggah.</p>"
  ]),
  ("Dampak bagi pengguna", [
   "<p>Pengguna akan merasakan trigger yang lebih responsif karena audio tidak menunggu UI. Kick lebih terdengar di speaker HP karena ada energi midrange, meskipun bass dalam tetap terbatas. Volume output lebih kuat, tetapi limiter menjaga puncak tetap di bawah full scale.</p>",
   "<p>Pengguna yang memakai MIDI Studio mendapat opsi USB/Bluetooth, program change, clock, dan velocity curve. Pengguna yang hanya memakai trigger tidak perlu mengaktifkan MIDI/Bluetooth.</p>"
  ]),
  ("Langkah berikutnya", [
   "<p>Uji build 0.1.87 di perangkat fisik, ambil screenshot asli, aktifkan privacy URL, dan jalankan closed testing. Setelah stabil, unggah ke production dan pantau Android vitals. Masukan pengguna akan menjadi dasar roadmap berikutnya.</p>"
  ])
 ]
}
for _a in ARTICLES:
    if _a["slug"] in EXTRA:
        _a["sections"].extend(EXTRA[_a["slug"]])


class _ArticleText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.lists = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag in ("p", "h2", "h3", "h4", "div", "section", "br"):
            self.parts.append("\n")
        elif tag in ("ul", "ol"):
            self.parts.append("\n")
            self.lists.append([tag, 0])
        elif tag == "li":
            if self.lists and self.lists[-1][0] == "ul":
                prefix = "- "
            else:
                if self.lists:
                    self.lists[-1][1] += 1
                prefix = f"{self.lists[-1][1]}. " if self.lists else "- "
            self.parts.append("\n" + prefix)
        elif tag == "a":
            self.links.append(dict(attrs).get("href", ""))

    def handle_endtag(self, tag):
        if tag in ("p", "h2", "h3", "h4", "div", "li"):
            self.parts.append("\n")
        elif tag in ("ul", "ol"):
            if self.lists:
                self.lists.pop()
            self.parts.append("\n")
        elif tag == "a" and self.links:
            href = self.links.pop()
            if href.startswith("http") and not href.startswith(SITE):
                self.parts.append(f" ({href})")

    def handle_data(self, data):
        self.parts.append(data)


def html_to_text(fragment):
    parser = _ArticleText()
    parser.feed(fragment)
    text = "".join(parser.parts).replace("\xa0", " ")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r" *\n *", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"\n\n(?=(?:- |\d+\. ))", "\n", text)
    return text.strip()


BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli",
         "Agustus", "September", "Oktober", "November", "Desember"]


def tanggal_indonesia(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {BULAN[int(m) - 1]} {y}"


def article_text(a):
    tanggal = tanggal_indonesia(DATE)
    lines = [
        f"Judul: {a['title']}",
        f"Deskripsi: {a['desc']}",
        f"Tanggal: {tanggal}",
        f"Penulis: {DEV}",
        f"Versi: AltoDrum {VER}",
        f"Kata kunci: {a['keywords']}",
        "",
        "RINGKASAN",
        "=" * 9,
        a["lead"],
        "",
    ]
    for heading, paras in a["sections"]:
        lines.extend([heading, "-" * len(heading), ""])
        for para in paras:
            lines.extend([html_to_text(para), ""])
    lines.extend([
        f"Sumber: {SITE}articles/{a['slug']}.html",
        "",
    ])
    return "\n".join(lines).strip() + "\n"


def write_article_txt():
    out = WEB / "artikel_txt"
    out.mkdir(parents=True, exist_ok=True)
    combined = [
        "ARTIKEL BLOG ALTODRUM",
        "=" * 22,
        f"Versi {VER} — {tanggal_indonesia(DATE)}",
        f"{len(ARTICLES)} artikel siap copas.",
        "",
    ]
    for a in ARTICLES:
        text = article_text(a)
        (out / f"{a['slug']}.txt").write_text(text, encoding="utf-8")
        combined.extend([text, "\n" + "=" * 72 + "\n"])
    (out / "SEMUA_ARTIKEL.txt").write_text("\n".join(combined).strip() + "\n", encoding="utf-8")
    (out / "README.txt").write_text(
        "ARTIKEL BLOG ALTODRUM — VERSI TXT\n"
        "================================\n\n"
        f"{len(ARTICLES)} artikel siap copas ke blog.\n\n"
        "File:\n"
        + "\n".join(f"- {a['slug']}.txt — {a['title']}" for a in ARTICLES)
        + "\n\nSEMUA_ARTIKEL.txt = gabungan semua artikel.\n"
        "HTML di ../articles/ tetap dipakai untuk website; folder ini untuk isi blog.\n",
        encoding="utf-8",
    )
    print(f"wrote {len(ARTICLES)} artikel TXT + gabungan")


def article_html(a, base="../"):
    sections = []
    for h2, paras in a["sections"]:
        sections.append(f"<h2>{h2}</h2>")
        sections.extend(paras)
    sections = "".join(sections)
    body = f'''<div class="wrap article-head">
<p class="eyebrow">Artikel AltoDrum</p>
<h1>{a["title"]}</h1>
<div class="article-meta"><span>{DATE}</span><span>•</span><span>{DEV}</span><span>•</span><span>AltoDrum {VER}</span></div>
<p class="lead">{a["lead"]}</p>
</div>
<div class="wrap">
<img class="article-cover" src="../assets/images/{a["image"]}" alt="{a["imagealt"]}" width="1920" height="1080">
<div class="prose">
{sections}
<div class="notice"><strong>Catatan:</strong> Artikel ini menjelaskan fitur yang ada di build {VER}. Uji perangkat fisik dan baca tutorial wiring sebelum merakit hardware. Audio keluar dari jack headphone, bukan USB.</div>
</div>
<div class="actions"><a class="btn btn-primary" href="05-tutorial-instalasi.html">Baca tutorial instalasi</a><a class="btn btn-ghost" href="../blog.html">Semua artikel</a></div>
<div class="related">'''
    for r in a["related"]:
        for b in ARTICLES:
            if b["slug"] == r:
                body += f'<a class="card" href="{r}.html"><h3>{b["title"]}</h3><p>{b["desc"]}</p><span class="more">Baca →</span></a>'
    body += '''</div></div>'''
    return body.replace("__BASE__", base)


def main():
    write_css()
    for a in ARTICLES:
        body = article_html(a)
        extra = article_schema(a["seo"], a["desc"], "articles/" + a["slug"] + ".html", a["image"])
        render("articles/" + a["slug"] + ".html", a["seo"] + " | AltoDrum", a["desc"], a["keywords"], body, base="../", ogtype="article", image="assets/images/" + a["image"], imagealt=a["imagealt"], extra=extra)
    write_article_txt()
    print("articles done")


if __name__ == "__main__":
    main()
