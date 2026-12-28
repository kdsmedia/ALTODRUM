from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "PAKET RILIS APLIKASI"
WEB = PKG / "08_WEBSITE"
SITE = "https://kdsmedia.github.io/ALTODRUM/"
APP = "AltoDrum"
DEV = "ALTOMEDIA INDONESIA"
EMAIL = "altomediaindonesia@gmail.com"
DATE = "2026-12-28"
VER = "0.1.87"

TEMPLATE = Template("""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>$title</title>
<meta name="description" content="$desc">
<meta name="keywords" content="$keywords">
<meta name="author" content="$author">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="$canonical">
<link rel="icon" type="image/png" href="${base}assets/images/icon-512.png">
<link rel="apple-touch-icon" href="${base}assets/images/icon-512.png">
<link rel="stylesheet" href="${base}css/style.css">
<meta property="og:type" content="$ogtype">
<meta property="og:site_name" content="$app">
<meta property="og:title" content="$title">
<meta property="og:description" content="$desc">
<meta property="og:url" content="$canonical">
<meta property="og:image" content="$image">
<meta property="og:image:alt" content="$imagealt">
<meta property="og:locale" content="id_ID">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="$title">
<meta name="twitter:description" content="$desc">
<meta name="twitter:image" content="$image">
$extra
</head>
<body>
<a class="skip" href="#main">Lewati ke konten</a>
<header class="site-head">
  <div class="wrap head-row">
    <a class="brand" href="${base}index.html" aria-label="AltoDrum beranda">
      <img src="${base}assets/images/icon-512.png" alt="Ikon aplikasi AltoDrum" width="42" height="42">
      <span><strong>ALTO DRUM</strong><small>ALTOMEDIA INDONESIA</small></span>
    </a>
    <button class="nav-toggle" aria-label="Buka menu" aria-expanded="false">☰</button>
    <nav class="nav" aria-label="Navigasi utama">
      <a href="${base}index.html">Beranda</a>
      <a href="${base}blog.html">Artikel</a>
      <a href="${base}about.html">Tentang</a>
      <a href="${base}faq.html">FAQ</a>
      <a href="${base}contact.html">Kontak</a>
      <a class="nav-cta" href="${base}articles/05-tutorial-instalasi.html">Instalasi</a>
    </nav>
  </div>
</header>
<main id="main">
$body
</main>
<footer class="site-foot">
  <div class="wrap foot-grid">
    <div>
      <strong>ALTO DRUM</strong>
      <p>Modul drum elektronik Android + trigger piezo ESP32. Audio lewat jack headphone ke ampli/speaker aktif.</p>
      <p class="muted">© 2026 ALTOMEDIA INDONESIA. Hak cipta dilindungi.</p>
    </div>
    <div>
      <strong>Informasi</strong>
      <a href="${base}about.html">Tentang aplikasi</a>
      <a href="${base}faq.html">FAQ</a>
      <a href="${base}articles/08-pembaruan-riwayat-versi.html">Riwayat versi</a>
      <a href="${base}contact.html">Kontak</a>
    </div>
    <div>
      <strong>Legal</strong>
      <a href="${base}privacy-policy.html">Privacy Policy</a>
      <a href="${base}terms.html">Terms &amp; Conditions</a>
      <a href="${base}disclaimer.html">Disclaimer</a>
      <a href="${base}data-deletion.html">Data Deletion</a>
      <a href="${base}security.html">Security</a>
      <a href="${base}cookie-policy.html">Cookie Policy</a>
      <a href="${base}copyright.html">Copyright</a>
    </div>
  </div>
</footer>
<script src="${base}js/site.js"></script>
</body>
</html>
""")


