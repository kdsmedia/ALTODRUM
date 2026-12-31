# Build information — AltoDrum 0.1.90

| Item | Nilai |
|---|---|
| Nama aplikasi | AltoDrum |
| Developer | ALTOMEDIA INDONESIA |
| Package / application ID | `com.altomedia.altodrum` |
| Version name | `0.1.90` |
| Version code | `90` |
| Minimum SDK | 26 (Android 8.0) |
| Target SDK | 36 |
| Compile SDK | 36 |
| APK | `AltoDrum-0.1.90.apk` — 17.690.688 byte |
| AAB | `AltoDrum-0.1.90.aab` — 13.788.326 byte |
| Firmware | `AltoDrum-esp32-firmware-0.1.90.bin` — 363.536 byte |
| APK SHA-256 | `43bef3df00a47d29da3461d02a0bd466d7f6579409e6303d6404ac8bc7facc78` |
| AAB SHA-256 | `dc2dec3107549d68afa70ee263fd4af8c989c3a21fb00fd8923c9913f27fa53d` |
| Firmware SHA-256 | `8de227ca1c89e641bcd0d1f21bcef38dac18aa2eae6d7d1431497d606275d571` |
| Build | GitHub Actions run 90 |
| Tanggal build | 31 Desember 2026 |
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

Build 0.1.90 dibuat dari source aplikasi yang sama dengan yang disalin ke paket ini. Build ini mencakup audit Android 16, perbaikan izin Bluetooth/receiver, verifikasi signature APK, dan pemulihan audio. APK/AAB 0.1.90 mewakili kode aplikasi di source.

## Verifikasi cepat

```bash
sha256sum -c CHECKSUMS.sha256
python3 - <<'PY'
from androguard.core.apk import APK
a=APK('AltoDrum-0.1.90.apk')
print(a.get_package(), a.get_androidversion_name(), a.get_androidversion_code())
PY
```
