"""Render a Play Console demo video for the REQUEST_INSTALL_PACKAGES declaration.

The video is a motion-graphics walkthrough built from the app's real store
screenshots. It shows the user-initiated update flow:
Settings > Periksa Pembaruan > Unduh APK > Izinkan pemasangan > Perbarui.
"""

from __future__ import annotations

import math
import subprocess
from pathlib import Path

import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "PAKET RILIS APLIKASI"
PROMO = PKG / "03_PLAY_STORE" / "promo"
OUT = PROMO / "video"
SHOTS = PKG / "03_PLAY_STORE" / "screenshots"
ICON = PKG / "03_PLAY_STORE" / "icon-512.png"

W, H = 1920, 1080
FPS = 30
DURATION = 100
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")

NAVY = (7, 12, 20)
PANEL = (20, 29, 42)
PANEL_2 = (27, 39, 55)
CYAN = (34, 211, 238)
CYAN_DARK = (14, 116, 144)
MAGENTA = (244, 114, 182)
GREEN = (74, 222, 128)
WHITE = (241, 245, 249)
MUTED = (148, 163, 184)
ORANGE = (251, 146, 60)

# Scene boundaries in seconds: (name, start, end)
SCENES = [
    ("intro", 0, 5),
    ("app", 5, 13),
    ("settings", 13, 25),
    ("update", 25, 42),
    ("unknown", 42, 55),
    ("installer", 55, 67),
    ("success", 67, 78),
    ("outro", 78, 100),
]


def font(size: int, bold: bool = False, mono: bool = False) -> ImageFont.FreeTypeFont:
    name = "DejaVuSansMono-Bold.ttf" if mono and bold else "DejaVuSansMono.ttf" if mono else "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(str(FONT_DIR / name), size)


def rgba(color, alpha=255):
    return tuple(color) + (alpha,) if len(color) == 3 else color


def text_width(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def wrap(draw, text, fnt, max_width):
    words = text.split()
    lines, line = [], ""
    for word in words:
        candidate = f"{line} {word}".strip()
        if text_width(draw, candidate, fnt) <= max_width or not line:
            line = candidate
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def paragraph(draw, xy, text, fnt, fill, max_width, gap=10):
    x, y = xy
    for raw in text.split("\n"):
        for line in wrap(draw, raw, fnt, max_width) if raw else [""]:
            draw.text((x, y), line, font=fnt, fill=fill)
            y += fnt.size + gap
    return y


def pill(draw, box, text, fnt, fill, fg, pad_x=20, pad_y=10, radius=18):
    x1, y1, x2, y2 = box
    draw.rounded_rectangle(box, radius=radius, fill=fill)
    tw = text_width(draw, text, fnt)
    th = fnt.size
    draw.text(((x1 + x2 - tw) / 2, y1 + pad_y + (y2 - y1 - pad_y * 2 - th) / 2), text, font=fnt, fill=fg)


def shadowed_box(frame, box, radius=28, fill=PANEL, outline=None, width=2, shadow=28):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x1, y1, x2, y2 = box
    d.rounded_rectangle((x1 + 8, y1 + 14, x2 + 18, y2 + 22), radius=radius, fill=(0, 0, 0, 170))
    layer = layer.filter(ImageFilter.GaussianBlur(shadow))
    frame.alpha_composite(layer)
    d = ImageDraw.Draw(frame)
    d.rounded_rectangle(box, radius=radius, fill=rgba(fill), outline=rgba(outline or PANEL_2), width=width)


def make_background():
    bg = Image.new("RGBA", (W, H), rgba(NAVY))
    d = ImageDraw.Draw(bg)
    for y in range(H):
        t = y / H
        d.line((0, y, W, y), fill=(7 + int(5 * t), 12 + int(7 * t), 20 + int(11 * t), 255))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((1150, -260, 2050, 640), fill=(34, 211, 238, 22))
    gd.ellipse((-450, 540, 500, 1450), fill=(244, 114, 182, 14))
    glow = glow.filter(ImageFilter.GaussianBlur(130))
    bg.alpha_composite(glow)
    d = ImageDraw.Draw(bg)
    for x in range(0, W, 80):
        d.line((x, 0, x, H), fill=(255, 255, 255, 8))
    for y in range(0, H, 80):
        d.line((0, y, W, y), fill=(255, 255, 255, 8))
    # Subtle concentric circles, matching the app's visual language.
    for r in (220, 330, 470, 640):
        d.arc((W - 120 - r, H - 120 - r, W - 120 + r, H - 120 + r), 180, 350, fill=(34, 211, 238, 42), width=2)
    return bg


BG = make_background()
APP = Image.open(SHOTS / "01-drum-play.png").convert("RGB")
SETTINGS = Image.open(SHOTS / "06-settings.png").convert("RGB")
SETTINGS_OLD = SETTINGS.copy()
_d = ImageDraw.Draw(SETTINGS_OLD)
_d.rounded_rectangle((570, 419, 1120, 455), radius=8, fill=(20, 29, 42))
_d.text((596, 423), "0.1.86 (build 86)", font=font(18), fill=MUTED)
ICON_IMG = Image.open(ICON).convert("RGBA")


def screen(img, dim=0):
    frame = BG.copy()
    shot = ImageOps.fit(img, (W, H), method=Image.Resampling.LANCZOS)
    frame.paste(shot, (0, 0))
    if dim:
        frame.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, dim)))
    return frame


