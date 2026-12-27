package com.altomedia.altodrum;
import static org.junit.Assert.assertEquals;
import org.junit.Test;

public class CoreTest {
    @Test public void parserSkipsGarbageAndHandlesSplit() {
        byte[] f = {(byte) 0xA5, 1, 1, 9, 0x0F, (byte) 0xFF, 0, 0, 0, 5, 7, 0};
        f[11] = (byte) PacketParser.crc8(f, 1, 10);
        byte[] bad = f.clone(); bad[5] = 0;
        final int[] got = {0, 0};
        PacketParser p = new PacketParser();
        PacketParser.Listener l = (type, s, peak, t, seq) -> { got[0]++; got[1] = peak; };
        p.feed(new byte[] {1, (byte) 0xA5, 2}, 3, l);
        p.feed(bad, 12, l);
        for (byte b : f) p.feed(new byte[] {b}, 1, l);
        assertEquals(1, got[0]);
        assertEquals(4095, got[1]);
    }
    @Test public void velocityStaysInRange() {
        assertEquals(1, Velocity.map(0, 120, 4095, 1));
        assertEquals(127, Velocity.map(5000, 120, 4095, 1));
    }
}
