package com.altomedia.altodrum;

import android.media.*;
import java.util.*;
import java.util.concurrent.ConcurrentLinkedQueue;

/** Sound engine: sampel & sintesis drum dicampur di satu thread. Tiap pad punya 3 varian (velocity + round-robin). */
final class Audio implements Runnable {
    static final int CLICK = 12;
    final int rate = AudioTrack.getNativeOutputSampleRate(AudioManager.STREAM_MUSIC);
    int frames = 192;
    float[] knob;                                  // master, drum, reverb, delay
    final float[] mix = new float[12];
    private final ConcurrentLinkedQueue<float[]> queue = new ConcurrentLinkedQueue<>();
    private volatile float[][][] bank;              // bank[pad][varian][sampel]
    private volatile int gen;                       // penjaga agar kit yang terakhir dipilih menang
    private volatile boolean running;
    private Thread thread;
    private int rr[] = new int[16];                // round-robin per pad (jika ada varian)

    android.content.res.AssetManager assets;

    /** Baca WAV (PCM 8/16/24-bit atau float32, mono/stereo), resample ke rate + tuning. */
    private float[] sample(String name, float tune, float len) {
        try (java.io.InputStream in = assets.open("drum/" + name + ".wav")) {
            java.io.ByteArrayOutputStream all = new java.io.ByteArrayOutputStream();
            byte[] tmp = new byte[8192];
            for (int n; (n = in.read(tmp)) > 0; ) all.write(tmp, 0, n);
            return decodeWav(all.toByteArray(), rate, tune, len);
        } catch (java.io.IOException e) {
            return new float[0];
        }
    }

    /** Dekode WAV lalu ubah ke mono pada `outRate` dengan faktor nada `tune`. */
    static float[] decodeWav(byte[] d, int outRate, float tune, float len) {
        if (d.length < 44 || d[0] != 'R' || d[1] != 'I' || d[2] != 'F' || d[3] != 'F') return new float[0];
        int fmt = -1, ch = 1, fileRate = 44100, bits = 16, dataOff = -1, dataLen = 0;
        for (int i = 12; i + 8 <= d.length; ) {
            int sz = (d[i + 4] & 255) | ((d[i + 5] & 255) << 8) | ((d[i + 6] & 255) << 16) | ((d[i + 7] & 255) << 24);
            if (sz < 0) break;
            int body = i + 8;
            if (d[i] == 'f' && d[i + 1] == 'm' && d[i + 2] == 't' && d[i + 3] == ' ') {
                fmt = (d[body] & 255) | ((d[body + 1] & 255) << 8);
                ch = (d[body + 2] & 255) | ((d[body + 3] & 255) << 8);
                fileRate = (d[body + 4] & 255) | ((d[body + 5] & 255) << 8) | ((d[body + 6] & 255) << 16) | ((d[body + 7] & 255) << 24);
                bits = (d[body + 14] & 255) | ((d[body + 15] & 255) << 8);
            } else if (d[i] == 'd' && d[i + 1] == 'a' && d[i + 2] == 't' && d[i + 3] == 'a') {
                dataOff = body;
                dataLen = Math.min(sz, d.length - body);
            }
            i = body + sz + (sz & 1);
        }
        int bytes = bits / 8;
        if (fmt < 0 || dataOff < 0 || ch < 1 || fileRate < 1 || bytes < 1) return new float[0];
        int frames = dataLen / (ch * bytes);
        if (frames < 2) return new float[0];
        double step = (double) fileRate * tune / outRate;
        int outLen = (int) ((frames - 1) / step * Math.min(1f, len));
        if (outLen < 1) outLen = 1;
        float[] o = new float[outLen];
        for (int k = 0; k < outLen; k++) {
            double p = k * step;
            int j = Math.min((int) p, frames - 1), j2 = Math.min(j + 1, frames - 1);
            float a = mixFrame(d, dataOff, j, ch, bytes, fmt, bits);
            float b = mixFrame(d, dataOff, j2, ch, bytes, fmt, bits);
            float fade = Math.min(1f, (outLen - k) / (outLen * .2f));
            o[k] = (a + (b - a) * (float) (p - j)) * fade;
        }
        return o;
    }

