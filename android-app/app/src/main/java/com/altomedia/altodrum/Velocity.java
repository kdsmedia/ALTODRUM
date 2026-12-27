package com.altomedia.altodrum;

public final class Velocity {
    private Velocity() {}
    /** curve: 1 = linear, di bawah 1 = lunak (lebih mudah keras), di atas 1 = keras. */
    public static int map(int peak, int threshold, int max, double curve) {
        double x = (peak - threshold) / (double) Math.max(1, max - threshold);
        x = Math.min(1, Math.max(0, x));
        return 1 + (int) Math.round(126 * Math.pow(x, curve));
    }
}
