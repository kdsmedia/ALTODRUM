package com.altomedia.altodrum;
import static org.junit.Assert.assertArrayEquals;
import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertTrue;
import org.junit.Test;

public class CoreTest {
    private static byte[] frame(int type, int sensor, int peak) {
        byte[] f = {(byte) 0xA5, 1, (byte) type, (byte) sensor, (byte) (peak >> 8), (byte) peak, 0, 0, 0, 5, 7, 0};
        f[11] = (byte) PacketParser.crc8(f, 1, 10);
        return f;
    }

    @Test public void parserSkipsGarbageAndHandlesSplit() {
        byte[] f = frame(1, 9, 4095);
        byte[] bad = f.clone();
        bad[5] = 0;
        final int[] got = {0, 0};
        PacketParser p = new PacketParser();
        PacketParser.Listener l = (type, s, peak, t, seq) -> { got[0]++; got[1] = peak; };
        p.feed(new byte[] {1, (byte) 0xA5, 2}, 3, l);
        p.feed(bad, 12, l);
        for (byte b : f) p.feed(new byte[] {b}, 1, l);
        assertEquals(1, got[0]);
        assertEquals(4095, got[1]);
    }

    @Test public void parserReportsStatusPacket() {
        final int[] type = {-1};
        PacketParser p = new PacketParser();
        p.feed(frame(2, 0, 2), 12, (t, s, peak, ts, seq) -> type[0] = t);
        assertEquals(2, type[0]);
    }

    @Test public void velocityThresholdsAndRange() {
        Trigger t = new Trigger();
        assertEquals(0, t.velocity(0, 0));
        assertEquals(0, t.velocity(0, Trigger.DEF_THRESHOLD - 1));
        assertEquals(127, t.velocity(0, 4095));
        assertEquals(127, t.velocity(0, 5000));   // di atas ceiling tetap 127
    }

    @Test public void velocityIsMonotonic() {
        Trigger t = new Trigger();
        int a = t.velocity(0, 500), b = t.velocity(0, 2000), c = t.velocity(0, 4000);
        assertTrue(a > 0 && a < b && b < c);
    }

    @Test public void sensitivityRaisesVelocity() {
        Trigger t = new Trigger();
        Trigger.Pad p = t.pad(3);
        p.sensitivity = 2f;
        int hard = t.velocity(3, 1000);
        p.sensitivity = .5f;
        int soft = t.velocity(3, 1000);
        assertTrue(hard > soft);
    }

    @Test public void curveShapesVelocity() {
        Trigger t = new Trigger();
        Trigger.Pad p = t.pad(5);
        p.curve = 2f;                             // keras: pukulan sedang dibaca lebih pelan
        int hard = t.velocity(5, 1500);
        p.curve = .5f;                            // lunak: pukulan sedang dibaca lebih keras
        int soft = t.velocity(5, 1500);
        assertTrue(soft > hard);
    }

    @Test public void minMaxVelocityRespected() {
        Trigger t = new Trigger();
        Trigger.Pad p = t.pad(2);
        p.minVelocity = 20;
        p.maxVelocity = 100;
        assertEquals(20, t.velocity(2, Trigger.DEF_THRESHOLD));
        assertEquals(100, t.velocity(2, 4095));
    }

    @Test public void resetRestoresDefaults() {
        Trigger t = new Trigger();
        Trigger.Pad p = t.pad(0);
        p.sensitivity = 2f;
        p.curve = 2f;
        p.threshold = 500;
        t.reset();
        assertEquals(Trigger.DEF_SENSITIVITY, t.pad(0).sensitivity, 1e-6);
        assertEquals(Trigger.DEF_CURVE, t.pad(0).curve, 1e-6);
        assertEquals(Trigger.DEF_THRESHOLD, t.pad(0).threshold);
    }

    private static void ascii(java.io.ByteArrayOutputStream o, String s) {
        for (int i = 0; i < s.length(); i++) o.write(s.charAt(i));
    }

    private static void le(java.io.ByteArrayOutputStream o, int v, int n) {
        for (int i = 0; i < n; i++) o.write((v >> (8 * i)) & 255);
    }

    private static byte[] wav(int fmt, int ch, int rate, int bits, byte[] data) {
        int ba = ch * bits / 8;
        java.io.ByteArrayOutputStream o = new java.io.ByteArrayOutputStream();
        ascii(o, "RIFF");
        le(o, 36 + data.length, 4);
        ascii(o, "WAVE");
        ascii(o, "fmt ");
        le(o, 16, 4);
        le(o, fmt, 2);
        le(o, ch, 2);
        le(o, rate, 4);
        le(o, rate * ba, 4);
        le(o, ba, 2);
        le(o, bits, 2);
        ascii(o, "data");
        le(o, data.length, 4);
        o.write(data, 0, data.length);
        return o.toByteArray();
    }

