# Prosedur menaikkan version code

## CI (disarankan)

`android-app/app/build.gradle`:

```gradle
versionCode((System.getenv('GITHUB_RUN_NUMBER') ?: '1') as int)
versionName('0.1.' + (System.getenv('GITHUB_RUN_NUMBER') ?: '0'))
```

Setiap CI run menaikkan version code. Tidak perlu edit manual.

## Build lokal

```bash
GITHUB_RUN_NUMBER=85 gradle -p android-app assembleRelease bundleRelease
```

## Aturan

- versionCode harus **naik** setiap upload Play.
- Jangan pernah menurunkan.
- Jangan memakai versionCode yang sudah dipakai.
- Catat versionCode/versionName di `version.json`.
- AAB dan APK harus memakai versionCode yang sama.

## Verifikasi

```bash
aapt dump badging app-release.apk | grep versionCode
# atau androguard
```
