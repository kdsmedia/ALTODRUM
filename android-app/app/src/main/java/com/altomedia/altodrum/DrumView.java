package com.altomedia.altodrum;

import android.app.Activity;
import android.content.Context;
import android.graphics.*;
import android.view.MotionEvent;
import android.view.View;
import android.widget.Toast;

/** Layar utama; semua koordinat mengikuti piksel gambar desain (layar 170,85 - 1174,671). */
final class DrumView extends View {
    private static final String[] KITS = KitData.NAMES;
    private static final String[] NAMES = {"KICK", "SNARE", "TOM 1", "TOM 2", "TOM 3", "FLOOR TOM",
            "CLOSE HH", "OPEN HH", "CRASH", "RIDE", "CRASH 2", "SPLASH"};
    private static final int CYAN = 0xFF5FD4F5, WHITE = 0xFFE8EAED, GREY = 0xFFA4AAB2, GREEN = 0xFF46E08A, ORANGE = 0xFFFFA23A;
    private final Paint p = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final int[] vel = new int[12];
    private final long[] hit = new long[12];
    private final int[] history = new int[24];
    private final float[] knob = {.82f, .90f, .35f, .40f};
    private String status = "BELUM TERHUBUNG";
    private int kit, lastPad = -1, lastPeak;
    private float scale = 1, dx, dy, downY;
    private int dragKnob = -1;
    private float px = -1, py = -1;   // titik yang sedang ditekan
    private boolean power;
    private static final int AMBER = 0xFFFFC24D, PINK = 0xFFFF7AC6, VIOLET = 0xFFB794FF, LIME = 0xFFA6E85C;
    private float ex, ey;   // ruang tambahan di layar yang lebih lebar/tinggi dari desain
    Runnable onConnect, onSettings;

