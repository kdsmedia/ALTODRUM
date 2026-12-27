# Build information — AltoDrum 0.1.85

| Item | Nilai |
|---|---|
| Nama aplikasi | AltoDrum |
| Developer | ALTOMEDIA INDONESIA |
| Package / application ID | `com.altomedia.altodrum` |
| Version name | `0.1.85` |
| Version code | `85` |
| Minimum SDK | 26 (Android 8.0) |
| Target SDK | 35 |
| Compile SDK | 35 |
| APK | `AltoDrum-0.1.85.apk` — 17.554.213 byte |
| AAB | `AltoDrum-0.1.85.aab` — 13.650.410 byte |
| Firmware | `AltoDrum-esp32-firmware-0.1.85.bin` — 363.536 byte |
| APK SHA-256 | `e6ef934e62ea930152f2a34c7d4482873f3722390a71345dfe119a8ec0f1eaf9` |
| AAB SHA-256 | `a4e320204b1a6429c2a5322c86163e23d0694de98f0bcb77029552869b4db6a5` |
| Firmware SHA-256 | `57fb3bec95cb864ec73f10d556b700270139cb6c7e702d7011d41bc3c85b58ff` |
| Build | GitHub Actions run 85 |
| Tanggal build | 27 Desember 2026 |
| CI | success |

## Signature

- APK: **v2 signature** terdeteksi; v1 tidak ada (tidak diperlukan untuk minSdk 26).
- AAB: `jarsigner -verify` → `jar verified`.
- Sertifikat upload/self-signed:
  - Owner: `CN=ALTOMEDIA, OU=Developer, O=ALTOMEDIA, L=Karawang, ST=Jawa Barat, C=ID`
  - SHA-256: `0A:81:BD:C3:E0:D9:94:C6:1E:E8:5F:E9:7A:EC:05:CF:81:20:50:FA:81:BB:31:AD:C7:77:CA:93:53:9C:E7:2D`
  - SHA-1: `4F:16:A6:FE:00:82:9A:88:38:24:CD:5A:BD:AF:28:37:8C:AB:A4:8D`
  - Valid: 27 Des 2026 – 14 Mei 2054
- Google Play akan memakai **Play App Signing**; sertifikat di atas adalah upload key.

## Catatan konsistensi

Build 0.1.85 dibuat dari source aplikasi yang sama dengan yang disalin ke paket ini. Setelah build 85, hanya dokumentasi/tutorial yang diperbarui; kode aplikasi tidak berubah. Karena itu APK/AAB 0.1.85 tetap mewakili kode aplikasi di source.

## Verifikasi cepat

```bash
sha256sum -c CHECKSUMS.sha256
python3 - <<'PY'
from androguard.core.apk import APK
a=APK('AltoDrum-0.1.85.apk')
print(a.get_package(), a.get_androidversion_name(), a.get_androidversion_code())
PY
```