def write_css():
    css = r"""
:root{--bg:#070a0f;--bg2:#0c1119;--panel:#121925;--panel2:#182233;--line:#263447;--text:#e8eaed;--muted:#a4aab2;--cyan:#5fd4f5;--green:#46e08a;--orange:#ffa23a;--violet:#b794ff;--max:1180px}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:linear-gradient(180deg,#070a0f 0%,#0b111b 55%,#070a0f 100%);color:var(--text);font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;line-height:1.7}
img{max-width:100%;height:auto;display:block}
a{color:var(--cyan);text-decoration:none}
a:hover{text-decoration:underline}
.wrap{width:min(var(--max),calc(100% - 36px));margin:auto}
.skip{position:absolute;left:-9999px;top:0;background:#fff;color:#000;padding:10px 14px;z-index:99}
.skip:focus{left:10px}
.site-head{position:sticky;top:0;z-index:50;background:rgba(7,10,15,.92);backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
.head-row{display:flex;align-items:center;gap:22px;min-height:72px}
.brand{display:flex;align-items:center;gap:12px;color:var(--text);text-decoration:none}
.brand img{border-radius:12px;box-shadow:0 0 22px rgba(95,212,245,.22)}
.brand strong{display:block;font-size:18px;letter-spacing:.08em}
.brand small{display:block;color:var(--muted);font-size:10px;letter-spacing:.16em}
.nav{margin-left:auto;display:flex;align-items:center;gap:20px;font-size:14px}
.nav a{color:var(--muted);text-decoration:none}
.nav a:hover{color:var(--text)}
.nav-cta{background:var(--cyan);color:#041016!important;padding:9px 15px;border-radius:10px;font-weight:800}
.nav-toggle{display:none;margin-left:auto;background:var(--panel);color:var(--text);border:1px solid var(--line);border-radius:10px;padding:8px 12px;font-size:20px}
.hero{padding:64px 0 34px;display:grid;grid-template-columns:1.05fr .95fr;gap:44px;align-items:center}
.eyebrow{color:var(--cyan);font-size:12px;font-weight:800;letter-spacing:.18em;text-transform:uppercase}
h1,h2,h3{line-height:1.22;margin:0 0 14px}
h1{font-size:clamp(34px,5vw,62px);letter-spacing:-.03em}
h2{font-size:clamp(24px,3vw,36px);letter-spacing:-.02em;margin-top:38px}
h3{font-size:20px;margin-top:26px}
.lead{font-size:clamp(17px,2vw,21px);color:#cbd3dc;max-width:70ch}
.muted{color:var(--muted)}
.hero-art{position:relative}
.hero-art img{border-radius:22px;border:1px solid #2b3a4e;box-shadow:0 24px 70px rgba(0,0,0,.55),0 0 50px rgba(95,212,245,.12)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0}
.chip{border:1px solid #2d4358;background:#0f1824;color:#cfe9f4;padding:6px 10px;border-radius:999px;font-size:12px}
.actions{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px}
.btn{display:inline-flex;align-items:center;gap:8px;padding:12px 18px;border-radius:12px;font-weight:800;text-decoration:none;border:1px solid transparent}
.btn-primary{background:var(--cyan);color:#041016}
.btn-ghost{border-color:#38536b;color:var(--text);background:#0e1722}
.btn:hover{text-decoration:none;filter:brightness(1.06)}
.section{padding:36px 0}
.section-head{display:flex;align-items:end;justify-content:space-between;gap:20px;margin-bottom:20px}
.section-head p{margin:0;color:var(--muted)}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.card{background:linear-gradient(180deg,#121925,#0e151f);border:1px solid var(--line);border-radius:16px;padding:20px;box-shadow:0 12px 34px rgba(0,0,0,.22)}
.card h3{margin:0 0 8px;font-size:18px}
.card p{color:var(--muted);margin:0 0 14px;font-size:14px}
.card .more{font-weight:800;font-size:13px}
.card-img{aspect-ratio:16/9;object-fit:cover;border-radius:12px;border:1px solid #2a3a4e;margin-bottom:14px;width:100%}
.feature{display:flex;gap:14px;align-items:flex-start}
.icon{width:42px;height:42px;border-radius:12px;background:rgba(95,212,245,.12);border:1px solid rgba(95,212,245,.35);display:grid;place-items:center;color:var(--cyan);font-weight:900;flex:0 0 auto}
.split{display:grid;grid-template-columns:1fr 1fr;gap:34px;align-items:center}
.shot{border-radius:16px;border:1px solid #2b3a4e;box-shadow:0 18px 50px rgba(0,0,0,.4)}
.prose{max-width:82ch}
.prose p{margin:0 0 16px}
.prose ul,.prose ol{margin:0 0 18px;padding-left:24px}
.prose li{margin:6px 0}
.prose blockquote{border-left:3px solid var(--cyan);margin:22px 0;padding:10px 18px;background:#0f1824;color:#cbd3dc;border-radius:0 10px 10px 0}
.prose table{width:100%;border-collapse:collapse;margin:20px 0;font-size:14px}
.prose th,.prose td{border:1px solid #2a3a4e;padding:9px 10px;text-align:left;vertical-align:top}
.prose th{background:#121b27;color:#dff6ff}
.prose code{background:#111b27;border:1px solid #2b3a4e;border-radius:6px;padding:1px 5px;font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:.92em}
.prose pre{background:#0b1119;border:1px solid #2b3a4e;border-radius:12px;padding:14px;overflow:auto}
.prose pre code{border:0;background:none;padding:0}
.notice{border:1px solid rgba(255,162,58,.45);background:rgba(255,162,58,.08);border-radius:14px;padding:14px 16px;color:#ffe1b8;margin:18px 0}
.article-head{padding:44px 0 8px}
.article-meta{display:flex;flex-wrap:wrap;gap:10px;color:var(--muted);font-size:13px;margin:10px 0 20px}
.article-cover{border-radius:18px;border:1px solid #2b3a4e;margin:18px 0 28px}
.toc{background:#0f1824;border:1px solid var(--line);border-radius:14px;padding:16px 20px;margin:22px 0}
.toc strong{display:block;margin-bottom:6px}
.toc a{display:block;color:#cbd3dc;font-size:14px;padding:2px 0}
.related{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:24px}
.pager{display:flex;justify-content:space-between;gap:12px;margin:30px 0;flex-wrap:wrap}
.site-foot{border-top:1px solid var(--line);background:#06090e;padding:36px 0;margin-top:40px}
.foot-grid{display:grid;grid-template-columns:1.5fr 1fr 1fr;gap:28px}
.site-foot strong{display:block;margin-bottom:8px}
.site-foot a{display:block;color:var(--muted);font-size:14px;margin:4px 0}
.site-foot p{color:var(--muted);font-size:14px;margin:0 0 10px}
.breadcrumb{font-size:13px;color:var(--muted);margin:18px 0}
.breadcrumb a{color:var(--muted)}
.faq-item{border-bottom:1px solid var(--line);padding:16px 0}
.faq-item h3{margin:0 0 8px;font-size:18px}
.faq-item p{margin:0;color:#cbd3dc}
.contact-box{display:grid;grid-template-columns:1fr 1fr;gap:22px}
.mono{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:13px}
.tag{font-size:12px;color:var(--muted)}
@media(max-width:900px){.hero,.split,.contact-box{grid-template-columns:1fr}.grid{grid-template-columns:1fr 1fr}.foot-grid{grid-template-columns:1fr 1fr}.nav{display:none}.nav.open{display:flex;position:absolute;top:72px;left:0;right:0;background:#0a1018;border-bottom:1px solid var(--line);padding:16px 24px;flex-direction:column;align-items:flex-start;gap:12px}.nav-toggle{display:block}}
@media(max-width:620px){.grid,.related,.foot-grid{grid-template-columns:1fr}.head-row{min-height:64px}.hero{padding-top:34px}h1{font-size:36px}}
@media print{.site-head,.site-foot,.actions,.nav-toggle{display:none}body{background:#fff;color:#000}a{color:#000}.card,.prose pre,.notice{border-color:#ccc;background:#fff;color:#000}}
"""
    (WEB / "css").mkdir(parents=True, exist_ok=True)
    (WEB / "css/style.css").write_text(css.strip() + "\n", encoding="utf-8")


