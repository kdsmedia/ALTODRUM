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
        android.content.SharedPreferences pr = c.getSharedPreferences("alto", 0);
        for (int i = 0; i < 12; i++) { audio.mix[i] = pr.getFloat("mix" + i, .8f); sens[i] = pr.getFloat("sens" + i, 1); }
        for (int i = 0; i < 4; i++) knob[i] = pr.getFloat("knob" + i, knob[i]);
        audio.knob = knob;
        audio.assets = c.getAssets();
        audio.kit(kit);
        fullMode = power;                  // layar awal: drum penuh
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
        if (k != kit) { full.clear(); audio.kit(k); }                 // hanya kit aktif yang disimpan ukuran penuh
        kit = k;
        getContext().getSharedPreferences("alto", 0).edit().putInt("kit", k).apply();
        invalidate();
    }

    boolean closePicker() {
        if (sheet > 0) { sheet = 0; save(); invalidate(); return true; }
        if (fullMode) { fullMode = false; invalidate(); return true; }
        if (!picker) return false;
        picker = false; invalidate();
        return true;
    }

    void status(String s) { status = s.toUpperCase(); invalidate(); }

    void hit(int pad, int velocity, int peak) {
        if (!power) return;
        velocity = Math.max(1, Math.min(127, Math.round(velocity * sens[pad])));
        if (recording) take.add(new int[]{(int) (android.os.SystemClock.uptimeMillis() - recStart), pad, velocity});
        strike(pad, velocity, peak);
    }

    private void strike(int pad, int velocity, int peak) {
        audio.play(pad, velocity);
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
    private static final float[][] SINGLE = {{405, 342, 95}, {235, 325, 72}, {222, 228, 56}, {337, 155, 60}, {476, 228, 58},
            {575, 297, 80}, {100, 240, 62}, {100, 350, 60}, {420, 96, 62}, {582, 126, 78}, {122, 138, 70}, {253, 98, 52}};
    private static final float[][] DOUBLE = {{300, 350, 88}, {390, 265, 64}, {285, 198, 54}, {390, 150, 58}, {495, 198, 54},
            {605, 302, 74}, {140, 252, 62}, {128, 334, 62}, {465, 95, 66}, {590, 140, 82}, {145, 135, 76}, {285, 90, 54}};
    private static final float[] KICK2 = {482, 350, 88};

    private static final float PANEL = .85f;   // skala panel atas
    private final Audio audio = new Audio();
    private final float[] sens = new float[12];
    private int sheet;                         // 0 tidak ada, 1 mixer, 2 efek, 3 trigger
    private final java.util.List<int[]> take = new java.util.ArrayList<>();
    private long recStart;
    private boolean recording, playing, metro;
    private final Runnable click = new Runnable() {
        public void run() { if (metro) { audio.play(Audio.CLICK, 100); postDelayed(this, 500); } }
    };
    private static final String[] TITLES = {"MIXER  (volume per pad)", "EFEK", "TRIGGER SETUP  (sensitivitas)"};
    private static final String[] FX = {"MASTER", "DRUM VOL", "REVERB", "DELAY"};

    private int rows() { return sheet == 1 ? 12 : sheet == 2 ? 4 : 10; }
    private float value(int i) { return sheet == 1 ? audio.mix[i] : sheet == 2 ? knob[i] : sens[i] / 2; }
    private RectF slot(int i) {
        float w = (900 + ex) / 2, l = 222 + (i % 2) * w, t = 175 + (i / 2) * 66;
        return new RectF(l + 130, t, l + w - 30, t + 40);
    }
    private void sheet(Canvas c) {
        p.setColor(0xE6000000); c.drawRect(170, 85, 1174 + ex, 671 + ey, p);
        frame.draw(c, 178, 92, 1166 + ex, 664 + ey);
        center(c, TITLES[sheet - 1], 672 + ex / 2, 137, 20, CYAN);
        RectF x = closeBox();
        button(c, "TUTUP", x.left, x.top, x.right, x.bottom, false, 0, 0);
        for (int i = 0; i < rows(); i++) {
            RectF r = slot(i);
            text(c, sheet == 2 ? FX[i] : NAMES[i], r.left - 12, r.centerY() + 5, 14, WHITE, Paint.Align.RIGHT);
            p.setColor(0x33FFFFFF); c.drawRoundRect(r, 6, 6, p);
            p.setColor(sheet == 3 ? AMBER : CYAN); c.drawRoundRect(r.left, r.top, r.left + r.width() * value(i), r.bottom, 6, 6, p);
        }
    }
    private void slide(float x, float y) {
        for (int i = 0; i < rows(); i++) {
            RectF r = slot(i);
            if (y < r.top - 8 || y > r.bottom + 8 || x < r.left - 10 || x > r.right + 10) continue;
            float v = Math.max(0, Math.min(1, (x - r.left) / r.width()));
            if (sheet == 1) audio.mix[i] = v; else if (sheet == 2) knob[i] = v; else sens[i] = Math.max(.2f, v * 2);
        }
    }
    private void save() {
        android.content.SharedPreferences.Editor e = getContext().getSharedPreferences("alto", 0).edit();
        for (int i = 0; i < 12; i++) { e.putFloat("mix" + i, audio.mix[i]); e.putFloat("sens" + i, sens[i]); }
        for (int i = 0; i < 4; i++) e.putFloat("knob" + i, knob[i]);
        e.apply();
    }

    private void stopSong() { playing = recording = false; removeCallbacks(songRunner); invalidate(); }
    private int next;
    private final Runnable songRunner = new Runnable() {
        public void run() {
            if (!playing || next >= take.size()) { playing = false; invalidate(); return; }
            int[] n = take.get(next++);
            strike(n[1], n[2], 3200);
            if (next < take.size()) postDelayed(this, take.get(next)[0] - n[0]); else playing = false;
        }
    };
    private void transport(int i) {
        stopSong();
        if (i == 0) { take.clear(); recording = true; recStart = android.os.SystemClock.uptimeMillis(); }
        else if (i == 1 && !take.isEmpty()) { playing = true; next = 0; postDelayed(songRunner, 100); }
    }

    @Override protected void onWindowVisibilityChanged(int v) {
        super.onWindowVisibilityChanged(v);
        if (v == VISIBLE) audio.start(); else { stopSong(); metro = false; removeCallbacks(click); save(); audio.stop(); }
    }

    private boolean fullMode;                      // mode main layar penuh
    private float fx = 1;                      // renggang mendatar antar pad

    private float spread(float x) { return 360 + (x - 360) * fx; }
    private float[][] layout(boolean twin) {
        float[][] src = twin ? DOUBLE : SINGLE, g = new float[src.length][];
        for (int i = 0; i < src.length; i++) g[i] = new float[]{spread(src[i][0]), 237 + (src[i][1] - 237) * .88f, src[i][2] * 1.2f};
        return g;
    }
    private float kitTop() { return fullMode ? 90 : 85 + 197 * PANEL + 3; }
    private RectF exitBox() { float x = kitX() + spread(322) * kitScale(); return new RectF(x - 42, 91, x + 42, 123); }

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
        float[][] g = layout(twin);
        for (int pad = 2; pad <= 4; pad++) drum(c, k, pad, g[pad], sample);
        if (twin) { drum(c, k, 0, g[0], sample); drum(c, k, 0, KICK2, sample); }
        drum(c, k, 1, g[1], sample);
        drum(c, k, 5, g[5], sample);
        if (!twin) drum(c, k, 0, g[0], sample);
        for (int pad : CYMBALS) cymbal(c, k, pad, g[pad], sample);
    }

    private float kitScale() { return Math.min((1004 + ex) / 750f, (671 + ey - kitTop()) / 408f); }
    private float kitX() { return 170 + (1004 + ex) / 2 - spread(338) * kitScale(); }
    private float kitY() { return (kitTop() + 671 + ey) / 2 - 242 * kitScale(); }

    /** Pad paling atas di titik layar (x, y), atau -1. */
    private int padAt(float x, float y) {
        float u = (x - kitX()) / kitScale(), v = (y - kitY()) / kitScale();
        boolean twin = KitData.TWIN[kit];
        float[][] g = layout(twin);
        int[] order = twin ? new int[]{6, 7, 9, 8, 11, 10, 5, 1, 0, 4, 3, 2} : new int[]{6, 7, 9, 8, 11, 10, 0, 5, 1, 4, 3, 2};
        int best = -1;
        double near = 1;
        for (int pad : order) {
            double d = Math.hypot(u - g[pad][0], v - g[pad][1]) / g[pad][2];
            if (d <= near) { near = d; best = pad; }
        }
        return best;
    }

    private void kit(Canvas c) {
        float top = kitTop() - 2;
        fx = Math.max(1, Math.min(1.35f, ((1004 + ex) / kitScale() - 190) / 475));
        p.setColor(0xFF121316); c.drawRect(170, top, 1174 + ex, 671 + ey, p);
        c.save(); c.clipRect(170, top, 1174 + ex, 671 + ey);
        for (float x = -600; x < 1180 + ex; x += 16) line(c, x, top, x + 600 + ey, 690 + ey, 5, 0xFF1C1E22);
        c.translate(kitX(), kitY()); c.scale(kitScale(), kitScale());
        stage(c, kit, 1);
        c.restore();
        fx = 1;                                // pratinjau pemilihan kit tidak direnggangkan
    }

    /** fx yang dipakai di layar utama, untuk sentuhan. */
    private void useSpread() { fx = Math.max(1, Math.min(1.35f, ((1004 + ex) / kitScale() - 190) / 475)); }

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
        float size = 12;
        p.setTextSize(size); p.setFakeBoldText(true);
        while (size > 8.5f && p.measureText(s) > r - l - 8) p.setTextSize(size -= .5f);
        center(c, s, (l + r) / 2, y + 1, size, 0x99FFFFFF);
        center(c, s, (l + r) / 2, y, size, 0xFF1D2127);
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

    /** Setengah lebar LCD (tengah atas). */
    private float lcdHalf() { return Math.min(215, 180 + Math.max(0, ex) * .15f); }
    private float mid() { return 672 + ex / 2; }
    private RectF leftPanel() { return new RectF(174, 90, mid() - lcdHalf() - 4, 282); }
    private RectF rightPanel() { return new RectF(mid() + lcdHalf() + 4, 90, 1170 + ex, 282); }
    private float knobX(int i) { RectF a = rightPanel(); return a.left + 14 + (a.width() - 28) * (i + .5f) / 4; }
    private static final float KNOB_Y = 214;

    private static final String[] MENU = {"DRUM PLAY", "DRUM KIT", "MIXER", "EFFECTS", "MIDI STUDIO", "TRIGGER SETUP", "● RECORDING"};
    private static final String[] TRANSPORT = {"● REC", "▶ PLAY", "■ STOP"};

    /** Tombol ke-i di panel kiri: 0-6 menu (3 kolom), 7-9 transport. */
    private RectF key(int i) {
        RectF a = leftPanel();
        float w = (a.width() - 28 - 12) / 3;
        int col = i < 7 ? i % 3 : i - 7, row = i < 7 ? i / 3 : 3;
        float l = a.left + 14 + col * (w + 6), t = 126 + row * 36;
        return new RectF(l, t, l + w, t + 30);
    }
    private RectF gearBox() { float r = mid() + lcdHalf(); return new RectF(r - 54, 243, r - 20, 271); }
    private float powerX() { return mid() - lcdHalf() + 37; }
    private static final float POWER_Y = 255;

    private static int level(float f) { return f < .6f ? GREEN : f < .85f ? 0xFFFFD84A : 0xFFFF5A36; }

    private void lcd(Canvas c) {
        float h = lcdHalf(), m = mid(), l = m - h, r = m + h;
        long age = lastPad < 0 ? Long.MAX_VALUE : System.currentTimeMillis() - hit[lastPad];
        float env = age < 900 ? 1 - age / 900f : 0;            // 1 saat dipukul, lalu meluruh
        int v = lastPad < 0 ? 0 : vel[lastPad];
        frame.draw(c, l, 90, r, 282);
        powerButton(c, powerX(), POWER_Y, 0, 0);
        RectF g = gearBox();
        button(c, "", g.left, g.top, g.right, g.bottom, false, 0, 0);
        center(c, "⚙", g.centerX(), g.centerY() + 7, 20, 0xFF1D2127);
        if (!power) return;

        text(c, String.format(java.util.Locale.US, "KIT %02d / %02d", kit + 1, KITS.length), l + 22, 113, 9.5f, AMBER, Paint.Align.LEFT);
        text(c, "120 BPM • 4/4 • METRONOME " + (metro ? "ON" : "OFF"), r - 22, 113, 9.5f, PINK, Paint.Align.RIGHT);
        text(c, "◀ PREV", l + 22, 138, 11, LIME, Paint.Align.LEFT);
        text(c, "NEXT ▶", r - 22, 138, 11, LIME, Paint.Align.RIGHT);
        center(c, KITS[kit], m, 140, 20, CYAN);
        center(c, "SAMPLE RATE: " + audio.rate + " Hz  •  BUFFER: " + audio.frames + (recording ? "  •  ● MEREKAM" : playing ? "  •  ▶ MEMUTAR" : ""), m, 159, 8.5f, VIOLET);

        center(c, v == 0 ? "--" : String.valueOf(v), l + 60, 197, 29, v == 0 ? AMBER : level(v / 127f));
        center(c, lastPad < 0 ? "VELOCITY" : NAMES[lastPad], l + 60, 211, 9, AMBER);

        float wl = l + 108, wr = r - 118;
        line(c, wl + 4, 190, wr - 4, 190, 1, 0x6646C8E8);
        for (float x = wl + 6; x < wr - 5; x += 3.5f) {
            float t = (x - wl) / (wr - wl);
            float a = 1 + 20 * env * v / 127f * (float) (Math.sin(Math.PI * t) * Math.abs(Math.sin(x * .23 + age * .025)));
            line(c, x, 190 - a, x, 190 + a, 2, CYAN);
        }

        float hl = r - 108;
        for (int i = 0; i < history.length; i++) {
            float x = hl + 3 + i * 3.5f;
            line(c, x, 210, x, 210 - Math.max(1, history[i] * 38 / 127f), 2.4f, history[i] == 0 ? 0x665FD4F5 : level(history[i] / 127f));
        }

        float shown = v / 127f * Math.min(1, env * 1.6f), seg = (r - l - 40) / 40;
        for (int i = 0; i < 40; i++) {
            float f = (i + 1) / 40f;
            p.setColor(f <= shown ? level(f) : 0x22FFFFFF);
            c.drawRect(l + 20 + i * seg, 224, l + 20 + i * seg + seg - 1.5f, 230, p);
        }

        // status koneksi; ketuk untuk menghubungkan
        boolean ok = status.startsWith("TERHUBUNG");
        String info = (status.startsWith("ESP32") ? status : "ESP32: " + status) + (lastPad < 0 ? "" : String.format(java.util.Locale.US, "  •  %.2fV", lastPeak * 3.3f / 4095));
        float max = 2 * h - 130, size = 9.5f;
        p.setTextSize(size); p.setFakeBoldText(true);
        while (size > 8 && p.measureText(info) > max) p.setTextSize(size -= .5f);
        while (info.length() > 8 && p.measureText(info) > max) info = info.substring(0, info.length() - 1);
        oval(c, m - p.measureText(info) / 2 - 8, 255, 3.5f, 3.5f, ok ? GREEN : ORANGE);
        center(c, info, m + 2, 258, size, ok ? GREEN : ORANGE);
    }

    private void panels(Canvas c) {
        RectF a = leftPanel(), b = rightPanel();
        frame.draw(c, a.left, a.top, a.right, a.bottom);
        text(c, "ALTO DRUM", a.left + 16, 116, 19, WHITE, Paint.Align.LEFT);
        text(c, "ALTOMEDIA " + version, a.right - 16, 115, 9, GREY, Paint.Align.RIGHT);
        for (int i = 0; i < 10; i++) {
            RectF k = key(i);
            button(c, i < 7 ? MENU[i] : TRANSPORT[i - 7], k.left, k.top, k.right, k.bottom, i == 0, 0, 0);
        }
        RectF from = key(7), to = key(9);
        center(c, take.isEmpty() ? "TRACK: --" : "TRACK: " + take.size() + " pukulan", (from.left + to.right) / 2 + (to.right - from.left) / 6, 219, 10, AMBER);

        frame.draw(c, b.left, b.top, b.right, b.bottom);
        text(c, "MASTER OUT: -- dB", b.left + 16, 114, 10.5f, WHITE, Paint.Align.LEFT);
        for (int k = 0; k < 16; k++) {
            p.setColor(0xFF2E3A34);
            float x = b.right - 16 - (16 - k) * 5;
            c.drawRect(x, 104, x + 3.5f, 110, p); c.drawRect(x, 113, x + 3.5f, 119, p);
        }
        text(c, "AUDIO ENGINE: AKTIF", b.left + 16, 140, 9, ORANGE, Paint.Align.LEFT);
        String[] names = {"MASTER", "DRUM VOL", "REVERB", "EFFECTS"};
        for (int i = 0; i < 4; i++) {
            float x = knobX(i);
            center(c, names[i], x, 174, 10, WHITE);
            knob(c, x, KNOB_Y, knob[i], i == 0 ? ORANGE : CYAN);
            center(c, Math.round(knob[i] * 100) + "%", x, 258, 11, GREY);
        }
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

        kit(c);
        if (fullMode) {
            useSpread();
            RectF b = exitBox();
            button(c, "☰ MENU", b.left, b.top, b.right, b.bottom, false, 0, 0);
            fx = 1;
        } else {
            float real = ex;
            c.save(); c.scale(PANEL, PANEL, 170, 85);
            ex = (1004 + real) / PANEL - 1004;
            panels(c);
            lcd(c);
            ex = real;
            c.restore();
        }
        if (picker) picker(c);
        if (sheet > 0) sheet(c);
        if (power && !picker) postInvalidateDelayed(50);   // kedip RGB
        if (lastPad >= 0 && System.currentTimeMillis() - hit[lastPad] < 950) postInvalidateDelayed(16);
        if (power) for (int i = 0; i < 12; i++) if (System.currentTimeMillis() - hit[i] < SWING_MS) { postInvalidateDelayed(16); break; }
    }

    @Override public boolean onTouchEvent(MotionEvent e) {
        float x = (e.getX() - dx) / scale + 170, y = (e.getY() - dy) / scale + 85;
                int act = e.getAction();
        boolean held = act == MotionEvent.ACTION_DOWN || act == MotionEvent.ACTION_MOVE;
        float k = picker || sheet > 0 || fullMode ? 1 : PANEL;
        px = held ? 170 + (x - 170) / k : -1; py = held ? 85 + (y - 85) / k : -1;
        invalidate();
        if (sheet > 0) {
            if (act == MotionEvent.ACTION_UP && closeBox().contains(x, y)) { sheet = 0; save(); }
            else slide(x, y);
            return true;
        }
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
            useSpread();
            if (fullMode && exitBox().contains(tx, ty)) { fullMode = false; px = py = -1; fx = 1; return true; }
            int pad = ty > kitTop() || fullMode ? padAt(tx, ty) : -1;
            fx = 1;
            if (pad >= 0) hit(pad, 100, 3200);
        }
        if (fullMode) return true;
        float real = ex;
        ex = (1004 + real) / PANEL - 1004;
        float ux = 170 + (x - 170) / PANEL, uy = 85 + (y - 85) / PANEL;
        if (down == MotionEvent.ACTION_DOWN) {
            downY = uy; dragKnob = -1;
            for (int i = 0; i < 4; i++) if (Math.abs(ux - knobX(i)) < 30 && Math.abs(uy - KNOB_Y) < 34) dragKnob = i;
        } else if (down == MotionEvent.ACTION_MOVE && dragKnob >= 0) {
            knob[dragKnob] = Math.max(0, Math.min(1, knob[dragKnob] + (downY - uy) / 120)); downY = uy;
        } else if (down == MotionEvent.ACTION_UP && dragKnob < 0) {
            tap(ux, uy);
        }
        ex = real;
        return true;
    }

    private void tap(float x, float y) {
        float h = lcdHalf(), m = mid();
        if (Math.hypot(x - powerX(), y - POWER_Y) < 24) {
            power = !power;
            if (!power) { stopSong(); metro = false; removeCallbacks(click); }
            getContext().getSharedPreferences("alto", 0).edit().putBoolean("power", power).apply();
            if (!power) { lastPad = -1; java.util.Arrays.fill(history, 0); java.util.Arrays.fill(hit, 0); }
            performHapticFeedback(android.view.HapticFeedbackConstants.VIRTUAL_KEY);
        } else if (gearBox().contains(x, y)) onSettings.run();
        else if (power && Math.abs(x - m) < h && y > 90 && y < 282) {
            if (y < 118 && x > m) { metro = !metro; removeCallbacks(click); if (metro) click.run(); }
            else if (y > 118 && y < 155 && x < m - h + 80) choose(kit - 1);
            else if (y > 118 && y < 155 && x > m + h - 80) choose(kit + 1);
            else if (y > 118 && y < 155) picker = true;
            else if (y > 240) onConnect.run();
        } else for (int i = 0; i < 10; i++) if (key(i).contains(x, y)) {
            if (i == 1) picker = true;
            else if (!power) Toast.makeText(getContext(), "Nyalakan power dulu", Toast.LENGTH_SHORT).show();
            else if (i == 0) fullMode = true;
            else if (i == 2) sheet = 1;
            else if (i == 3) sheet = 2;
            else if (i == 5) sheet = 3;
            else if (i == 6) transport(recording ? 2 : 0);
            else if (i >= 7) transport(i - 7);
            else Toast.makeText(getContext(), "MIDI Studio belum tersedia", Toast.LENGTH_SHORT).show();
        }
        invalidate();
    }
}
