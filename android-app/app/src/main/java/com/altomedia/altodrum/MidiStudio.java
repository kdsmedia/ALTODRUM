package com.altomedia.altodrum;

import android.content.Context;
import android.content.SharedPreferences;
import android.content.pm.PackageManager;
import android.media.midi.*;
import android.os.Handler;
import android.os.Looper;

import java.util.ArrayList;

/** MIDI Studio: kirim note ke perangkat MIDI (USB/virtual), terima note, learn, panic. */
final class MidiStudio {
    interface Listener {
        void onMidiIn(int pad, int velocity);
        void onMidiLearn(int pad, int note);
        void onMidiChanged();
    }

    static final String[] PAD_NAMES = {"KICK", "SNARE", "TOM 1", "TOM 2", "TOM 3", "FLOOR TOM",
            "CLOSE HH", "OPEN HH", "CRASH", "RIDE", "CRASH 2", "SPLASH"};
    /** General MIDI drum map. */
    static final int[] DEFAULT_NOTES = {36, 38, 50, 48, 45, 43, 42, 46, 49, 51, 57, 55};

    private final Context ctx;
    private final Handler h = new Handler(Looper.getMainLooper());
    private final MidiManager mm;
    private final boolean supported;

    private MidiDeviceInfo[] devices = new MidiDeviceInfo[0];
    private MidiDevice device;
    private MidiInputPort out;
    private MidiOutputPort in;
    private int sel, selId = -1;
    private int gen;                       // buang hasil openDevice yang sudah usang
    private boolean started, learning;

    boolean outOn, inOn;
    int channel = 10;
    final int[] notes = DEFAULT_NOTES.clone();
    volatile int learnPad = -1;

    private volatile String status = "MIDI SIAP";
    private volatile int lastOut = -1, lastOutVel, lastIn = -1, lastInVel;
    private volatile int outCount, inCount;
    private volatile Listener listener;

    MidiStudio(Context c) {
        ctx = c;
        MidiManager m = null;
        boolean ok = false;
        try {
            m = (MidiManager) c.getSystemService(Context.MIDI_SERVICE);
            ok = m != null && c.getPackageManager().hasSystemFeature(PackageManager.FEATURE_MIDI);
        } catch (Throwable ignored) { }
        mm = m;
        supported = ok;
        load();
    }

    boolean supported() { return supported; }

    static String noteName(int n) {
        String[] names = {"C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"};
        n = Math.max(0, Math.min(127, n));
        return names[n % 12] + (n / 12 - 1);
    }

    String statusText() {
        String s = status == null ? "" : status;
        if (lastOut >= 0) s += "  •  OUT " + noteName(lastOut) + "(" + lastOut + ") v" + lastOutVel;
        if (lastIn >= 0) s += "  •  IN " + noteName(lastIn) + "(" + lastIn + ") v" + lastInVel;
        if (outCount + inCount > 0) s += "  •  " + outCount + "/" + inCount + " msg";
        return s;
    }

    String deviceLabel() {
        if (!supported) return "MIDI N/A";
        if (devices.length == 0) return "NO DEVICE";
        String n = name(devices[sel]);
        if (n.length() > 30) n = n.substring(0, 28) + "…";
        return (sel + 1) + "/" + devices.length + "  " + n;
    }

    private static String name(MidiDeviceInfo info) {
        try {
            String n = info.getProperties().getString(MidiDeviceInfo.PROPERTY_NAME);
            if (n != null && n.length() > 0) return n;
        } catch (Throwable ignored) { }
        return "MIDI " + info.getId();
    }

    private static int port(MidiDeviceInfo info, int type) {
        for (MidiDeviceInfo.PortInfo p : info.getPorts()) if (p.getType() == type) return p.getPortNumber();
        return -1;
    }

    // ---- lifecycle ----

