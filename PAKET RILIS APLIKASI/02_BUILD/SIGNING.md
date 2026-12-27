# Signing dan Play App Signing

## Prinsip

- **Jangan** menyimpan keystore, password, atau token di repo/paket publik.
- Gunakan **Google Play App Signing**. Google menyimpan app signing key; developer memegang **upload key**.
- Backup upload key di dua tempat aman offline. Jika upload key hilang, ajukan reset ke Google Play.
- Jika memakai Play App Signing, kehilangan upload key tidak otomatis menghilangkan aplikasi; reset upload key dapat dilakukan.

## CI saat ini

Workflow `.github/workflows/build.yml`:

```yaml
- run: echo "$KS" | base64 -d > "$RUNNER_TEMP/release.jks"
  env: { KS: '${ secrets.KEYSTORE_BASE64 }' }
- run: gradle -p android-app testDebugUnitTest assembleRelease bundleRelease
  env:
    KEYSTORE_PATH: ${ runner.temp }/release.jks
    KEYSTORE_PASSWORD: ${ secrets.KEYSTORE_PASSWORD }
    KEY_ALIAS: ${ secrets.KEY_ALIAS }
    KEY_PASSWORD: ${ secrets.KEY_PASSWORD }
```

Secret yang diperlukan:

- `KEYSTORE_BASE64` — isi keystore yang di-base64 satu baris.
- `KEYSTORE_PASSWORD`
- `KEY_ALIAS`
- `KEY_PASSWORD`

## Membuat upload key baru (jika belum ada)

```bash
keytool -genkeypair -v -keystore release.jks -alias upload   -keyalg RSA -keysize 2048 -validity 10000   -dname "CN=ALTOMEDIA, OU=Developer, O=ALTOMEDIA, L=Karawang, ST=Jawa Barat, C=ID"
base64 -w0 release.jks > release.jks.b64
```

Jangan menjalankan ini jika sudah memiliki upload key produksi. Jangan menimpa keystore lama.

## Backup

- Simpan `release.jks` + password di password manager/offline vault.
- Simpan salinan di lokasi fisik aman terpisah.
- Jangan unggah ke GitHub, Google Drive publik, atau folder `PAKET RILIS APLIKASI`.
- Catat SHA-256 keystore dan tanggal pembuatan.

## Verifikasi sertifikat

```bash
/tmp/jdk/bin/keytool -printcert -jarfile AltoDrum-0.1.85.aab
```

Sertifikat upload key paket ini:

- SHA-256: `0A:81:BD:C3:E0:D9:94:C6:1E:E8:5F:E9:7A:EC:05:CF:81:20:50:FA:81:BB:31:AD:C7:77:CA:93:53:9C:E7:2D`
- SHA-1: `4F:16:A6:FE:00:82:9A:88:38:24:CD:5A:BD:AF:28:37:8C:AB:A4:8D`

## Jika pindah ke Play App Signing

1. Buat app di Play Console.
2. Unggah AAB pertama; ikuti alur Play App Signing.
3. Simpan sertifikat app signing yang diberikan Google.
4. Gunakan upload key yang sama untuk build berikutnya.
5. Jangan mengganti applicationId.
