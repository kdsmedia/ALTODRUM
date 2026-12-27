package com.altomedia.altodrum;

/** Pembaca paket protokol v1 (lihat protocol/README.md); tahan byte hilang atau rusak. */
public final class PacketParser {
    public interface Listener { void onPacket(int type, int sensor, int peak, long timeUs, int seq); }
    private final byte[] f = new byte[12];
    private int n;

    public void feed(byte[] data, int len, Listener out) {
        for (int i = 0; i < len; i++) {
            f[n++] = data[i];
            while (n > 0 && ((f[0] & 0xFF) != 0xA5 || (n == 12 && !valid()))) drop();
            if (n == 12) {
                long t = 0;
                for (int k = 6; k < 10; k++) t = (t << 8) | (f[k] & 0xFF);
                out.onPacket(f[2], f[3], ((f[4] & 0xFF) << 8) | (f[5] & 0xFF), t, f[10] & 0xFF);
                n = 0;
            }
        }
    }
    private void drop() { System.arraycopy(f, 1, f, 0, --n); }
    private boolean valid() {
        return f[1] == 1 && (f[2] == 1 || f[2] == 2) && f[3] >= 0 && f[3] < 10 && crc8(f, 1, 10) == (f[11] & 0xFF);
    }
    static int crc8(byte[] d, int from, int len) {
        int c = 0;
        for (int i = from; i < from + len; i++) {
            c ^= d[i] & 0xFF;
            for (int b = 0; b < 8; b++) c = ((c & 0x80) != 0 ? (c << 1) ^ 0x07 : c << 1) & 0xFF;
        }
        return c;
    }
}