    private static float mixFrame(byte[] d, int base, int frame, int ch, int bytes, int fmt, int bits) {
        int off = base + frame * ch * bytes;
        float sum = 0;
        for (int c = 0; c < ch; c++) sum += sampleAt(d, off + c * bytes, fmt, bits);
        return sum / ch;
    }

    private static float sampleAt(byte[] d, int o, int fmt, int bits) {
        if (fmt == 3 && bits == 32) {
            return Float.intBitsToFloat((d[o] & 255) | ((d[o + 1] & 255) << 8) | ((d[o + 2] & 255) << 16) | ((d[o + 3] & 255) << 24));
        }
        if (bits == 16) return (short) ((d[o] & 255) | (d[o + 1] << 8)) / 32768f;
        if (bits == 24) {
            int v = (d[o] & 255) | ((d[o + 1] & 255) << 8) | ((d[o + 2] & 255) << 16);
            if ((v & 0x800000) != 0) v |= 0xFF000000;
            return v / 8388608f;
        }
        if (bits == 8) return ((d[o] & 255) - 128) / 128f;
        if (bits == 32) return ((d[o] & 255) | ((d[o + 1] & 255) << 8) | ((d[o + 2] & 255) << 16) | ((d[o + 3] & 255) << 24)) / 2147483648f;
        return 0;
    }

    Audio() { Arrays.fill(mix, .8f); }

    void kit(final int k) {
        final int g = ++gen;
        new Thread(() -> {
            float[][][] b = build(k);
            if (g == gen) bank = b;                 // abaikan hasil build yang sudah usang
        }, "kit-build").start();
    }

    synchronized void play(int pad, int velocity) {
        float g = (float) Math.pow(velocity / 127f, 1.5);
        int var = 0;
        float[][][] b = bank;
        if (b != null && pad >= 0 && pad < b.length && b[pad] != null && b[pad].length > 1) {
            int cnt = b[pad].length;
            int v = Math.max(1, Math.min(127, velocity));
            // velocity memilih lapisan (soft -> hard); round-robin di sekitar lapisan itu
            int base = (int) Math.round((v - 1) / 126.0 * (cnt - 1));
            int lo = Math.max(0, base - 1), hi = Math.min(cnt - 1, base + 1);
            var = lo + (rr[pad]++ % (hi - lo + 1));
        }
        queue.add(new float[]{pad, var, g * (pad == CLICK ? 1 : mix[pad]) * (pad == 0 ? 1.3f : 1f), 0});
    }

    /** Indeks 3 varian (urut soft->hard) untuk kit k, pad, dari pool berukuran n. */
    static int[] picks(int k, int pad, int n) {
        int base = Math.min(k, n - 1);
        if (pad == 4) base = (base + n / 2) % n;                                  // TOM 3: mid tom lain
        if (pad == 10) base = (base + ((k == 1 || k == 2) ? n / 3 : n / 2)) % n;   // CRASH 2
        int[] idx = {base % n, (base + n / 3) % n, (base + 2 * n / 3) % n};
        Arrays.sort(idx);
        return idx;
    }

