from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
from pathlib import Path
import random

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "PAKET RILIS APLIKASI"
PLAY = PKG / "03_PLAY_STORE"
SHOTS = PLAY / "screenshots"
PROMO = PLAY / "promo"
TUT = PKG / "07_TUTORIAL_PUBLIKASI" / "images"
WEB = PKG / "08_WEBSITE" / "assets" / "images"
for d in (SHOTS, PROMO, TUT, WEB):
    d.mkdir(parents=True, exist_ok=True)

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONTM = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
random.seed(84)


def font(size, bold=False, mono=False):
    return ImageFont.truetype(FONTM if mono else (FONTB if bold else FONT), size)


def text(d, xy, s, size=28, fill=(232, 234, 237, 255), bold=False, mono=False, anchor=None, align="left"):
    d.text(xy, s, font=font(size, bold, mono), fill=fill, anchor=anchor, align=align)


def tw(d, s, size, bold=False, mono=False):
    b = d.textbbox((0, 0), s, font=font(size, bold, mono))
    return b[2] - b[0], b[3] - b[1]


def grad(w, h, c1=(8, 11, 17), c2=(16, 22, 32)):
    im = Image.new("RGB", (w, h))
    px = im.load()
    for y in range(h):
        for x in range(w):
            t = max(0, min(1, x / w * .55 + y / h * .45))
            px[x, y] = tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
    return im


def glow(im, xy, r, color):
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x, y = xy
    d.ellipse((x - r, y - r, x + r, y + r), fill=color)
    im.alpha_composite(layer.filter(ImageFilter.GaussianBlur(r * .55)))


def rrect(im, box, r, fill, outline=None, width=1):
    ImageDraw.Draw(im).rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def paste_fit(im, path, box, shadow=True):
    src = Image.open(path).convert("RGBA")
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    src = ImageOps.contain(src, (w, h), Image.Resampling.LANCZOS)
    px = x0 + (w - src.width) // 2
    py = y0 + (h - src.height) // 2
    if shadow:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        sd = ImageDraw.Draw(sh)
        sd.ellipse((px + 10, py + src.height * .72, px + src.width - 10, py + src.height * .96), fill=(0, 0, 0, 130))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)))
    im.alpha_composite(src, (px, py))


def icon(im, size=80, xy=(60, 36)):
    ic = Image.open(ROOT / "ALTOMEDIA/lainnya/icon-playstore-512.png").convert("RGBA")
    ic = ImageOps.fit(ic, (size, size), Image.Resampling.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size, size), radius=int(size * .22), fill=255)
    im.paste(ic, xy, mask)


def base_screen(title, sub=""):
    im = grad(1920, 1080).convert("RGBA")
    d = ImageDraw.Draw(im)
    for _ in range(24):
        x, y, r = random.randint(0, 1920), random.randint(0, 1080), random.randint(60, 260)
        d.ellipse((x - r, y - r, x + r, y + r), outline=(95, 212, 245, 12), width=1)
    d.rectangle((0, 0, 1920, 112), fill=(7, 10, 15, 235))
    d.line((0, 112, 1920, 112), fill=(95, 212, 245, 70), width=2)
    icon(im, 70, (54, 22))
    text(d, (142, 32), "ALTO DRUM", 34, (232, 234, 237, 255), True)
    text(d, (144, 72), "ALTOMEDIA INDONESIA", 15, (154, 163, 174, 255))
    text(d, (1770, 38), title, 24, (95, 212, 245, 255), True, anchor="ra")
    text(d, (1770, 70), sub, 16, (164, 171, 182, 255), anchor="ra")
    return im


def footer(im, active="DRUM PLAY"):
    d = ImageDraw.Draw(im)
    d.rectangle((0, 982, 1920, 1080), fill=(7, 10, 15, 245))
    d.line((0, 982, 1920, 982), fill=(95, 212, 245, 60), width=2)
    items = ["DRUM PLAY", "DRUM KIT", "MIXER", "EFEK", "TRIGGER SETUP", "MIDI STUDIO"]
    x = 60
    for s in items:
        w = tw(d, s, 17, True)[0]
        on = s == active
        d.rounded_rectangle((x - 18, 1004, x + w + 18, 1058), radius=14,
                            fill=(21, 31, 43, 255) if on else (10, 14, 20, 255),
                            outline=(95, 212, 245, 180) if on else (55, 65, 78, 255))
        text(d, (x, 1019), s, 17, (95, 212, 245, 255) if on else (160, 170, 182, 255), True)
        x += w + 58
    text(d, (1860, 1021), "POWER", 15, (70, 224, 138, 255), True, anchor="ra")


