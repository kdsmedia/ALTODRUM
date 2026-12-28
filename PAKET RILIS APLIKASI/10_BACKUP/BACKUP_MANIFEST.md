# Backup manifest

| Item | Berkas | Keterangan |
|---|---|---|
| Source code | `ALTODRUM-source-0.1.87.zip` | 234 file; termasuk Android, firmware, AUDIO, docs |
| Aset | `ALTODRUM-assets-0.1.87.zip` | Play Store, tutorial images, website images |
| Konfigurasi | `ALTODRUM-config-0.1.87.zip` | Gradle, manifest, workflow, metadata |
| Database | `NO_DATABASE.md` | Tidak ada database |
| Signing | `SIGNING_KEY.md` | Tidak ada keystore di paket |
| Checksum | `CHECKSUMS.sha256` | SHA-256 semua arsip |
| Restore | `RESTORE.md` | Prosedur pemulihan |

## Lokasi

`10_BACKUP/`.

## Catatan

- Source backup adalah hardlink/salinan dari `01_SOURCE_CODE/ALTODRUM-source-0.1.87.zip`.
- Jangan menghapus salah satu tanpa memeriksa yang lain.
- Backup ini tidak menggantikan backup Git/offsite.
