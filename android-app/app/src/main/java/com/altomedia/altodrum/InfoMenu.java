package com.altomedia.altodrum;

import android.app.*;
import android.content.*;
import android.content.pm.PackageInfo;
import android.net.Uri;
import android.os.Build;
import android.widget.Toast;

final class InfoMenu {
    private static final String[] ITEMS = {"Tentang", "Kebijakan Privasi", "Disclaimer",
            "Hubungi Admin", "Beri Rating di Play Store", "Versi Aplikasi", "Periksa Pembaruan"};

    static void show(Activity a) {
        Frame.apply(new AlertDialog.Builder(a).setTitle("AltoDrum").setItems(ITEMS, (d, i) -> {
            if (i == 0) text(a, i, "AltoDrum adalah modul suara drum elektronik dan pengontrol untuk perangkat drum rakitan "
                    + "berbasis ESP32.\n\nFitur: 10 drum kit, mixer per pad, trigger setup, dan MIDI Studio "
                    + "(MIDI Out/In USB & Bluetooth, note per pad, learn, program change, clock, velocity curve, panic, monitor).\n\nPengembang: ALTOMEDIA INDONESIA.");
            else if (i == 1) text(a, i, "AltoDrum tidak meminta akses kontak, mikrofon, atau penyimpanan, "
                    + "dan tidak mengumpulkan atau mengirim data pribadi.\n\nInternet hanya dipakai untuk memeriksa pembaruan di GitHub; GitHub dapat mencatat alamat IP Anda sesuai kebijakannya.\n\nAkses USB dipakai untuk membaca data pukulan dari ESP32 dan, bila Anda mengaktifkan MIDI Studio, untuk mengirim/menerima MIDI ke perangkat MIDI USB. Data MIDI tidak disimpan atau dikirim ke server.\n\nBluetooth hanya dipakai saat Anda menekan BT untuk memindai/menyambung perangkat MIDI Bluetooth. Pada Android 11 ke bawah, pemindaian BLE memerlukan izin lokasi; aplikasi tidak memakai lokasi untuk keperluan lain.\n\n"
                    + "Menghubungi admin atau memberi rating akan membuka aplikasi email atau Play Store, yang memiliki kebijakan privasi sendiri.");
            else if (i == 2) text(a, i, "Aplikasi disediakan apa adanya. Rangkaian elektronik rakitan adalah tanggung jawab pengguna. "
                    + "Sambungan piezo atau catu daya yang salah dapat merusak ESP32, ponsel, atau amplifier. "
                    + "Latensi dan kestabilan berbeda pada tiap perangkat. Mulailah pengujian audio pada volume rendah.");
            else if (i == 3) open(a, new Intent(Intent.ACTION_SENDTO, Uri.parse("mailto:"))
                    .putExtra(Intent.EXTRA_EMAIL, new String[] {"altomediaindonesia@gmail.com"})
                    .putExtra(Intent.EXTRA_SUBJECT, "AltoDrum"), "Aplikasi email tidak ditemukan.");
            else if (i == 4) rate(a);
            else if (i == 6) Updater.check(a, true);
            else text(a, i, version(a));
        }).show());
    }

    private static void text(Context c, int i, String body) {
        Frame.apply(new AlertDialog.Builder(c).setTitle(ITEMS[i]).setMessage(body).setPositiveButton("Tutup", null).show());
    }

    private static void open(Context c, Intent intent, String error) {
        try { c.startActivity(intent); }
        catch (ActivityNotFoundException e) { Toast.makeText(c, error, Toast.LENGTH_LONG).show(); }
    }

    private static void rate(Context c) {
        String id = c.getPackageName();
        try { c.startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse("market://details?id=" + id))); }
        catch (ActivityNotFoundException e) {
            open(c, new Intent(Intent.ACTION_VIEW, Uri.parse("https://play.google.com/store/apps/details?id=" + id)),
                    "Play Store tidak tersedia.");
        }
    }

    @SuppressWarnings("deprecation")
    private static String version(Context c) {
        try {
            PackageInfo p = c.getPackageManager().getPackageInfo(c.getPackageName(), 0);
            long code = Build.VERSION.SDK_INT >= 28 ? p.getLongVersionCode() : p.versionCode;
            return "Versi " + p.versionName + "\nBuild " + code + "\n" + p.packageName;
        } catch (Exception e) { return "Versi tidak diketahui"; }
    }
}
