# Cara menerbitkan website

## Opsi 1 — GitHub Pages (disarankan)

1. Salin seluruh isi `08_WEBSITE/` ke root repo `kdsmedia/ALTODRUM` atau folder `docs/`.
2. Buka repo → Settings → Pages.
3. Source: branch `main`, folder `/` atau `/docs`.
4. Tunggu deployment.
5. Buka `https://kdsmedia.github.io/ALTODRUM/`.
6. Pastikan `privacy-policy.html` dapat diakses tanpa login.
7. Perbarui URL privacy di Play Console.

## Opsi 2 — hosting biasa

Unggah isi folder ini ke `public_html`/root web. Tidak ada backend, database, atau build step. File statis: HTML, CSS, JS, PNG.

## Opsi 3 — Blogger

- Buat halaman/post baru.
- Salin bagian `<main>...</main>` dari halaman/artikel ke editor HTML Blogger.
- Salin `css/style.css` ke tema atau tambahkan `<style>` di template.
- Ganti tautan relatif (`../`) sesuai struktur Blogger.
- Untuk halaman legal, buat halaman terpisah dan tautkan di menu.
- Jangan menyalin `<head>` penuh ke post; gunakan setelan SEO Blogger untuk title/description.

## Checklist

- [ ] Semua tautan internal berfungsi.
- [ ] Privacy policy publik.
- [ ] Gambar OG 1200×630 dapat diakses.
- [ ] Sitemap/robots.
- [ ] Tidak ada cookie/analytics yang tidak dijelaskan.
- [ ] Kontak email aktif.
