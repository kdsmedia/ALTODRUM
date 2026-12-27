# Backup signing key

**Keystore tidak disertakan di paket ini.** Ini disengaja.

## Yang harus disimpan

- `release.jks` (upload key).
- `KEYSTORE_PASSWORD`.
- `KEY_ALIAS`.
- `KEY_PASSWORD`.
- SHA-256 keystore.
- Sertifikat SHA-256: `0A:81:BD:C3:E0:D9:94:C6:1E:E8:5F:E9:7A:EC:05:CF:81:20:50:FA:81:BB:31:AD:C7:77:CA:93:53:9C:E7:2D`.

## Lokasi

- Password manager / vault offline.
- Salinan fisik di tempat aman.
- Jangan GitHub, folder publik, atau paket rilis.

## Jika hilang

- Dengan Play App Signing, ajukan reset upload key di Play Console.
- Tanpa Play App Signing, kehilangan signing key dapat membuat update tidak mungkin; hubungi Google Play support.

## Backup CI

Secret GitHub: `KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD`. Ekspor secret ke vault secara aman, jangan lewat chat/email biasa.