def top_badge(frame, label="DEMO ALUR FITUR  •  PLAY CONSOLE"):
    d = ImageDraw.Draw(frame)
    f = font(22, bold=True)
    tw = text_width(d, label, f)
    box = (W - tw - 88, 28, W - 34, 78)
    d.rounded_rectangle(box, radius=16, fill=(7, 12, 20, 205), outline=(34, 211, 238, 110), width=1)
    d.ellipse((box[0] + 18, 45, box[0] + 30, 57), fill=MAGENTA + (255,))
    d.text((box[0] + 42, 43), label, font=f, fill=(226, 232, 240, 240))


def caption(frame, text, accent=CYAN, sub=None):
    d = ImageDraw.Draw(frame)
    d.rectangle((0, 920, W, 1040), fill=(5, 9, 16, 225))
    d.rectangle((0, 920, 10, 1040), fill=rgba(accent))
    f = font(34, bold=False)
    max_w = W - 130
    lines = wrap(d, text, f, max_w)
    y = 942
    for line in lines[:2]:
        d.text((54, y), line, font=f, fill=WHITE)
        y += 43
    if sub:
        d.text((54, 1010), sub, font=font(18), fill=(148, 163, 184))


def timeline(frame, t):
    d = ImageDraw.Draw(frame)
    d.rectangle((0, H - 7, W, H), fill=(12, 20, 31))
    x = int(W * (t / DURATION))
    d.rectangle((0, H - 7, x, H), fill=CYAN)
    for _, start, end in SCENES:
        xx = int(W * start / DURATION)
        d.line((xx, H - 15, xx, H), fill=(30, 45, 60), width=2)


def scene_label(frame, label, number):
    d = ImageDraw.Draw(frame)
    f = font(21, bold=True)
    txt = f"{number}/6  {label}"
    tw = text_width(d, txt, f)
    box = (34, 28, 34 + tw + 28, 78)
    d.rounded_rectangle(box, radius=16, fill=(7, 12, 20, 205), outline=(34, 211, 238, 90), width=1)
    d.text((box[0] + 14, 42), txt, font=f, fill=(203, 213, 225))


def tap(frame, x, y, phase, color=CYAN):
    if phase <= 0 or phase >= 1:
        return
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for k, radius in enumerate((22, 42, 66)):
        p = max(0.0, min(1.0, phase - k * 0.12))
        if p <= 0:
            continue
        alpha = int(190 * (1 - p))
        d.ellipse((x - radius, y - radius, x + radius, y + radius), outline=rgba(color, alpha), width=3)
    d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=rgba(color, 230))
    frame.alpha_composite(layer)


def highlight(frame, box, phase=0.7, color=CYAN, radius=16, width=4):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    pulse = 0.45 + 0.35 * (0.5 + 0.5 * math.sin(phase * math.tau))
    d.rounded_rectangle(box, radius=radius, fill=rgba(color, int(28 * pulse)), outline=rgba(color, int(220 * pulse)), width=width)
    frame.alpha_composite(layer)


