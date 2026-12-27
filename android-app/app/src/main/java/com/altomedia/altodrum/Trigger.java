package com.altomedia.altodrum;

/**
 * Pemrosesan trigger dan pemetaan velocity per pad (brief bagian 10).
 * Kelas ini murni logika agar dapat diuji tanpa Android.
 *
 * Alur: peak ADC -> threshold -> sensitivity -> velocity curve -> velocity 1..127.
 */
public final class Trigger {
    public static final int PADS = 12;

    /** Nilai bawaan yang aman; disetel ulang dari pengukuran pad asli. */
    public static final int DEF_THRESHOLD = 120;
    public static final int DEF_CEILING = 4095;
    public static final float DEF_SENSITIVITY = 1f;
    public static final float DEF_CURVE = 1f;

    public static final class Pad {
        public int threshold = DEF_THRESHOLD;   // peak ADC minimum; di bawahnya dianggap tidak dipukul
        public int ceiling = DEF_CEILING;       // peak ADC yang dianggap pukulan terkeras
        public float sensitivity = DEF_SENSITIVITY;  // penguatan sebelum kurva (0,2 - 2,0)
        public float curve = DEF_CURVE;         // <1 lunak, >1 keras
        public int minVelocity = 1;
        public int maxVelocity = 127;

        public void reset() {
            threshold = DEF_THRESHOLD;
            ceiling = DEF_CEILING;
            sensitivity = DEF_SENSITIVITY;
            curve = DEF_CURVE;
            minVelocity = 1;
            maxVelocity = 127;
        }
    }

    private final Pad[] pads = new Pad[PADS];

    public Trigger() {
        for (int i = 0; i < PADS; i++) pads[i] = new Pad();
    }

    public Pad pad(int i) {
        return pads[Math.max(0, Math.min(PADS - 1, i))];
    }

    /** 0 berarti tidak ada pukulan (peak di bawah threshold); selain itu 1..127. */
    public int velocity(int i, int peak) {
        Pad p = pad(i);
        if (peak < p.threshold) return 0;
        double x = (peak - p.threshold) / (double) Math.max(1, p.ceiling - p.threshold);
        x = clamp01(x * p.sensitivity);
        double shaped = Math.pow(clamp01(x), Math.max(.1f, p.curve));
        int lo = clamp(p.minVelocity, 1, 127);
        int hi = clamp(p.maxVelocity, lo, 127);
        return lo + (int) Math.round((hi - lo) * shaped);
    }

    public void reset() {
        for (Pad p : pads) p.reset();
    }

    private static double clamp01(double v) { return v < 0 ? 0 : v > 1 ? 1 : v; }
    private static int clamp(int v, int lo, int hi) { return v < lo ? lo : v > hi ? hi : v; }
}