    private String version = "";
    private final Frame frame;
    private final Bitmap knobArt;
    private final android.util.SparseArray<Bitmap> full = new android.util.SparseArray<>(), small = new android.util.SparseArray<>();
    private boolean picker;
    private final Paint art = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG);
    private final RectF dst = new RectF();

    DrumView(Context c) {
        super(c);
        frame = new Frame(c, 22);
        knobArt = BitmapFactory.decodeResource(c.getResources(), R.drawable.knob);
        kit = c.getSharedPreferences("alto", 0).getInt("kit", 0) % KitData.NAMES.length;
        power = c.getSharedPreferences("alto", 0).getBoolean("power", true);
        try { version = "v" + c.getPackageManager().getPackageInfo(c.getPackageName(), 0).versionName; }
        catch (Exception ignored) { }
    }

    /** Ambil gambar; sample 1 = ukuran penuh, 4 = pratinjau kecil. */
    private Bitmap art(int id, int sample) {
        android.util.SparseArray<Bitmap> cache = sample == 1 ? full : small;
        Bitmap b = cache.get(id);
        if (b == null) {
            BitmapFactory.Options o = new BitmapFactory.Options();
            o.inSampleSize = sample;
            b = BitmapFactory.decodeResource(getResources(), id, o);
            cache.put(id, b);
        }
        return b;
    }

    private void choose(int k) {
        k = (k + KITS.length) % KITS.length;
        if (k != kit) full.clear();                 // hanya kit aktif yang disimpan ukuran penuh
        kit = k;
        getContext().getSharedPreferences("alto", 0).edit().putInt("kit", k).apply();
        invalidate();
    }

    boolean closePicker() {
        if (!picker) return false;
        picker = false; invalidate();
        return true;
    }

    void status(String s) { status = s.toUpperCase(); invalidate(); }

    void hit(int pad, int velocity, int peak) {
        if (!power) return;
        vel[pad] = velocity; hit[pad] = System.currentTimeMillis(); lastPad = pad;
        System.arraycopy(history, 1, history, 0, history.length - 1);
        history[history.length - 1] = velocity;
        lastPeak = peak;
        invalidate();
    }

    private void box(Canvas c, float l, float t, float r, float b, float rad, int top, int bottom) {
        p.setShader(new LinearGradient(0, t, 0, b, top, bottom, Shader.TileMode.CLAMP));
        c.drawRoundRect(l, t, r, b, rad, rad, p);
        p.setShader(null);
        p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(1); p.setColor(0xFF5A6068);
        c.drawRoundRect(l, t, r, b, rad, rad, p);
        p.setStyle(Paint.Style.FILL);
    }
    private void text(Canvas c, String s, float x, float y, float size, int color, Paint.Align a) {
        p.setTextSize(size); p.setColor(color); p.setTextAlign(a); p.setFakeBoldText(true);
        c.drawText(s, x, y, p);
    }
    private void center(Canvas c, String s, float x, float y, float size, int color) { text(c, s, x, y, size, color, Paint.Align.CENTER); }
    private void oval(Canvas c, float x, float y, float rx, float ry, int color) { p.setColor(color); c.drawOval(x - rx, y - ry, x + rx, y + ry, p); }
    private void line(Canvas c, float x1, float y1, float x2, float y2, float w, int color) {
        p.setColor(color); p.setStrokeWidth(w); c.drawLine(x1, y1, x2, y2, p);
    }
    /** 1 tepat saat dipukul, lalu turun ke 0. */
    private float glow(int pad) { return Math.max(0, 1 - (System.currentTimeMillis() - hit[pad]) / 260f); }

    private final Camera camera = new Camera();
    private final Matrix tilt = new Matrix();
    private static final long SWING_MS = 2400;
    private static final int[] CYMBALS = {10, 11, 8, 9, 7, 6};

    /** x, y, radius tiap pad (indeks = ID pad); dua kick memakai KICK2 untuk bass kedua. */
    private static final float[][] SINGLE = {{405, 342, 95}, {242, 325, 68}, {228, 205, 54}, {337, 155, 60}, {448, 206, 60},
            {575, 297, 78}, {113, 266, 69}, {103, 314, 68}, {415, 102, 66}, {567, 133, 87}, {122, 143, 78}, {253, 111, 54}};
    private static final float[][] DOUBLE = {{300, 350, 88}, {390, 265, 64}, {285, 198, 54}, {390, 150, 58}, {495, 198, 54},
            {605, 302, 74}, {140, 252, 62}, {128, 334, 62}, {465, 95, 66}, {590, 140, 82}, {145, 135, 76}, {285, 90, 54}};
    private static final float[] KICK2 = {482, 350, 88};

    private void disc(Canvas c, int id, float x, float y, float r, int sample) {
        dst.set(x - r * 1.047f, y - r * 1.047f, x + r * 1.047f, y + r * 1.047f);
        c.drawBitmap(art(id, sample), null, dst, art);
    }

    /** Nama pad menempel di permukaan, sedikit miring seperti sablon. */
    private void print(Canvas c, String name, float x, float y, float size, float angle, int ink) {
        c.save(); c.rotate(angle, x, y);
        center(c, name, x, y + size * .35f, size, ink);
        c.restore();
    }

    private void drum(Canvas c, int k, int pad, float[] g, int sample) {
        float x = g[0], y = g[1], r = g[2], lit = sample == 1 ? glow(pad) : 0;
        oval(c, x + 4, y + 8, r + 3, r + 3, 0x80000000);
        c.save(); c.scale(1 - .035f * lit, 1 - .035f * lit, x, y);
        disc(c, KitData.DRUM[k], x, y, r, sample);
        if (lit > 0) oval(c, x, y, r * .86f, r * .86f, ((int) (110 * lit) << 24) | 0xFFFFFF);
        if (pad == 0) {
            oval(c, x, y, r * .5f, r * .5f, 0xFFE4E2DC);
            print(c, NAMES[0], x, y, r * .32f, 0, KitData.RING[k] == 0xFFB9C0C8 ? 0xFF202228 : KitData.RING[k]);
        } else print(c, NAMES[pad].startsWith("TOM") ? "TOM" : pad == 5 ? "FLOOR" : NAMES[pad], x - (pad == 5 ? r * .42f : 0),
                y + r * (pad == 5 ? .48f : .71f), 15, pad == 5 ? 40 : 0, 0xFFFFFFFF);
        c.restore();
    }

    /** Simbal berayun: miring 3D pada porosnya lalu meredam; makin keras makin lebar. */
    private void cymbal(Canvas c, int k, int pad, float[] g, int sample) {
        float x = g[0], y = g[1], r = g[2];
        long age = System.currentTimeMillis() - hit[pad];
        float ax = 0, ay = 0, az = 0;
        if (sample == 1 && age >= 0 && age < SWING_MS) {
            float t = age / 1000f, force = .35f + .65f * vel[pad] / 127f;
            float a = (float) (force * Math.exp(-t / .65f) * (1 - age / (float) SWING_MS));
            double w = 2 * Math.PI * (pad == 9 ? 2.0 : pad == 11 ? 3.4 : 2.6) * t;
            ax = 26 * a * (float) Math.sin(w);
            ay = 14 * a * (float) Math.sin(w * .83 + 1) * Math.min(1, t * 8);
            az = 7 * a * (float) Math.sin(w * .5);
        }
        oval(c, x + 6, y + 12, r, r * (1 - Math.abs(ax) / 90), 0x66000000);
        camera.save(); camera.rotateX(ax); camera.rotateY(ay); camera.getMatrix(tilt); camera.restore();
        tilt.preTranslate(-x, -y); tilt.postTranslate(x, y);
        c.save(); c.concat(tilt); c.rotate(az, x, y);
        disc(c, KitData.CYMBAL[k], x, y, r, sample);
        if (ax != 0) oval(c, x, y, r, r, ax > 0 ? ((int) (ax * 3) << 24) | 0xFFFFFF : (int) (-ax * 4) << 24);
        print(c, NAMES[pad], x + r * .18f, y + r * .7f, 15, -14, 0xE6201408);
        c.restore();
    }

    /** Set drum tampak atas pada bidang x 25..695, y 25..445. */
    private void stage(Canvas c, int k, int sample) {
        boolean twin = KitData.TWIN[k];
        float[][] g = twin ? DOUBLE : SINGLE;
        for (int pad = 2; pad <= 4; pad++) drum(c, k, pad, g[pad], sample);
        if (twin) { drum(c, k, 0, g[0], sample); drum(c, k, 0, KICK2, sample); }
        drum(c, k, 1, g[1], sample);
        drum(c, k, 5, g[5], sample);
        if (!twin) drum(c, k, 0, g[0], sample);
        for (int pad : CYMBALS) cymbal(c, k, pad, g[pad], sample);
    }

    private float kitScale() { return Math.min((1004 + ex) / 670f, (435 + ey) / 420f); }
    private float kitX() { return 170 + (1004 + ex) / 2 - 360 * kitScale(); }
    private float kitY() { return 135 + (435 + ey) / 2 - 235 * kitScale(); }

    /** Pad paling atas di titik layar (x, y), atau -1. */
    private int padAt(float x, float y) {
        float u = (x - kitX()) / kitScale(), v = (y - kitY()) / kitScale();
        boolean twin = KitData.TWIN[kit];
        float[][] g = twin ? DOUBLE : SINGLE;
        int[] order = twin ? new int[]{6, 7, 9, 8, 11, 10, 5, 1, 0, 4, 3, 2} : new int[]{6, 7, 9, 8, 11, 10, 0, 5, 1, 4, 3, 2};
        for (int pad : order)
            if (Math.hypot(u - g[pad][0], v - g[pad][1]) <= g[pad][2]
                    || pad == 0 && twin && Math.hypot(u - KICK2[0], v - KICK2[1]) <= KICK2[2]) return pad;
        return -1;
    }

    private void kit(Canvas c) {
        p.setColor(0xFF121316); c.drawRect(170, 136, 1174 + ex, 569 + ey, p);
        c.save(); c.clipRect(170, 136, 1174 + ex, 569 + ey);
        for (float x = -300; x < 1180 + ex; x += 16) line(c, x, 136, x + 450 + ey, 586 + ey, 5, 0xFF1C1E22);
        c.translate(kitX(), kitY()); c.scale(kitScale(), kitScale());
        stage(c, kit, 1);
        c.restore();
    }

    /** Kotak pilihan kit ke-i pada layar pemilihan (4 kolom). */
    private RectF cell(int i) {
        float w = (932 + ex) / 4, h = (466 + ey) / 3;
        float l = 206 + (i % 4) * w + (i >= 8 ? w : 0), t = 156 + (i / 4) * h;
        return new RectF(l + 4, t + 4, l + w - 4, t + h - 4);
    }

    private RectF closeBox() { return new RectF(1086 + ex, 112, 1142 + ex, 144); }

    private void picker(Canvas c) {
        p.setColor(0xD9000000); c.drawRect(170, 85, 1174 + ex, 671 + ey, p);
        frame.draw(c, 178, 92, 1166 + ex, 664 + ey);
        center(c, "PILIH DRUM KIT", 672 + ex / 2, 137, 20, CYAN);
        RectF x = closeBox();
        button(c, "TUTUP", x.left, x.top, x.right, x.bottom, false, 0, 0);
        for (int i = 0; i < KITS.length; i++) {
            RectF r = cell(i);
            box(c, r.left, r.top, r.right, r.bottom, 8, i == kit ? 0xFF123B48 : 0xFF22262D, 0xFF101216);
            if (i == kit) {
                p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(3); p.setColor(CYAN);
                c.drawRoundRect(r.left, r.top, r.right, r.bottom, 8, 8, p);
                p.setStyle(Paint.Style.FILL);
            }
            float s = Math.min((r.right - r.left - 8) / 670f, (r.bottom - r.top - 26) / 420f);
            c.save();
            c.translate((r.left + r.right) / 2 - 360 * s, (r.top + r.bottom - 24) / 2 - 235 * s);
            c.scale(s, s);
            stage(c, i, 4);
            c.restore();
            center(c, KITS[i], (r.left + r.right) / 2, r.bottom - 8, 13, i == kit ? CYAN : WHITE);
        }
    }

    private void knob(Canvas c, float x, float y, float value, int color) {
        p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(3.5f);
        p.setColor(0xFF17191D); c.drawArc(x - 25, y - 25, x + 25, y + 25, 135, 270, false, p);
        p.setColor(color); c.drawArc(x - 25, y - 25, x + 25, y + 25, 135, 270 * value, false, p);
        p.setStyle(Paint.Style.FILL);
        dst.set(x - 24.5f, y - 23.6f, x + 24.5f, y + 28.9f);
        c.drawBitmap(knobArt, null, dst, art);
        double a = Math.toRadians(135 + 270 * value);
        float cos = (float) Math.cos(a), sin = (float) Math.sin(a);
        line(c, x + cos * 5, y + sin * 5, x + cos * 13, y + sin * 13, 4, 0xFF15171A);
        line(c, x + cos * 6, y + sin * 6, x + cos * 12, y + sin * 12, 2, color);
    }

    /** Tombol fisik silver: bayangan, bezel gelap, muka logam; turun saat ditekan. ox/oy = geseran kanvas. */
    private void button(Canvas c, String s, float l, float t, float r, float b, boolean active, float ox, float oy) {
        boolean down = px >= l + ox && px <= r + ox && py >= t + oy && py <= b + oy;
        float d = down ? 1.5f : 0;
        p.setColor(0x66000000); c.drawRoundRect(l, t + 3, r, b + 3, 7, 7, p);
        p.setColor(0xFF15171A); c.drawRoundRect(l, t, r, b + 1, 7, 7, p);
        p.setShader(new LinearGradient(0, t, 0, b,
                new int[]{0xFFF7F9FB, 0xFFC9CFD6, 0xFF98A0A9, 0xFFC2C8CF},
                new float[]{0, .45f, .6f, 1}, Shader.TileMode.CLAMP));
        c.drawRoundRect(l + 1.5f, t + 1.5f + d, r - 1.5f, b - 1.5f + d, 5.5f, 5.5f, p);
        p.setShader(null);
        line(c, l + 6, t + 2.5f + d, r - 6, t + 2.5f + d, 1, 0xCCFFFFFF);
        float y = (t + b) / 2 + 4.3f + d;
        center(c, s, (l + r) / 2, y + 1, 12, 0x99FFFFFF);
        center(c, s, (l + r) / 2, y, 12, 0xFF1D2127);
        if (active) line(c, l + 16, b - 5 + d, r - 16, b - 5 + d, 2.5f, 0xFF0091C2);
    }

    /** Tombol push bulat; saat ON cincinnya berkedip RGB. */
    private void powerButton(Canvas c, float x, float y, float ox, float oy) {
        boolean down = Math.hypot(px - ox - x, py - oy - y) < 24;
        long now = System.currentTimeMillis();
        int rgb = Color.HSVToColor(new float[]{(now % 3000) * .12f, .9f, 1});
        boolean bright = now / 400 % 2 == 0;
        if (power) oval(c, x, y, 23, 23, (rgb & 0xFFFFFF) | (bright ? 0x66000000 : 0x22000000));
        oval(c, x, y, 20, 20, 0xFF101214);
        oval(c, x, y, 18, 18, power ? (bright ? rgb : (rgb & 0xFFFFFF) | 0x88000000) : 0xFF3A3F46);
        float cy = y + (down ? 1.5f : power ? .7f : 0);
        p.setShader(new LinearGradient(0, cy - 14, 0, cy + 14, 0xFFF4F6F8, 0xFF8B939C, Shader.TileMode.CLAMP));
        c.drawCircle(x, cy, 13.5f, p);
        p.setShader(null);
        p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(2.2f); p.setColor(power ? 0xFF0091C2 : 0xFF50565E);
        c.drawArc(x - 6, cy - 6, x + 6, cy + 6, -55, 290, false, p);
        p.setStyle(Paint.Style.FILL);
        line(c, x, cy - 8, x, cy - 1, 2.2f, power ? 0xFF0091C2 : 0xFF50565E);
    }

    /** Setengah lebar LCD; melebar di layar panjang tanpa menabrak judul dan MASTER OUT. */
    private float lcdHalf() { return Math.min(220, 158 + Math.max(0, ex) * .45f); }

    private static int level(float f) { return f < .6f ? GREEN : f < .85f ? 0xFFFFD84A : 0xFFFF5A36; }

    private void lcd(Canvas c) {
        float h = lcdHalf(), l = 672 - h, r = 672 + h;
        long age = lastPad < 0 ? Long.MAX_VALUE : System.currentTimeMillis() - hit[lastPad];
        float env = age < 900 ? 1 - age / 900f : 0;            // 1 saat dipukul, lalu meluruh
        int v = lastPad < 0 ? 0 : vel[lastPad];
        c.save(); c.translate(ex / 2, 0);
        frame.draw(c, l, 90, r, 246);
        if (!power) { c.restore(); return; }

        text(c, String.format(java.util.Locale.US, "KIT %02d / %02d", kit + 1, KITS.length), l + 22, 113, 9.5f, AMBER, Paint.Align.LEFT);
        text(c, "120 BPM • 4/4 • METRONOME OFF", r - 22, 113, 9.5f, PINK, Paint.Align.RIGHT);
        text(c, "◀ PREV", l + 22, 137, 11, py > 116 && py < 150 && Math.abs(px - ex / 2 - l - 41) < 28 ? WHITE : LIME, Paint.Align.LEFT);
        text(c, "NEXT ▶", r - 22, 137, 11, py > 116 && py < 150 && Math.abs(px - ex / 2 - r + 41) < 28 ? WHITE : LIME, Paint.Align.RIGHT);
        center(c, KITS[kit], 672, 140, 19, CYAN);
        center(c, "SAMPLE RATE: --  •  LATENCY: --  •  BUFFER: --", 672, 156, 8, VIOLET);

        // velocity pukulan terakhir
        center(c, v == 0 ? "--" : String.valueOf(v), l + 60, 187, 27, v == 0 ? AMBER : level(v / 127f));
        center(c, lastPad < 0 ? "VELOCITY" : NAMES[lastPad], l + 60, 199, 8.5f, AMBER);

        // gelombang: tinggi mengikuti velocity
        float wl = l + 108, wr = r - 118;
        line(c, wl + 4, 181.5f, wr - 4, 181.5f, 1, 0x6646C8E8);
        for (float x = wl + 6; x < wr - 5; x += 3.5f) {
            float t = (x - wl) / (wr - wl);
            float a = 1 + 16 * env * v / 127f * (float) (Math.sin(Math.PI * t) * Math.abs(Math.sin(x * .23 + age * .025)));
            line(c, x, 181.5f - a, x, 181.5f + a, 2, CYAN);
        }

        // riwayat velocity
        float hl = r - 110;
        for (int i = 0; i < history.length; i++) {
            float x = hl + 5 + i * 3.5f;
            line(c, x, 197, x, 197 - Math.max(1, history[i] * 31 / 127f), 2.4f, history[i] == 0 ? 0x665FD4F5 : level(history[i] / 127f));
        }

        // meter level: turun setelah pukulan
        float shown = v / 127f * Math.min(1, env * 1.6f), seg = (r - l - 40) / 40;
        for (int i = 0; i < 40; i++) {
            float f = (i + 1) / 40f;
            p.setColor(f <= shown ? level(f) : 0x22FFFFFF);
            c.drawRect(l + 20 + i * seg, 208, l + 20 + i * seg + seg - 1.5f, 212, p);
        }

        // status koneksi; ketuk untuk menghubungkan
        boolean ok = status.startsWith("TERHUBUNG");
        String info = (status.startsWith("ESP32") ? status : "ESP32: " + status) + (lastPad < 0 ? "" : String.format(java.util.Locale.US, "  •  PEAK %.2fV", lastPeak * 3.3f / 4095));
        float size = 9.5f;
        p.setTextSize(size); p.setFakeBoldText(true);
        while (size > 8 && p.measureText(info) > 2 * h - 60) p.setTextSize(size -= .5f);
        while (info.length() > 8 && p.measureText(info) > 2 * h - 60) info = info.substring(0, info.length() - 1);
        oval(c, 672 - p.measureText(info) / 2 - 9, 226, 3.5f, 3.5f, ok ? GREEN : ORANGE);
        center(c, info, 672, 229, size, ok ? GREEN : ORANGE);
        c.restore();
    }

    @Override protected void onDraw(Canvas c) {
        int left = 0, top = 0, right = 0, bottom = 0;
        if (android.os.Build.VERSION.SDK_INT >= 28 && getRootWindowInsets() != null
                && getRootWindowInsets().getDisplayCutout() != null) {
            android.view.DisplayCutout cut = getRootWindowInsets().getDisplayCutout();
            left = cut.getSafeInsetLeft(); top = cut.getSafeInsetTop();
            right = cut.getSafeInsetRight(); bottom = cut.getSafeInsetBottom();
        }
        float w = getWidth() - left - right, h = getHeight() - top - bottom;
        scale = Math.min(w / 1004f, h / 586f);
        dx = left; dy = top;
        ex = w / scale - 1004; ey = h / scale - 586;
        c.drawColor(0xFF2D3036);
        c.translate(dx, dy); c.scale(scale, scale); c.translate(-170, -85);
        p.setColor(0xFF2D3036); c.drawRect(170, 85, 1174 + ex, 671 + ey, p);

        // kepala
        text(c, "ALTO DRUM", 187, 118, 27, WHITE, Paint.Align.LEFT);
        box(c, 361, 99, 445, 121, 3, 0xFF30343A, 0xFF22252A);
        center(c, "▲ ALTOMEDIA", 403, 110, 9, WHITE); center(c, "INDONESIA", 408, 119, 7, GREY);
        text(c, version, 457, 115, 12, GREY, Paint.Align.LEFT);
        c.save(); c.translate(ex, 0);
        text(c, "MASTER OUT: -- dB", 953, 115, 12, WHITE, Paint.Align.RIGHT);
        box(c, 961, 97, 1045, 123, 3, 0xFF101214, 0xFF101214);
        for (int k = 0; k < 18; k++) {
            p.setColor(0xFF2E3A34);
            c.drawRect(966 + k * 4.2f, 101, 969 + k * 4.2f, 108, p); c.drawRect(966 + k * 4.2f, 112, 969 + k * 4.2f, 119, p);
        }
        box(c, 1061, 104, 1081, 116, 2, 0xFF8A9199, 0xFF8A9199);
        box(c, 1096, 101, 1107, 119, 2, 0xFF30343A, 0xFF30343A);
        button(c, "", 1127, 96, 1157, 124, false, ex, 0); center(c, "⚙", 1142, 117, 21, 0xFF1D2127);
        c.restore();
        line(c, 170, 135, 1174 + ex, 135, 1, 0xFF15171A);
        kit(c);

        lcd(c);
        // panel bawah
        c.save(); c.translate(0, ey);
        line(c, 170, 570, 1174 + ex, 570, 2, 0xFF15171A);
        String[] row1 = {"DRUM PLAY", "DRUM KIT", "MIXER", "EFFECTS"}, row2 = {"TRIGGER SETUP", "MIDI STUDIO", "● RECORDING"};
        for (int i = 0; i < 4; i++) button(c, row1[i], 186 + i * 90, 585, 267 + i * 90, 615, i == 0, 0, ey);
        for (int i = 0; i < 3; i++) button(c, row2[i], 186 + i * 120, 630, 297 + i * 120, 660, false, 0, ey);
        c.save(); c.translate(ex / 2, 0);
        line(c, 554, 575, 554, 668, 1, 0xFF15171A); line(c, 790, 575, 790, 668, 1, 0xFF15171A);
        center(c, "RECORDING & SONG PLAYER", 672, 592, 11, WHITE);
        String[] tr = {"● REC", "▶ PLAY", "■ STOP"};
        for (int i = 0; i < 3; i++) button(c, tr[i], 571 + i * 70, 603, 633 + i * 70, 633, false, ex / 2, ey);
        box(c, 571, 641, 773, 661, 4, 0xFF15171A, 0xFF15171A); center(c, "TRACK: --", 672, 655, 10, GREY);
        c.restore();
        c.save(); c.translate(ex, 0);
        String[] kn = {"MASTER", "DRUM VOL", "REVERB", "EFFECTS"};
        for (int i = 0; i < 4; i++) {
            float x = 836 + i * 70;
            center(c, kn[i], x, 592, 11, WHITE);
            knob(c, x, 626, knob[i], i == 0 ? ORANGE : CYAN);
            center(c, Math.round(knob[i] * 100) + "%", x, 663, 11, GREY);
        }
        center(c, "AUDIO ENGINE:", 1124, 592, 11, WHITE); center(c, "BELUM ADA", 1124, 606, 11, ORANGE);
        powerButton(c, 1124, 634, ex, ey);
        center(c, power ? "ON" : "OFF", 1124, 668, 11, power ? GREEN : GREY);
        c.restore();
        c.restore();
        if (picker) picker(c);
        if (power && !picker) postInvalidateDelayed(50);   // kedip RGB
        if (lastPad >= 0 && System.currentTimeMillis() - hit[lastPad] < 950) postInvalidateDelayed(16);
        if (power) for (int i = 0; i < 12; i++) if (System.currentTimeMillis() - hit[i] < SWING_MS) { postInvalidateDelayed(16); break; }
    }

    @Override public boolean onTouchEvent(MotionEvent e) {
        float x = (e.getX() - dx) / scale + 170, y = (e.getY() - dy) / scale + 85;
        float by = y - ey, kx = x - ex, cx = x - ex / 2;
        int act = e.getAction();
        boolean held = act == MotionEvent.ACTION_DOWN || act == MotionEvent.ACTION_MOVE;
        px = held ? x : -1; py = held ? y : -1;
        invalidate();
        if (picker) {
            if (e.getAction() == MotionEvent.ACTION_UP) {
                for (int i = 0; i < KITS.length; i++)
                    if (cell(i).contains(x, y)) { choose(i); picker = false; }
                if (closeBox().contains(x, y)) picker = false;
                invalidate();
            }
            return true;
        }
        int down = e.getActionMasked();
        if (down == MotionEvent.ACTION_DOWN || down == MotionEvent.ACTION_POINTER_DOWN) {
            int i = e.getActionIndex();
            float tx = (e.getX(i) - dx) / scale + 170, ty = (e.getY(i) - dy) / scale + 85;
            int pad = ty > 136 && ty < 569 + ey ? padAt(tx, ty) : -1;
            if (pad >= 0) hit(pad, 100, 3200);
        }
        if (e.getAction() == MotionEvent.ACTION_DOWN) {
            downY = y; dragKnob = by > 600 && by < 665 && kx > 802 && kx < 1082 ? (int) ((kx - 802) / 70) : -1;
        } else if (e.getAction() == MotionEvent.ACTION_MOVE && dragKnob >= 0) {
            knob[dragKnob] = Math.max(0, Math.min(1, knob[dragKnob] + (downY - y) / 120)); downY = y;
        } else if (e.getAction() == MotionEvent.ACTION_UP && dragKnob < 0) {
            if (Math.hypot(kx - 1124, by - 634) < 26) {
                power = !power;
                getContext().getSharedPreferences("alto", 0).edit().putBoolean("power", power).apply();
                if (!power) { lastPad = -1; java.util.Arrays.fill(history, 0); java.util.Arrays.fill(hit, 0); }
                performHapticFeedback(android.view.HapticFeedbackConstants.VIRTUAL_KEY);
            }
            else if (kx > 1120 && y < 130) onSettings.run();
            else if (!power && y > 110 && y < 250 && Math.abs(cx - 672) < lcdHalf()) { }   // LCD mati
            else if (y > 215 && y < 244 && Math.abs(cx - 672) < lcdHalf()) onConnect.run();
            else if (y > 116 && y < 150 && Math.abs(cx - (672 - lcdHalf() + 41)) < 28) choose(kit - 1);
            else if (y > 116 && y < 150 && Math.abs(cx - (672 + lcdHalf() - 41)) < 28) choose(kit + 1);
            else if ((by > 585 && by < 614 && x > 276 && x < 357)
                    || (y > 122 && y < 150 && Math.abs(cx - 672) < 100)) picker = true;
            else if (by > 580 && ((x < 540 && !(x < 271 && by < 620)) || (cx > 560 && cx < 785)))
                Toast.makeText(getContext(), "Fitur ini belum tersedia", Toast.LENGTH_SHORT).show();
        }
        invalidate();
        return true;
    }
}
