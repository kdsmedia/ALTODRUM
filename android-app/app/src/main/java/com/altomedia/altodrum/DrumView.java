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
            "HI-HAT 1", "HI-HAT 2", "CRASH", "RIDE"};
    private static final int CYAN = 0xFF5FD4F5, WHITE = 0xFFE8EAED, GREY = 0xFFA4AAB2, GREEN = 0xFF46E08A, ORANGE = 0xFFFFA23A;
    private final Paint p = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final int[] vel = new int[10];
    private final long[] hit = new long[10];
    private final int[] history = new int[24];
    private final float[] knob = {.82f, .90f, .35f, .40f};
    private String status = "BELUM TERHUBUNG";
    private int kit, lastPad = -1, lastPeak;
    private float scale = 1, dx, dy, downY;
    private int dragKnob = -1;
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

    /** Gambar (2 piksel per satuan pada ukuran penuh) dipusatkan di x, dengan titik tinggi ay diletakkan di y. */
    private void sprite(Canvas c, int id, float x, float y, float ay, int sample) {
        Bitmap b = art(id, sample);
        float w = b.getWidth() * sample / 2f, h = b.getHeight() * sample / 2f;
        dst.set(x - w / 2, y - ay, x + w / 2, y - ay + h);
        c.drawBitmap(b, null, dst, art);
    }

    /** Nama pad seperti sablon: tinta menempel di permukaan, dipipihkan mengikuti perspektifnya. */
    private void print(Canvas c, String name, float x, float y, float size, float flat, int ink) {
        c.save(); c.translate(x, y); c.scale(1, flat);
        center(c, name, 0, size * .35f, size, ink);
        c.restore();
    }

    private void drum(Canvas c, int k, int pad, int sample) {
        float[] g = KitData.PADS[k][pad];
        float x = g[0], y = g[1], rx = g[2], ry = g[3];
        float lit = sample == 1 ? glow(pad) : 0, down = 4 * lit;
        sprite(c, KitData.ART[k][pad], x, y + down, ry + 12, sample);
        if (lit > 0) oval(c, x, y + down, rx - 8, ry - 6, ((int) (150 * lit) << 24) | 0x3FD2FF);
        print(c, NAMES[pad], x, y + down + ry * .22f, 17, ry / rx + .12f, KitData.DARK_HEAD[k] ? 0xF0DCE3EE : 0xD8262A33);
    }

    private void cymbal(Canvas c, int k, int pad, String name, int sample) {
        float[] g = KitData.PADS[k][pad];
        float x = g[0], y = g[1], rx = g[2], ry = g[3];
        float lit = sample == 1 ? glow(pad) : 0;
        c.save();
        c.rotate((float) Math.sin((System.currentTimeMillis() - hit[pad]) / 28.0) * 5 * lit, x, y);
        sprite(c, KitData.ART[k][pad], x, y, ry + 8, sample);
        if (lit > 0) oval(c, x, y, rx, ry, ((int) (120 * lit) << 24) | 0x7FE3FF);
        if (name != null) print(c, name, x, y + ry * .56f, 17, .7f, KitData.DARK_CYMBAL[k] ? 0xF0DCE3EE : 0xCC2E2004);
        c.restore();
    }

    private void kick(Canvas c, int k, float x, boolean named, int sample) {
        float[] g = KitData.PADS[k][0];
        float y = g[1], r = g[2], lit = sample == 1 ? glow(0) : 0;
        sprite(c, KitData.ART[k][0], x, y, r + 30, sample);
        if (lit > 0) {
            p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(4 + 7 * lit); p.setColor(((int) (230 * lit) << 24) | 0x3FD2FF);
            c.drawOval(x - r * .87f, y - r * .87f, x + r * .87f, y + r * .87f, p);
            p.setStyle(Paint.Style.FILL);
        }
        if (named) print(c, NAMES[0], x, y + r * .43f, 18 * r / 98, 1,
                k == 1 || k == 3 ? 0xE6202638 : 0xFFF2F4F7);      // tinta gelap untuk membran depan terang
    }

    /** Set drum kit k pada panggung 1160 x 430. Kick digambar terakhir: paling depan. */
    private void stage(Canvas c, int k, int sample) {
        Path rug = new Path();
        rug.moveTo(170, 150); rug.lineTo(990, 150); rug.lineTo(1130, 428); rug.lineTo(30, 428); rug.close();
        p.setColor(KitData.FLOOR[k]); c.drawPath(rug, p);
        Bitmap hw = art(KitData.ART[k][10], sample);
        dst.set(0, 0, hw.getWidth() * sample / 2f, hw.getHeight() * sample / 2f);
        c.drawBitmap(hw, null, dst, art);

        cymbal(c, k, 8, "CRASH", sample);
        cymbal(c, k, 9, "RIDE", sample);
        for (int pad = 2; pad <= 4; pad++) drum(c, k, pad, sample);     // tiga tom di tengah
        cymbal(c, k, 7, null, sample);                                    // hi-hat: satu tiang, dua piringan
        cymbal(c, k, 6, "HI-HAT", sample);
        line(c, 140, 160, 140, 210, 4, 0xFFC9D0D8);
        drum(c, k, 1, sample);
        drum(c, k, 5, sample);
        if (KitData.TWIN[k]) {                                            // dua bass drum, satu input
            kick(c, k, 510, false, sample);
            kick(c, k, 650, false, sample);
            print(c, NAMES[0], 580, 403, 18, 1, 0xFFF2F4F7);
        } else kick(c, k, 580, true, sample);
    }

    private void kit(Canvas c) {
        float s = Math.min((1004 + ex) / 1160f, (435 + ey) / 430f);
        c.save();
        c.translate(170 + (1004 + ex - 1160 * s) / 2, 135 + (435 + ey - 430 * s) / 2);
        c.scale(s, s);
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
        button(c, "TUTUP", x.left, x.top, x.right, x.bottom, false);
        for (int i = 0; i < KITS.length; i++) {
            RectF r = cell(i);
            box(c, r.left, r.top, r.right, r.bottom, 8, i == kit ? 0xFF123B48 : 0xFF22262D, 0xFF101216);
            if (i == kit) {
                p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(3); p.setColor(CYAN);
                c.drawRoundRect(r.left, r.top, r.right, r.bottom, 8, 8, p);
                p.setStyle(Paint.Style.FILL);
            }
            float s = Math.min((r.right - r.left - 8) / 1110f, (r.bottom - r.top - 26) / 400f);
            c.save();
            c.translate((r.left + r.right) / 2 - 580 * s, (r.top + r.bottom - 24) / 2 - 232 * s);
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

    private void button(Canvas c, String s, float l, float t, float r, float b, boolean active) {
        box(c, l, t, r, b, 6, 0xFF353A41, 0xFF1C1F23);
        center(c, s, (l + r) / 2, (t + b) / 2 + 4, 11, active ? CYAN : WHITE);
        if (active) line(c, l + 14, b - 3, r - 14, b - 3, 2, CYAN);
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

        text(c, String.format(java.util.Locale.US, "KIT %02d / %02d", kit + 1, KITS.length), l + 22, 113, 9, GREY, Paint.Align.LEFT);
        text(c, "120 BPM • 4/4 • METRONOME OFF", r - 22, 113, 9, GREY, Paint.Align.RIGHT);
        button(c, "PREV", l + 20, 121, l + 62, 145, false); button(c, "NEXT", r - 62, 121, r - 20, 145, false);
        center(c, KITS[kit], 672, 140, 19, CYAN);
        center(c, "SAMPLE RATE: --  •  LATENCY: --  •  BUFFER: --", 672, 156, 8, GREY);

        // velocity pukulan terakhir
        box(c, l + 20, 162, l + 100, 201, 5, 0xFF0C0E12, 0xFF171A20);
        center(c, v == 0 ? "--" : String.valueOf(v), l + 60, 186, 26, v == 0 ? GREY : level(v / 127f));
        center(c, lastPad < 0 ? "VELOCITY" : NAMES[lastPad], l + 60, 197, 8, WHITE);

        // gelombang: tinggi mengikuti velocity
        float wl = l + 108, wr = r - 118;
        box(c, wl, 162, wr, 201, 5, 0xFF0C0E12, 0xFF171A20);
        line(c, wl + 4, 181.5f, wr - 4, 181.5f, 1, 0xFF24505E);
        for (float x = wl + 6; x < wr - 5; x += 3.5f) {
            float t = (x - wl) / (wr - wl);
            float a = 1 + 16 * env * v / 127f * (float) (Math.sin(Math.PI * t) * Math.abs(Math.sin(x * .23 + age * .025)));
            line(c, x, 181.5f - a, x, 181.5f + a, 2, CYAN);
        }

        // riwayat velocity
        float hl = r - 110;
        box(c, hl, 162, r - 20, 201, 5, 0xFF0C0E12, 0xFF171A20);
        for (int i = 0; i < history.length; i++) {
            float x = hl + 5 + i * 3.5f;
            line(c, x, 197, x, 197 - Math.max(1, history[i] * 31 / 127f), 2.4f, history[i] == 0 ? 0xFF3A3F46 : level(history[i] / 127f));
        }

        // meter LED: turun setelah pukulan
        float shown = v / 127f * Math.min(1, env * 1.6f), seg = (r - l - 40) / 40;
        for (int i = 0; i < 40; i++) {
            float f = (i + 1) / 40f;
            p.setColor(f <= shown ? level(f) : 0xFF20252C);
            c.drawRect(l + 20 + i * seg, 206, l + 20 + i * seg + seg - 1.5f, 213, p);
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
        box(c, 1127, 96, 1157, 124, 5, 0xFF3A3F46, 0xFF1F2226); center(c, "⚙", 1142, 117, 21, WHITE);
        c.restore();
        line(c, 170, 135, 1174 + ex, 135, 1, 0xFF15171A);
        kit(c);

        lcd(c);
        // panel bawah
        c.save(); c.translate(0, ey);
        line(c, 170, 570, 1174 + ex, 570, 2, 0xFF15171A);
        button(c, "DRUM PLAY", 186, 585, 279, 614, true); button(c, "DRUM KIT", 288, 585, 372, 614, false);
        button(c, "MIXER", 382, 585, 449, 614, false); button(c, "EFFECTS", 459, 585, 537, 614, false);
        button(c, "TRIGGER SETUP", 186, 631, 302, 660, false); button(c, "MIDI STUDIO", 311, 631, 418, 660, false);
        button(c, "● RECORDING", 428, 631, 537, 660, false);
        c.save(); c.translate(ex / 2, 0);
        line(c, 554, 575, 554, 668, 1, 0xFF15171A); line(c, 790, 575, 790, 668, 1, 0xFF15171A);
        center(c, "RECORDING & SONG PLAYER", 672, 592, 11, WHITE);
        button(c, "● REC", 571, 604, 632, 633, false); button(c, "▶ PLAY", 641, 604, 702, 633, false);
        button(c, "■ STOP", 711, 604, 773, 633, false);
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
        box(c, 1095, 617, 1154, 645, 14, 0xFF15171A, 0xFF23272C);
        oval(c, 1109, 631, 11, 11, 0xFF6B7178); center(c, "ON", 1137, 635, 11, GREY);
        center(c, "OFF", 1124, 662, 11, GREY);
        c.restore();
        c.restore();
        if (picker) picker(c);
        if (lastPad >= 0 && System.currentTimeMillis() - hit[lastPad] < 950) postInvalidateDelayed(16);
        else for (int i = 0; i < 10; i++) if (glow(i) > 0) { postInvalidateDelayed(16); break; }
    }

    @Override public boolean onTouchEvent(MotionEvent e) {
        float x = (e.getX() - dx) / scale + 170, y = (e.getY() - dy) / scale + 85;
        float by = y - ey, kx = x - ex, cx = x - ex / 2;
        if (picker) {
            if (e.getAction() == MotionEvent.ACTION_UP) {
                for (int i = 0; i < KITS.length; i++)
                    if (cell(i).contains(x, y)) { choose(i); picker = false; }
                if (closeBox().contains(x, y)) picker = false;
                invalidate();
            }
            return true;
        }
        if (e.getAction() == MotionEvent.ACTION_DOWN) {
            downY = y; dragKnob = by > 600 && by < 665 && kx > 802 && kx < 1082 ? (int) ((kx - 802) / 70) : -1;
        } else if (e.getAction() == MotionEvent.ACTION_MOVE && dragKnob >= 0) {
            knob[dragKnob] = Math.max(0, Math.min(1, knob[dragKnob] + (downY - y) / 120)); downY = y;
        } else if (e.getAction() == MotionEvent.ACTION_UP && dragKnob < 0) {
            if (kx > 1120 && y < 130) onSettings.run();
            else if (y > 215 && y < 244 && Math.abs(cx - 672) < lcdHalf()) onConnect.run();
            else if (y > 116 && y < 150 && Math.abs(cx - (672 - lcdHalf() + 41)) < 28) choose(kit - 1);
            else if (y > 116 && y < 150 && Math.abs(cx - (672 + lcdHalf() - 41)) < 28) choose(kit + 1);
            else if ((by > 585 && by < 614 && x > 288 && x < 372)
                    || (y > 122 && y < 150 && Math.abs(cx - 672) < 100)) picker = true;
            else if (by > 580 && ((x < 540 && !(x < 280 && by < 618)) || (cx > 560 && cx < 785)))
                Toast.makeText(getContext(), "Fitur ini belum tersedia", Toast.LENGTH_SHORT).show();
        }
        invalidate();
        return true;
    }
}