def logo(frame, x=48, y=34, size=54, text=True):
    d = ImageDraw.Draw(frame)
    icon = ICON_IMG.resize((size, size), Image.Resampling.LANCZOS)
    frame.alpha_composite(icon, (x, y))
    if text:
        d.text((x + size + 16, y + 2), "ALTO DRUM", font=font(23, bold=True), fill=WHITE)
        d.text((x + size + 16, y + 31), "ALTOMEDIA INDONESIA", font=font(11, bold=True), fill=MUTED)


def scene_intro(local, duration):
    frame = BG.copy()
    d = ImageDraw.Draw(frame)
    # Big icon on the right with a soft glow.
    icon = ICON_IMG.resize((420, 420), Image.Resampling.LANCZOS)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((1210, 140, 1830, 760), fill=(34, 211, 238, 28))
    glow = glow.filter(ImageFilter.GaussianBlur(80))
    frame.alpha_composite(glow)
    frame.alpha_composite(icon, (1320, 250))
    logo(frame, 48, 36, 60)
    d.text((100, 214), "Demo izin", font=font(30, bold=True), fill=CYAN)
    d.text((100, 258), "pemasangan paket", font=font(64, bold=True), fill=WHITE)
    paragraph(d, (100, 356), "Alur pembaruan APK yang dimulai pengguna.", font(29), (203, 213, 225), 1030)
    d.rounded_rectangle((100, 466, 1030, 548), radius=18, fill=(15, 24, 36), outline=(34, 211, 238, 90), width=1)
    d.text((124, 482), "REQUEST_INSTALL_PACKAGES", font=font(24, bold=True, mono=True), fill=CYAN)
    d.text((100, 600), "AltoDrum 0.1.87  •  Play Console", font=font(24, bold=True), fill=(148, 163, 184))
    d.text((100, 680), "Video ini menjelaskan kapan izin dipakai dan apa yang dilakukan pengguna.", font=font(23), fill=(148, 163, 184))
    d.rectangle((0, 920, W, 1040), fill=(5, 9, 16, 225))
    d.rectangle((0, 920, 10, 1040), fill=MAGENTA)
    d.text((54, 948), "Demo alur fitur untuk reviewer Google Play.", font=font(33, bold=False), fill=WHITE)
    d.text((54, 1003), "Bukan instalasi otomatis. Semua langkah dimulai oleh pengguna.", font=font(19), fill=(148, 163, 184))
    return frame


def scene_app(local, duration):
    frame = screen(APP, dim=20)
    d = ImageDraw.Draw(frame)
    d.rounded_rectangle((58, 798, 690, 872), radius=16, fill=(7, 12, 20, 220), outline=(34, 211, 238, 90), width=1)
    d.text((82, 818), "Layar utama Drum Play", font=font(25, bold=True), fill=CYAN)
    caption(frame, "Aplikasi AltoDrum dibuka. Pengguna dapat langsung memainkan pad atau membuka menu Pengaturan.", CYAN)
    timeline(frame, 5 + local)
    return frame


def scene_settings(local, duration):
    frame = screen(SETTINGS_OLD, dim=25)
    d = ImageDraw.Draw(frame)
    # The "Periksa Pembaruan" row in the real settings screenshot.
    highlight(frame, (475, 466, 1422, 574), local * 1.4, CYAN, 18, 5)
    tap(frame, 812, 520, min(1.0, max(0.0, (local - 2.0) / 1.0)))
    d.rounded_rectangle((90, 650, 720, 724), radius=16, fill=(7, 12, 20, 220), outline=(34, 211, 238, 90), width=1)
    d.text((112, 670), "Periksa Pembaruan", font=font(24, bold=True), fill=CYAN)
    d.text((112, 700), "Cek rilis terbaru di GitHub", font=font(17), fill=MUTED)
    caption(frame, "Pengguna membuka Pengaturan dan menekan Periksa Pembaruan. Aplikasi memeriksa version.json.", CYAN)
    timeline(frame, 13 + local)
    return frame


