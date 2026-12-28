# Prosedur build AAB baru

1. Pastikan JDK 17, Android SDK 36, Gradle 8.13.
2. Set env signing (jangan tulis password di file):
   ```bash
   export KEYSTORE_PATH=/path/release.jks
   export KEYSTORE_PASSWORD=...
   export KEY_ALIAS=upload
   export KEY_PASSWORD=...
   ```
3. Set `GITHUB_RUN_NUMBER` ke nomor build baru.
4. Build:
   ```bash
   gradle -p android-app clean testDebugUnitTest assembleRelease bundleRelease
   ```
5. Verifikasi:
   ```bash
   jarsigner -verify -verbose -certs android-app/app/build/outputs/bundle/release/app-release.aab
   ```
6. Salin ke `ALTOMEDIA/aab/AltoDrum.aab` (CI melakukan otomatis).
7. Unggah ke Play Console Internal testing.
8. Uji.
9. Naikkan ke track berikutnya.

## Jangan

- Mengunggah AAB yang tidak ditandatangani.
- Mengganti applicationId.
- Menurunkan versionCode.
- Mengunggah keystore ke repo.