    void start(Listener l) {
        listener = l;
        if (!supported) { status = "MIDI TIDAK DIDUKUNG PERANGKAT"; notifyUi(); return; }
        if (!started) {
            try { mm.registerDeviceCallback(callback, h); started = true; }
            catch (Throwable e) { status = "MIDI CALLBACK GAGAL"; }
        }
        refresh();
        openIfNeeded();
    }

    void stop() {
        closePorts();
        if (started) { try { mm.unregisterDeviceCallback(callback); } catch (Throwable ignored) { } started = false; }
        learnPad = -1;
    }

    void release() { stop(); listener = null; }

    // ---- devices ----

    void refresh() {
        if (!supported) { status = "MIDI TIDAK DIDUKUNG PERANGKAT"; notifyUi(); return; }
        try {
            ArrayList<MidiDeviceInfo> list = new ArrayList<>();
            for (MidiDeviceInfo i : mm.getDevices())
                if (i.getInputPortCount() + i.getOutputPortCount() > 0) list.add(i);
            devices = list.toArray(new MidiDeviceInfo[0]);
        } catch (Throwable e) {
            devices = new MidiDeviceInfo[0];
        }
        if (devices.length == 0) {
            sel = 0;
            status = "TIDAK ADA PERANGKAT MIDI";
            notifyUi();
            return;
        }
        int idx = -1;
        if (selId >= 0) for (int j = 0; j < devices.length; j++) if (devices[j].getId() == selId) idx = j;
        if (idx < 0) { idx = 0; selId = devices[0].getId(); save(); }
        sel = idx;
        if (device == null) status = "SIAP: " + name(devices[sel]);
        notifyUi();
    }

    void cycle(int dir) {
        if (devices.length == 0) refresh();
        if (devices.length == 0) return;
        sel = (sel + (dir >= 0 ? 1 : -1) + devices.length) % devices.length;
        selId = devices[sel].getId();
        save();
        closePorts();
        openIfNeeded();
        notifyUi();
    }

    void openIfNeeded() {
        if (!supported) return;
        if (!outOn && !inOn) { closePorts(); notifyUi(); return; }
        if (devices.length == 0) refresh();
        if (devices.length == 0) { closePorts(); status = "TIDAK ADA PERANGKAT MIDI"; notifyUi(); return; }
        final MidiDeviceInfo info = devices[sel];
        if (device != null && device.getInfo().getId() == info.getId()) { ensurePorts(info); notifyUi(); return; }
        closePorts();
        final int g = gen;
        status = "MEMBUKA " + name(info) + "..."; notifyUi();
        try {
            mm.openDevice(info, d -> {
                if (g != gen) { if (d != null) try { d.close(); } catch (Throwable ignored) { } return; }
                if (d == null) { status = "GAGAL MEMBUKA (izin USB?)"; notifyUi(); return; }
                device = d;
                selId = info.getId();
                save();
                ensurePorts(info);
                status = (out != null || in != null) ? "TERHUBUNG: " + name(info) : "PERANGKAT TANPA PORT";
                notifyUi();
            }, h);
        } catch (Throwable e) {
            status = "GAGAL MEMBUKA: " + e.getMessage();
            notifyUi();
        }
    }

    private void ensurePorts(MidiDeviceInfo info) {
        if (device == null) return;
        if (outOn && out == null && info.getInputPortCount() > 0) {
            int pn = port(info, MidiDeviceInfo.PortInfo.TYPE_INPUT);
            if (pn >= 0) try { out = device.openInputPort(pn); } catch (Throwable e) { status = "PORT OUT GAGAL"; }
        }
        if (!outOn) closeOut();
        if (inOn && in == null && info.getOutputPortCount() > 0) {
            int pn = port(info, MidiDeviceInfo.PortInfo.TYPE_OUTPUT);
            if (pn >= 0) try {
                in = device.openOutputPort(pn);
                if (in != null) in.connect(receiver);
            } catch (Throwable e) { status = "PORT IN GAGAL"; }
        }
        if (!inOn) closeIn();
    }

