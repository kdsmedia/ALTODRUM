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
    private String status = "BELUM TERHUBUNG", last = "BELUM ADA PUKULAN";
    private int kit, lastPad = -1;
    private float scale = 1, dx, dy, downY;
    private int dragKnob = -1;
    private float ex, ey, spread = 1;   // ruang tambahan dan rasio sebar horizontal
    Runnable onConnect, onSettings;

    /** Geser satu instrumen: posisinya menyebar, bentuknya tidak gepeng. */
    private void at(Canvas c, float cx) { c.save(); c.translate(672 + ex / 2 + (cx - 672) * spread - cx, ey / 2); }

    private String version = "";
    private final Frame frame;
    DrumView(Context c) {
        super(c);
        frame = new Frame(c, 22);
        try { version = "v" + c.getPackageManager().getPackageInfo(c.getPackageName(), 0).versionName; }
        catch (Exception ignored) { }
    }

    void status(String s) { status = s.toUpperCase(); invalidate(); }

    void hit(int pad, int velocity, int peak) {
        vel[pad] = velocity; hit[pad] = System.currentTimeMillis(); lastPad = pad;
        System.arraycopy(history, 1, history, 0, history.length - 1);
        history[history.length - 1] = velocity;
        last = String.format(java.util.Locale.US, "LAST TRIGGER: %s • VEL: %d • PEAK: %.2fV", NAMES[pad], velocity, peak * 3.3f / 4095);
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
    private boolean lit(int i) { return System.currentTimeMillis() - hit[i] < 140; }

    private void cymbal(Canvas c, float x, float y, float rx, float ry, float standTo, int pad) {
        line(c, x, y, x, standTo, 5, 0xFF5C636B);
        oval(c, x, y + 4, rx, ry, 0xFF15171A);
        oval(c, x, y, rx, ry, lit(pad) ? 0xFF3E7F96 : 0xFF474C53);
        p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(1);
        for (int k = 1; k < 5; k++) oval(c, x, y, rx * k / 5, ry * k / 5, 0xFF5B6168);
        p.setStyle(Paint.Style.FILL);
        oval(c, x, y - 5, 13, 7, 0xFF8B929A);
    }
    private void drum(Canvas c, float x, float y, float rx, float ry, float h, boolean glow) {
        box(c, x - rx, y, x + rx, y + h, 14, 0xFF4A5058, 0xFF14161A);
        for (int k = -1; k <= 1; k += 2) line(c, x + k * rx * .7f, y + 14, x + k * rx * .7f, y + h - 4, 7, 0xFFAEB5BD);
        oval(c, x, y, rx + 3, ry + 3, 0xFFB9C0C8);
        oval(c, x, y, rx - 3, ry - 3, glow ? CYAN : 0xFF17191C);
        oval(c, x, y, rx - 9, ry - 8, 0xFF2A2D32);
    }
    private void meter(Canvas c, float x, float y, int pad) {
        box(c, x - 45, y - 9, x + 45, y + 9, 4, 0xFF2B2F35, 0xFF1A1D21);
        p.setShader(new LinearGradient(x - 40, 0, x + 7, 0, 0xFFFF5A36, 0xFFFFD84A, Shader.TileMode.CLAMP));
        c.drawRect(x - 40, y - 4, x - 40 + (vel[pad] == 0 ? 47 : 47 * vel[pad] / 127f), y + 4, p);
        p.setShader(null);
        center(c, vel[pad] == 0 ? "1-127" : String.valueOf(vel[pad]), x + 26, y + 4, 10, WHITE);
    }
    private void label(Canvas c, String s, float x, float y, float w) {
        box(c, x - w / 2, y - 11, x + w / 2, y + 11, 4, 0xFF3A3F46, 0xFF22252A);
        center(c, s, x, y + 4, 12, WHITE);
    }
    private void button(Canvas c, String s, float l, float t, float r, float b, boolean active) {
        box(c, l, t, r, b, 6, 0xFF353A41, 0xFF1C1F23);
        center(c, s, (l + r) / 2, (t + b) / 2 + 4, 11, active ? CYAN : WHITE);
        if (active) line(c, l + 14, b - 3, r - 14, b - 3, 2, CYAN);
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
        ex = w / scale - 1004; ey = h / scale - 586; spread = (1004 + ex) / 1004;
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
        boolean ok = status.startsWith("TERHUBUNG");
        oval(c, 192, 152, 5, 5, ok ? GREEN : ORANGE);
        String s = "ESP32: " + status;
        text(c, s.length() > 46 ? s.substring(0, 46) : s, 203, 156, 11, ok ? GREEN : ORANGE, Paint.Align.LEFT);
        c.save(); c.translate(ex, 0);
        text(c, "⏱ TEMPO: 120 BPM", 898, 156, 11, WHITE, Paint.Align.LEFT);
        text(c, "△ METRONOME: [OFF] (4/4)", 1016, 156, 11, WHITE, Paint.Align.LEFT);
        c.restore();

        // papan dan instrumen
        Path board = new Path();
        float mid = 672 + ex / 2;
        board.moveTo(mid - 424 * spread, 245); board.lineTo(mid + 426 * spread, 245);
        board.lineTo(mid + 494 * spread, 558 + ey); board.lineTo(mid - 494 * spread, 558 + ey); board.close();
        p.setColor(0xFF33373D); c.drawPath(board, p);
        c.save(); c.translate(ex / 2, 0);
        Path lcdFrame = new Path();
        lcdFrame.moveTo(470, 135); lcdFrame.lineTo(874, 135); lcdFrame.lineTo(840, 228); lcdFrame.lineTo(504, 228); lcdFrame.close();
        p.setColor(0xFF555B63); c.drawPath(lcdFrame, p);
        frame.draw(c, 496, 142, 848, 224);
        button(c, "PREV", 517, 165, 555, 186, false); button(c, "NEXT", 788, 165, 826, 186, false);
        center(c, "KIT 0" + (kit + 1) + ": " + KITS[kit], 672, 183, 19, CYAN);
        center(c, "SAMPLE RATE: -- • LATENCY: -- • BUFFER: --", 672, 207, 11, GREY);
        c.restore();

        at(c, 942);
        cymbal(c, 942, 237, 68, 33, 345, 8); label(c, "CRASH", 941, 294, 54);
        c.restore();
        // hi-hat: satu tiang, dua piringan; atas = input HI-HAT 1, bawah = input HI-HAT 2
        at(c, 297);
        line(c, 297, 440, 270, 462, 5, 0xFF5C636B); line(c, 297, 440, 324, 462, 5, 0xFF5C636B);
        cymbal(c, 297, 346, 68, 32, 452, 7);
        cymbal(c, 297, 324, 68, 32, 346, 6);
        line(c, 297, 270, 297, 319, 3, 0xFFB9C0C8);
        label(c, "HI-HAT", 297, 415, 62);
        c.restore();
        at(c, 672);
        oval(c, 672, 455, 108, 85, lit(0) ? CYAN : 0xFF8B929A); oval(c, 672, 455, 101, 79, 0xFF121417);
        center(c, "KICK", 672, 430, 13, WHITE);
        c.restore();
        float[][] d = {{479, 340, 57, 33}, {605, 297, 55, 32}, {737, 297, 55, 32}, {864, 340, 57, 33}, {962, 455, 72, 42}};
        for (int i = 0; i < 5; i++) {
            int pad = i + 1;
            at(c, d[i][0]);
            drum(c, d[i][0], d[i][1], d[i][2], d[i][3], 48, lit(pad));
            center(c, NAMES[pad], d[i][0], d[i][1] + 4, 13, WHITE);
            c.restore();
        }
        float[][] m = {{479, 409}, {605, 364}, {737, 364}, {864, 409}, {962, 533}};
        for (int i = 0; i < 5; i++) { at(c, m[i][0]); meter(c, m[i][0], m[i][1], i + 1); c.restore(); }
        at(c, 1048);
        cymbal(c, 1048, 331, 74, 35, 370, 9); meter(c, 1048, 391, 9); label(c, "RIDE", 1048, 416, 42);
        c.restore();
        // pad besar: menampilkan pukulan terakhir
        at(c, 395);
        p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(3); p.setColor(CYAN);
        c.drawArc(308, 410, 482, 535, 130, 80, false, p); c.drawArc(308, 410, 482, 535, -30, 60, false, p);
        p.setStyle(Paint.Style.FILL);
        drum(c, 395, 458, 68, 43, 52, true);
        int v = lastPad < 0 ? 0 : vel[lastPad];
        center(c, "VELOCITY: " + (v == 0 ? "--" : v), 395, 453, 12, WHITE);
        center(c, v == 0 ? "" : v > 110 ? "[VERY HARD]" : v > 90 ? "[HARD]" : v > 60 ? "[MEDIUM]" : "[SOFT]", 395, 468, 12, WHITE);
        box(c, 350, 524, 440, 544, 4, 0xFF2B2F35, 0xFF1A1D21);
        p.setColor(CYAN); c.drawRect(355, 530, 355 + (v == 0 ? 50 : 50 * v / 127f), 538, p);
        center(c, "1-127", 422, 538, 10, WHITE);

        c.restore();
        at(c, 672);
        // visualizer dari riwayat velocity
        frame.draw(c, 516, 444, 828, 566);
        for (int k = 0; k < 24; k++) {
            float x = 540 + k * 5.4f, a = 1 + history[k] / 5f;
            line(c, x, 498 - a, x, 498 + a, 2, CYAN);
            line(c, 676 + k * 5.4f, 528, 676 + k * 5.4f, 527 - history[k] / 2.2f, 4, ORANGE);
        }
        center(c, last, 672, 545, 10, GREY);

        c.restore();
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
            p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(4); p.setColor(i == 0 ? ORANGE : CYAN);
            c.drawArc(x - 24, 602, x + 24, 650, 135, 270 * knob[i], false, p);
            p.setStyle(Paint.Style.FILL);
            oval(c, x, 626, 18, 18, 0xFF4A5058);
            double a = Math.toRadians(135 + 270 * knob[i]);
            line(c, x, 626, x + (float) Math.cos(a) * 16, 626 + (float) Math.sin(a) * 16, 3, WHITE);
            center(c, Math.round(knob[i] * 100) + "%", x, 662, 11, GREY);
        }
        center(c, "AUDIO ENGINE:", 1124, 592, 11, WHITE); center(c, "BELUM ADA", 1124, 606, 11, ORANGE);
        box(c, 1095, 617, 1154, 645, 14, 0xFF15171A, 0xFF23272C);
        oval(c, 1109, 631, 11, 11, 0xFF6B7178); center(c, "ON", 1137, 635, 11, GREY);
        center(c, "OFF", 1124, 662, 11, GREY);
        c.restore();
        c.restore();
        for (long t : hit) if (System.currentTimeMillis() - t < 140) { postInvalidateDelayed(150); break; }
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
            else if (x < 480 && y > 140 && y < 170) onConnect.run();
            else if (y > 160 && y < 192 && cx > 510 && cx < 562) kit = (kit + 8) % 9;
            else if (y > 160 && y < 192 && cx > 782 && cx < 832) kit = (kit + 1) % 9;
            else if (by > 580 && ((x < 540 && !(x < 280 && by < 618)) || (cx > 560 && cx < 785)))
                Toast.makeText(getContext(), "Fitur ini belum tersedia", Toast.LENGTH_SHORT).show();
        }
        invalidate();
        return true;
    }
}
