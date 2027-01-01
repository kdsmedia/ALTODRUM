package com.altomedia.altodrum;

import android.Manifest;
import android.annotation.SuppressLint;
import android.app.Activity;
import android.app.AlertDialog;
import android.bluetooth.BluetoothAdapter;
import android.bluetooth.BluetoothDevice;
import android.bluetooth.BluetoothManager;
import android.bluetooth.le.BluetoothLeScanner;
import android.bluetooth.le.ScanCallback;
import android.bluetooth.le.ScanFilter;
import android.bluetooth.le.ScanResult;
import android.bluetooth.le.ScanSettings;
import android.content.Context;
import android.content.SharedPreferences;
import android.content.pm.PackageManager;
import android.location.LocationManager;
import android.media.midi.*;
import android.os.Build;
import android.os.Handler;
import android.os.Looper;
import android.os.ParcelUuid;

import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.UUID;
import java.util.concurrent.locks.LockSupport;

/** MIDI Studio: MIDI out/in, program change, clock, velocity curve, Bluetooth MIDI. */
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
    static final float CURVE_MIN = .5f, CURVE_MAX = 2f;
    static final int BPM_MIN = 40, BPM_MAX = 240;

    private static final UUID BLE_MIDI = UUID.fromString("03B80E5A-EDE8-4B33-A751-6CE34EC4C700");
    private static final int REQ_BT = 71;

    private final Context ctx;
    private final Handler h = new Handler(Looper.getMainLooper());
    private final MidiManager mm;
    private final boolean supported;
    private final Object sendLock = new Object();

    private MidiDeviceInfo[] devices = new MidiDeviceInfo[0];
    private MidiDevice device;
    private volatile MidiInputPort out;
    private MidiOutputPort in;
    private int sel, selId = -1;
    private int gen;                       // buang hasil open yang sudah usang
    private boolean started;

    boolean outOn, inOn, pcOn, clockOn;
    int channel = 10;
    volatile int bpm = 120;
    float velCurve = 1f;
    final int[] notes = DEFAULT_NOTES.clone();
    volatile int learnPad = -1;
    private volatile int kit;

    private volatile boolean clockRun;
    private Thread clockThread;

    private BluetoothDevice btDevice;
    private String btMac, btName;
    private boolean usingBt, btOpening, btScanning;
    private BluetoothLeScanner btScanner;
    private Runnable btStop;
    private final LinkedHashMap<String, BluetoothDevice> btFound = new LinkedHashMap<>();
    private final ArrayList<String> btNames = new ArrayList<>();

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
        if (btScanning) return "SCAN BT...";
        if (usingBt && device != null) {
            String n = btName == null ? "BT" : btName;
            if (n.length() > 26) n = n.substring(0, 24) + "…";
            return "BT  " + n;
        }
        if (devices.length == 0) return "NO DEVICE";
        String n = name(devices[sel]);
        if (n.length() > 30) n = n.substring(0, 28) + "…";
        return (sel + 1) + "/" + devices.length + "  " + n;
    }

    boolean btActive() { return usingBt || btScanning; }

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
        boolean tried = false;
        if (btMac != null && device == null && (outOn || inOn)) tried = openBtByMac();
        if (!tried) openIfNeeded();
    }

    void stop() {
        stopBtScan();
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
                if (i.getType() != MidiDeviceInfo.TYPE_BLUETOOTH && i.getInputPortCount() + i.getOutputPortCount() > 0)
                    list.add(i);
            devices = list.toArray(new MidiDeviceInfo[0]);
        } catch (Throwable e) {
            devices = new MidiDeviceInfo[0];
        }
        if (usingBt) { notifyUi(); return; }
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
        closePorts();
        if (btMac != null) { btMac = null; save(); }
        if (devices.length == 0) refresh();
        if (devices.length == 0) return;
        sel = (sel + (dir >= 0 ? 1 : -1) + devices.length) % devices.length;
        selId = devices[sel].getId();
        save();
        openIfNeeded();
        notifyUi();
    }

    void openIfNeeded() {
        if (!supported || btOpening) return;
        if (usingBt && device != null) { ensurePorts(device.getInfo()); notifyUi(); return; }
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
            if (pn >= 0) try {
                out = device.openInputPort(pn);
                if (out != null) {
                    if (pcOn) programChange(kit);
                }
            } catch (Throwable e) { status = "PORT OUT GAGAL"; }
        }
        if (!outOn) closeOut();
        if (outOn && out != null && clockOn && !clockRun) startClock();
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
        btOpening = false;
        closeIn();
        closeOut();
        if (device != null) {
            try { device.close(); } catch (Throwable ignored) { }
            device = null;
        }
        usingBt = false;
        btDevice = null;
    }

    private void closeOut() {
        stopClock();
        MidiInputPort o = out;
        out = null;
        if (o != null) synchronized (sendLock) { try { o.close(); } catch (Throwable ignored) { } }
    }

    private void closeIn() {
        MidiOutputPort i = in;
        in = null;
        if (i != null) try { i.close(); } catch (Throwable ignored) { }
    }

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
        if (b) {
            boolean tried = btMac != null && device == null && openBtByMac();
            if (!tried) openIfNeeded();
        } else { closeOut(); if (!inOn) closePorts(); }
        notifyUi();
    }

    void setIn(boolean b) {
        if (!supported) { status = "MIDI TIDAK DIDUKUNG PERANGKAT"; notifyUi(); return; }
        inOn = b;
        if (!b) { learnPad = -1; closeIn(); if (!outOn) closePorts(); }
        save();
        status = b ? "MIDI IN AKTIF" : "MIDI IN NONAKTIF";
        if (b) {
            boolean tried = btMac != null && device == null && openBtByMac();
            if (!tried) openIfNeeded();
        }
        notifyUi();
    }

    void setChannel(int c) { channel = ((c - 1 + 16) % 16) + 1; save(); status = "CHANNEL " + channel; notifyUi(); }

    void setPc(boolean b) {
        if (!supported) { status = "MIDI TIDAK DIDUKUNG PERANGKAT"; notifyUi(); return; }
        pcOn = b;
        save();
        if (b) programChange(kit);
        status = b ? "PROGRAM CHANGE ON" : "PROGRAM CHANGE OFF";
        notifyUi();
    }

    void setKit(int k) {
        k = Math.max(0, Math.min(127, k));
        if (k == kit) return;
        kit = k;
        if (pcOn && out != null) programChange(k);
    }

    void setClock(boolean b) {
        if (!supported) { status = "MIDI TIDAK DIDUKUNG PERANGKAT"; notifyUi(); return; }
        clockOn = b;
        save();
        if (b) {
            if (out == null) status = "CLOCK MENUNGGU MIDI OUT";
            else { startClock(); status = "CLOCK " + bpm + " BPM"; }
        } else {
            stopClock();
            status = "CLOCK OFF";
        }
        notifyUi();
    }

    void setBpm(int b) {
        bpm = Math.max(BPM_MIN, Math.min(BPM_MAX, b));
        save();
        status = "TEMPO " + bpm + " BPM";
        notifyUi();
    }

    void setVelCurve(float c) {
        c = Math.max(CURVE_MIN, Math.min(CURVE_MAX, c));
        velCurve = Math.round(c * 10) / 10f;
        save();
        status = "VEL CURVE " + velCurve;
        notifyUi();
    }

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

    static byte[] programChangeMsg(int ch, int program) {
        return new byte[]{(byte) (0xC0 | (ch & 15)), (byte) (program & 127)};
    }

    /** Curve MIDI out: >1 butuh pukulan lebih keras, <1 lebih mudah mencapai velocity tinggi. */
    static int curveVelocity(int v, float curve) {
        v = Math.max(1, Math.min(127, v));
        double c = Math.max(CURVE_MIN, Math.min(CURVE_MAX, curve));
        return Math.max(1, Math.min(127, (int) Math.round(127 * Math.pow(v / 127.0, c))));
    }

    void note(int pad, int velocity) {
        if (!outOn || pad < 0 || pad > 11) return;
        MidiInputPort o = out;
        if (o == null) return;
        int ch = Math.max(1, Math.min(16, channel)) - 1;
        int n = notes[pad] & 127;
        int v = curveVelocity(velocity, velCurve);
        byte[] msg = noteOn(ch, n, v);
        synchronized (sendLock) {
            try { o.send(msg, 0, 3); }
            catch (Throwable e) { status = "KIRIM GAGAL: " + e.getMessage(); notifyUi(); return; }
        }
        lastOut = n; lastOutVel = v; outCount++;
        final int off = n, offCh = ch;
        h.postDelayed(() -> sendOff(offCh, off), 180);
        notifyUi();
    }

    private void sendOff(int ch, int n) {
        MidiInputPort o = out;
        if (o == null) return;
        byte[] msg = noteOff(ch, n);
        synchronized (sendLock) { try { o.send(msg, 0, 3); } catch (Throwable ignored) { } }
    }

    void programChange(int k) {
        MidiInputPort o = out;
        if (!supported || o == null) { status = "PC MENUNGGU MIDI OUT"; notifyUi(); return; }
        int ch = Math.max(1, Math.min(16, channel)) - 1;
        byte[] msg = programChangeMsg(ch, k);
        synchronized (sendLock) { try { o.send(msg, 0, 2); } catch (Throwable ignored) { } }
        status = "PC " + ((k & 127) + 1);
        notifyUi();
    }

    private void startClock() {
        stopClock();
        if (!clockOn || out == null) return;
        sendRaw(new byte[]{(byte) 0xFA}, 1);
        clockRun = true;
        clockThread = new Thread(() -> {
            long next = System.nanoTime();
            while (clockRun) {
                MidiInputPort o = out;
                if (o == null) { clockRun = false; break; }
                byte[] tick = {(byte) 0xF8};
                synchronized (sendLock) {
                    try { o.send(tick, 0, 1); }
                    catch (Throwable e) { clockRun = false; break; }
                }
                long period = 60_000_000_000L / ((long) Math.max(BPM_MIN, Math.min(BPM_MAX, bpm)) * 24L);
                next += period;
                long sleep = next - System.nanoTime();
                if (sleep > 0) LockSupport.parkNanos(sleep);
                else next = System.nanoTime();
            }
        }, "midi-clock");
        clockThread.setDaemon(true);
        clockThread.setPriority(Thread.NORM_PRIORITY + 2);
        clockThread.start();
    }

    private void stopClock() {
        boolean was = clockRun;
        clockRun = false;
        Thread t = clockThread;
        clockThread = null;
        if (t != null) t.interrupt();
        if (was) sendRaw(new byte[]{(byte) 0xFC}, 1);
    }

    private void sendRaw(byte[] msg, int len) {
        MidiInputPort o = out;
        if (o == null) return;
        synchronized (sendLock) { try { o.send(msg, 0, len); } catch (Throwable ignored) { } }
    }

    void panic() {
        MidiInputPort o = out;
        if (o == null) { status = "MIDI OUT BELUM AKTIF"; notifyUi(); return; }
        int ch = Math.max(1, Math.min(16, channel)) - 1;
        byte[][] msgs = {{(byte) (0xB0 | ch), 123, 0}, {(byte) (0xB0 | ch), 120, 0}};
        synchronized (sendLock) {
            for (byte[] m : msgs) try { o.send(m, 0, 3); } catch (Throwable ignored) { }
        }
        status = "ALL NOTES OFF";
        notifyUi();
    }

    // ---- Bluetooth MIDI ----

    private Activity activity() { return ctx instanceof Activity ? (Activity) ctx : null; }

    private static boolean granted(Activity a, String p) {
        return a.checkSelfPermission(p) == PackageManager.PERMISSION_GRANTED;
    }

    private static boolean btReady(Activity a) {
        if (Build.VERSION.SDK_INT >= 31)
            return granted(a, Manifest.permission.BLUETOOTH_SCAN) && granted(a, Manifest.permission.BLUETOOTH_CONNECT);
        return granted(a, Manifest.permission.ACCESS_FINE_LOCATION);
    }

    private static void requestBt(Activity a) {
        String[] p = Build.VERSION.SDK_INT >= 31
                ? new String[]{Manifest.permission.BLUETOOTH_SCAN, Manifest.permission.BLUETOOTH_CONNECT}
                : new String[]{Manifest.permission.ACCESS_FINE_LOCATION};
        a.requestPermissions(p, REQ_BT);
    }

    void onPermissionsResult(int code, int[] result) {
        if (code != REQ_BT) return;
        boolean ok = result != null && result.length > 0;
        if (ok) for (int r : result) if (r != PackageManager.PERMISSION_GRANTED) ok = false;
        if (ok) startBtScan();
        else { status = "IZIN BLUETOOTH DITOLAK"; notifyUi(); }
    }

    private BluetoothAdapter btAdapter() {
        try {
            BluetoothManager bm = (BluetoothManager) ctx.getSystemService(Context.BLUETOOTH_SERVICE);
            return bm == null ? null : bm.getAdapter();
        } catch (Throwable e) { return null; }
    }

    @SuppressLint("MissingPermission")
    void startBtScan() {
        if (!supported) { status = "MIDI TIDAK DIDUKUNG PERANGKAT"; notifyUi(); return; }
        Activity a = activity();
        if (a == null) { status = "BT BUTUH ACTIVITY"; notifyUi(); return; }
        if (!btReady(a)) { requestBt(a); status = "IZIN BLUETOOTH DIMINTA"; notifyUi(); return; }
        if (Build.VERSION.SDK_INT >= 28 && Build.VERSION.SDK_INT < 31) {
            try {
                LocationManager lm = (LocationManager) ctx.getSystemService(Context.LOCATION_SERVICE);
                if (lm != null && !lm.isLocationEnabled()) {
                    status = "AKTIFKAN LOKASI UNTUK SCAN BT";
                    notifyUi();
                    return;
                }
            } catch (Throwable ignored) { }
        }
        BluetoothAdapter ad = btAdapter();
        if (ad == null || !ad.isEnabled()) { status = "BLUETOOTH MATI"; notifyUi(); return; }
        BluetoothLeScanner sc;
        try { sc = ad.getBluetoothLeScanner(); } catch (Throwable e) { sc = null; }
        if (sc == null) { status = "BT SCAN TIDAK TERSEDIA"; notifyUi(); return; }

        stopBtScan();
        btFound.clear();
        btNames.clear();
        btScanner = sc;
        btScanning = true;
        status = "MEMINDAI BT MIDI...";
        notifyUi();
        try {
            ScanFilter f = new ScanFilter.Builder().setServiceUuid(new ParcelUuid(BLE_MIDI)).build();
            ScanSettings s = new ScanSettings.Builder().setScanMode(ScanSettings.SCAN_MODE_LOW_LATENCY).build();
            sc.startScan(Collections.singletonList(f), s, btCallback);
        } catch (Throwable e) {
            btScanning = false;
            btScanner = null;
            status = "BT SCAN GAGAL: " + e.getMessage();
            notifyUi();
            return;
        }
        btStop = this::finishBtScan;
        h.postDelayed(btStop, 8000);
    }

    @SuppressLint("MissingPermission")
    private void stopBtScan() {
        if (btStop != null) { h.removeCallbacks(btStop); btStop = null; }
        if (btScanner != null) { try { btScanner.stopScan(btCallback); } catch (Throwable ignored) { } btScanner = null; }
        btScanning = false;
    }

    private void finishBtScan() {
        stopBtScan();
        if (btFound.isEmpty()) { status = "TIDAK ADA BT MIDI"; notifyUi(); return; }
        Activity a = activity();
        if (a == null) { status = "BT DITEMUKAN (" + btFound.size() + ")"; notifyUi(); return; }
        final List<BluetoothDevice> list = new ArrayList<>(btFound.values());
        String[] items = btNames.toArray(new String[0]);
        try {
            Frame.apply(new AlertDialog.Builder(a).setTitle("Pilih Bluetooth MIDI")
                    .setItems(items, (d, i) -> connectBt(list.get(i))).show());
        } catch (Throwable e) { status = "BT DIALOG GAGAL"; notifyUi(); }
    }

    private final ScanCallback btCallback = new ScanCallback() {
        @Override public void onScanResult(int type, ScanResult r) {
            final BluetoothDevice d = r.getDevice();
            h.post(() -> addBt(d));
        }
        @Override public void onBatchScanResults(List<ScanResult> rs) {
            for (final ScanResult r : rs) h.post(() -> addBt(r.getDevice()));
        }
        @Override public void onScanFailed(int error) {
            h.post(() -> { btScanning = false; btScanner = null; status = "SCAN BT GAGAL (" + error + ")"; notifyUi(); });
        }
    };

    @SuppressLint("MissingPermission")
    private void addBt(BluetoothDevice d) {
        if (d == null) return;
        String addr;
        try { addr = d.getAddress(); } catch (Throwable e) { return; }
        if (btFound.containsKey(addr)) return;
        String n;
        try { n = d.getName(); } catch (Throwable e) { n = null; }
        if (n == null || n.length() == 0) n = addr;
        btFound.put(addr, d);
        btNames.add(n + "   " + addr);
        status = "BT: " + n;
        notifyUi();
    }

    private boolean openBtByMac() {
        if (!supported || mm == null || btMac == null) return false;
        Activity a = activity();
        if (a == null || !btReady(a)) return false;
        BluetoothAdapter ad = btAdapter();
        if (ad == null || !ad.isEnabled()) return false;
        try { connectBt(ad.getRemoteDevice(btMac)); return btOpening; }
        catch (Throwable e) { return false; }
    }

    @SuppressLint("MissingPermission")
    private void connectBt(BluetoothDevice d) {
        if (!supported || mm == null) { status = "MIDI TIDAK DIDUKUNG PERANGKAT"; notifyUi(); return; }
        String n;
        try { n = d.getName(); } catch (Throwable e) { n = null; }
        if (n == null || n.length() == 0) { try { n = d.getAddress(); } catch (Throwable e) { n = "BT"; } }
        closePorts();
        usingBt = true;
        btOpening = true;
        btDevice = d;
        btName = n;
        try { btMac = d.getAddress(); } catch (Throwable ignored) { }
        save();
        final int g = gen;
        final String bn = n;
        status = "MENYAMBUNG BT: " + n;
        notifyUi();
        try {
            mm.openBluetoothDevice(d, dev -> {
                if (g != gen) { if (dev != null) try { dev.close(); } catch (Throwable ignored) { } return; }
                btOpening = false;
                if (dev == null) { status = "BT GAGAL DISAMBUNG"; usingBt = false; btDevice = null; notifyUi(); return; }
                device = dev;
                selId = -1;
                ensurePorts(dev.getInfo());
                status = (out != null || in != null) ? "BT: " + bn : "BT TANPA PORT";
                notifyUi();
            }, h);
        } catch (Throwable e) {
            btOpening = false;
            status = "BT GAGAL: " + e.getMessage();
            usingBt = false;
            btDevice = null;
            notifyUi();
        }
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
        pcOn = p.getBoolean("midiPc", false);
        clockOn = p.getBoolean("midiClock", false);
        channel = Math.max(1, Math.min(16, p.getInt("midiCh", 10)));
        bpm = Math.max(BPM_MIN, Math.min(BPM_MAX, p.getInt("midiBpm", 120)));
        velCurve = Math.max(CURVE_MIN, Math.min(CURVE_MAX, p.getFloat("midiCurve", 1f)));
        velCurve = Math.round(velCurve * 10) / 10f;
        selId = p.getInt("midiDevId", -1);
        btMac = p.getString("midiBtMac", null);
        for (int i = 0; i < 12; i++) notes[i] = Math.max(0, Math.min(127, p.getInt("midiNote" + i, DEFAULT_NOTES[i])));
    }

    void save() {
        SharedPreferences.Editor e = prefs().edit();
        e.putBoolean("midiOut", outOn);
        e.putBoolean("midiIn", inOn);
        e.putBoolean("midiPc", pcOn);
        e.putBoolean("midiClock", clockOn);
        e.putInt("midiCh", channel);
        e.putInt("midiBpm", bpm);
        e.putFloat("midiCurve", velCurve);
        e.putInt("midiDevId", selId);
        if (btMac != null) e.putString("midiBtMac", btMac); else e.remove("midiBtMac");
        for (int i = 0; i < 12; i++) e.putInt("midiNote" + i, notes[i]);
        e.apply();
    }

    private void notifyUi() {
        Listener l = listener;
        if (l != null) h.post(l::onMidiChanged);
    }
}