    private void closePorts() {
        gen++;
        closeIn();
        closeOut();
        if (device != null) { try { device.close(); } catch (Throwable ignored) { } device = null; }
    }

    private void closeOut() { if (out != null) { try { out.close(); } catch (Throwable ignored) { } out = null; } }
    private void closeIn() { if (in != null) { try { in.close(); } catch (Throwable ignored) { } in = null; } }

    private final MidiManager.DeviceCallback callback = new MidiManager.DeviceCallback() {
        @Override public void onDeviceAdded(MidiDeviceInfo info) { refresh(); openIfNeeded(); }
        @Override public void onDeviceRemoved(MidiDeviceInfo info) {
            if (device != null && device.getInfo().getId() == info.getId()) closePorts();
            refresh();
            openIfNeeded();
        }
    };

    // ---- settings ----

    void setOut(boolean b) {
        if (!supported) { status = "MIDI TIDAK DIDUKUNG PERANGKAT"; notifyUi(); return; }
        outOn = b;
        save();
        status = b ? "MIDI OUT AKTIF" : "MIDI OUT NONAKTIF";
        if (b) openIfNeeded();
        else { closeOut(); if (!inOn) closePorts(); }
        notifyUi();
    }

    void setIn(boolean b) {
        if (!supported) { status = "MIDI TIDAK DIDUKUNG PERANGKAT"; notifyUi(); return; }
        inOn = b;
        if (!b) { learnPad = -1; closeIn(); if (!outOn) closePorts(); }
        save();
        status = b ? "MIDI IN AKTIF" : "MIDI IN NONAKTIF";
        if (b) openIfNeeded();
        notifyUi();
    }

    void setChannel(int c) { channel = ((c - 1 + 16) % 16) + 1; save(); notifyUi(); }

    void setNote(int pad, int n) {
        if (pad < 0 || pad > 11) return;
        notes[pad] = ((n % 128) + 128) % 128;
        save();
        notifyUi();
    }

    void resetNotes() {
        System.arraycopy(DEFAULT_NOTES, 0, notes, 0, 12);
        save();
        notifyUi();
    }

    void learn(int pad) {
        if (pad < 0 || pad > 11) return;
        if (!inOn || in == null) { status = inOn ? "MIDI IN BELUM TERHUBUNG" : "AKTIFKAN MIDI IN UNTUK LEARN"; notifyUi(); return; }
        learnPad = pad;
        status = "LEARN " + PAD_NAMES[pad] + ": mainkan note dari controller";
        notifyUi();
    }

    void cancelLearn() { learnPad = -1; status = "LEARN DIBATALKAN"; notifyUi(); }

    // ---- send ----

    static byte[] noteOn(int ch, int note, int velocity) {
        return new byte[]{(byte) (0x90 | (ch & 15)), (byte) (note & 127), (byte) Math.max(1, Math.min(127, velocity))};
    }

    static byte[] noteOff(int ch, int note) {
        return new byte[]{(byte) (0x80 | (ch & 15)), (byte) (note & 127), 0};
    }

    void note(int pad, int velocity) {
        if (!outOn || out == null || pad < 0 || pad > 11) return;
        int ch = Math.max(1, Math.min(16, channel)) - 1;
        int n = notes[pad] & 127;
        int v = Math.max(1, Math.min(127, velocity));
        byte[] msg = noteOn(ch, n, v);
        try { out.send(msg, 0, 3); }
        catch (Throwable e) { status = "KIRIM GAGAL: " + e.getMessage(); notifyUi(); return; }
        lastOut = n; lastOutVel = v; outCount++;
        final int off = n, offCh = ch;
        h.postDelayed(() -> sendOff(offCh, off), 180);
        notifyUi();
    }

    private void sendOff(int ch, int n) {
        MidiInputPort o = out;
        if (o == null) return;
        byte[] msg = noteOff(ch, n);
        try { o.send(msg, 0, 3); } catch (Throwable ignored) { }
    }