names = ["KICK", "SNARE", "TOM 1", "TOM 2", "TOM 3", "FLOOR TOM", "CLOSE HH", "OPEN HH", "CRASH", "RIDE", "CRASH 2", "SPLASH"]

# 01 main
im = base_screen("ACOUSTIC ROCK", "USB OTG • FW v2")
for path, box, label in [
    ("kit0_cym.webp", (720, 130, 1080, 490), "CRASH"),
    ("kit0_hh.webp", (80, 170, 330, 420), "CLOSE HH"),
    ("kit0_kick.webp", (100, 500, 520, 920), "KICK"),
    ("kit0_snare.webp", (470, 520, 790, 840), "SNARE"),
    ("kit0_drum.webp", (780, 430, 1120, 770), "TOM 1"),
    ("kit0_drum.webp", (1060, 400, 1380, 720), "TOM 2"),
    ("kit0_ride.webp", (1300, 430, 1690, 820), "RIDE"),
    ("kit0_splash.webp", (1570, 120, 1810, 360), "SPLASH"),
]:
    paste_fit(im, ROOT / "android-app/app/src/main/res/drawable-nodpi" / path, box)
    d = ImageDraw.Draw(im)
    x = (box[0] + box[2]) // 2
    y = box[3] - 18
    w = tw(d, label, 18, True)[0]
    d.rounded_rectangle((x - w // 2 - 14, y - 12, x + w // 2 + 14, y + 24), radius=10, fill=(5, 8, 12, 210), outline=(95, 212, 245, 90))
    text(d, (x, y - 7), label, 18, (232, 234, 237, 255), True, anchor="ma")
paste_fit(im, ROOT / "android-app/app/src/main/res/drawable-nodpi/frame_lcd.png", (760, 745, 1400, 955), shadow=False)
d = ImageDraw.Draw(im)
text(d, (1080, 792), "ACOUSTIC ROCK", 30, (95, 212, 245, 255), True, anchor="ma")
text(d, (1080, 836), "KICK  •  127", 22, (232, 234, 237, 255), True, anchor="ma")
text(d, (1080, 874), "PEAK 3200   VEL 127", 16, (164, 171, 182, 255), anchor="ma")
footer(im, "DRUM PLAY")
im.convert("RGB").save(SHOTS / "01-drum-play.png", quality=95)

# 02 kit grid
im = base_screen("DRUM KIT", "10 KIT")
d = ImageDraw.Draw(im)
kit_names = ["ACOUSTIC ROCK", "HARD ROCK", "HEAVY METAL", "JAZZ", "POP", "FUNK", "ELECTRONIC", "LATIN", "DANGDUT", "STUDIO CUSTOM"]
colors = [(27, 127, 149), (192, 38, 44), (185, 192, 200), (138, 90, 43), (232, 85, 154), (139, 69, 214), (24, 224, 255), (240, 138, 29), (31, 168, 79), (43, 86, 201)]
for i, (n, c) in enumerate(zip(kit_names, colors)):
    col, row = i % 5, i // 5
    x, y = 60 + col * 370, 145 + row * 405
    d.rounded_rectangle((x, y, x + 340, y + 370), radius=24, fill=(16, 22, 31, 235), outline=(*c, 170), width=2)
    paste_fit(im, ROOT / f"android-app/app/src/main/res/drawable-nodpi/kit{i}_drum.webp", (x + 30, y + 18, x + 310, y + 280), shadow=False)
    d.rounded_rectangle((x + 24, y + 300, x + 316, y + 348), radius=14, fill=(*c, 45), outline=(*c, 180))
    text(d, (x + 170, y + 313), n, 16, (232, 234, 237, 255), True, anchor="ma")
text(d, (60, 940), "Pilih kit, lalu mainkan pad. Pengaturan tersimpan otomatis.", 18, (164, 171, 182, 255))
footer(im, "DRUM KIT")
im.convert("RGB").save(SHOTS / "02-drum-kit.png", quality=95)

# 03 mixer
im = base_screen("MIXER", "VOLUME PER PAD")
d = ImageDraw.Draw(im)
vals = [90, 82, 76, 74, 72, 70, 68, 66, 64, 62, 60, 58]
for i, n in enumerate(names):
    y = 145 + i * 66
    d.rounded_rectangle((60, y, 1840, y + 54), radius=14, fill=(16, 22, 31, 220), outline=(55, 65, 78, 150))
    text(d, (84, y + 14), n, 19, (232, 234, 237, 255), True)
    d.rounded_rectangle((360, y + 17, 1510, y + 37), radius=10, fill=(8, 12, 18, 255))
    d.rounded_rectangle((360, y + 17, 360 + int(1150 * vals[i] / 100), y + 37), radius=10, fill=(95, 212, 245, 255) if i == 0 else (70, 224, 138, 255))
    text(d, (1550, y + 12), f"{vals[i]}%", 20, (95, 212, 245, 255) if i == 0 else (232, 234, 237, 255), True)
text(d, (60, 948), "Geser bar untuk mengatur volume tiap pad. Perubahan langsung terdengar.", 17, (164, 171, 182, 255))
footer(im, "MIXER")
im.convert("RGB").save(SHOTS / "03-mixer.png", quality=95)

# 04 trigger
im = base_screen("TRIGGER SETUP", "12 PAD")
d = ImageDraw.Draw(im)
for x, h in zip([70, 610, 930, 1250, 1530], ["PAD", "THRESH", "CEILING", "SENS", "CURVE"]):
    text(d, (x, 135), h, 17, (95, 212, 245, 255), True)
for i, n in enumerate(names):
    y = 180 + i * 62
    d.rounded_rectangle((60, y, 1850, y + 52), radius=12, fill=(16, 22, 31, 220), outline=(55, 65, 78, 140))
    text(d, (80, y + 13), n, 17, (232, 234, 237, 255), True)
    for x, v in zip([610, 930, 1250, 1530], ["120", "4095", "1.0", "1.0"]):
        text(d, (x, y + 13), v, 18, (164, 171, 182, 255), mono=True)
text(d, (60, 948), "Threshold firmware tetap; layar ini memetakan peak ADC menjadi velocity 1–127.", 17, (164, 171, 182, 255))
footer(im, "TRIGGER SETUP")
im.convert("RGB").save(SHOTS / "04-trigger-setup.png", quality=95)

# 05 MIDI
im = base_screen("MIDI STUDIO", "USB + BLUETOOTH")
d = ImageDraw.Draw(im)
rrect(im, (60, 140, 930, 930), 24, (16, 22, 31, 235), (95, 212, 245, 100), 2)
text(d, (90, 170), "MIDI OUT", 24, (95, 212, 245, 255), True)
for i, (k, v) in enumerate([("STATUS", "AKTIF"), ("PORT", "USB MIDI"), ("CHANNEL", "10"), ("CLOCK", "120 BPM"), ("VEL CURVE", "1.0"), ("PROGRAM", "KIT 1")]):
    y = 230 + i * 78
    text(d, (92, y), k, 17, (154, 163, 174, 255))
    text(d, (400, y), v, 18, (232, 234, 237, 255), True)
rrect(im, (990, 140, 1860, 930), 24, (16, 22, 31, 235), (183, 148, 255, 100), 2)
text(d, (1020, 170), "NOTE PER PAD", 24, (183, 148, 255, 255), True)
notes = ["36 KICK", "38 SNARE", "48 TOM 1", "45 TOM 2", "41 TOM 3", "43 FLOOR", "42 CLOSE HH", "46 OPEN HH", "49 CRASH", "51 RIDE", "57 CRASH 2", "55 SPLASH"]
for i, n in enumerate(notes):
    col, row = i % 2, i // 2
    x, y = 1020 + col * 410, 230 + row * 100
    d.rounded_rectangle((x, y, x + 380, y + 76), radius=14, fill=(25, 29, 38, 255), outline=(183, 148, 255, 80))
    text(d, (x + 16, y + 14), n, 18, (232, 234, 237, 255), True)
    text(d, (x + 16, y + 44), "CH 10", 14, (154, 163, 174, 255))
text(d, (60, 948), "MIDI Studio: Out/In USB & Bluetooth, learn, program change, clock, panic.", 17, (164, 171, 182, 255))
footer(im, "MIDI STUDIO")
im.convert("RGB").save(SHOTS / "05-midi-studio.png", quality=95)

# 06 settings
im = base_screen("PENGATURAN", "ALTOMEDIA INDONESIA")
d = ImageDraw.Draw(im)
rrect(im, (480, 130, 1440, 950), 28, (27, 31, 37, 250), (95, 212, 245, 90), 2)
text(d, (520, 170), "PENGATURAN", 28, (232, 234, 237, 255), True)
text(d, (520, 212), "AltoDrum  •  ALTOMEDIA INDONESIA", 15, (154, 163, 174, 255))
items = [("i", "Tentang", "Tentang aplikasi dan fitur"), ("#", "Versi Aplikasi", "0.1.91 (build 91)"), ("U", "Periksa Pembaruan", "Cek rilis terbaru di GitHub"), ("@", "Hubungi Admin", "altomediaindonesia@gmail.com"), ("*", "Beri Rating", "Dukung di Play Store"), ("!", "Disclaimer", "Batasan dan keamanan perangkat")]
for i, (g, t, s) in enumerate(items):
    y = 270 + i * 105
    d.rounded_rectangle((520, y, 1400, y + 88), radius=16, fill=(35, 40, 48, 255), outline=(95, 212, 245, 50))
    d.ellipse((540, y + 20, 592, y + 72), fill=(95, 212, 245, 40), outline=(95, 212, 245, 150))
    text(d, (566, y + 29), g, 24, (95, 212, 245, 255), True, anchor="ma")
    text(d, (615, y + 14), t, 20, (232, 234, 237, 255), True)
    text(d, (615, y + 48), s, 14, (154, 163, 174, 255))
text(d, (60, 948), "Pengaturan, dukungan, pembaruan, dan informasi legal tersedia dari menu ini.", 17, (164, 171, 182, 255))
footer(im, "DRUM PLAY")
im.convert("RGB").save(SHOTS / "06-settings.png", quality=95)

# feature graphic
im = grad(1024, 500, (6, 9, 14), (18, 26, 40)).convert("RGBA")
glow(im, (820, 260), 260, (24, 224, 255, 40))
d = ImageDraw.Draw(im)
icon(im, 150, (56, 48))
text(d, (230, 62), "ALTO DRUM", 54, (232, 234, 237, 255), True)
text(d, (232, 124), "ELECTRONIC DRUM MODULE", 20, (95, 212, 245, 255), True)
for i, s in enumerate(["10 DRUM KIT", "USB OTG", "MIDI STUDIO"]):
    x = 58 + i * 165
    d.rounded_rectangle((x, 180, x + 150, 218), radius=12, fill=(95, 212, 245, 35), outline=(95, 212, 245, 120))
    text(d, (x + 75, 188), s, 13, (232, 234, 237, 255), True, anchor="ma")
text(d, (58, 258), "Drum elektronik Android +", 32, (232, 234, 237, 255), True)
text(d, (58, 300), "trigger piezo ESP32.", 32, (232, 234, 237, 255), True)
text(d, (58, 356), "Mainkan 10 kit, atur mixer & velocity,", 18, (164, 171, 182, 255))
text(d, (58, 386), "sambungkan lewat USB OTG.", 18, (164, 171, 182, 255))
paste_fit(im, ROOT / "android-app/app/src/main/res/drawable-nodpi/kit0_drum.webp", (690, 60, 1010, 410), shadow=False)
paste_fit(im, ROOT / "android-app/app/src/main/res/drawable-nodpi/kit0_cym.webp", (830, 250, 1080, 500), shadow=False)
text(d, (972, 454), "ALTOMEDIA INDONESIA", 13, (154, 163, 174, 255), anchor="ra")
im.convert("RGB").save(PLAY / "feature-graphic-1024x500.png", quality=95)
im.convert("RGB").save(PROMO / "feature-graphic-1024x500.png", quality=95)

# promo / OG
im = grad(1200, 630, (5, 8, 13), (19, 28, 43)).convert("RGBA")
glow(im, (970, 330), 300, (24, 224, 255, 38))
d = ImageDraw.Draw(im)
icon(im, 132, (64, 52))
text(d, (220, 68), "ALTO DRUM", 52, (232, 234, 237, 255), True)
text(d, (222, 128), "ALTOMEDIA INDONESIA", 18, (95, 212, 245, 255), True)
text(d, (64, 220), "Drum elektronik Android", 42, (232, 234, 237, 255), True)
text(d, (64, 270), "dengan trigger ESP32.", 42, (232, 234, 237, 255), True)
text(d, (64, 340), "10 drum kit • mixer per pad • trigger setup", 20, (164, 171, 182, 255))
text(d, (64, 374), "MIDI Studio • USB OTG • audio via jack headphone", 20, (164, 171, 182, 255))
d.rounded_rectangle((64, 430, 390, 492), radius=16, fill=(95, 212, 245, 255))
text(d, (227, 447), "UNDUH & COBA", 18, (5, 10, 16, 255), True, anchor="ma")
text(d, (64, 540), "altomediaindonesia@gmail.com", 16, (154, 163, 174, 255))
paste_fit(im, ROOT / "android-app/app/src/main/res/drawable-nodpi/kit0_drum.webp", (780, 100, 1120, 440), shadow=False)
paste_fit(im, ROOT / "android-app/app/src/main/res/drawable-nodpi/kit0_cym.webp", (960, 300, 1230, 570), shadow=False)
im.convert("RGB").save(PROMO / "og-image-1200x630.png", quality=95)
im.convert("RGB").save(WEB / "og-image.png", quality=95)
Image.open(PROMO / "og-image-1200x630.png").resize((800, 450), Image.Resampling.LANCZOS).save(PROMO / "thumbnail-800x450.png", quality=95)

# tutorial cover
im = grad(1200, 1600, (6, 9, 15), (20, 30, 46)).convert("RGBA")
glow(im, (600, 300), 360, (24, 224, 255, 36))
d = ImageDraw.Draw(im)
icon(im, 180, (510, 90))
text(d, (600, 300), "PANDUAN PUBLIKASI", 52, (232, 234, 237, 255), True, anchor="ma")
text(d, (600, 360), "GOOGLE PLAY STORE", 52, (95, 212, 245, 255), True, anchor="ma")
text(d, (600, 450), "ALTO DRUM  •  ALTOMEDIA INDONESIA", 22, (232, 234, 237, 255), True, anchor="ma")
text(d, (600, 520), "Langkah demi langkah untuk aplikasi", 22, (164, 171, 182, 255), anchor="ma")
text(d, (600, 552), "Android + firmware ESP32", 22, (164, 171, 182, 255), anchor="ma")
for i, s in enumerate(["Akun developer", "Store listing", "Data safety", "Testing", "Produksi"]):
    y = 700 + i * 95
    d.rounded_rectangle((250, y, 950, y + 66), radius=16, fill=(20, 27, 38, 255), outline=(95, 212, 245, 80))
    text(d, (290, y + 16), f"0{i+1}", 22, (95, 212, 245, 255), True)
    text(d, (360, y + 16), s, 22, (232, 234, 237, 255), True)
text(d, (600, 1470), "Versi 1.0  •  Desember 2026", 16, (154, 163, 174, 255), anchor="ma")
im.convert("RGB").save(TUT / "tutorial-cover.png", quality=95)


def console(title, sub, fields, button="SIMPAN", out="console.png"):
    im = grad(1200, 760, (7, 10, 15), (18, 24, 33)).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 1200, 70), fill=(12, 16, 22, 255))
    d.line((0, 70, 1200, 70), fill=(95, 212, 245, 60), width=2)
    icon(im, 38, (24, 16))
    text(d, (76, 22), "Google Play Console", 22, (232, 234, 237, 255), True)
    text(d, (1160, 25), "ILUSTRASI", 14, (255, 162, 58, 255), True, anchor="ra")
    d.rectangle((0, 70, 250, 760), fill=(10, 14, 20, 255))
    for i, s in enumerate(["Dashboard", "Semua aplikasi", "AltoDrum", "Store listing", "Data safety", "Testing", "Production"]):
        text(d, (24, 100 + i * 48), s, 15, (95, 212, 245, 255) if i == 2 else (164, 171, 182, 255), i == 2)
    text(d, (285, 105), title, 30, (232, 234, 237, 255), True)
    text(d, (285, 148), sub, 16, (154, 163, 174, 255))
    y = 195
    for lab, val in fields:
        text(d, (285, y), lab, 14, (154, 163, 174, 255))
        d.rounded_rectangle((285, y + 24, 1120, y + 70), radius=10, fill=(22, 28, 37, 255), outline=(75, 86, 100, 255))
        text(d, (302, y + 36), val, 16, (232, 234, 237, 255))
        y += 92
    d.rounded_rectangle((940, 660, 1120, 716), radius=12, fill=(95, 212, 245, 255))
    text(d, (1030, 674), button, 15, (5, 10, 16, 255), True, anchor="ma")
    im.convert("RGB").save(TUT / out, quality=95)


