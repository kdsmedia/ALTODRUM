# Build information — AltoDrum 0.1.87

| Item | Nilai |
|---|---|
| Nama aplikasi | AltoDrum |
| Developer | ALTOMEDIA INDONESIA |
| Package / application ID | `com.altomedia.altodrum` |
| Version name | `0.1.87` |
| Version code | `87` |
| Minimum SDK | 26 (Android 8.0) |
| Target SDK | 36 |
| Compile SDK | 36 |
| APK | `AltoDrum-0.1.87.apk` — 17.551.225 byte |
| AAB | `AltoDrum-0.1.87.aab` — 13.647.744 byte |
| Firmware | `AltoDrum-esp32-firmware-0.1.87.bin` — 363.536 byte |
| APK SHA-256 | `52b88518922c6a50f219dd3bce7195c155f0ea5b9ff0ef88879ce8a53541eb4b` |
| AAB SHA-256 | `d88b32cab0e4516ff72b2b3684606e656696e15201e7fe0c9c429a832d0e37fe` |
| Firmware SHA-256 | `2673ce20014e2e22d11a5c1acc386e25ad29547b19aeaa8b56094a575bd191cf` |
| Build | GitHub Actions run 87 |
| Tanggal build | 28 Desember 2026 |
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

Build 0.1.87 dibuat dari source aplikasi yang sama dengan yang disalin ke paket ini. Setelah build 87, hanya dokumentasi/tutorial yang diperbarui; kode aplikasi tidak berubah. Karena itu APK/AAB 0.1.87 tetap mewakili kode aplikasi di source.

## Verifikasi cepat

```bash
sha256sum -c CHECKSUMS.sha256
python3 - <<'PY'
from androguard.core.apk import APK
a=APK('AltoDrum-0.1.87.apk')
print(a.get_package(), a.get_androidversion_name(), a.get_androidversion_code())
PY
```
