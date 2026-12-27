package com.altomedia.altodrum;

import android.app.*;
import android.content.*;
import android.net.Uri;
import android.os.Build;
import android.widget.Toast;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.util.Scanner;
import org.json.JSONObject;

/** Cek pembaruan dari repo resmi. Android menolak APK yang tanda tangannya berbeda. */
final class Updater {
    private static final String BASE = "https://raw.githubusercontent.com/kdsmedia/ALTODRUM/main/ALTOMEDIA/";

    static void check(Activity a, boolean manual) {
        new Thread(() -> {
            try {
                HttpURLConnection c = (HttpURLConnection) new URL(BASE + "update.json").openConnection();
                c.setConnectTimeout(8000);
                c.setReadTimeout(8000);
                JSONObject j;
                try (InputStream in = c.getInputStream(); Scanner s = new Scanner(in, "UTF-8")) {
                    j = new JSONObject(s.useDelimiter("\\A").next());
                }
                @SuppressWarnings("deprecation")
                long mine = Build.VERSION.SDK_INT >= 28
                        ? a.getPackageManager().getPackageInfo(a.getPackageName(), 0).getLongVersionCode()
                        : a.getPackageManager().getPackageInfo(a.getPackageName(), 0).versionCode;
                a.runOnUiThread(() -> {
                    if (a.isFinishing() || a.isDestroyed()) return;
                    if (j.optLong("versionCode") <= mine) { if (manual) say(a, "Aplikasi sudah versi terbaru."); return; }
                    new AlertDialog.Builder(a)
                            .setTitle("Pembaruan tersedia: " + j.optString("versionName"))
                            .setMessage(j.optString("date") + "\\n\\n" + j.optString("changelog"))
                            .setPositiveButton("Update Sekarang", (d, w) -> {
                                try { a.startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(BASE + "apk/AltoDrum.apk"))); }
                                catch (ActivityNotFoundException e) { say(a, "Browser tidak ditemukan."); }
                            })
                            .setNegativeButton("Nanti", null).show();
                });
            } catch (Exception e) {
                if (manual) a.runOnUiThread(() -> say(a, "Gagal memeriksa pembaruan. Periksa internet."));
            }
        }).start();
    }

    private static void say(Context c, String s) { Toast.makeText(c, s, Toast.LENGTH_LONG).show(); }
}