def draw_dialog(frame, local, duration):
    # Dialog follows the layout and wording used by Updater.java.
    shadowed_box(frame, (326, 132, 1594, 858), radius=32, fill=(24, 34, 47), outline=(45, 64, 82), width=2)
    d = ImageDraw.Draw(frame)
    d.text((382, 176), "Pembaruan AltoDrum", font=font(45, bold=True), fill=WHITE)
    d.text((383, 236), "Versi terbaru: 0.1.87  •  28 Desember 2026", font=font(21), fill=CYAN)
    d.line((382, 280, 1538, 280), fill=(45, 64, 82), width=1)

    paragraph(d, (382, 308), "Build terpasang: 0.1.86", font(25), (203, 213, 225), 1100)
    paragraph(d, (382, 352), "Pembaruan tersedia dari dalam aplikasi. Pengguna dapat memilih Nanti atau melanjutkan.", font(23), MUTED, 1100)

    d.text((382, 424), "Catatan pembaruan", font=font(20, bold=True), fill=WHITE)
    notes = [
        "Target Android 16 / API 36",
        "Perbaikan izin pemasangan paket",
        "Trigger USB lebih responsif",
    ]
    y = 458
    for note in notes:
        d.ellipse((386, y + 8, 398, y + 20), fill=CYAN)
        d.text((416, y), note, font=font(22), fill=(203, 213, 225))
        y += 39

    progress = 0.0
    if local > 6:
        progress = min(1.0, (local - 6) / 9)
    ready = progress >= 0.999
    bar_box = (382, 620, 1538, 644)
    d.rounded_rectangle(bar_box, radius=12, fill=(11, 20, 31))
    fill_w = int((bar_box[2] - bar_box[0]) * progress)
    if fill_w > 0:
        d.rounded_rectangle((bar_box[0], bar_box[1], bar_box[0] + fill_w, bar_box[3]), radius=12, fill=CYAN)
    if local <= 6:
        status = "Siap diunduh setelah pengguna menekan Unduh APK."
        status_color = MUTED
    elif not ready:
        status = f"Mengunduh pembaruan...  {int(progress * 100)}%"
        status_color = CYAN
    else:
        status = "Unduhan terverifikasi SHA-256. Siap dipasang."
        status_color = GREEN
    d.text((382, 662), status, font=font(21, bold=ready), fill=status_color)

    # Buttons
    d.rounded_rectangle((382, 748, 696, 812), radius=16, fill=(16, 25, 37), outline=(51, 72, 92), width=1)
    d.text((486, 767), "Nanti", font=font(21, bold=True), fill=(203, 213, 225))
    button_box = (1018, 748, 1538, 812)
    button_color = (14, 116, 144) if not ready else (21, 128, 61)
    d.rounded_rectangle(button_box, radius=16, fill=button_color)
    btn_text = "Pasang Pembaruan" if ready else "Unduh APK"
    d.text((1080 if ready else 1160, 766), btn_text, font=font(22, bold=True), fill=WHITE)

    # Tap cues: Unduh at 6s, Pasang at 15s.
    if 5.3 <= local <= 7.0:
        tap(frame, 1280, 780, min(1.0, (local - 5.3) / 1.2), CYAN)
    if ready and local >= 15.0:
        tap(frame, 1280, 780, min(1.0, (local - 15.0) / 1.0), GREEN)



def scene_update(local, duration):
    frame = screen(SETTINGS_OLD, dim=110)
    frame = frame.filter(ImageFilter.GaussianBlur(4))
    draw_dialog(frame, local, duration)
    top_badge(frame)
    if local < 6.0:
        text = "Pengguna memeriksa pembaruan. Dialog menampilkan versi baru dan catatan rilis."
    elif local < 15.0:
        text = "Pengguna menekan Unduh APK. Unduhan baru dimulai setelah tindakan ini."
    else:
        text = "Unduhan selesai dan SHA-256 cocok. Pengguna menekan Pasang Pembaruan."
    caption(frame, text, CYAN, "Tidak ada unduhan atau instalasi otomatis.")
    timeline(frame, 25 + local)
    return frame


