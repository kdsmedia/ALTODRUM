from pathlib import Path
import sys, subprocess, shutil, re, os
sys.path.insert(0, str(Path(__file__).resolve().parent))
from site_common import PKG, APP, DEV, EMAIL, DATE, VER, SITE
import markdown
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

# copy missing website image
src = PKG/"03_PLAY_STORE/screenshots/06-settings.png"
dst = PKG/"08_WEBSITE/assets/images/screenshot-settings.png"
if src.exists():
    shutil.copy2(src, dst)


def make(title, subtitle, files, outbase, cover="assets"):
    # HTML
    parts = []
    for rel in files:
        p = PKG / rel
        md = p.read_text(encoding="utf-8")
        body = markdown.markdown(md, extensions=["tables", "fenced_code", "sane_lists"])
        parts.append(f'<section class="doc"><div class="doclabel">{rel}</div>{body}</section>')
    cover_img = "03_PLAY_STORE/icon-512.png" if cover == "assets" else cover
    cover_uri = os.path.relpath(PKG/cover_img, (PKG/outbase).parent)
    html = f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><title>{title}</title>
<style>
@page{{size:A4;margin:17mm 15mm}}
body{{font-family:DejaVu Sans,Arial,sans-serif;font-size:10pt;line-height:1.55;color:#17212b;margin:0}}
.cover{{page-break-after:always;text-align:center;padding-top:25mm}}
.cover img{{width:120mm;border-radius:5mm}}
.cover h1{{font-size:25pt;color:#0b5f73;margin:8mm 0 3mm}}
.cover p{{color:#4d5b69}}
.doc{{page-break-before:always}}
.doc:first-of-type{{page-break-before:auto}}
.doclabel{{font-size:8pt;color:#7b8794;letter-spacing:.08em;text-transform:uppercase;margin-bottom:3mm}}
h1{{font-size:20pt;color:#0b5f73;margin:0 0 3mm;border-bottom:1px solid #d8e1e8;padding-bottom:2mm}}
h2{{font-size:14pt;color:#0b5f73;margin:5mm 0 2mm}}
h3{{font-size:11.5pt;color:#253746;margin:4mm 0 1.5mm}}
p{{margin:0 0 2.6mm}}
ul,ol{{margin:0 0 3mm 5mm;padding:0}}
li{{margin:1mm 0}}
table{{width:100%;border-collapse:collapse;margin:3mm 0;font-size:8.8pt}}
th,td{{border:1px solid #b9c6d1;padding:1.5mm;text-align:left;vertical-align:top}}
th{{background:#eaf6fa}}
code{{background:#eef3f7;padding:.3mm 1mm;border-radius:1mm;font-family:DejaVu Sans Mono,monospace;font-size:.92em}}
pre{{background:#f2f5f8;border:1px solid #d8e1e8;padding:2.5mm;border-radius:2mm;white-space:pre-wrap;font-size:8.5pt}}
blockquote{{border-left:2mm solid #5fd4f5;margin:3mm 0;padding:2mm 4mm;background:#f4fbfd}}
</style></head><body>
<div class="cover"><img src="{cover_uri}" alt="AltoDrum"><h1>{title}</h1><p>{subtitle}<br>{DEV}<br>{DATE}</p><p>Versi aplikasi {VER} • {SITE}</p></div>
{''.join(parts)}
</body></html>"""
    htmlp = PKG / (outbase + ".html")
    htmlp.write_text(html, encoding="utf-8")
    pdf = PKG / (outbase + ".pdf")
    cmd = ["chromium", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
           f"--print-to-pdf={pdf}", htmlp.resolve().as_uri()]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    print(outbase, "pdf", r.returncode, pdf.stat().st_size if pdf.exists() else 0)
    if not pdf.exists() or pdf.stat().st_size < 10000:
        raise SystemExit("pdf failed " + outbase)
    # DOCX
    doc = Document()
    s = doc.sections[0]
    s.top_margin = Inches(.65); s.bottom_margin = Inches(.65); s.left_margin = Inches(.7); s.right_margin = Inches(.7)
    doc.styles["Normal"].font.name = "DejaVu Sans"; doc.styles["Normal"].font.size = Pt(10)
    for sn, sz, col in [("Title", 24, RGBColor(11,95,115)), ("Heading 1", 18, RGBColor(11,95,115)), ("Heading 2", 13, RGBColor(11,95,115)), ("Heading 3", 11, RGBColor(37,55,70))]:
        st = doc.styles[sn]; st.font.name = "DejaVu Sans"; st.font.size = Pt(sz); st.font.color.rgb = col
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(PKG/cover_img), width=Inches(3.2))
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(f"{title}\n{subtitle}\n{DEV}\n{DATE}"); r.bold = True; r.font.size = Pt(15)
    doc.add_page_break()
    for rel in files:
        md = (PKG / rel).read_text(encoding="utf-8")
        in_code = False
        for raw in md.splitlines():
            line = raw.rstrip()
            if line.strip().startswith("```"):
                in_code = not in_code
                continue
            if not line.strip():
                continue
            if line.startswith("# "):
                doc.add_heading(line[2:].strip(), level=1)
            elif line.startswith("## "):
                doc.add_heading(line[3:].strip(), level=2)
            elif line.startswith("### "):
                doc.add_heading(line[4:].strip(), level=3)
            elif re.match(r"^\s*[-*]\s+", line):
                doc.add_paragraph(re.sub(r"^\s*[-*]\s+", "", line), style="List Bullet")
            elif re.match(r"^\s*\d+\.\s+", line):
                doc.add_paragraph(re.sub(r"^\s*\d+\.\s+", "", line), style="List Number")
            elif line.startswith("|"):
                doc.add_paragraph(line)
            else:
                doc.add_paragraph(line)
        doc.add_page_break()
    doc.save(PKG / (outbase + ".docx"))
    print(outbase, "docx", (PKG/(outbase+".docx")).stat().st_size)


make("Dokumen Legal AltoDrum", "Privacy, Terms, Disclaimer, Copyright, Data, Permissions, Security, Cookie", [
    "04_LEGAL/PRIVACY_POLICY.md","04_LEGAL/TERMS_AND_CONDITIONS.md","04_LEGAL/DISCLAIMER.md","04_LEGAL/COPYRIGHT_NOTICE.md",
    "04_LEGAL/DATA_COLLECTION_DISCLOSURE.md","04_LEGAL/DATA_DELETION_POLICY.md","04_LEGAL/APP_PERMISSIONS.md",
    "04_LEGAL/SECURITY_INFORMATION.md","04_LEGAL/COOKIE_POLICY.md"], "04_LEGAL/LEGAL_PACKAGE")

make("Dokumentasi Teknis AltoDrum", "Arsitektur, protokol USB, firmware, audio, MIDI, permissions, data, API, security", [
    "05_TECHNICAL/PACKAGE_AND_VERSION.md","05_TECHNICAL/ARCHITECTURE.md","05_TECHNICAL/USB_PROTOCOL.md","05_TECHNICAL/FIRMWARE.md",
    "05_TECHNICAL/ANDROID_APP.md","05_TECHNICAL/AUDIO_LATENCY.md","05_TECHNICAL/MIDI.md","05_TECHNICAL/PERMISSIONS.md",
    "05_TECHNICAL/DATA_STORAGE.md","05_TECHNICAL/API.md","05_TECHNICAL/SERVER.md","05_TECHNICAL/DATABASE.md",
    "05_TECHNICAL/SECURITY.md","05_TECHNICAL/COMPATIBILITY.md","05_TECHNICAL/NOTIFICATIONS.md","05_TECHNICAL/UPDATE_SYSTEM.md",
    "05_TECHNICAL/TESTING_REPORT.md","05_TECHNICAL/TROUBLESHOOTING.md"], "05_TECHNICAL/TECHNICAL_DOCUMENTATION")

make("Panduan Play Console AltoDrum", "Store listing, app access, ads, rating, audience, data safety, permissions", [
    "06_PLAY_CONSOLE/README.md","06_PLAY_CONSOLE/STORE_LISTING.md","06_PLAY_CONSOLE/APP_ACCESS.md","06_PLAY_CONSOLE/ADS_DECLARATION.md",
    "06_PLAY_CONSOLE/CONTENT_RATING.md","06_PLAY_CONSOLE/TARGET_AUDIENCE.md","06_PLAY_CONSOLE/DATA_SAFETY.md",
    "06_PLAY_CONSOLE/PERMISSIONS_DECLARATION.md","06_PLAY_CONSOLE/PRICING_DISTRIBUTION.md","06_PLAY_CONSOLE/PRIVACY_URL.md",
    "06_PLAY_CONSOLE/REVIEW_CHECKLIST.md"], "06_PLAY_CONSOLE/PLAY_CONSOLE_GUIDE")

make("Panduan Pemeliharaan AltoDrum", "Version history, changelog, update, build AAB, bug/crash, backup", [
    "09_UPDATE_MAINTENANCE/VERSION_HISTORY.md","09_UPDATE_MAINTENANCE/CHANGELOG.md","09_UPDATE_MAINTENANCE/RELEASE_NOTES_0.1.90.md",
    "09_UPDATE_MAINTENANCE/UPDATE_PROCEDURE.md","09_UPDATE_MAINTENANCE/VERSION_CODE_PROCEDURE.md","09_UPDATE_MAINTENANCE/BUILD_AAB.md",
    "09_UPDATE_MAINTENANCE/BUG_CRASH.md","09_UPDATE_MAINTENANCE/NOTIFICATION_UPDATE.md","09_UPDATE_MAINTENANCE/MAINTENANCE_CALENDAR.md",
    "09_UPDATE_MAINTENANCE/BACKUP_DATABASE.md"], "09_UPDATE_MAINTENANCE/MAINTENANCE_GUIDE")

print("combined docs done")
