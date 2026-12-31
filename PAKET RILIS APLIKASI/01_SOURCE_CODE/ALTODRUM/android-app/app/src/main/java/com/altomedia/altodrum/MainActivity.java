package com.altomedia.altodrum;

import android.app.*;
import android.content.*;
import android.graphics.Color;
import android.hardware.usb.*;
import android.os.*;
import android.view.*;
import android.widget.*;
import androidx.activity.ComponentActivity;
import androidx.activity.OnBackPressedCallback;
import androidx.core.content.ContextCompat;
import com.hoho.android.usbserial.driver.*;
import com.hoho.android.usbserial.util.SerialInputOutputManager;
import java.util.List;

public class MainActivity extends ComponentActivity implements SerialInputOutputManager.Listener {
    private static final String PERMISSION = "com.altomedia.altodrum.USB_PERMISSION";
    private final PacketParser parser = new PacketParser();
    private DrumView view;
    private final Handler updateHandler = new Handler(Looper.getMainLooper());
    private final Runnable updateLoop = new Runnable() {
        @Override public void run() {
            Updater.check(MainActivity.this, false);
            updateHandler.postDelayed(this, 6 * 60 * 60 * 1000L);
        }
    };
    private UsbManager usb;
    private UsbSerialPort port;
    private SerialInputOutputManager io;

    private final BroadcastReceiver receiver = new BroadcastReceiver() {
        @Override public void onReceive(Context c, Intent i) {
            String action = i.getAction();
            if (UsbManager.ACTION_USB_DEVICE_DETACHED.equals(action)) disconnect("ESP32 terputus");
            else if (UsbManager.ACTION_USB_DEVICE_ATTACHED.equals(action)) connect(true);
            else if (i.getBooleanExtra(UsbManager.EXTRA_PERMISSION_GRANTED, false)) connect(false);
            else view.status("Izin USB ditolak. Tekan Hubungkan untuk mencoba lagi.");
        }
    };

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        usb = (UsbManager) getSystemService(USB_SERVICE);
        if (Build.VERSION.SDK_INT >= 28) {
            WindowManager.LayoutParams lp = getWindow().getAttributes();
            lp.layoutInDisplayCutoutMode = WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
            getWindow().setAttributes(lp);
        }
        view = new DrumView(this);
        view.onConnect = () -> connect(true);
        view.onSettings = () -> InfoMenu.show(this);
        setContentView(view);
        getOnBackPressedDispatcher().addCallback(this, new OnBackPressedCallback(true) {
            @Override public void handleOnBackPressed() {
                if (!view.closePicker()) finish();
            }
        });
        IntentFilter filter = new IntentFilter(PERMISSION);
        filter.addAction(UsbManager.ACTION_USB_DEVICE_ATTACHED);
        filter.addAction(UsbManager.ACTION_USB_DEVICE_DETACHED);
        ContextCompat.registerReceiver(this, receiver, filter, ContextCompat.RECEIVER_NOT_EXPORTED);
    }

    @Override public void onRequestPermissionsResult(int code, String[] perms, int[] result) {
        super.onRequestPermissionsResult(code, perms, result);
        if (view != null) view.onPermissionsResult(code, result);
    }

    @Override protected void onStart() {
        super.onStart();
        connect(true);
        updateHandler.removeCallbacks(updateLoop);
        updateHandler.post(updateLoop);
    }
    @Override protected void onStop() {
        updateHandler.removeCallbacks(updateLoop);
        disconnect("Terhenti");
        super.onStop();
    }
    @Override protected void onDestroy() { updateHandler.removeCallbacks(updateLoop); unregisterReceiver(receiver); super.onDestroy(); }

    private void connect(boolean ask) {
        if (port != null) return;
        List<UsbSerialDriver> found = UsbSerialProber.getDefaultProber().findAllDrivers(usb);
        if (found.isEmpty()) { view.status("ESP32 tidak ditemukan. Periksa kabel OTG."); return; }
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
            view.status("Terhubung, menunggu data...");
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
        view.status(why);
    }

    @Override public void onNewData(byte[] data) {
        parser.feed(data, data.length, (type, sensor, peak, t, seq) -> {
            if (type == 2) runOnUiThread(() -> view.status("Terhubung (USB OTG) • firmware v" + peak));
            else view.hitNow(sensor, peak);
        });
    }

    @Override public void onWindowFocusChanged(boolean focus) {
        super.onWindowFocusChanged(focus);
        if (focus) getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
                | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION
                | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY);
    }

    @Override public void onRunError(Exception e) { runOnUiThread(() -> disconnect("Koneksi USB terputus")); }
}