def draw_toggle(draw, x, y, on, phase):
    w, h = 104, 54
    track = (x, y, x + w, y + h)
    color = CYAN_DARK if on else (71, 85, 105)
    draw.rounded_rectangle(track, radius=h // 2, fill=color)
    knob_x = x + w - h + 3 if on else x + 3
    draw.ellipse((knob_x, y + 3, knob_x + h - 6, y + h - 3), fill=WHITE)


def scene_unknown(local, duration):
    frame = BG.copy()
    d = ImageDraw.Draw(frame)
    # Android settings-style header.
    d.rectangle((0, 0, W, 128), fill=(17, 24, 39))
    d.text((58, 38), "‹", font=font(54), fill=WHITE)
    d.text((126, 42), "Instal aplikasi tidak dikenal", font=font(36, bold=True), fill=WHITE)
    d.text((58, 82), "Pengaturan Android", font=font(20), fill=MUTED)
    d.rounded_rectangle((70, 166, W - 70, 500), radius=24, fill=(24, 34, 47), outline=(45, 64, 82), width=1)
    icon = ICON_IMG.resize((100, 100), Image.Resampling.LANCZOS)
    frame.alpha_composite(icon, (108, 194))
    d.text((232, 198), "AltoDrum", font=font(32, bold=True), fill=WHITE)
    d.text((232, 246), "com.altomedia.altodrum", font=font(20, mono=True), fill=MUTED)
    d.text((232, 286), "Izinkan dari sumber ini", font=font(24, bold=True), fill=(226, 232, 240))
    d.text((232, 322), "Hanya untuk memasang APK pembaruan yang Anda pilih.", font=font(19), fill=(148, 163, 184))
    on = local >= 5.0
    draw_toggle(d, 1580, 246, on, local)
    tap(frame, 1632, 272, min(1.0, max(0.0, (local - 4.2) / 1.2)), CYAN)
    d.rounded_rectangle((70, 548, W - 70, 686), radius=20, fill=(15, 24, 36), outline=(34, 211, 238, 80), width=1)
    d.text((100, 574), "Mengapa izin ini diminta?", font=font(24, bold=True), fill=CYAN)
    paragraph(d, (100, 614), "Aplikasi hanya membuka pemasang Android setelah pengguna menekan Pasang Pembaruan. Izin ini tidak dipakai untuk memasang aplikasi lain.", font(20), (203, 213, 225), W - 210)
    if on:
        d.rounded_rectangle((70, 724, 500, 784), radius=14, fill=(14, 116, 144))
        d.text((110, 741), "Kembali ke AltoDrum", font=font(20, bold=True), fill=WHITE)
    top_badge(frame)
    if on:
        caption(frame, "Pengguna mengaktifkan izin hanya untuk AltoDrum, lalu kembali ke aplikasi.", GREEN)
    else:
        caption(frame, "Pengguna diarahkan ke pengaturan Android untuk mengizinkan pemasangan dari AltoDrum.", CYAN)
    timeline(frame, 42 + local)
    return frame


def scene_installer(local, duration):
    frame = BG.copy()
    d = ImageDraw.Draw(frame)
    d.rectangle((0, 0, W, 70), fill=(17, 24, 39))
    d.text((54, 18), "Android  •  Pemasang paket", font=font(20), fill=(203, 213, 225))
    shadowed_box(frame, (330, 128, 1590, 920), radius=28, fill=(243, 244, 246), outline=(203, 213, 225), width=2, shadow=24)
    d = ImageDraw.Draw(frame)
    icon = ICON_IMG.resize((120, 120), Image.Resampling.LANCZOS)
    frame.alpha_composite(icon, (900, 180))
    d.text((760, 330), "Perbarui aplikasi?", font=font(42, bold=True), fill=(15, 23, 42))
    d.text((820, 394), "AltoDrum", font=font(31, bold=True), fill=(15, 23, 42))
    d.text((714, 448), "Versi 0.1.86  →  0.1.87", font=font(23), fill=(71, 85, 105))
    paragraph(d, (430, 526), "Aplikasi ini akan diperbarui. Data yang tersimpan di aplikasi tidak dihapus.", font(24), (51, 65, 85), 1060)
    d.rounded_rectangle((430, 632, 1490, 704), radius=16, fill=(254, 249, 195), outline=(234, 179, 8, 100), width=1)
    d.text((456, 650), "Hanya lanjutkan jika Anda memilih pembaruan ini dari dalam AltoDrum.", font=font(19, bold=True), fill=(113, 63, 18))
    # Buttons
    d.rounded_rectangle((430, 792, 830, 862), radius=16, fill=(229, 231, 235))
    d.text((570, 812), "Batal", font=font(22, bold=True), fill=(51, 65, 85))
    d.rounded_rectangle((1070, 792, 1500, 862), radius=16, fill=(3, 105, 161))
    d.text((1174, 812), "Perbarui", font=font(22, bold=True), fill=WHITE)
    tap(frame, 1285, 828, min(1.0, max(0.0, (local - 5.0) / 1.2)), (3, 105, 161))
    top_badge(frame)
    caption(frame, "Android menampilkan konfirmasi pemasangan. Pengguna menekan Perbarui untuk menyelesaikan pembaruan.", CYAN)
    timeline(frame, 55 + local)
    return frame


def scene_success(local, duration):
    frame = screen(SETTINGS, dim=50)
    d = ImageDraw.Draw(frame)
    caption(frame, "Aplikasi kembali terbuka dengan versi 0.1.87. Izin pemasangan tidak digunakan lagi sampai pembaruan berikutnya.", GREEN)
    timeline(frame, 67 + local)
    return frame


def scene_outro(local, duration):
    frame = BG.copy()
    d = ImageDraw.Draw(frame)
    logo(frame, 52, 38, 56)
    d.text((100, 176), "Kenapa AltoDrum meminta izin ini?", font=font(49, bold=True), fill=WHITE)
    paragraph(d, (100, 244), "Izin REQUEST_INSTALL_PACKAGES hanya dipakai untuk alur pembaruan APK yang dimulai pengguna.", font(26), (203, 213, 225), 1480)
    cards = [
        ("1", "Pengguna memulai", "Periksa Pembaruan → Unduh APK → Pasang Pembaruan. Tidak ada unduhan atau instalasi otomatis."),
        ("2", "APK dari sumber resmi", "URL dibatasi ke GitHub resmi ALTOMEDIA; checksum SHA-256 dan nama paket diverifikasi."),
        ("3", "Konfirmasi Android", "Android tetap menampilkan layar konfirmasi. Pengguna dapat membatalkan kapan saja."),
    ]
    y = 370
    for num, title, body in cards:
        d.rounded_rectangle((100, y, 1820, y + 145), radius=22, fill=(20, 29, 42, 235), outline=(45, 64, 82), width=1)
        d.ellipse((130, y + 44, 190, y + 104), fill=CYAN)
        d.text((153, y + 56), num, font=font(25, bold=True), fill=(7, 12, 20))
        d.text((220, y + 28), title, font=font(27, bold=True), fill=WHITE)
        paragraph(d, (220, y + 72), body, font(20), (148, 163, 184), 1540)
        y += 162
    d.rectangle((0, 920, W, 1040), fill=(5, 9, 16, 235))
    d.rectangle((0, 920, 10, 1040), fill=MAGENTA)
    d.text((54, 944), "Untuk pembaruan aplikasi yang dimulai pengguna.", font=font(33, bold=False), fill=WHITE)
    d.text((54, 1000), "ALTOMEDIA INDONESIA  •  AltoDrum 0.1.87  •  kdsmedia.github.io/ALTODRUM", font=font(18), fill=(148, 163, 184))
    timeline(frame, 78 + local)
    return frame


def render(t):
    for name, start, end in SCENES:
        if start <= t < end:
            local = t - start
            fn = {
                "intro": scene_intro,
                "app": scene_app,
                "settings": scene_settings,
                "update": scene_update,
                "unknown": scene_unknown,
                "installer": scene_installer,
                "success": scene_success,
                "outro": scene_outro,
            }[name]
            return fn(local, end - start)
    return scene_outro(DURATION - 78, 22)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    target = OUT / "PERMISSION_DEMO_100s.mp4"
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    cmd = [
        ffmpeg, "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
        "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(target),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    total = DURATION * FPS
    try:
        for i in range(total):
            frame = render(i / FPS).convert("RGB")
            proc.stdin.write(frame.tobytes())
            if i % 150 == 0:
                print(f"frame {i}/{total}", flush=True)
    finally:
        proc.stdin.close()
        err = proc.stderr.read().decode("utf-8", "replace")
        code = proc.wait()
    if code != 0:
        raise SystemExit(f"ffmpeg failed: {err}")
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