    private float[][][] build(int k) {
        float[][][] b = new float[13][][];
        b[CLICK] = new float[][]{tone(1500, 0, .04f, 0)};
        if (k == 6) {                              // kit Electronic tetap sintesis
            float tune = new float[]{1, .9f, .8f, 1.15f, 1.08f, 1.22f, 1, 1.3f, 1.12f, .96f}[k];
            float len = new float[]{1, 1.15f, 1.3f, .85f, .9f, .75f, .8f, .95f, .9f, 1.1f}[k];
            b[0] = new float[][]{kick(tone(55 * tune, 120, .35f * len, .05f))};
            b[1] = new float[][]{tone(185 * tune, 60, .22f * len, .9f)};
            b[2] = new float[][]{tone(220 * tune, 70, .35f * len, .08f)};
            b[3] = new float[][]{tone(170 * tune, 55, .4f * len, .08f)};
            b[4] = new float[][]{tone(135 * tune, 45, .45f * len, .08f)};
            b[5] = new float[][]{tone(95 * tune, 30, .6f * len, .1f)};
            b[6] = new float[][]{metal(.07f, tune)};
            b[7] = new float[][]{metal(.5f * len, tune)};
            b[8] = new float[][]{metal(1.6f * len, tune * .9f)};
            b[9] = new float[][]{metal(1.8f * len, tune * 1.25f)};
            b[10] = new float[][]{metal(1.4f * len, tune * .75f)};
            b[11] = new float[][]{metal(.6f * len, tune * 1.5f)};
            return b;
        }
        // Kit akustik: 3 varian per pad dari pool sampel bersama (urut soft -> hard).
        String[] pool = {"kick", "snare", "tom1", "tom2", "tom2", "floor", "closehh", "openhh", "crash", "ride", "crash", "splash"};
        int[] count = {10, 16, 9, 10, 10, 8, 9, 6, 9, 12, 9, 9};
        float[] tune = {1, 1, 1, 1, .85f, 1, 1, 1, 1, 1, 1, 1};
        for (int pad = 0; pad < 12; pad++) {
            int n = count[pad];
            int[] idx = picks(k, pad, n);
            b[pad] = new float[][]{
                    sample("src/" + pool[pad] + "_" + (idx[0] + 1), tune[pad], 1f),
                    sample("src/" + pool[pad] + "_" + (idx[1] + 1), tune[pad], 1f),
                    sample("src/" + pool[pad] + "_" + (idx[2] + 1), tune[pad], 1f)};
            if (pad == 0) {
                for (int v = 0; v < b[0].length; v++) b[0][v] = kick(b[0][v]);
            }
        }
        return b;
    }

    /** Kick: band-pass sampel + sub-bass, body, punch, dan click pendek. */
    private float[] kick(float[] s) {
        if (s == null) s = new float[0];
        int n = Math.max(s.length, (int) (rate * .42f));
        float[] o = new float[n];
        float a300 = (float) (1 - Math.exp(-2 * Math.PI * 300 / rate));
        float a90 = (float) (1 - Math.exp(-2 * Math.PI * 90 / rate));
        float lp300 = 0, lp90 = 0;
        double sub = 0, body = 0, punch = 0, click = 0;
        for (int i = 0; i < n; i++) {
            float x = i < s.length ? s[i] : 0;
            lp300 += a300 * (x - lp300);
            lp90 += a90 * (x - lp90);
            float band = lp300 - lp90;
            float t = i / (float) rate;
            float subEnv = (float) Math.exp(-5 * t / .42f);
            float bodyEnv = (float) Math.exp(-7 * t / .25f);
            float punchEnv = (float) Math.exp(-10 * t / .12f);
            float clickEnv = (float) Math.exp(-t * 260);
            float subF = 48 + 42 * (float) Math.exp(-t * 30);
            float bodyF = 120 + 45 * (float) Math.exp(-t * 25);
            float punchF = 200 + 55 * (float) Math.exp(-t * 40);
            sub += 2 * Math.PI * subF / rate;
            body += 2 * Math.PI * bodyF / rate;
            punch += 2 * Math.PI * punchF / rate;
            click += 2 * Math.PI * 2400 / rate;
            o[i] = band * 1.5f
                    + subEnv * .10f * (float) Math.sin(sub)
                    + bodyEnv * 1.0f * (float) Math.sin(body)
                    + punchEnv * .60f * (float) Math.sin(punch)
                    + clickEnv * .15f * (float) Math.sin(click);
        }
        float peak = 0;
        for (float v : o) peak = Math.max(peak, Math.abs(v));
        if (peak > 0) for (int i = 0; i < n; i++) o[i] *= .95f / peak;
        return o;
    }

    /** Badan drum: sinus yang nadanya turun, ditambah derau. */
    private float[] tone(float hz, float bend, float sec, float noise) {
        float[] o = new float[(int) (rate * sec)];
        Random r = new Random(1);
        double ph = 0;
        for (int i = 0; i < o.length; i++) {
            float t = i / (float) rate, env = (float) Math.exp(-5 * t / sec);
            ph += 2 * Math.PI * (hz + bend * Math.exp(-t * 35)) / rate;
            o[i] = env * ((1 - noise) * (float) Math.sin(ph) + noise * (r.nextFloat() * 2 - 1) * .7f);
        }
        return o;
    }