console("Buat aplikasi baru", "Nama, bahasa, jenis aplikasi, dan deklarasi awal.", [("Nama aplikasi", "AltoDrum"), ("Bahasa default", "Bahasa Indonesia (id)"), ("Jenis aplikasi", "Aplikasi"), ("Gratis / berbayar", "Gratis")], "BUAT APLIKASI", "console-01-create-app.png")
console("Store listing", "Detail listing yang dilihat pengguna.", [("Nama aplikasi", "AltoDrum"), ("Deskripsi singkat", "Drum elektronik Android + trigger ESP32"), ("Deskripsi lengkap", "10 kit, mixer, trigger, MIDI Studio..."), ("Kategori", "Musik & Audio")], "SIMPAN", "console-02-store-listing.png")
console("Data safety", "Jawaban harus sesuai perilaku aplikasi.", [("Data dikumpulkan", "Tidak ada"), ("Data dibagikan", "Tidak ada"), ("Enkripsi transit", "Ya (HTTPS untuk update)"), ("Penghapusan data", "Pengaturan lokal dapat dihapus")], "BERIKUTNYA", "console-03-data-safety.png")
console("Pengujian", "Internal / closed testing sebelum produksi.", [("Track", "Internal testing"), ("Rilis", "0.1.91 (91)"), ("Negara", "Indonesia + negara lain"), ("Penguji", "Email penguji internal")], "BUAT RILIS", "console-04-testing.png")
console("Produksi", "Ajukan rilis setelah testing dan deklarasi selesai.", [("Negara", "Semua negara"), ("Harga", "Gratis"), ("AAB", "AltoDrum-0.1.91.aab"), ("Status", "Siap ditinjau")], "AJUKAN TINJAUAN", "console-05-production.png")
console("Kebijakan & penolakan", "Tindak lanjuti email Google Play.", [("Cek", "Kebijakan Program Developer"), ("Perbaiki", "Data safety / privacy / konten"), ("Unggah ulang", "AAB versi lebih tinggi"), ("Ajukan", "Tinjauan ulang")], "BUKA KEBIJAKAN", "console-06-policy.png")

# copy website images
for src, name in [
    (SHOTS / "01-drum-play.png", "screenshot-drum-play.png"),
    (SHOTS / "02-drum-kit.png", "screenshot-drum-kit.png"),
    (SHOTS / "03-mixer.png", "screenshot-mixer.png"),
    (SHOTS / "04-trigger-setup.png", "screenshot-trigger.png"),
    (SHOTS / "05-midi-studio.png", "screenshot-midi.png"),
    (PLAY / "feature-graphic-1024x500.png", "feature-graphic.png"),
    (PROMO / "thumbnail-800x450.png", "thumbnail.png"),
    (ROOT / "ALTOMEDIA/lainnya/icon-playstore-512.png", "icon-512.png"),
]:
    Image.open(src).save(WEB / name)

print("assets generated")