def render(slug, title, desc, keywords, body, base="", ogtype="website", image="assets/images/og-image.png", imagealt="AltoDrum — drum elektronik Android + ESP32", extra="", author=DEV):
    canonical = SITE + ("" if slug == "index.html" else slug)
    if image.startswith("assets/"):
        image = SITE + image
    html = TEMPLATE.substitute(
        title=title, desc=desc, keywords=keywords, author=author,
        canonical=canonical, ogtype=ogtype, image=image, imagealt=imagealt,
        app=APP, base=base, body=body, extra=extra,
    )
    out = WEB / slug
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote", slug)


def article_schema(title, desc, slug, image):
    return f'''<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Article","headline":"{title}","description":"{desc}","image":"{SITE}assets/images/{image}","datePublished":"{DATE}","dateModified":"{DATE}","author":{{"@type":"Organization","name":"{DEV}"}},"publisher":{{"@type":"Organization","name":"{DEV}","logo":{{"@type":"ImageObject","url":"{SITE}assets/images/icon-512.png"}}}},"mainEntityOfPage":{{"@type":"WebPage","@id":"{SITE}{slug}"}}}}</script>'''


def breadcrumb(slug, title):
    return f'<div class="wrap breadcrumb"><a href="../index.html">Beranda</a> › <a href="../blog.html">Artikel</a> › {title}</div>'
