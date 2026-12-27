package com.altomedia.altodrum;

import android.app.Activity;
import android.content.Context;
import android.graphics.*;
import android.view.MotionEvent;
import android.view.View;
import android.widget.Toast;

/** Layar utama; semua koordinat mengikuti piksel gambar desain (layar 170,85 - 1174,671). */
final class DrumView extends View {
    private static final String[] KITS = {"ACOUSTIC ROCK", "HARD ROCK", "HEAVY METAL", "JAZZ", "POP",
            "FUNK", "ELECTRONIC", "LATIN", "DANGDUT"};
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
    private final Bitmap hardware, kick, snare, tom, floorTom, crash, ride, hatTop, hatBottom, knobArt;
    private final Paint art = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG);
    private final RectF dst = new RectF();

    private static Bitmap art(Context c, int id) { return BitmapFactory.decodeResource(c.getResources(), id); }
    DrumView(Context c) {
        super(c);
        frame = new Frame(c, 22);
        hardware = art(c, R.drawable.kit_hardware);
        kick = art(c, R.drawable.kick);
        snare = art(c, R.drawable.snare);
        tom = art(c, R.drawable.tom);
        floorTom = art(c, R.drawable.floor_tom);
        crash = art(c, R.drawable.crash);
        ride = art(c, R.drawable.ride);
        hatTop = art(c, R.drawable.hihat_top);
        hatBottom = art(c, R.drawable.hihat_bottom);
        knobArt = art(c, R.drawable.knob);
        try { version = "v" + c.getPackageManager().getPackageInfo(c.getPackageName(), 0).versionName; }
        catch (Exception ignored) { }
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

    /** Gambar PNG (2 piksel per satuan) dengan titik (ax, ay) miliknya diletakkan di (x, y). */
    private void sprite(Canvas c, Bitmap b, float x, float y, float ax, float ay) {
        float w = b.getWidth() / 2f, h = b.getHeight() / 2f;
        dst.set(x - ax, y - ay, x - ax + w, y - ay + h);
        c.drawBitmap(b, null, dst, art);
    }

    private void tag(Canvas c, String name, float x, float y, int pad, float k) {
        String t = k > 0 ? name + "  " + vel[pad] : name;
        p.setTextSize(13); p.setFakeBoldText(true);
        float half = p.measureText(t) / 2 + 9;
        p.setColor(k > 0 ? 0xF0087EA4 : 0xC0101216);
        c.drawRoundRect(x - half, y - 11, x + half, y + 9, 10, 10, p);
        center(c, t, x, y + 4, 13, WHITE);
    }

    private void drum(Canvas c, Bitmap b, float x, float y, float rx, float ry, float anchorY, int pad) {
        float k = glow(pad), down = 4 * k;
        sprite(c, b, x, y + down, b.getWidth() / 4f, anchorY);
        if (k > 0) oval(c, x, y + down, rx - 8, ry - 6, ((int) (150 * k) << 24) | 0x3FD2FF);
        tag(c, NAMES[pad], x, y + down + ry * .36f, pad, k);
    }

    private void cymbal(Canvas c, Bitmap b, float x, float y, float rx, float ry, float anchorY, int pad) {
        float k = glow(pad);
        c.save();
        c.rotate((float) Math.sin((System.currentTimeMillis() - hit[pad]) / 28.0) * 5 * k, x, y);
        sprite(c, b, x, y, b.getWidth() / 4f, anchorY);
        if (k > 0) oval(c, x, y, rx, ry, ((int) (120 * k) << 24) | 0x7FE3FF);
        c.restore();
    }

    /** Set drum dari sudut pandang drummer, pada panggung 1160 x 430. */
    private void kit(Canvas c) {
        float s = Math.min((1004 + ex) / 1160f, (435 + ey) / 430f);
        c.save();
        c.translate(170 + (1004 + ex - 1160 * s) / 2, 135 + (435 + ey - 430 * s) / 2);
        c.scale(s, s);
        sprite(c, hardware, 0, 0, 0, 0);
        cymbal(c, crash, 235, 95, 122, 56, 64, 8);
        cymbal(c, ride, 945, 112, 138, 62, 70, 9);
        tag(c, "CRASH", 235, 128, 8, glow(8));
        tag(c, "RIDE", 945, 150, 9, glow(9));

        float k = glow(0);
        sprite(c, kick, 565, 300, 152, 152);
        if (k > 0) {
            p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(4 + 8 * k); p.setColor(((int) (230 * k) << 24) | 0x3FD2FF);
            c.drawOval(565 - 108, 300 - 108, 565 + 108, 300 + 108, p);
            p.setStyle(Paint.Style.FILL);
        }
        tag(c, "KICK", 565, 362, 0, k);

        drum(c, tom, 468, 158, 84, 52, 64, 2);
        drum(c, tom, 662, 158, 84, 52, 64, 3);
        drum(c, tom, 800, 222, 84, 52, 64, 4);

        // hi-hat: satu tiang, piringan atas = input 1, piringan bawah = input 2
        cymbal(c, hatBottom, 125, 218, 102, 46, 54, 7);
        cymbal(c, hatTop, 125, 196, 102, 46, 54, 6);
        line(c, 125, 138, 125, 188, 4, 0xFFC9D0D8);
        float k1 = glow(6), k2 = glow(7);
        tag(c, k1 > 0 ? "HI-HAT 1" : k2 > 0 ? "HI-HAT 2" : "HI-HAT", 125, 278, k1 > 0 ? 6 : 7, Math.max(k1, k2));

        drum(c, snare, 340, 298, 100, 62, 74, 1);
        drum(c, floorTom, 925, 296, 108, 66, 78, 5);
        c.restore();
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

        text(c, "KIT 0" + (kit + 1) + " / 0" + KITS.length, l + 22, 113, 9, GREY, Paint.Align.LEFT);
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
        if (lastPad >= 0 && System.currentTimeMillis() - hit[lastPad] < 950) postInvalidateDelayed(16);
        else for (int i = 0; i < 10; i++) if (glow(i) > 0) { postInvalidateDelayed(16); break; }
    }

    @Override public boolean onTouchEvent(MotionEvent e) {
        float x = (e.getX() - dx) / scale + 170, y = (e.getY() - dy) / scale + 85;
        float by = y - ey, kx = x - ex, cx = x - ex / 2;
        if (e.getAction() == MotionEvent.ACTION_DOWN) {
            downY = y; dragKnob = by > 600 && by < 665 && kx > 802 && kx < 1082 ? (int) ((kx - 802) / 70) : -1;
        } else if (e.getAction() == MotionEvent.ACTION_MOVE && dragKnob >= 0) {
            knob[dragKnob] = Math.max(0, Math.min(1, knob[dragKnob] + (downY - y) / 120)); downY = y;
        } else if (e.getAction() == MotionEvent.ACTION_UP && dragKnob < 0) {
            if (kx > 1120 && y < 130) onSettings.run();
            else if (y > 215 && y < 244 && Math.abs(cx - 672) < lcdHalf()) onConnect.run();
            else if (y > 116 && y < 150 && Math.abs(cx - (672 - lcdHalf() + 41)) < 28) kit = (kit + 8) % 9;
            else if (y > 116 && y < 150 && Math.abs(cx - (672 + lcdHalf() - 41)) < 28) kit = (kit + 1) % 9;
            else if (by > 580 && ((x < 540 && !(x < 280 && by < 618)) || (cx > 560 && cx < 785)))
                Toast.makeText(getContext(), "Fitur ini belum tersedia", Toast.LENGTH_SHORT).show();
        }
        invalidate();
        return true;
    }
}