    void panic() {
        MidiInputPort o = out;
        if (o == null) { status = "MIDI OUT BELUM AKTIF"; notifyUi(); return; }
        int ch = Math.max(1, Math.min(16, channel)) - 1;
        byte[][] msgs = {{(byte) (0xB0 | ch), 123, 0}, {(byte) (0xB0 | ch), 120, 0},
                {(byte) (0x80 | ch), 0, 0}};
        for (byte[] m : msgs) try { o.send(m, 0, 3); } catch (Throwable ignored) { }
        status = "ALL NOTES OFF";
        notifyUi();
    }

    // ---- receive ----

    private final MidiReceiver receiver = new MidiReceiver(256) {
        private int st, need, d1;

        @Override public void onSend(byte[] data, int off, int count, long ts) {
            for (int i = 0; i < count; i++) {
                int b = data[off + i] & 255;
                if (b >= 0xF8) continue;                  // realtime
                if (b >= 0x80) {
                    if (b < 0xF0) {
                        st = b;
                        int hi = b & 0xF0;
                        need = hi == 0xC0 || hi == 0xD0 ? 1 : 2;
                    } else { st = 0; need = 0; }
                    d1 = 0;
                    continue;
                }
                if (st == 0 || need == 0) continue;
                if (d1 == 0) {
                    d1 = b;
                    if (need == 1) { handle(st, d1, 0); d1 = 0; }
                } else {
                    handle(st, d1, b);
                    d1 = 0;
                }
            }
        }
    };

    private void handle(int status, int d1, int d2) {
        int type = status & 0xF0;
        if (type == 0x90 && d2 > 0) onNoteOn(d1, d2);
        else if (type == 0x80 || (type == 0x90 && d2 == 0)) onNoteOff(d1);
    }

    private void onNoteOn(int n, int v) {
        lastIn = n; lastInVel = v; inCount++;
        int lp = learnPad;
        if (lp >= 0) {
            learnPad = -1;
            notes[lp] = n & 127;
            save();
            status = "LEARN OK: " + PAD_NAMES[lp] + " = " + noteName(n) + "(" + n + ")";
            Listener l = listener;
            if (l != null) {
                final int p = lp;
                h.post(() -> { l.onMidiLearn(p, n); l.onMidiIn(p, v); });
            }
            notifyUi();
            return;
        }
        int pad = -1;
        for (int i = 0; i < 12; i++) if ((notes[i] & 127) == n) { pad = i; break; }
        status = pad >= 0 ? "IN " + noteName(n) + " → " + PAD_NAMES[pad] : "IN " + noteName(n) + " (tak dipetakan)";
        if (pad >= 0) {
            Listener l = listener;
            if (l != null) { final int p = pad, vel = v; h.post(() -> l.onMidiIn(p, vel)); }
        }
        notifyUi();
    }

    private void onNoteOff(int n) { }

    // ---- persistence ----

    private SharedPreferences prefs() { return ctx.getSharedPreferences("alto", 0); }

    private void load() {
        SharedPreferences p = prefs();
        outOn = p.getBoolean("midiOut", false);
        inOn = p.getBoolean("midiIn", false);
        channel = Math.max(1, Math.min(16, p.getInt("midiCh", 10)));
        selId = p.getInt("midiDevId", -1);
        for (int i = 0; i < 12; i++) notes[i] = Math.max(0, Math.min(127, p.getInt("midiNote" + i, DEFAULT_NOTES[i])));
    }

    void save() {
        SharedPreferences.Editor e = prefs().edit();
        e.putBoolean("midiOut", outOn);
        e.putBoolean("midiIn", inOn);
        e.putInt("midiCh", channel);
        e.putInt("midiDevId", selId);
        for (int i = 0; i < 12; i++) e.putInt("midiNote" + i, notes[i]);
        e.apply();
    }

    private void notifyUi() {
        Listener l = listener;
        if (l != null) h.post(l::onMidiChanged);
    }
}
