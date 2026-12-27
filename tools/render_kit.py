"""Membuat gambar 3D untuk 10 drum kit, potensio, dan KitData.java.
Jalankan: python3 tools/render_kit.py   (PREVIEW_DIR=... ikut menyimpan PNG untuk pratinjau)
Ukuran memakai satuan panggung 1160 x 430; gambar dibuat 2x agar tajam."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'android-app/app/src/main')
OUT = os.path.join(ROOT, 'res/drawable-nodpi')
PREVIEW = os.environ.get('PREVIEW_DIR')
SS, FINAL = 4, 2
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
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

    def poly(self, pts):
        m = Image.new('L', self.img.size)
        ImageDraw.Draw(m).polygon([(x * SS, y * SS) for x, y in pts], fill=255)
        return np.asarray(m) > 0

    def shadow(self, cx, cy, rx, ry, alpha=150, blur=7):
        m = Image.new('L', self.img.size)
        ImageDraw.Draw(m).ellipse([(cx - rx) * SS, (cy - ry) * SS, (cx + rx) * SS, (cy + ry) * SS], fill=alpha)
        layer = Image.new('RGBA', self.img.size, (0, 0, 0, 0))
        layer.putalpha(m.filter(ImageFilter.GaussianBlur(blur * SS)))
        self.img.alpha_composite(layer)

    def tube(self, pts, width, metal='chrome'):
        d = ImageDraw.Draw(self.img)
        for k, color, off in zip((1.0, .72, .22), TUBE[metal], (0, 0, -.16)):
            p = [((x + off * width) * SS, y * SS) for x, y in pts]
            d.line(p, fill=color + (255,), width=max(1, int(width * k * SS)), joint='curve')
            r = width * k * SS / 2
            for x, y in (p[0], p[-1]):
                d.ellipse([x - r, y - r, x + r, y + r], fill=color + (255,))

    def text(self, s, x, y, size, color):
        ImageDraw.Draw(self.img).text((x * SS, y * SS), s, font=ImageFont.truetype(FONT, int(size * SS)),
                                      fill=color + (255,), anchor='mm')

    def save(self, name):
        out = self.img.resize((self.w * FINAL, self.h * FINAL), Image.LANCZOS)
        out.save(os.path.join(OUT, name + '.webp'), quality=92, method=6)
        if PREVIEW:
            out.save(os.path.join(PREVIEW, name + '.png'))


TUBE = {'chrome': [(45, 49, 56), (142, 150, 160), (240, 244, 250)],
        'black': [(8, 9, 11), (44, 47, 54), (140, 146, 158)],
        'gold': [(70, 48, 14), (184, 142, 62), (255, 236, 170)]}
TINT = {'chrome': (1.0, 1.0, 1.05), 'black': (.30, .31, .35), 'gold': (1.22, .95, .48)}


def metal_ring(a, kind):
    v = 135 + 70 * np.cos(2 * a + .9) + 27 * np.cos(5 * a) + 40 * np.maximum(0, np.cos(a + 2.2)) ** 12
    return v[..., None] * np.array(TINT[kind], np.float32)


def finish(a, k, n, depth):
    """Warna badan drum: n = posisi melintang (-1..1), depth = 0 (atas) .. 1 (bawah)."""
    light = .24 + .76 * np.clip(np.cos(np.arcsin(n) + .45), 0, 1)
    base = np.array(k['shell'], np.float32)
    f, gloss = k['finish'], 1.0
    if f == 'burst':
        mix = np.clip(np.abs(depth - .5) * 2, 0, 1)[..., None] ** 1.6
        base = base * (1 - mix) + np.array(k['shell2'], np.float32) * mix
    col = base * light[..., None]
    if f in ('wood', 'burst'):
        grain = np.sin(np.arcsin(n) * 38 + 2.2 * np.sin(depth * 5 + n * 9)) + .5 * np.sin(np.arcsin(n) * 91 + depth * 3)
        col = col * (1 + .11 * grain)[..., None]
        gloss = .65
    if f == 'sparkle':
        col = col + (np.where(rng.random(n.shape) > .982, 85, 0) * light)[..., None]
    if f == 'pearl':
        col = col + 14 * np.stack([np.sin(n * 7 + depth * 3), np.sin(n * 7 + depth * 3 + 2), np.sin(n * 7 + depth * 3 + 4)], -1)
    if f == 'flame':
        tip = .55 + .3 * np.abs(np.sin(np.arcsin(n) * 6.5)) ** 3
        fire = depth > tip
        heat = np.clip((depth - tip) / .4, 0, 1)[..., None]
        col = np.where(fire[..., None], (np.array([190, 24, 14]) * (1 - heat) + np.array([255, 170, 30]) * heat) * light[..., None], col)
        gloss = .5
    if f == 'matte':
        gloss = .25
    spec = np.exp(-((n + .46) / .07) ** 2) * .9 + np.exp(-((n - .62) / .03) ** 2) * .35
    return col + (215 * gloss * spec)[..., None]


def shell(a, k, cx, cy, rx, ry, h, profile):
    """Badan drum dengan jari-jari yang bisa berubah (lurus, conga, kendang)."""
    mask = np.zeros(a.x.shape, bool)
    nn = np.zeros(a.x.shape, np.float32)
    dd = np.zeros(a.x.shape, np.float32)
    for t in np.linspace(1, 0, 90):
        R = rx * profile(t)
        n = (a.x - cx) / R
        inside = np.abs(n) <= 1
        y_low = cy + t * h + ry * (R / rx) * np.sqrt(np.clip(1 - n ** 2, 0, 1))
        hit = inside & (a.y <= y_low + h / 60) & (a.y >= cy + t * h - h / 60) & ~mask
        nn[hit], dd[hit] = n[hit], t
        mask |= hit
    a.paint(mask, finish(a, k, np.clip(nn, -1, 1), dd))


PROFILES = {'drum': lambda t: 1.0,
            'conga': lambda t: 1 + .10 * np.sin(np.pi * min(1, t * 1.5)) - .36 * t ** 2,
            'kendang': lambda t: .97 + .16 * np.sin(np.pi * min(1, t * 1.15)) - .22 * t ** 2}


def band(a, cx, y0, rx, ry, thick, kind, R=1.0):
    n = np.clip((a.x - cx) / (rx * R), -1, 1)
    curve = y0 + ry * R * np.sqrt(1 - n ** 2)
    m = (np.abs(a.x - cx) <= rx * R + 1) & (a.y >= curve) & (a.y <= curve + thick)
    light = .55 + .5 * np.clip(np.cos(np.arcsin(n) + .45), 0, 1)
    a.paint(m, metal_ring(np.arcsin(n) * 1.7, kind) * light[..., None])


def head(a, k, cx, cy, hx, hy):
    r = np.hypot((a.x - cx) / hx, (a.y - cy) / hy)
    base = np.array(k['head'], np.float32)
    v = 1 - .14 * r ** 3 - .06 * (a.x - cx) / hx + .08 * (a.y - cy) / hy - .28 * np.clip((r - .9) / .1, 0, 1)
    col = base * v[..., None] + rng.normal(0, 3.2, a.x.shape)[..., None]
    if k.get('skin'):
        col = col * (1 + .05 * np.sin(a.x * .11 + 3 * np.sin(a.y * .07)) + .04 * np.sin(a.y * .19 + a.x * .05))[..., None]
    a.paint(a.ell(cx, cy, hx, hy), col)
    if k.get('dot'):                                       # membran dengan cincin hitam
        a.paint(a.ell(cx, cy, hx * .86, hy * .86) & ~a.ell(cx, cy, hx * .76, hy * .76), (24, 24, 28), 215)


def drum(name, k, rx, ry, h, shape='drum'):
    profile = PROFILES[shape]
    a = Art(2 * rx + 40, 2 * ry + h + 34)
    cx, cy = a.w / 2, ry + 12
    hw = k['metal']
    a.shadow(cx, cy + h + 10, rx + 4, ry, 170)
    shell(a, k, cx, cy, rx, ry, h, profile)
    if shape == 'kendang':                                 # tali rotan menyilang
        for i in range(14):
            t0, t1 = -1.5 + i * .23, -1.5 + i * .23
            for d in (-.16, .16):
                pts = []
                for t, ang in ((.04, t0), (.96, t1 + d * 1.4)):
                    if abs(ang) < 1.5:
                        R = rx * profile(t)
                        pts.append((cx + R * np.sin(ang), cy + t * h + ry * (R / rx) * np.cos(ang)))
                if len(pts) == 2:
                    a.tube(pts, 2.6, 'gold')
        for t in (.34, .66):
            band(a, cx, cy + t * h, rx, ry, 4, 'gold', profile(t))
    elif shape == 'conga':
        band(a, cx, cy + h * .22, rx, ry, 5, hw, profile(.22))
        for ang in (-1.05, -.3, .45, 1.15):
            a.tube([(cx + rx * np.sin(ang), cy + ry * np.cos(ang) + 2),
                    (cx + rx * profile(.22) * np.sin(ang), cy + h * .25 + ry * np.cos(ang))], 4, hw)
        band(a, cx, cy + h - 6, rx, ry, 7, hw, profile(1))
    else:
        band(a, cx, cy + 3, rx, ry, 6, hw)
        band(a, cx, cy + h - 7, rx, ry, 8, hw)
        for t in (-1.15, -.55, .05, .65, 1.2):
            x, y0 = cx + rx * np.sin(t), cy + ry * np.cos(t) + 7
            a.tube([(x, y0), (x, y0 + h - 8)], 2.6, hw)
            a.tube([(x, y0 + h * .28), (x, y0 + h * .62)], 7.5, hw)
    q = np.arctan2((a.y - cy) / ry, (a.x - cx) / rx)
    rim = k.get('hoop', hw)
    a.paint(a.ell(cx, cy + 4, rx + 5, ry + 4), np.array((48, 52, 60)) * np.array(TINT[rim]))
    a.paint(a.ell(cx, cy, rx + 5, ry + 4), metal_ring(q, rim))
    a.paint(a.ell(cx, cy, rx - 1, ry - 1), metal_ring(q + 1.6, rim) * .62)
    head(a, k, cx, cy, rx - 6, ry - 5)
    for t in np.linspace(0, 2 * np.pi, 9)[:-1] + .35:
        x, y = cx + (rx + 1) * np.cos(t), cy + (ry + .5) * np.sin(t)
        a.paint(a.ell(x, y + 1.5, 4.2, 3.6), (30, 32, 38))
        a.paint(a.ell(x, y, 3.6, 3), np.array((214, 220, 228)) * np.array(TINT[k['metal']]).clip(.45, 1.25))
    a.save(name)


def pad(name, k, rx, ry):
    """Pad elektronik segi delapan dengan membran mesh dan cincin LED."""
    h = 24
    a = Art(2 * rx + 40, 2 * ry + h + 34)
    cx, cy = a.w / 2, ry + 12
    octa = lambda dx, dy, s: [(cx + dx + rx * s * np.cos(t), cy + dy + ry * s * np.sin(t))
                              for t in np.linspace(0, 2 * np.pi, 9)[:-1] + np.pi / 8]
    a.shadow(cx, cy + h + 8, rx, ry, 180)
    for d in range(h, 0, -1):
        a.paint(a.poly(octa(0, d, 1.06)), np.array((30, 33, 40)) + 40 * max(0, 1 - abs(d - 7) / 5))
    a.paint(a.poly(octa(0, 0, 1.06)), (78, 84, 96))
    a.paint(a.poly(octa(0, 0, 1.0)), np.array(k['led'], np.float32))
    a.paint(a.poly(octa(0, 0, .91)), (20, 22, 27))
    r = np.hypot((a.x - cx) / rx, (a.y - cy) / ry)
    mesh = 52 + 18 * np.sign(np.sin(a.x * 3.4) * np.sin(a.y * 3.4)) - 24 * r ** 2 - 8 * (a.x - cx) / rx
    a.paint(a.ell(cx, cy, rx * .8, ry * .8), mesh[..., None] * np.array((1, 1.03, 1.12)))
    a.save(name)


def cymbal(name, k, rx, ry, phase=.0, china=False):
    a = Art(2 * rx + 20, 2 * ry + 30)
    cx, cy = a.w / 2, ry + 8
    base = np.array(k['cym'], np.float32)
    dx, dy = (a.x - cx) / rx, (a.y - cy) / ry
    r, q = np.sqrt(dx ** 2 + dy ** 2), np.arctan2(dy, dx)
    a.shadow(cx, cy + 13, rx, ry, 120, 6)
    a.paint(a.ell(cx, cy + 4.5, rx, ry), base * .45)
    if k.get('pad'):                                       # pad simbal karet
        light = .9 - .25 * dx - .2 * dy + .09 * np.sin(r * rx * 1.1)
        a.paint(r <= 1, np.array((44, 47, 55)) * light[..., None])
        a.paint((r > .9) & (r <= 1) & (a.y > cy - ry * .25), np.array(k['led'], np.float32))
    else:
        matte = k.get('matte', False)
        sheen = np.abs(np.cos(q - 2.25 - phase)) ** 14 + .55 * np.abs(np.cos(q - .7 - phase)) ** 40
        sheen = sheen * (.35 if matte else 1)
        rings = np.interp(r * rx / 1.6, np.arange(200), rng.normal(0, 1, 200))
        light = .80 - .10 * dx - .08 * dy + .52 * sheen * np.clip(r * 2, 0, 1) + .055 * rings - .10 * np.clip((r - .93) / .07, 0, 1)
        if k.get('hammer'):
            light += .09 * np.sin(a.x * .55) * np.sin(a.y * .8)
        if china:                                          # tepi terbalik ala china
            light += np.where(r > .76, .22 * np.sin((r - .76) / .24 * np.pi * 2), 0)
        a.paint(r <= 1, base * light[..., None] + (90 * sheen ** 2)[..., None])
        if k.get('rivet'):
            for t in np.linspace(0, 2 * np.pi, 7)[:-1]:
                a.paint(a.ell(cx + rx * .72 * np.cos(t), cy + ry * .72 * np.sin(t), 3.2, 2.4), base * .4)
    bx, by = rx * .23, ry * .25
    bell = np.array((60, 64, 74)) if k.get('pad') else base * 1.04
    a.paint(a.ell(cx, cy + 1, bx + 3, by + 3), bell * .55)
    u, v = (a.x - cx) / bx, (a.y - (cy - 4)) / by
    lum = .78 + .55 * np.exp(-(((u + .4) ** 2 + (v + .45) ** 2) / .22)) - .28 * np.clip(u * .6 + v * .8, 0, 1)
    a.paint(a.ell(cx, cy - 4, bx, by), bell * lum[..., None])
    a.paint(a.ell(cx, cy - 8, 9, 6), (38, 40, 46))
    a.paint(a.ell(cx, cy - 10, 6, 4), (205, 212, 222))
    a.save(name)


def kick(name, k, r):
    a = Art(2 * r + 60, 2 * r + 36)
    cx, cy = a.w / 2, r + 30
    hw = k['metal']
    a.shadow(cx, cy + r - 6, r + 12, 14, 200)
    for d in range(12, 0, -1):
        n = np.clip((a.x - cx) / r, -1, 1)
        col = finish(a, k, n, np.full(n.shape, .5 + d / 30, np.float32)) * (1 - d * .012)
        a.paint(a.ell(cx, cy - d, r - d * .1, r - d * .1), col)
    q = np.arctan2(a.y - cy, a.x - cx)
    hoop = .62 + .5 * np.maximum(0, np.cos(q + 2.1)) ** 3 + .22 * np.maximum(0, np.cos(q - .9)) ** 10
    a.paint(a.ell(cx, cy, r, r), np.array(k['rim'], np.float32) * hoop[..., None])
    a.paint(a.ell(cx, cy, r - 10, r - 10), metal_ring(q, hw))
    rr = np.hypot(a.x - cx, a.y - cy) / (r - 13)
    base = np.array(k['front'], np.float32)
    v = 1 + .9 * np.exp(-(((a.x - cx + r * .35) ** 2 + (a.y - cy + r * .4) ** 2) / (r * r * .22))) - .35 * rr ** 4
    a.paint(a.ell(cx, cy, r - 13, r - 13), base * v[..., None] + rng.normal(0, 1.4, a.x.shape)[..., None])
    s = r / 98
    ink = k['logo']
    if k.get('ornament'):                                  # ukiran melingkar
        d = ImageDraw.Draw(a.img)
        for t in np.linspace(0, 2 * np.pi, 33)[:-1]:
            x, y = cx + (r - 22) * np.cos(t), cy + (r - 22) * np.sin(t)
            d.regular_polygon((x * SS, y * SS, 4.2 * s * SS), 4, rotation=int(np.degrees(t)), fill=(236, 190, 72, 255))
    a.text('ALTO', cx, cy - 16 * s, 26 * s, ink)
    a.text(k['name'], cx, cy + 8 * s, 8.6 * s, ink)
    for t in np.linspace(0, 2 * np.pi, 11)[:-1] - np.pi / 2:
        c, sn = np.cos(t), np.sin(t)
        a.tube([(cx + (r - 16) * c, cy + (r - 16) * sn), (cx + (r + 3) * c, cy + (r + 3) * sn)], 7 * s, hw)
    for side in (-1, 1):
        a.tube([(cx + side * (r - 16), cy + r * .42), (cx + side * (r + 24), cy + r + 2)], 8 * s, hw)
    a.save(name)


def epad_kick(name, k, r):
    a = Art(2 * r + 60, 2 * r + 36)
    cx, cy = a.w / 2, r + 30
    a.shadow(cx, cy + r - 6, r + 12, 14, 200)
    d = ImageDraw.Draw(a.img)
    box = lambda m, dy, fill: d.rounded_rectangle([(cx - r + m) * SS, (cy - r + m + dy) * SS, (cx + r - m) * SS,
                                                   (cy + r - m + dy) * SS], radius=(40 - m * .5) * SS, fill=fill)
    box(4, -10, (22, 24, 30, 255))
    box(4, 0, (74, 80, 94, 255))
    box(12, 0, tuple(k['led']) + (255,))
    box(17, 0, (21, 23, 29, 255))
    for i in range(int(-r + 28), int(r - 28), 7):
        d.line([((cx - r + 28) * SS, (cy + i) * SS), ((cx + r - 28) * SS, (cy + i) * SS)], fill=(36, 40, 50, 255), width=2 * SS)
    a.text('ALTO', cx, cy - 16, 26, (236, 240, 246))
    a.text(k['name'], cx, cy + 8, 9, tuple(k['led']))
    for side in (-1, 1):
        a.tube([(cx + side * (r - 14), cy + r * .5), (cx + side * (r + 20), cy + r + 2)], 8, 'black')
    a.save(name)


def hardware(name, metal, rack=False):
    a = Art(1160, 430)
    w = 1 if not rack else 1.5

    def stand(x, top, foot, spread=46):
        a.shadow(x, foot, spread + 10, 8, 150, 4)
        for dx, dy in ((-spread, 0), (spread, 0)):
            a.tube([(x, foot - 46), (x + dx, foot + dy)], 7, metal)
        a.tube([(x, foot - 46), (x + 6, foot - 8)], 6, metal)
        a.tube([(x, top), (x, foot - 46)], 9, metal)
        a.tube([(x, foot - 118), (x, foot - 104)], 14, metal)

    if rack:                                               # rangka rak elektronik
        for x in (290, 870):
            a.shadow(x, 415, 50, 8, 150, 4)
            a.tube([(x, 205), (x, 408)], 13, metal)
            a.tube([(x - 46, 412), (x + 46, 412)], 11, metal)
        a.tube([(215, 130), (290, 205), (870, 205), (950, 140)], 14, metal)
        a.tube([(140, 232), (290, 240)], 11, metal)
    else:
        stand(215, 100, 345)
        stand(950, 115, 360)
        stand(372, 345, 420, 52)
        a.tube([(580, 250), (580, 205), (400, 205)], 9, metal)
        a.tube([(580, 205), (760, 205)], 9, metal)
        for x, y in ((712, 345), (878, 345), (840, 368)):
            a.tube([(x, y - 14), (x + (x - 795) * .1, y + 56)], 8, metal)
    stand(140, 210, 410, 54)
    a.save(name)


def knob():
    a = Art(56, 60)
    cx, cy = 28, 27
    a.shadow(cx + 2, cy + 7, 23, 22, 190, 4)
    q = np.arctan2(a.y - cy, a.x - cx)
    a.paint(a.ell(cx, cy + 4, 23, 23), (18, 19, 23))
    grip = 52 + 34 * np.cos(q * 36) + 55 * np.maximum(0, np.cos(q + 2.2)) ** 3
    a.paint(a.ell(cx, cy, 23, 23), grip[..., None] * np.array((1, 1.02, 1.08)))
    bevel = 135 - 70 * ((a.x - cx) / 18 + (a.y - cy) / 18)
    a.paint(a.ell(cx, cy, 18.5, 18.5), bevel[..., None] * np.array((1, 1.02, 1.06)))
    r = np.hypot(a.x - cx, a.y - cy)
    face = 150 + 62 * np.cos(2 * q + 1.6) + 22 * np.cos(4 * q) + np.interp(r * 3, np.arange(64), rng.normal(0, 7, 64))
    a.paint(a.ell(cx, cy, 16, 16), face[..., None] * np.array((1, 1.01, 1.04)))
    a.save('knob')


# urutan pad = ID sensor: kick, snare, tom1, tom2, tom3, floor, hihat1, hihat2, crash, ride
def layout(kick_r=98, snare=(372, 318, 96, 58), floor=(795, 314, 100, 60), tom=(82, 48), tom_x=(392, 580, 768)):
    return {'kick_r': kick_r, 'pads': [(580, 328, kick_r, kick_r), snare, (tom_x[0], 172) + tom, (tom_x[1], 172) + tom,
                                       (tom_x[2], 172) + tom, floor, (140, 218, 102, 46), (140, 240, 102, 46),
                                       (215, 112, 122, 56), (950, 128, 138, 62)]}


WHITE, CREAM, DARK = (228, 226, 219), (232, 218, 184), (38, 39, 45)
KITS = [
    dict(id='rock', name='ACOUSTIC ROCK', finish='sparkle', shell=(158, 18, 34), metal='chrome', head=WHITE,
         cym=(196, 154, 72), rim=(168, 22, 40), front=(24, 25, 29), logo=(236, 238, 242), floor=(52, 30, 34)),
    dict(id='hard', name='HARD ROCK', finish='gloss', shell=(18, 62, 176), metal='chrome', head=WHITE, dot=True,
         cym=(214, 170, 76), rim=(20, 70, 190), front=(228, 228, 232), logo=(16, 40, 110), floor=(22, 30, 52),
         layout=layout(100, snare=(368, 316, 96, 58), floor=(804, 300, 104, 62)), depth=1.18),
    dict(id='metal', name='HEAVY METAL', finish='flame', shell=(26, 26, 30), metal='black', head=DARK,
         cym=(150, 142, 126), china=True, rim=(34, 34, 40), front=(16, 16, 18), logo=(232, 70, 40), floor=(38, 14, 12),
         layout=layout(80, snare=(322, 316, 96, 58), floor=(842, 312, 100, 60)), twin=True, depth=1.12),
    dict(id='jazz', name='JAZZ', finish='wood', shell=(152, 88, 38), metal='chrome', head=CREAM, skin=True,
         cym=(160, 128, 72), matte=True, rivet=True, rim=(120, 66, 28), front=(226, 212, 180), logo=(80, 46, 20),
         floor=(46, 36, 24), layout=layout(80, snare=(376, 318, 90, 54), floor=(788, 316, 88, 54), tom=(72, 43)), depth=.82),
    dict(id='pop', name='POP', finish='pearl', shell=(224, 224, 230), metal='chrome', head=WHITE,
         cym=(218, 180, 92), rim=(226, 226, 232), front=(236, 120, 168), logo=(255, 255, 255), floor=(58, 34, 54)),
    dict(id='funk', name='FUNK', finish='burst', shell=(250, 150, 20), shell2=(104, 24, 128), metal='gold', head=WHITE,
         cym=(206, 160, 70), rim=(116, 30, 136), front=(246, 156, 26), logo=(70, 10, 92), floor=(44, 22, 54),
         ornament=True),
    dict(id='electro', name='ELECTRONIC', finish='matte', shell=(36, 40, 50), metal='black', head=DARK, pad=True,
         led=(0, 208, 255), cym=(50, 54, 62), rim=(36, 40, 50), front=(20, 22, 28), logo=(0, 208, 255),
         floor=(10, 30, 42), layout=layout(90)),
    dict(id='latin', name='LATIN', finish='wood', shell=(184, 100, 34), metal='chrome', head=(216, 188, 140), skin=True,
         cym=(184, 122, 60), hammer=True, rim=(150, 70, 24), front=(178, 58, 30), logo=(255, 226, 150),
         floor=(56, 34, 18), shapes={'snare': 'timbale', 'tom': 'bongo', 'tom3': 'conga', 'floor': 'conga'},
         layout=layout(88, floor=(800, 300, 84, 52), tom=(74, 44))),
    dict(id='dangdut', name='DANGDUT', finish='wood', shell=(122, 52, 22), metal='gold', head=(222, 196, 146), skin=True,
         cym=(212, 172, 78), rim=(12, 112, 66), front=(10, 92, 56), logo=(248, 204, 84), floor=(16, 48, 32),
         ornament=True, shapes={'tom': 'kendang', 'tom3': 'kendang', 'floor': 'kendang'},
         layout=layout(92, floor=(798, 300, 88, 54), tom=(74, 44))),
    dict(id='studio', name='STUDIO CUSTOM', finish='burst', shell=(222, 166, 92), shell2=(52, 24, 12), metal='gold',
         hoop='black', head=WHITE, cym=(176, 140, 78), rim=(40, 22, 14), front=(30, 24, 22), logo=(236, 196, 110),
         floor=(40, 30, 22)),
]
BASE_H = {'snare': 42, 'tom': 44, 'tom3': 44, 'floor': 52}


def build(k):
    lay = k.get('layout') or layout()
    p = lay['pads']
    names = {}
    for slot, i in (('snare', 1), ('tom', 2), ('tom3', 4), ('floor', 5)):
        names[slot] = f"{k['id']}_{slot}"
        rx, ry = p[i][2], p[i][3]
        shape = k.get('shapes', {}).get(slot, 'drum')
        h = int(BASE_H[slot] * k.get('depth', 1))
        if slot == 'tom3' and shape == k.get('shapes', {}).get('tom', 'drum'):
            names[slot] = names['tom']
            continue
        if k.get('pad'):
            pad(names[slot], k, rx, ry)
        elif shape == 'timbale':
            drum(names[slot], dict(k, finish='gloss', shell=(182, 190, 202), head=WHITE, skin=False), rx, ry, 30)
        elif shape == 'bongo':
            drum(names[slot], k, rx, ry, 48, 'conga')
        elif shape in ('conga', 'kendang'):
            drum(names[slot], k, rx, ry, 100 if slot == 'floor' else 66, shape)
        else:
            drum(names[slot], k, rx, ry, h)
    (epad_kick if k.get('pad') else kick)(f"{k['id']}_kick", k, lay['kick_r'])
    cymbal(f"{k['id']}_crash", k, 122, 56, china=k.get('china', False))
    cymbal(f"{k['id']}_ride", k, 138, 62, .5)
    cymbal(f"{k['id']}_hattop", k, 102, 46, -.2)
    cymbal(f"{k['id']}_hatbottom", k, 102, 46, .9)
    hw = 'hw_rack' if k.get('pad') else 'hw_' + k['metal']
    art = [f"{k['id']}_kick", names['snare'], names['tom'], names['tom'], names['tom3'], names['floor'],
           f"{k['id']}_hattop", f"{k['id']}_hatbottom", f"{k['id']}_crash", f"{k['id']}_ride", hw]
    print(k['name'])
    return art, lay


def java(rows):
    R = lambda n: 'R.drawable.' + n
    lines = ['package com.altomedia.altodrum;', '', '/** Dibuat oleh tools/render_kit.py; jangan diubah manual. */',
             'final class KitData {', '    static final String[] NAMES = {' + ', '.join(f'"{k["name"]}"' for k in KITS) + '};',
             '    /** Per kit: gambar untuk pad 0-9, lalu gambar tiang. */', '    static final int[][] ART = {']
    lines += ['        {' + ', '.join(R(n) for n in art) + '},' for art, _ in rows]
    lines += ['    };', '    /** Per kit dan pad: x, y, rx, ry pada panggung. */', '    static final float[][][] PADS = {']
    lines += ['        {' + ', '.join('{%d, %d, %d, %d}' % p for p in lay['pads']) + '},' for _, lay in rows]
    lines += ['    };']
    flag = lambda key: ', '.join('true' if k.get(key) else 'false' for k in KITS)
    lines += ['    static final boolean[] TWIN = {' + flag('twin') + '};',
              '    static final boolean[] DARK_HEAD = {' + ', '.join('true' if sum(k['head']) < 300 else 'false' for k in KITS) + '};',
              '    static final boolean[] DARK_CYMBAL = {' + flag('pad') + '};',
              '    static final int[] FLOOR = {' + ', '.join('0xFF%02X%02X%02X' % k['floor'] for k in KITS) + '};', '}', '']
    open(os.path.join(ROOT, 'java/com/altomedia/altodrum/KitData.java'), 'w').write('\n'.join(lines))


for f in os.listdir(OUT):
    if f not in ('frame_lcd.png', 'ic_launcher_foreground.png'):
        os.remove(os.path.join(OUT, f))
rows = [build(k) for k in KITS]
for m in ('chrome', 'black', 'gold'):
    hardware('hw_' + m, m)
hardware('hw_rack', 'black', rack=True)
knob()
java(rows)
