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
