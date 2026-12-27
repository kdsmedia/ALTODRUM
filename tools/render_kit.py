"""Membuat gambar 3D set drum dan potensio untuk aplikasi (jalankan: python3 tools/render_kit.py).
Ukuran di sini memakai satuan panggung; PNG dibuat 2x agar tajam."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'android-app/app/src/main/res/drawable-nodpi')
SS = 4          # piksel per satuan saat menggambar
FINAL = 2       # piksel per satuan pada PNG
rng = np.random.default_rng(7)


class Art:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.img = Image.new('RGBA', (w * SS, h * SS))
        ys, xs = np.mgrid[0:h * SS, 0:w * SS].astype(np.float32)
        self.x, self.y = xs / SS, ys / SS

    def paint(self, mask, rgb, alpha=255):
        rgb = np.broadcast_to(np.asarray(rgb, np.float32), mask.shape + (3,))
        layer = np.zeros(mask.shape + (4,), np.uint8)
        layer[..., :3] = np.clip(rgb, 0, 255)
        layer[..., 3] = np.where(mask, alpha, 0)
        self.img.alpha_composite(Image.fromarray(layer, 'RGBA'))

    def ell(self, cx, cy, rx, ry):
        return ((self.x - cx) / rx) ** 2 + ((self.y - cy) / ry) ** 2 <= 1

    def shadow(self, cx, cy, rx, ry, alpha=150, blur=7):
        m = Image.new('L', self.img.size)
        ImageDraw.Draw(m).ellipse([(cx - rx) * SS, (cy - ry) * SS, (cx + rx) * SS, (cy + ry) * SS], fill=alpha)
        layer = Image.new('RGBA', self.img.size, (0, 0, 0, 0))
        layer.putalpha(m.filter(ImageFilter.GaussianBlur(blur * SS)))
        self.img.alpha_composite(layer)

    def tube(self, pts, width):
        """Pipa krom: tiga garis bertumpuk (tepi gelap, badan, kilap)."""
        d = ImageDraw.Draw(self.img)
        for k, color, off in ((1.0, (45, 49, 56), 0), (.72, (142, 150, 160), 0), (.22, (240, 244, 250), -.16)):
            p = [((x + off * width) * SS, y * SS) for x, y in pts]
            d.line(p, fill=color + (255,), width=max(1, int(width * k * SS)), joint='curve')
            r = width * k * SS / 2
            for x, y in (p[0], p[-1]):
                d.ellipse([x - r, y - r, x + r, y + r], fill=color + (255,))

    def save(self, name):
        self.img.resize((self.w * FINAL, self.h * FINAL), Image.LANCZOS).save(os.path.join(OUT, name + '.png'), optimize=True)


def chrome(a):
    """Warna krom menurut sudut keliling."""
    v = 135 + 70 * np.cos(2 * a + .9) + 45 * np.cos(5 * a) * .6 + 40 * np.maximum(0, np.cos(a + 2.2)) ** 12
    return np.stack([v * .97, v, v * 1.05], -1)


def drum(name, rx, ry, h):
    w, hh = 2 * rx + 28, 2 * ry + h + 34
    a = Art(w, hh)
    cx, cy = w / 2, ry + 12
    a.shadow(cx, cy + h + 10, rx + 4, ry, 170)
    n = np.clip((a.x - cx) / rx, -1, 1)
    curve = np.sqrt(1 - n ** 2)
    shell = (np.abs(a.x - cx) <= rx) & (a.y >= cy) & (a.y <= cy + h + ry * curve)
    light = .22 + .78 * np.clip(np.cos(np.arcsin(n) + .45), 0, 1)
    spec = np.exp(-((n + .46) / .07) ** 2) * .9 + np.exp(-((n - .62) / .03) ** 2) * .35
    spark = rng.random(a.x.shape)
    base = np.array([158, 18, 34], np.float32)          # cat merah mengilap
    col = base * light[..., None] + 215 * spec[..., None] + np.where(spark > .985, 70, 0)[..., None] * light[..., None]
    a.paint(shell, col)
    ang = np.arcsin(n)
    for top, bot in ((cy + ry * curve + 3, cy + ry * curve + 9), (cy + h + ry * curve - 7, cy + h + ry * curve + 1)):
        a.paint((np.abs(a.x - cx) <= rx + 1) & (a.y >= top) & (a.y <= bot), chrome(ang * 1.7) * (.55 + .5 * light[..., None]))
    for t in (-1.15, -.55, .05, .65, 1.2):              # lug dan batang setelan
        x = cx + rx * np.sin(t)
        y0 = cy + ry * np.cos(t) + 7
        a.tube([(x, y0), (x, y0 + h - 8)], 2.6)
        a.tube([(x, y0 + h * .28), (x, y0 + h * .62)], 7.5)
    # hoop atas
    q = np.arctan2((a.y - cy) / ry, (a.x - cx) / rx)
    a.paint(a.ell(cx, cy + 4, rx + 5, ry + 4), (48, 52, 60))
    a.paint(a.ell(cx, cy, rx + 5, ry + 4), chrome(q))
    a.paint(a.ell(cx, cy, rx - 1, ry - 1), chrome(q + 1.6) * .62)
    # membran putih berlapis
    hx, hy = rx - 6, ry - 5
    r = np.sqrt(((a.x - cx) / hx) ** 2 + ((a.y - cy) / hy) ** 2)
    v = 226 - 34 * r ** 3 - 14 * ((a.x - cx) / hx) - 20 * ((a.y - cy) / hy) * -1 - 62 * np.clip((r - .9) / .1, 0, 1)
    v = v + rng.normal(0, 3.2, a.x.shape) - 16 * np.exp(-((r / .34) ** 2)) * (rng.random(a.x.shape) * .9 + .3)
    a.paint(a.ell(cx, cy, hx, hy), np.stack([v, v * .99, v * .955], -1))
    for t in np.linspace(0, 2 * np.pi, 9)[:-1] + .35:  # kepala baut di hoop
        x, y = cx + (rx + 1) * np.cos(t), cy + (ry + .5) * np.sin(t)
        a.paint(a.ell(x, y + 1.5, 4.2, 3.6), (40, 43, 50))
        a.paint(a.ell(x, y, 3.6, 3), (214, 220, 228))
    a.save(name)
    print(name, w, hh, 'pusat membran y =', cy)


def cymbal(name, rx, ry, phase=.0):
    w, h = 2 * rx + 20, 2 * ry + 30
    a = Art(w, h)
    cx, cy = w / 2, ry + 8
    a.shadow(cx, cy + 13, rx, ry, 120, 6)
    a.paint(a.ell(cx, cy + 4.5, rx, ry), (92, 66, 26))     # tebal tepi
    dx, dy = (a.x - cx) / rx, (a.y - cy) / ry
    r, q = np.sqrt(dx ** 2 + dy ** 2), np.arctan2(dy, dx)
    sheen = np.abs(np.cos(q - 2.25 - phase)) ** 14 + .55 * np.abs(np.cos(q - .7 - phase)) ** 40
    rings = np.interp(r * rx / 1.6, np.arange(200), rng.normal(0, 1, 200))
    light = .80 - .10 * dx - .08 * dy + .52 * sheen * np.clip(r * 2, 0, 1) + .055 * rings - .10 * np.clip((r - .93) / .07, 0, 1)
    col = np.array([196, 154, 72], np.float32) * light[..., None] + (90 * sheen ** 2)[..., None]
    a.paint(r <= 1, col)
    bx, by = rx * .23, ry * .25
    a.paint(a.ell(cx, cy + 1, bx + 3, by + 3), (112, 84, 36))
    u, v = (a.x - cx) / bx, (a.y - (cy - 4)) / by
    lum = .78 + .55 * np.exp(-(((u + .4) ** 2 + (v + .45) ** 2) / .22)) - .28 * np.clip(u * .6 + v * .8, 0, 1)
    a.paint(a.ell(cx, cy - 4, bx, by), np.array([204, 164, 82], np.float32) * lum[..., None])
    a.paint(a.ell(cx, cy - 8, 9, 6), (38, 40, 46))         # pengunci
    a.paint(a.ell(cx, cy - 10, 6, 4), (205, 212, 222))
    a.save(name)
    print(name, w, h, 'pusat y =', cy)


def kick(name, r):
    w, h = 2 * r + 60, 2 * r + 36
    a = Art(w, h)
    cx, cy = w / 2, r + 30
    a.shadow(cx, cy + r - 6, r + 12, 14, 200)
    for k in range(24, 0, -1):                            # badan ke belakang
        d = a.ell(cx, cy - k, r - k * .1, r - k * .1)
        n = np.clip((a.x - cx) / r, -1, 1)
        light = .25 + .6 * np.clip(np.cos(np.arcsin(n) + .5), 0, 1) - k * .006
        a.paint(d, np.array([150, 16, 32], np.float32) * light[..., None])
    q = np.arctan2(a.y - cy, a.x - cx)
    hoop = .62 + .5 * np.maximum(0, np.cos(q + 2.1)) ** 3 + .22 * np.maximum(0, np.cos(q - .9)) ** 10
    a.paint(a.ell(cx, cy, r, r), np.array([168, 22, 40], np.float32) * hoop[..., None])
    a.paint(a.ell(cx, cy, r - 11, r - 11), chrome(q))
    rr = np.hypot(a.x - cx, a.y - cy) / (r - 14)
    v = 22 + 30 * np.exp(-(((a.x - cx + r * .35) ** 2 + (a.y - cy + r * .4) ** 2) / (r * r * .22))) - 10 * rr ** 4
    v = v + rng.normal(0, 1.4, a.x.shape)
    a.paint(a.ell(cx, cy, r - 14, r - 14), np.stack([v, v * 1.02, v * 1.1], -1))
    d = ImageDraw.Draw(a.img)
    for text, size, y, color in (('ALTO', 32, -12, (236, 238, 242)), ('ALTOMEDIA INDONESIA', 9, 14, (150, 156, 166))):
        font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', size * SS)
        d.text((cx * SS, (cy + y) * SS), text, font=font, fill=color + (255,), anchor='mm')
    for t in np.linspace(0, 2 * np.pi, 11)[:-1] - np.pi / 2:
        c, s = np.cos(t), np.sin(t)
        a.tube([(cx + (r - 17) * c, cy + (r - 17) * s), (cx + (r + 3) * c, cy + (r + 3) * s)], 7)
    for side in (-1, 1):                                   # kaki penahan
        a.tube([(cx + side * (r - 16), cy + r * .42), (cx + side * (r + 24), cy + r + 2)], 8)
    a.save(name)
    print(name, w, h, 'pusat y =', cy)


def hardware():
    """Karpet dan semua tiang; koordinat sama dengan panggung 1160 x 430 di DrumView."""
    a = Art(1160, 430)
    rug = Image.new('L', a.img.size)
    ImageDraw.Draw(rug).polygon([(p * SS, q * SS) for p, q in ((170, 150), (990, 150), (1130, 428), (30, 428))], fill=255)
    m = np.asarray(rug) > 0
    weave = rng.normal(0, 3.5, a.x.shape) + 2.5 * np.sin(a.x * 2.4) * np.sin(a.y * 2.4)
    v = 24 + (a.y - 150) * .07 + weave
    a.paint(m, np.stack([v * 1.25, v * .92, v * .95], -1), 235)

    def stand(x, top, foot, spread=46):
        a.shadow(x, foot, spread + 10, 8, 150, 4)
        a.tube([(x, foot - 46), (x - spread, foot)], 7)
        a.tube([(x, foot - 46), (x + spread, foot)], 7)
        a.tube([(x, foot - 46), (x + 6, foot - 8)], 6)
        a.tube([(x, top), (x, foot - 46)], 9)
        a.tube([(x, foot - 118), (x, foot - 104)], 14)

    stand(235, 80, 330)                                    # crash
    stand(945, 100, 345)                                   # ride
    stand(125, 185, 405, 54)                               # hi-hat
    stand(340, 320, 418, 52)                               # snare
    a.tube([(565, 215), (565, 172), (500, 165)], 9)        # pemegang tom
    a.tube([(565, 172), (628, 165)], 9)
    a.tube([(792, 232), (728, 262), (690, 286)], 8)        # pemegang tom 3
    for x, y in ((808, 340), (992, 340), (955, 372)):      # kaki floor tom
        a.tube([(x, y - 20), (x + (x - 900) * .12, y + 74)], 8)
    a.save('kit_hardware')


def knob():
    a = Art(56, 60)
    cx, cy = 28, 27
    a.shadow(cx + 2, cy + 7, 23, 22, 190, 4)
    q = np.arctan2(a.y - cy, a.x - cx)
    a.paint(a.ell(cx, cy + 4, 23, 23), (18, 19, 23))
    grip = 52 + 34 * np.cos(q * 36) + 55 * np.maximum(0, np.cos(q + 2.2)) ** 3
    a.paint(a.ell(cx, cy, 23, 23), np.stack([grip, grip * 1.02, grip * 1.08], -1))
    u = (a.x - cx) / 18 + (a.y - cy) / 18
    bevel = 135 - 70 * u
    a.paint(a.ell(cx, cy, 18.5, 18.5), np.stack([bevel, bevel * 1.02, bevel * 1.06], -1))
    r = np.hypot(a.x - cx, a.y - cy)
    face = 150 + 62 * np.cos(2 * q + 1.6) + 22 * np.cos(4 * q) + np.interp(r * 3, np.arange(64), rng.normal(0, 7, 64))
    a.paint(a.ell(cx, cy, 16, 16), np.stack([face, face * 1.01, face * 1.04], -1))
    a.save('knob')


drum('tom', 84, 52, 52)
drum('snare', 100, 62, 44)
drum('floor_tom', 108, 66, 58)
cymbal('crash', 122, 56)
cymbal('ride', 138, 62, .5)
cymbal('hihat_top', 102, 46, -.2)
cymbal('hihat_bottom', 102, 46, .9)
kick('kick', 122)
hardware()
knob()
