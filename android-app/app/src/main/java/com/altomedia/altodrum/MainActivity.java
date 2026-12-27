package com.altomedia.altodrum;

import android.app.*;
import android.content.*;
import android.graphics.Color;
import android.hardware.usb.*;
import android.os.*;
import android.view.*;
import android.widget.*;
import com.hoho.android.usbserial.driver.*;
import com.hoho.android.usbserial.util.SerialInputOutputManager;
import java.util.List;

public class MainActivity extends Activity implements SerialInputOutputManager.Listener {
    private static final String PERMISSION = "com.altomedia.altodrum.USB_PERMISSION";
    private static final String[] PADS = {"Kick", "Snare", "Tom 1", "Tom 2", "Tom 3",
            "Floor Tom", "Hi-Hat 1", "Hi-Hat 2", "Crash", "Ride"};
    private final TextView[] pads = new TextView[10];
    private final PacketParser parser = new PacketParser();
    private TextView status;
    private UsbManager usb;
    private UsbSerialPort port;
    private SerialInputOutputManager io;

    private final BroadcastReceiver receiver = new BroadcastReceiver() {
        @Override public void onReceive(Context c, Intent i) {
            if (UsbManager.ACTION_USB_DEVICE_DETACHED.equals(i.getAction())) disconnect("ESP32 terputus");
            else if (i.getBooleanExtra(UsbManager.EXTRA_PERMISSION_GRANTED, false)) connect(false);
            else status.setText("Izin USB ditolak. Tekan Hubungkan untuk mencoba lagi.");
        }
    };

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        usb = (UsbManager) getSystemService(USB_SERVICE);
        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setBackgroundColor(Color.rgb(18, 20, 24));
        status = new TextView(this);
        status.setTextColor(Color.WHITE);
        root.addView(status);
        Button button = new Button(this);
        button.setText("Hubungkan");
        button.setOnClickListener(v -> connect(true));
        root.addView(button);
        Button menu = new Button(this);
        menu.setText("Menu");
        menu.setOnClickListener(v -> InfoMenu.show(this));
        root.addView(menu);
        LinearLayout row = null;
        for (int i = 0; i < 10; i++) {
            if (i % 5 == 0) {
                row = new LinearLayout(this);
                root.addView(row, new LinearLayout.LayoutParams(-1, 0, 1));
            }
            pads[i] = new TextView(this);
            pads[i].setText(PADS[i]);
            pads[i].setTextColor(Color.WHITE);
            pads[i].setGravity(Gravity.CENTER);
            pads[i].setBackgroundColor(Color.rgb(45, 49, 58));
            LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(0, -1, 1);
            lp.setMargins(6, 6, 6, 6);
            row.addView(pads[i], lp);
        }
        setContentView(root);
        IntentFilter filter = new IntentFilter(PERMISSION);
        filter.addAction(UsbManager.ACTION_USB_DEVICE_DETACHED);
        if (Build.VERSION.SDK_INT >= 33) registerReceiver(receiver, filter, Context.RECEIVER_NOT_EXPORTED);
        else registerReceiver(receiver, filter);
    }

    @Override protected void onStart() { super.onStart(); connect(true); }
    @Override protected void onStop() { disconnect("Terhenti"); super.onStop(); }
    @Override protected void onDestroy() { unregisterReceiver(receiver); super.onDestroy(); }

    private void connect(boolean ask) {
        if (port != null) return;
        List<UsbSerialDriver> found = UsbSerialProber.getDefaultProber().findAllDrivers(usb);
        if (found.isEmpty()) { status.setText("ESP32 tidak ditemukan. Periksa kabel OTG."); return; }
        UsbSerialDriver driver = found.get(0);
        if (!usb.hasPermission(driver.getDevice())) {
            if (ask) {
                int flags = Build.VERSION.SDK_INT >= 31 ? PendingIntent.FLAG_MUTABLE : 0;
                usb.requestPermission(driver.getDevice(), PendingIntent.getBroadcast(this, 0,
                        new Intent(PERMISSION).setPackage(getPackageName()), flags));
            }
            return;
        }
        try {
            UsbDeviceConnection conn = usb.openDevice(driver.getDevice());
            if (conn == null) throw new java.io.IOException("perangkat tidak bisa dibuka");
            port = driver.getPorts().get(0);
            port.open(conn);
            port.setParameters(921600, 8, UsbSerialPort.STOPBITS_1, UsbSerialPort.PARITY_NONE);
            port.setDTR(false);
            port.setRTS(false);
            io = new SerialInputOutputManager(port, this);
            io.start();
            status.setText("Terhubung, menunggu data...");
        } catch (Exception e) {
            disconnect("Gagal membuka USB: " + e.getMessage());
        }
    }

    private void disconnect(String why) {
        if (io != null) { io.setListener(null); io.stop(); io = null; }
        if (port != null) {
            try { port.close(); } catch (Exception ignored) { }
            port = null;
        }
        status.setText(why);
    }

    @Override public void onNewData(byte[] data) {
        parser.feed(data, data.length, (type, sensor, peak, t, seq) -> runOnUiThread(() -> {
            if (type == 2) { status.setText("Terhubung. Firmware v" + peak); return; }
            int v = Velocity.map(peak, 120, 4095, 1.0);
            TextView pad = pads[sensor];
            pad.setText(PADS[sensor] + "\n" + v);
            pad.setBackgroundColor(Color.rgb(40, 80 + v, 200));
            pad.postDelayed(() -> pad.setBackgroundColor(Color.rgb(45, 49, 58)), 120);
        }));
    }

    @Override public void onRunError(Exception e) { runOnUiThread(() -> disconnect("Koneksi USB terputus")); }
}