    /** Simbal: derau high-pass dan gelombang kotak tak selaras. */
    private float[] metal(float sec, float tune) {
        float[] o = new float[(int) (rate * sec)];
        Random r = new Random(2);
        float last = 0;
        float[] f = {3127, 4211, 5393, 6571, 8017};
        for (int i = 0; i < o.length; i++) {
            float x = (r.nextFloat() * 2 - 1) * .7f;
            for (float hz : f) x += ((i * hz * tune / rate) % 1 < .5f ? .12f : -.12f);
            o[i] = (x - last) * .3f * (float) Math.exp(-5.0 * i / o.length);
            last = x;
        }
        return o;
    }

    void start() {
        if (running) return;
        running = true;
        thread = new Thread(this, "audio");
        thread.start();
    }

    void stop() {
        running = false;
        try { if (thread != null) thread.join(300); } catch (InterruptedException ignored) { }
        queue.clear();
    }

    @Override public void run() {
        android.os.Process.setThreadPriority(android.os.Process.THREAD_PRIORITY_URGENT_AUDIO);
        int min = AudioTrack.getMinBufferSize(rate, AudioFormat.CHANNEL_OUT_MONO, AudioFormat.ENCODING_PCM_16BIT);
        AudioTrack out;
        try {
            out = new AudioTrack.Builder()
                    .setAudioAttributes(new AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_GAME).build())
                    .setAudioFormat(new AudioFormat.Builder().setSampleRate(rate).setEncoding(AudioFormat.ENCODING_PCM_16BIT)
                            .setChannelMask(AudioFormat.CHANNEL_OUT_MONO).build())
                    .setBufferSizeInBytes(Math.max(min, frames * 4))
                    .setPerformanceMode(AudioTrack.PERFORMANCE_MODE_LOW_LATENCY).build();
        } catch (Exception e) {
            running = false;
            return;
        }
        if (out.getState() != AudioTrack.STATE_INITIALIZED) {
            out.release();
            running = false;
            return;
        }
        float[] k = knob == null ? new float[]{.82f, .9f, .35f, .4f} : knob;
        short[] buf = new short[frames];
        List<float[]> voices = new ArrayList<>();
        float[][] combs = new float[4][], echo = {new float[rate / 4]};
        int[] len = {1557, 1617, 1491, 1422};
        for (int c = 0; c < 4; c++) combs[c] = new float[len[c]];
        int n = 0;
        try {
        out.play();
        while (running) {
            float[][][] b = bank;
            for (float[] v; (v = queue.poll()) != null; ) {
                if (v[0] == 6) for (Iterator<float[]> it = voices.iterator(); it.hasNext(); ) if (it.next()[0] == 7) it.remove();
                voices.add(v);
                if (voices.size() > 32) voices.remove(0);
            }
            for (int i = 0; i < frames; i++, n++) {
                float dry = 0, click = 0;
                for (int j = voices.size() - 1; j >= 0; j--) {
                    float[] v = voices.get(j);
                    float[] s = b == null ? null : b[(int) v[0]][(int) v[1]];
                    if (s == null || v[3] >= s.length) { voices.remove(j); continue; }
                    float x = s[(int) v[3]++] * v[2];
                    if (v[0] == CLICK) click += x; else dry += x;
                }
                dry *= k[1];
                float wet = 0;
                for (float[] c : combs) { int p = n % c.length; wet += c[p]; c[p] = dry * .25f + c[p] * .8f; }
                int e = n % echo[0].length;
                float d = echo[0][e];
                echo[0][e] = dry + d * .4f;
                float y = (dry + wet * k[2] * .6f + d * k[3] * .5f + click * .5f) * k[0];
                // Makeup gain + soft limiter: raw samples are low level, but
                // tanh keeps peaks below full scale without hard clipping.
                float mixOut = (float) Math.tanh(y * 4f) * .95f;
                buf[i] = (short) (32000 * mixOut);
                if (n == Integer.MAX_VALUE - 1) n = 0;
            }
            if (out.write(buf, 0, frames) < 0) break;
        }
        } catch (Exception ignored) {
        } finally {
            running = false;
            try { out.release(); } catch (Exception ignored) { }
        }
    }
}