    @Test public void variantsAreDistinctSortedAndInRange() {
        int[] count = {10, 16, 9, 10, 10, 8, 9, 6, 9, 12, 9, 9};
        for (int k : new int[] {0, 1, 2, 3, 4, 5, 7, 8, 9}) {
            for (int pad = 0; pad < 12; pad++) {
                int[] p = Audio.picks(k, pad, count[pad]);
                assertEquals(3, p.length);
                assertTrue(p[0] >= 0 && p[2] < count[pad]);
                assertTrue(p[0] < p[1] && p[1] < p[2]);
            }
        }
    }

    @Test public void crash2UsesDifferentVariantsThanCrash() {
        int[] a = Audio.picks(0, 8, 9), b = Audio.picks(0, 10, 9);
        assertTrue(a[0] != b[0] || a[1] != b[1] || a[2] != b[2]);
    }

    @Test public void tom3DiffersFromTom2() {
        assertTrue(Audio.picks(3, 4, 10)[0] != Audio.picks(3, 3, 10)[0]);
    }

    @Test public void midiDefaultsAndNoteNames() {
        assertEquals(12, MidiStudio.DEFAULT_NOTES.length);
        assertEquals(36, MidiStudio.DEFAULT_NOTES[0]);      // kick
        assertEquals(38, MidiStudio.DEFAULT_NOTES[1]);      // snare
        assertEquals(42, MidiStudio.DEFAULT_NOTES[6]);      // closed hi-hat
        assertEquals("C2", MidiStudio.noteName(36));
        assertEquals("C#2", MidiStudio.noteName(37));
        assertEquals("G9", MidiStudio.noteName(127));
        assertEquals("G9", MidiStudio.noteName(130));       // di-clamp
    }

    @Test public void midiMessageBytes() {
        assertArrayEquals(new byte[]{(byte) 0x99, 36, 100}, MidiStudio.noteOn(9, 36, 100));   // kanal 10
        assertArrayEquals(new byte[]{(byte) 0x89, 36, 0}, MidiStudio.noteOff(9, 36));
        assertArrayEquals(new byte[]{(byte) 0x99, 36, 127}, MidiStudio.noteOn(9, 36, 200));  // clamp
        assertArrayEquals(new byte[]{(byte) 0x90, 0, 1}, MidiStudio.noteOn(0, 128, 0));      // clamp
    }

    @Test public void midiCurveAndProgramChange() {
        assertEquals(64, MidiStudio.curveVelocity(64, 1f));
        assertTrue(MidiStudio.curveVelocity(64, 2f) < 64);
        assertTrue(MidiStudio.curveVelocity(64, .5f) > 64);
        assertEquals(1, MidiStudio.curveVelocity(1, 2f));
        assertEquals(127, MidiStudio.curveVelocity(127, 2f));
        assertArrayEquals(new byte[]{(byte) 0xC9, 3}, MidiStudio.programChangeMsg(9, 3));
    }

    @Test public void decodeWavPcm16Mono() {
        short[] v = {0, 1000, -1000, 16384, -16384};
        byte[] data = new byte[v.length * 2];
        for (int i = 0; i < v.length; i++) {
            data[2 * i] = (byte) v[i];
            data[2 * i + 1] = (byte) (v[i] >> 8);
        }
        float[] o = Audio.decodeWav(wav(1, 1, 44100, 16, data), 44100, 1f, 1f);
        assertEquals(4, o.length);
        assertEquals(0, o[0], 1e-4);
        assertEquals(1000 / 32768f, o[1], 1e-4);
        assertEquals(16384 / 32768f, o[3], 1e-4);
    }

    @Test public void decodeWavFloat32StereoDownmix() {
        float[] l = {0.5f, -0.5f, 0.25f};
        byte[] data = new byte[l.length * 2 * 4];
        for (int i = 0; i < l.length; i++) {
            for (int c = 0; c < 2; c++) {
                int bits = Float.floatToIntBits(c == 0 ? l[i] : 0.5f * l[i]);
                for (int b = 0; b < 4; b++) data[(i * 2 + c) * 4 + b] = (byte) (bits >> (8 * b));
            }
        }
        float[] o = Audio.decodeWav(wav(3, 2, 44100, 32, data), 44100, 1f, 1f);
        assertEquals(2, o.length);
        assertEquals(0.375f, o[0], 1e-4);   // rata-rata L,R
        assertEquals(-0.375f, o[1], 1e-4);
    }

    @Test public void decodeWavPitchDoublesSpeed() {
        short[] v = {0, 1000, 2000, 3000, 4000};
        byte[] data = new byte[v.length * 2];
        for (int i = 0; i < v.length; i++) {
            data[2 * i] = (byte) v[i];
            data[2 * i + 1] = (byte) (v[i] >> 8);
        }
        float[] o = Audio.decodeWav(wav(1, 1, 44100, 16, data), 44100, 2f, 1f);
        assertEquals(2, o.length);
    }
}
