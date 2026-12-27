package com.altomedia.altodrum;

import android.media.*;
import java.util.*;
import java.util.concurrent.ConcurrentLinkedQueue;

/** Sound engine: suara drum disintesis per kit, dicampur di satu thread. */
final class Audio implements Runnable {
    static final int CLICK = 12;
    final int rate = AudioTrack.getNativeOutputSampleRate(AudioManager.STREAM_MUSIC);
    int frames = 256;
    float[] knob;                                  // master, drum, reverb, delay
    final float[] mix = new float[12];
    private final ConcurrentLinkedQueue<float[]> queue = new ConcurrentLinkedQueue<>();
    private volatile float[][] bank;
    private volatile int gen;                       // penjaga agar kit yang terakhir dipilih menang
    private volatile boolean running;
    private Thread thread;

    android.content.res.AssetManager assets;

    /** WAV mono 16-bit 44,1 kHz (header 44 byte), disetel nadanya dan dipendekkan. */
    private float[] sample(String name, float tune, float len) {
        try (java.io.InputStream in = assets.open("drum/" + name + ".wav")) {
            java.io.ByteArrayOutputStream all = new java.io.ByteArrayOutputStream();
            byte[] tmp = new byte[8192];
            for (int n; (n = in.read(tmp)) > 0; ) all.write(tmp, 0, n);
            byte[] d = all.toByteArray();
            int count = (d.length - 44) / 2;
            double step = 44100.0 * tune / rate;
            float[] o = new float[(int) ((count - 1) / step * Math.min(1, len))];
            for (int i = 0; i < o.length; i++) {
                double p = i * step;
                int j = (int) p, a = 44 + 2 * j;
                float x = (short) ((d[a] & 255) | (d[a + 1] << 8)), y = (short) ((d[a + 2] & 255) | (d[a + 3] << 8));
                float fade = Math.min(1, (o.length - i) / (o.length * .2f));
                o[i] = (float) ((x + (y - x) * (p - j)) / 32768 * fade);
            }
            return o;
        } catch (java.io.IOException e) {
            return new float[0];
        }
    }

    Audio() { Arrays.fill(mix, .8f); }

    void kit(final int k) {
        final int g = ++gen;
        new Thread(() -> {
            float[][] b = build(k);
            if (g == gen) bank = b;                 // abaikan hasil build yang sudah usang
        }, "kit-build").start();
    }

    void play(int pad, int velocity) {
        float g = (float) Math.pow(velocity / 127f, 1.5);
        queue.add(new float[]{pad, g * (pad == CLICK ? 1 : mix[pad]), 0});
    }

    private float[][] build(int k) {
        float tune = new float[]{1, .9f, .8f, 1.15f, 1.08f, 1.22f, 1, 1.3f, 1.12f, .96f}[k];
        float len = new float[]{1, 1.15f, 1.3f, .85f, .9f, .75f, .8f, .95f, .9f, 1.1f}[k];
        float[][] b = new float[13][];
        b[0] = tone(55 * tune, 120, .35f * len, .05f);
        b[1] = tone(185 * tune, 60, .22f * len, k == 6 ? .9f : .7f);
        b[2] = tone(220 * tune, 70, .35f * len, .08f);
        b[3] = tone(170 * tune, 55, .4f * len, .08f);
        b[4] = tone(135 * tune, 45, .45f * len, .08f);
        b[5] = tone(95 * tune, 30, .6f * len, .1f);
        b[6] = metal(.07f, tune); b[7] = metal(.5f * len, tune);
        b[8] = metal(1.6f * len, tune * .9f); b[9] = metal(1.8f * len, tune * 1.25f);
        b[10] = metal(1.4f * len, tune * .75f); b[11] = metal(.6f * len, tune * 1.5f);
        b[CLICK] = tone(1500, 0, .04f, 0);
        if (k != 6) {                              // kit Electronic tetap sintesis
            String[] file = {"kick", "snare", "htom", "htom", "ltom", "ltom", "hhc", "hho", "crash", "ride", "crash2", "crash"};
            float[] pitch = {1, 1, 1.12f, .94f, 1.08f, .9f, 1, 1, 1, 1, 1, 1.5f};
            for (int i = 0; i < 12; i++) b[i] = sample(file[i], pitch[i] * tune, len);
        }
        return b;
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
        out.play();
        float[] k = knob == null ? new float[]{.82f, .9f, .35f, .4f} : knob;
        short[] buf = new short[frames];
        List<float[]> voices = new ArrayList<>();
        float[][] combs = new float[4][], echo = {new float[rate / 4]};
        int[] len = {1557, 1617, 1491, 1422};
        for (int c = 0; c < 4; c++) combs[c] = new float[len[c]];
        int n = 0;
        while (running) {
            float[][] b = bank;
            for (float[] v; (v = queue.poll()) != null; ) {
                if (v[0] == 6) for (Iterator<float[]> it = voices.iterator(); it.hasNext(); ) if (it.next()[0] == 7) it.remove();
                voices.add(v);
                if (voices.size() > 32) voices.remove(0);
            }
            for (int i = 0; i < frames; i++, n++) {
                float dry = 0, click = 0;
                for (int j = voices.size() - 1; j >= 0; j--) {
                    float[] v = voices.get(j);
                    float[] s = b == null ? null : b[(int) v[0]];
                    if (s == null || v[2] >= s.length) { voices.remove(j); continue; }
                    float x = s[(int) v[2]++] * v[1];
                    if (v[0] == CLICK) click += x; else dry += x;
                }
                dry *= k[1];
                float wet = 0;
                for (float[] c : combs) { int p = n % c.length; wet += c[p]; c[p] = dry * .25f + c[p] * .8f; }
                int e = n % echo[0].length;
                float d = echo[0][e];
                echo[0][e] = dry + d * .4f;
                float y = (dry + wet * k[2] * .6f + d * k[3] * .5f + click * .5f) * k[0];
                buf[i] = (short) (32000 * y / (1 + Math.abs(y) * .4f) / 1.2f * (Math.abs(y) > 2 ? 2 / Math.abs(y) : 1));
                if (n == Integer.MAX_VALUE - 1) n = 0;
            }
            if (out.write(buf, 0, frames) < 0) break;
        }
        out.release();
    }
}
