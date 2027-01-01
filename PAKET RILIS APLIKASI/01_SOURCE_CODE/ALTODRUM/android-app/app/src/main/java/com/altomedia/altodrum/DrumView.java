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
        for (int i = 0; i < 12; i++) {
            audio.mix[i] = pr.getFloat("mix" + i, .8f);
            // migrasi: versi lama hanya menyimpan sensitivitas di kunci "sens"+i
            Trigger.Pad pad = trigger.pad(i);
            pad.sensitivity = pr.getFloat("trigsens" + i, pr.getFloat("sens" + i, Trigger.DEF_SENSITIVITY));
            pad.threshold = pr.getInt("trigthr" + i, Trigger.DEF_THRESHOLD);
            pad.ceiling = pr.getInt("trigceil" + i, Trigger.DEF_CEILING);
            pad.curve = pr.getFloat("trigcurve" + i, Trigger.DEF_CURVE);
            pad.minVelocity = pr.getInt("trigminv" + i, 1);
            pad.maxVelocity = pr.getInt("trigmaxv" + i, 127);
        }
        for (int i = 0; i < 4; i++) knob[i] = pr.getFloat("knob" + i, knob[i]);
        audio.knob = knob;
        audio.assets = c.getAssets();
        midi = new MidiStudio(c);
        midi.setKit(kit);
        midiListener = new MidiStudio.Listener() {
            @Override public void onMidiIn(int pad, int velocity) {
                post(() -> { if (power) strike(pad, velocity, 0, false); });
            }
            @Override public void onMidiLearn(int pad, int note) {
                post(() -> {
                    midiPad = pad;
                    Toast.makeText(getContext(), NAMES[pad] + " = " + MidiStudio.noteName(note), Toast.LENGTH_SHORT).show();
                    invalidate();
                });
            }
            @Override public void onMidiChanged() { postInvalidate(); }
        };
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
        midi.setKit(k);
        invalidate();
    }

    boolean closePicker() {
        if (sheet > 0) { sheet = 0; save(); invalidate(); return true; }
        if (fullMode) { fullMode = false; invalidate(); return true; }
        if (!picker) return false;
        picker = false; invalidate();
        return true;
    }

    void status(String s) { status = s.toUpperCase(java.util.Locale.ROOT); invalidate(); }

    /** peak = nilai ADC mentah; velocity dihitung dari pengaturan trigger pad. */
    void hit(int pad, int peak) {
        if (!power) return;
        int velocity = trigger.velocity(pad, peak);
        if (velocity <= 0) return;
        strike(pad, velocity, peak);
    }

    /** Dipanggil dari thread USB: bunyikan audio segera, update visual lewat UI. */
    void hitNow(int pad, int peak) {
        if (!power) return;
        int velocity = trigger.velocity(pad, peak);
        if (velocity <= 0) return;
        audio.play(pad, velocity);
        post(() -> visual(pad, velocity, peak, true));
    }

    private void strike(int pad, int velocity, int peak) { strike(pad, velocity, peak, true); }

    private void strike(int pad, int velocity, int peak, boolean sendMidi) {
        audio.play(pad, velocity);
        visual(pad, velocity, peak, sendMidi);
    }

    private void visual(int pad, int velocity, int peak, boolean sendMidi) {
        if (!power) return;
        if (sendMidi) midi.note(pad, velocity);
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
    private static final int[] CYMBALS = {7, 6, 8, 11, 10, 9};   // urutan gambar, bawah ke atas

    /** Bidang acuan 1601x608: x, y, radius tiap pad (indeks = ID pad). Kick kedua: KICK2. */
    private static final float REF_W = 1601, REF_H = 608;
    private static final float[][] PADS = {{573, 548, 205}, {800, 350, 170}, {547, 221, 125}, {802, 123, 127}, {1077, 228, 142},
            {1430, 443, 168}, {237, 316, 144}, {197, 505, 144}, {309, 98, 178}, {1323, 68, 196}, {978, 2, 146}, {611, 22, 115}};
    private static final float[] KICK2 = {1028, 548, 205};
    /** x, y, kemiringan, ukuran huruf. */
    private static final float[][] LABEL = {{573, 546, 0, 78}, {801, 481, -3, 36}, {591, 297, -25, 29}, {803, 212, -3, 29},
            {1027, 315, 25, 31}, {1341, 527, 45, 36}, {318, 399, -40, 33}, {280, 575, -36, 33}, {382, 225, -25, 36},
            {1239, 203, 25, 46}, {949, 118, 12, 31}, {638, 114, -16, 26}};

    private static final float PANEL = .85f;   // skala panel atas
    private final Audio audio = new Audio();
    private final Trigger trigger = new Trigger();
    private final MidiStudio midi;
    private final MidiStudio.Listener midiListener;
    private int midiPad;
    private int trigParam;                      // 0 sensitivitas, 1 threshold, 2 kurva
    private int sheet;                         // 0 tidak ada, 1 mixer, 2 efek, 3 trigger, 4 MIDI
    private boolean metro;
    private final Runnable click = new Runnable() {
        public void run() { if (metro) { audio.play(Audio.CLICK, 100); postDelayed(this, beatMs()); } }
    };
    private long beatMs() { return Math.max(120, Math.round(60000.0 / Math.max(MidiStudio.BPM_MIN, Math.min(MidiStudio.BPM_MAX, midi.bpm)))); }
    private static final String[] TITLES = {"MIXER  (volume per pad)", "EFEK", "TRIGGER SETUP", "MIDI STUDIO"};
    private static final String[] SUBS = {"Geser bar untuk volume per pad", "Geser bar untuk mengatur efek",
            "Pilih tab, lalu geser bar", ""};
    private static final String[] FX = {"MASTER", "DRUM VOL", "REVERB", "DELAY"};
    private static final String[] TRIG_TAB = {"SENS", "THRESH", "CURVE"};

    // rentang yang dapat disetel pada layar Trigger Setup
    private static final float SENS_MIN = .2f, SENS_MAX = 2f;
    private static final float CURVE_MIN = .5f, CURVE_MAX = 2f;
    private static final int THR_MIN = 20, THR_MAX = 1020;

    private int rows() { return sheet == 1 ? 12 : sheet == 2 ? 4 : Trigger.PADS; }
    private float value(int i) {
        if (sheet == 1) return audio.mix[i];
        if (sheet == 2) return knob[i];
        Trigger.Pad p = trigger.pad(i);
        float v;
        switch (trigParam) {
            case 1: v = (p.threshold - THR_MIN) / (float) (THR_MAX - THR_MIN); break;
            case 2: v = (p.curve - CURVE_MIN) / (CURVE_MAX - CURVE_MIN); break;
            default: v = (p.sensitivity - SENS_MIN) / (SENS_MAX - SENS_MIN);
        }
        return Math.max(0, Math.min(1, v));
    }
    private void setValue(int i, float v) {
        if (sheet == 1) { audio.mix[i] = v; return; }
        if (sheet == 2) { knob[i] = v; return; }
        Trigger.Pad p = trigger.pad(i);
        switch (trigParam) {
            case 1: p.threshold = Math.round(THR_MIN + v * (THR_MAX - THR_MIN)); break;
            case 2: p.curve = CURVE_MIN + v * (CURVE_MAX - CURVE_MIN); break;
            default: p.sensitivity = SENS_MIN + v * (SENS_MAX - SENS_MIN);
        }
    }
    private String sheetValue(int i) {
        if (sheet == 1) return Math.round(audio.mix[i] * 100) + "%";
        if (sheet == 2) return Math.round(knob[i] * 100) + "%";
        Trigger.Pad p = trigger.pad(i);
        if (trigParam == 1) return String.valueOf(p.threshold);
        if (trigParam == 2) return String.format(java.util.Locale.US, "%.2f", p.curve);
        return String.format(java.util.Locale.US, "%.2f", p.sensitivity);
    }
    private RectF slot(int i) {
        float w = (900 + ex) / 2, l = 222 + (i % 2) * w, t = 175 + (i / 2) * 66;
        return new RectF(l + 130, t, l + w - 30, t + 40);
    }
    private RectF trigTab(int i) { return new RectF(200 + i * 70, 112, 264 + i * 70, 144); }
    private RectF trigReset() { return new RectF(986 + ex, 112, 1078 + ex, 144); }
    private void sheet(Canvas c) {
        p.setColor(0xE6000000); c.drawRect(170, 85, 1174 + ex, 671 + ey, p);
        frame.draw(c, 178, 92, 1166 + ex, 664 + ey);
        center(c, TITLES[sheet - 1], 672 + ex / 2, 137, 20, CYAN);
        if (sheet != 4) center(c, SUBS[sheet - 1], 672 + ex / 2, 158, 10, GREY);
        RectF x = closeBox();
        button(c, "TUTUP", x.left, x.top, x.right, x.bottom, false, 0, 0);
        if (sheet == 3) {
            for (int i = 0; i < 3; i++) {
                RectF t = trigTab(i);
                button(c, TRIG_TAB[i], t.left, t.top, t.right, t.bottom, trigParam == i, 0, 0);
            }
            RectF r = trigReset();
            button(c, "RESET", r.left, r.top, r.right, r.bottom, false, 0, 0);
        }
        if (sheet == 4) { midiSheet(c); return; }
        for (int i = 0; i < rows(); i++) {
            RectF r = slot(i);
            text(c, sheet == 2 ? FX[i] : NAMES[i], r.left - 12, r.centerY() + 5, 14, WHITE, Paint.Align.RIGHT);
            p.setColor(0x33FFFFFF); c.drawRoundRect(r, 6, 6, p);
            p.setColor(sheet == 3 ? AMBER : CYAN); c.drawRoundRect(r.left, r.top, r.left + r.width() * value(i), r.bottom, 6, 6, p);
            text(c, sheetValue(i), r.right + 26, r.centerY() + 4, 9, GREY, Paint.Align.RIGHT);
        }
    }
    private void slide(float x, float y) {
        for (int i = 0; i < rows(); i++) {
            RectF r = slot(i);
            if (y < r.top - 8 || y > r.bottom + 8 || x < r.left - 10 || x > r.right + 10) continue;
            setValue(i, Math.max(0, Math.min(1, (x - r.left) / r.width())));
        }
    }

    // ---- MIDI Studio ----
    private void mBtn(Canvas c, String s, RectF r, boolean active) { button(c, s, r.left, r.top, r.right, r.bottom, active, 0, 0); }

    private RectF mOut() { return new RectF(200, 150, 292, 182); }
    private RectF mIn() { return new RectF(300, 150, 392, 182); }
    private RectF mLearn() { return new RectF(400, 150, 492, 182); }
    private RectF mPanic() { return new RectF(500, 150, 592, 182); }
    private RectF mPc() { return new RectF(600, 150, 692, 182); }
    private RectF mClock() { return new RectF(700, 150, 792, 182); }
    private RectF mBt() { return new RectF(800, 150, 892, 182); }
    private RectF mDevice() { return new RectF(200, 190, 610, 222); }
    private RectF mScan() { return new RectF(618, 190, 698, 222); }
    private RectF mChMinus() { return new RectF(732, 190, 766, 222); }
    private RectF mChPlus() { return new RectF(808, 190, 842, 222); }
    private RectF mBpmMinus() { return new RectF(890, 190, 924, 222); }
    private RectF mBpmPlus() { return new RectF(970, 190, 1004, 222); }
    private RectF mVelMinus() { return new RectF(1042, 190, 1076, 222); }
    private RectF mVelPlus() { return new RectF(1120, 190, 1154, 222); }

    private RectF mCell(int i) {
        float l = 200, r = 1150 + ex, gap = 10, w = (r - l - 2 * gap) / 3;
        float t = 232, b = 560, g = 8, h = (b - t - 3 * g) / 4;
        int col = i % 3, row = i / 3;
        float x = l + col * (w + gap), y = t + row * (h + g);
        return new RectF(x, y, x + w, y + h);
    }

    private RectF mNoteMinus() { return new RectF(236, 572, 272, 608); }
    private RectF mNotePlus() { return new RectF(336, 572, 372, 608); }
    private RectF mTest() { return new RectF(390, 572, 480, 608); }
    private RectF mReset() { return new RectF(488, 572, 580, 608); }

    private void fit(Canvas c, String s, float x, float y, float max, float size, int color) {
        p.setTextSize(size); p.setFakeBoldText(true);
        while (size > 7 && p.measureText(s) > max) { size -= .5f; p.setTextSize(size); }
        while (s.length() > 4 && p.measureText(s) > max) s = s.substring(0, s.length() - 1);
        text(c, s, x, y, size, color, Paint.Align.LEFT);
    }

    private void midiSheet(Canvas c) {
        mBtn(c, "OUT", mOut(), midi.outOn);
        mBtn(c, "IN", mIn(), midi.inOn);
        mBtn(c, "LEARN", mLearn(), midi.learnPad >= 0);
        mBtn(c, "PANIC", mPanic(), false);
        mBtn(c, "PC", mPc(), midi.pcOn);
        mBtn(c, "CLOCK", mClock(), midi.clockOn);
        mBtn(c, "BT", mBt(), midi.btActive());
        mBtn(c, midi.deviceLabel(), mDevice(), false);
        mBtn(c, "SCAN", mScan(), false);

        text(c, "CH", 708, 215, 12, WHITE, Paint.Align.LEFT);
        mBtn(c, "-", mChMinus(), false);
        center(c, String.valueOf(midi.channel), 787, 216, 16, CYAN);
        mBtn(c, "+", mChPlus(), false);

        text(c, "BPM", 856, 215, 12, WHITE, Paint.Align.LEFT);
        mBtn(c, "-", mBpmMinus(), false);
        center(c, String.valueOf(midi.bpm), 948, 216, 14, CYAN);
        mBtn(c, "+", mBpmPlus(), false);

        text(c, "VEL", 1016, 215, 12, WHITE, Paint.Align.LEFT);
        mBtn(c, "-", mVelMinus(), false);
        center(c, String.format(java.util.Locale.US, "%.1f", midi.velCurve), 1098, 216, 14, CYAN);
        mBtn(c, "+", mVelPlus(), false);

        for (int i = 0; i < 12; i++) {
            RectF r = mCell(i);
            box(c, r.left, r.top, r.right, r.bottom, 8, i == midiPad ? 0xFF123B48 : 0xFF22262D, 0xFF101216);
            if (i == midiPad) {
                p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(2.5f); p.setColor(CYAN);
                c.drawRoundRect(r.left, r.top, r.right, r.bottom, 8, 8, p);
                p.setStyle(Paint.Style.FILL);
            }
            text(c, NAMES[i], r.left + 12, r.top + 22, 12.5f, WHITE, Paint.Align.LEFT);
            text(c, "NOTE " + midi.notes[i] + "  " + MidiStudio.noteName(midi.notes[i]),
                    r.left + 12, r.top + 44, 10.5f, i == midiPad ? CYAN : GREY, Paint.Align.LEFT);
            if (midi.learnPad == i) text(c, "LEARN...", r.right - 12, r.top + 22, 10, ORANGE, Paint.Align.RIGHT);
        }

        text(c, "NOTE", 200, 596, 11, WHITE, Paint.Align.LEFT);
        mBtn(c, "-", mNoteMinus(), false);
        center(c, String.valueOf(midi.notes[midiPad]), 289, 597, 15, CYAN);
        mBtn(c, "+", mNotePlus(), false);
        mBtn(c, "TEST", mTest(), false);
        mBtn(c, "RESET", mReset(), false);
        fit(c, midi.statusText(), 200, 630, 1150 + ex - 200, 10, midi.outOn || midi.inOn ? GREEN : ORANGE);
    }

    private void midiTap(float x, float y) {
        if (mOut().contains(x, y)) { midi.setOut(!midi.outOn); return; }
        if (mIn().contains(x, y)) { midi.setIn(!midi.inOn); return; }
        if (mLearn().contains(x, y)) {
            if (!midi.inOn) Toast.makeText(getContext(), "Aktifkan MIDI IN dulu", Toast.LENGTH_SHORT).show();
            else if (midi.learnPad == midiPad) midi.cancelLearn();
            else midi.learn(midiPad);
            return;
        }
        if (mPanic().contains(x, y)) { midi.panic(); return; }
        if (mPc().contains(x, y)) { midi.setPc(!midi.pcOn); return; }
        if (mClock().contains(x, y)) { midi.setClock(!midi.clockOn); return; }
        if (mBt().contains(x, y)) { midi.startBtScan(); return; }
        if (mDevice().contains(x, y)) { midi.cycle(1); return; }
        if (mScan().contains(x, y)) { midi.refresh(); midi.openIfNeeded(); return; }
        if (mChMinus().contains(x, y)) { midi.setChannel(midi.channel - 1); return; }
        if (mChPlus().contains(x, y)) { midi.setChannel(midi.channel + 1); return; }
        if (mBpmMinus().contains(x, y)) { midi.setBpm(midi.bpm - 1); bpmChanged(); return; }
        if (mBpmPlus().contains(x, y)) { midi.setBpm(midi.bpm + 1); bpmChanged(); return; }
        if (mVelMinus().contains(x, y)) { midi.setVelCurve(midi.velCurve - .1f); return; }
        if (mVelPlus().contains(x, y)) { midi.setVelCurve(midi.velCurve + .1f); return; }
        for (int i = 0; i < 12; i++) if (mCell(i).contains(x, y)) { midiPad = i; invalidate(); return; }
        if (mNoteMinus().contains(x, y)) { midi.setNote(midiPad, midi.notes[midiPad] - 1); return; }
        if (mNotePlus().contains(x, y)) { midi.setNote(midiPad, midi.notes[midiPad] + 1); return; }
        if (mTest().contains(x, y)) { if (power) strike(midiPad, 100, 0); return; }
        if (mReset().contains(x, y)) { midi.resetNotes(); return; }
    }

    private void bpmChanged() {
        if (metro) { removeCallbacks(click); postDelayed(click, beatMs()); }
    }

    private void save() {
        android.content.SharedPreferences.Editor e = getContext().getSharedPreferences("alto", 0).edit();
        for (int i = 0; i < 12; i++) {
            e.putFloat("mix" + i, audio.mix[i]);
            Trigger.Pad pad = trigger.pad(i);
            e.putFloat("trigsens" + i, pad.sensitivity);
            e.putInt("trigthr" + i, pad.threshold);
            e.putInt("trigceil" + i, pad.ceiling);
            e.putFloat("trigcurve" + i, pad.curve);
            e.putInt("trigminv" + i, pad.minVelocity);
            e.putInt("trigmaxv" + i, pad.maxVelocity);
        }
        for (int i = 0; i < 4; i++) e.putFloat("knob" + i, knob[i]);
        e.apply();
    }

    /** Audio engine hanya berjalan selama layar terlihat. */
    @Override protected void onWindowVisibilityChanged(int v) {
        super.onWindowVisibilityChanged(v);
        if (v == VISIBLE) { audio.start(); midi.start(midiListener); }
        else { metro = false; removeCallbacks(click); save(); audio.stop(); midi.stop(); }
    }

    @Override protected void onDetachedFromWindow() {
        midi.release();
        audio.stop();
        super.onDetachedFromWindow();
    }

    void onPermissionsResult(int code, int[] result) { midi.onPermissionsResult(code, result); }

    private boolean fullMode;                      // mode main layar penuh

    private float kitTop() { return fullMode ? 85 : 85 + 197 * PANEL + 3; }
    private RectF area() { return new RectF(170, kitTop(), 1174 + ex, 671 + ey); }

    /** Posisi mengikuti lebar dan tinggi area; radius memakai skala terkecil agar tetap bulat. */
    private static float[] place(RectF a, float[] g) {
        float sx = a.width() / REF_W, sy = a.height() / REF_H;
        return new float[]{a.left + g[0] * sx, a.top + g[1] * sy, g[2] * Math.min(sx, sy)};
    }

    /** Tombol di bagian bawah LCD: 0 = sebelumnya, 1 = layar penuh, 2 = berikutnya. */
    private RectF nav(int i) {
        float gap = 6, w = (2 * lcdHalf() - 44 - 2 * gap) / 3, l = mid() - lcdHalf() + 22 + i * (w + gap);
        return new RectF(l, 242, l + w, 270);
    }

    /** Gagang kecil di kiri atas (seperti di gambar contoh) untuk kembali ke menu. */
    private RectF handle() {
        RectF a = area();
        float sx = a.width() / REF_W, sy = a.height() / REF_H;
        return new RectF(a.left + 19 * sx, a.top + 64 * sy, a.left + 28 * sx, a.top + 112 * sy);
    }
    private boolean onHandle(float x, float y) {
        RectF h = handle();
        h.inset(-22, -22);
        return h.contains(x, y);
    }
    private boolean swallow;                       // abaikan angkat jari setelah gagang ditekan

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

    private void label(Canvas c, String name, int pad, int ink, RectF a, float[] ref) {
        float[] l = LABEL[pad];
        float[] o = place(a, ref);
        float s = o[2] / ref[2];          // jarak label mengikuti skala radius
        print(c, name, o[0] + (l[0] - PADS[pad][0]) * s, o[1] + (l[1] - PADS[pad][1]) * s, l[3] * s, l[2], ink);
    }

    private void drum(Canvas c, int k, int pad, float[] ref, RectF a, int sample) {
        float[] g = place(a, ref);
        float x = g[0], y = g[1], r = g[2], lit = sample == 1 ? glow(pad) : 0;
        oval(c, x + 4, y + 8, r + 3, r + 3, 0x80000000);
        c.save(); c.scale(1 - .035f * lit, 1 - .035f * lit, x, y);
        int id = k == 0 && pad == 0 ? R.drawable.kit0_kick : k == 0 && pad == 1 ? R.drawable.kit0_snare : KitData.DRUM[k];
        disc(c, id, x, y, r, sample);
        if (lit > 0) oval(c, x, y, r * .86f, r * .86f, ((int) (110 * lit) << 24) | 0xFFFFFF);
        int ring = KitData.RING[k] == 0xFFB9C0C8 ? 0xFF202228 : KitData.RING[k];
        if (pad == 0) {
            oval(c, x, y, r * .49f, r * .49f, 0xFFE4E2DC);
            label(c, "KICK", pad, ring, a, ref);
        } else label(c, pad == 1 ? "SNARE" : pad == 5 ? "FLOOR" : "TOM", pad, pad == 1 && k == 0 ? ring : 0xFFFFFFFF, a, ref);
        c.restore();
    }

    /** Simbal berayun: miring 3D pada porosnya lalu meredam; makin keras makin lebar. */
    private void cymbal(Canvas c, int k, int pad, RectF area, int sample) {
        float[] g = place(area, PADS[pad]);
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
        int id = k != 0 ? KitData.CYMBAL[k] : pad == 11 ? R.drawable.kit0_splash : pad == 9 ? R.drawable.kit0_ride
                : pad == 6 || pad == 7 ? R.drawable.kit0_hh : KitData.CYMBAL[0];
        disc(c, id, x, y, r, sample);
        if (ax != 0) oval(c, x, y, r, r, ax > 0 ? ((int) (ax * 3) << 24) | 0xFFFFFF : (int) (-ax * 4) << 24);
        label(c, pad == 6 ? "CLOSE HH" : pad == 7 ? "OPEN HH" : pad == 10 ? "CRASH" : NAMES[pad], pad, 0xE6201408, area, PADS[pad]);
        c.restore();
    }

    private void stage(Canvas c, int k, RectF a, int sample) {
        drum(c, k, 0, PADS[0], a, sample);
        drum(c, k, 0, KICK2, a, sample);
        for (int pad : new int[]{2, 4, 1, 3, 5}) drum(c, k, pad, PADS[pad], a, sample);
        for (int pad : CYMBALS) cymbal(c, k, pad, a, sample);
    }

    /** Pad paling atas di titik layar (x, y), atau -1. */
    private int padAt(float x, float y) {
        RectF a = area();
        for (int pad : new int[]{9, 10, 11, 8, 6, 7, 5, 3, 1, 4, 2, 0}) {
            float[] g = place(a, PADS[pad]);
            if (Math.hypot(x - g[0], y - g[1]) <= g[2]) return pad;
        }
        float[] g = place(a, KICK2);
        return Math.hypot(x - g[0], y - g[1]) <= g[2] ? 0 : -1;
    }

    private void kit(Canvas c) {
        RectF a = area();
        float top = a.top;
        p.setColor(0xFF121316); c.drawRect(a, p);
        c.save(); c.clipRect(a);
        for (float x = -600; x < 1180 + ex; x += 16) line(c, x, top, x + 600 + ey, 690 + ey, 5, 0xFF1C1E22);
        stage(c, kit, a, 1);
        if (fullMode) {
            p.setColor(0xCCFFFFFF); c.drawRoundRect(handle(), 4, 4, p);
        }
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
            float s = Math.min((r.right - r.left - 8) / REF_W, (r.bottom - r.top - 26) / REF_H);
            c.save();
            c.clipRect(r);
            float cx = (r.left + r.right) / 2, cy = (r.top + r.bottom - 24) / 2;
            stage(c, i, new RectF(cx - REF_W * s / 2, cy - REF_H * s / 2, cx + REF_W * s / 2, cy + REF_H * s / 2), 4);
            c.restore();
            center(c, KITS[i], (r.left + r.right) / 2, r.bottom - 8, 13, i == kit ? CYAN : WHITE);
        }
    }

    private void knob(Canvas c, float x, float y, float value, int color) {
        float r = knobR(), s = r / 25f;
        p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(3.5f * s);
        p.setColor(0xFF17191D); c.drawArc(x - r, y - r, x + r, y + r, 135, 270, false, p);
        p.setColor(color); c.drawArc(x - r, y - r, x + r, y + r, 135, 270 * value, false, p);
        p.setStyle(Paint.Style.FILL);
        dst.set(x - 24.5f * s, y - 23.6f * s, x + 24.5f * s, y + 28.9f * s);
        c.drawBitmap(knobArt, null, dst, art);
        double a = Math.toRadians(135 + 270 * value);
        float cos = (float) Math.cos(a), sin = (float) Math.sin(a);
        line(c, x + cos * 5 * s, y + sin * 5 * s, x + cos * 13 * s, y + sin * 13 * s, 4 * s, 0xFF15171A);
        line(c, x + cos * 6 * s, y + sin * 6 * s, x + cos * 12 * s, y + sin * 12 * s, 2 * s, color);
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
        boolean down = Math.hypot(px - ox - x, py - oy - y) < 38;
        long now = System.currentTimeMillis();
        int rgb = Color.HSVToColor(new float[]{(now % 3000) * .12f, .9f, 1});
        boolean bright = now / 400 % 2 == 0;
        if (power) oval(c, x, y, 36, 36, (rgb & 0xFFFFFF) | (bright ? 0x66000000 : 0x22000000));
        oval(c, x, y, 33, 33, 0xFF101214);
        oval(c, x, y, 30, 30, power ? (bright ? rgb : (rgb & 0xFFFFFF) | 0x88000000) : 0xFF3A3F46);
        float cy = y + (down ? 2.0f : power ? 1.0f : 0);
        p.setShader(new LinearGradient(0, cy - 23, 0, cy + 23, 0xFFF4F6F8, 0xFF8B939C, Shader.TileMode.CLAMP));
        c.drawCircle(x, cy, 23, p);
        p.setShader(null);
        p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(3.2f); p.setColor(power ? 0xFF0091C2 : 0xFF50565E);
        c.drawArc(x - 10, cy - 10, x + 10, cy + 10, -55, 290, false, p);
        p.setStyle(Paint.Style.FILL);
        line(c, x, cy - 13, x, cy - 2, 3.2f, power ? 0xFF0091C2 : 0xFF50565E);
    }

    /** Setengah lebar LCD (tengah atas). */
    private float lcdHalf() { return Math.min(215, 180 + Math.max(0, ex) * .15f); }
    private float mid() { return 672 + ex / 2; }
    private RectF leftPanel() { return new RectF(174, 90, mid() - lcdHalf() - 4, 282); }
    private RectF rightPanel() { return new RectF(mid() + lcdHalf() + 4, 90, 1170 + ex, 282); }
    private float knobX(int i) { RectF a = rightPanel(); return a.left + 14 + (a.width() - 28) * (i + .5f) / 4; }
    private static final float KNOB_Y = 222;
    /** Radius knob: sebesar mungkin tanpa bertabrakan; tetap mudah disentuh (target ~48dp). */
    private float knobR() { return Math.min(36f, Math.max(22f, (rightPanel().width() - 28) / 8f - 4)); }

    private static final String[] MENU = {"DRUM PLAY", "DRUM KIT", "MIXER", "TRIGGER SETUP", "MIDI STUDIO"};

    /** Tombol ke-i di panel kiri: dua kolom, tombol terakhir selebar panel. */
    private RectF key(int i) {
        RectF a = leftPanel();
        float w = (a.width() - 28 - 8) / 2, l = a.left + 14 + (i % 2) * (w + 8), t = 130 + (i / 2) * 48;
        return new RectF(l, t, i == 4 ? a.right - 14 : l + w, t + 40);
    }
    private RectF gearBox() { float r = rightPanel().right; return new RectF(r - 84, 92, r - 12, 164); }
    private float powerX() { return rightPanel().left + 44; }
    private static final float POWER_Y = 128;

    private static int level(float f) { return f < .6f ? GREEN : f < .85f ? 0xFFFFD84A : 0xFFFF5A36; }

    private void lcd(Canvas c) {
        float h = lcdHalf(), m = mid(), l = m - h, r = m + h;
        long age = lastPad < 0 ? Long.MAX_VALUE : System.currentTimeMillis() - hit[lastPad];
        float env = age < 900 ? 1 - age / 900f : 0;            // 1 saat dipukul, lalu meluruh
        int v = lastPad < 0 ? 0 : vel[lastPad];
        frame.draw(c, l, 90, r, 282);
        String[] labels = {"\u25C0 PREV", "PENUH", "NEXT \u25B6"};
        for (int i = 0; i < 3; i++) {
            RectF b = nav(i);
            button(c, labels[i], b.left, b.top, b.right, b.bottom, false, 0, 0);
        }
        if (!power) return;

        text(c, String.format(java.util.Locale.US, "KIT %02d / %02d", kit + 1, KITS.length), l + 22, 113, 9.5f, AMBER, Paint.Align.LEFT);
        text(c, midi.bpm + " BPM • 4/4 • METRONOME " + (metro ? "ON" : "OFF"), r - 22, 113, 9.5f, PINK, Paint.Align.RIGHT);
        center(c, KITS[kit], m, 140, 20, CYAN);
        center(c, "SAMPLE RATE: " + audio.rate + " Hz  •  BUFFER: " + audio.frames, m, 159, 8.5f, VIOLET);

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
            c.drawRect(l + 20 + i * seg, 216, l + 20 + i * seg + seg - 1.5f, 221, p);
        }

        // status koneksi; ketuk untuk menghubungkan
        boolean ok = status.startsWith("TERHUBUNG");
        String info = (status.startsWith("ESP32") ? status : "ESP32: " + status) + (lastPad < 0 ? "" : String.format(java.util.Locale.US, "  •  %.2fV", lastPeak * 3.3f / 4095));
        float max = 2 * h - 130, size = 9.5f;
        p.setTextSize(size); p.setFakeBoldText(true);
        while (size > 8 && p.measureText(info) > max) p.setTextSize(size -= .5f);
        while (info.length() > 8 && p.measureText(info) > max) info = info.substring(0, info.length() - 1);
        oval(c, m - p.measureText(info) / 2 - 8, 232, 3.5f, 3.5f, ok ? GREEN : ORANGE);
        center(c, info, m + 2, 235, size, ok ? GREEN : ORANGE);
    }

    private void panels(Canvas c) {
        RectF a = leftPanel(), b = rightPanel();
        frame.draw(c, a.left, a.top, a.right, a.bottom);
        text(c, "ALTO DRUM", a.left + 16, 116, 19, WHITE, Paint.Align.LEFT);
        text(c, "ALTOMEDIA " + version, a.right - 16, 115, 9, GREY, Paint.Align.RIGHT);
        for (int i = 0; i < MENU.length; i++) {
            RectF k = key(i);
            button(c, MENU[i], k.left, k.top, k.right, k.bottom, i == 0, 0, 0);
        }

        frame.draw(c, b.left, b.top, b.right, b.bottom);
        powerButton(c, powerX(), POWER_Y, 0, 0);
        RectF g = gearBox();
        button(c, "", g.left, g.top, g.right, g.bottom, false, 0, 0);
        center(c, "⚙", g.centerX(), g.centerY() + 9, 30, 0xFF1D2127);
        center(c, "AUDIO: AKTIF", (b.left + b.right) / 2, 128, 10, ORANGE);
        String[] names = {"MASTER", "DRUM VOL", "REVERB", "EFFECTS"};
        for (int i = 0; i < 4; i++) {
            float x = knobX(i);
            center(c, names[i], x, 178, 11, WHITE);
            knob(c, x, KNOB_Y, knob[i], i == 0 ? ORANGE : CYAN);
            center(c, Math.round(knob[i] * 100) + "%", x, 276, 12, GREY);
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
        if (!fullMode) {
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

    @Override public boolean performClick() {
        return super.performClick();
    }

    @Override public boolean onTouchEvent(MotionEvent e) {
        if (e.getAction() == MotionEvent.ACTION_UP) performClick();
        float x = (e.getX() - dx) / scale + 170, y = (e.getY() - dy) / scale + 85;
                int act = e.getAction();
        boolean held = act == MotionEvent.ACTION_DOWN || act == MotionEvent.ACTION_MOVE;
        float k = picker || sheet > 0 || fullMode ? 1 : PANEL;
        px = held ? 170 + (x - 170) / k : -1; py = held ? 85 + (y - 85) / k : -1;
        invalidate();
        if (sheet > 0) {
            if (act == MotionEvent.ACTION_UP && closeBox().contains(x, y)) { sheet = 0; save(); }
            else if (sheet == 4 && act == MotionEvent.ACTION_UP) midiTap(x, y);
            else if (sheet == 3 && act == MotionEvent.ACTION_UP) {
                boolean used = false;
                for (int i = 0; i < 3; i++) if (trigTab(i).contains(x, y)) { trigParam = i; used = true; }
                if (trigReset().contains(x, y)) { trigger.reset(); save(); used = true; }
                if (!used) slide(x, y);
            }
            else if (sheet != 4) slide(x, y);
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
            if (fullMode && onHandle(tx, ty)) { fullMode = false; swallow = true; px = py = -1; dragKnob = -1; return true; }
            if (ty > kitTop() || fullMode) {
                int pad = padAt(tx, ty);
                if (pad >= 0) hit(pad, 3200);
            }
        }
        if (swallow) {
            if (down == MotionEvent.ACTION_UP || down == MotionEvent.ACTION_CANCEL) swallow = false;
            return true;
        }
        if (fullMode) return true;
        float real = ex;
        ex = (1004 + real) / PANEL - 1004;
        float ux = 170 + (x - 170) / PANEL, uy = 85 + (y - 85) / PANEL;
        if (down == MotionEvent.ACTION_DOWN) {
            downY = uy; dragKnob = -1;
            float hw = (rightPanel().width() - 28) / 8f + 6, best = Float.MAX_VALUE;
            for (int i = 0; i < 4; i++) {
                float dx = ux - knobX(i), dy = uy - KNOB_Y;
                if (Math.abs(dx) < hw && Math.abs(dy) < 46) {
                    float d = dx * dx + dy * dy;
                    if (d < best) { best = d; dragKnob = i; }
                }
            }
        } else if (down == MotionEvent.ACTION_MOVE && dragKnob >= 0) {
            knob[dragKnob] = Math.max(0, Math.min(1, knob[dragKnob] + (downY - uy) / 120)); downY = uy;
        } else if (down == MotionEvent.ACTION_UP && dragKnob < 0 && y < kitTop()) {
            tap(ux, uy);
        }
        ex = real;
        return true;
    }

    private void tap(float x, float y) {
        float h = lcdHalf(), m = mid();
        if (nav(0).contains(x, y)) choose(kit - 1);
        else if (nav(1).contains(x, y)) fullMode = true;
        else if (nav(2).contains(x, y)) choose(kit + 1);
        else if (Math.hypot(x - powerX(), y - POWER_Y) < 38) {
            power = !power;
            if (!power) { metro = false; removeCallbacks(click); }
            getContext().getSharedPreferences("alto", 0).edit().putBoolean("power", power).apply();
            if (!power) { lastPad = -1; java.util.Arrays.fill(history, 0); java.util.Arrays.fill(hit, 0); }
            performHapticFeedback(android.view.HapticFeedbackConstants.VIRTUAL_KEY);
        } else if (gearBox().contains(x, y)) onSettings.run();
        else if (power && Math.abs(x - m) < h && y > 90 && y < 282) {
            if (y < 118 && x > m) { metro = !metro; removeCallbacks(click); if (metro) click.run(); }
            else if (y > 118 && y < 155) picker = true;
            else if (y > 222) onConnect.run();
        } else for (int i = 0; i < MENU.length; i++) if (key(i).contains(x, y)) {
            if (i == 1) picker = true;
            else if (!power) Toast.makeText(getContext(), "Nyalakan power dulu", Toast.LENGTH_SHORT).show();
            else if (i == 0) fullMode = true;
            else if (i == 2) sheet = 1;
            else if (i == 3) sheet = 3;
            else if (i == 4) { sheet = 4; midi.refresh(); midi.openIfNeeded(); }
        }
        invalidate();
    }
}
