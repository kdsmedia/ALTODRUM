package com.altomedia.altodrum;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.ActivityNotFoundException;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageInfo;
import android.net.Uri;
import android.os.Build;
import android.widget.Toast;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.IOException;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.util.Scanner;

/** Pemeriksa pembaruan tanpa izin pemasangan aplikasi. */
final class Updater {
    private static final String BASE = "https://raw.githubusercontent.com/kdsmedia/ALTODRUM/main/ALTOMEDIA/";
    private static final String PLAY = "market://details?id=com.altomedia.altodrum";
    private static final String PLAY_WEB = "https://play.google.com/store/apps/details?id=com.altomedia.altodrum";
    private static boolean showing;

    static void check(Activity a, boolean manual) {
        new Thread(() -> {
            try {
                HttpURLConnection c = (HttpURLConnection) new URL(BASE + "version.json?t=" + System.currentTimeMillis()).openConnection();
                c.setConnectTimeout(8000);
                c.setReadTimeout(8000);
                c.setUseCaches(false);
                JSONObject j;
                try (InputStream in = c.getInputStream(); Scanner s = new Scanner(in, "UTF-8")) {
                    j = new JSONObject(s.useDelimiter("\\A").next());
                }
                String apk = j.optString("apk_url");
                if (!apk.startsWith("https://")) throw new IOException("URL tidak diizinkan");
                long mine = installed(a);
                a.runOnUiThread(() -> {
                    if (a.isFinishing() || a.isDestroyed()) return;
                    if (j.optLong("version_code") > mine) show(a, j, mine, apk);
                    else if (manual) say(a, "Aplikasi sudah menggunakan versi terbaru.");
                });
            } catch (Exception e) {
                if (manual) a.runOnUiThread(() -> say(a, "Pemeriksaan gagal. Periksa internet lalu coba lagi."));
            }
        }).start();
    }

    @SuppressWarnings("deprecation")
    private static long installed(Context c) throws Exception {
        PackageInfo p = c.getPackageManager().getPackageInfo(c.getPackageName(), 0);
        return Build.VERSION.SDK_INT >= 28 ? p.getLongVersionCode() : p.versionCode;
    }

    private static void show(Activity a, JSONObject j, long mine, String apk) {
        if (showing) return;
        boolean must = j.optBoolean("mandatory") || mine < j.optLong("minimum_version_code");
        StringBuilder text = new StringBuilder(j.optString("description"))
                .append("\n\nVersi terbaru: ").append(j.optString("version_name"))
                .append("  (").append(j.optString("release_date")).append(")\nBuild terpasang: ").append(mine);
        if (must) text.append("\n\nPembaruan ini wajib untuk melanjutkan.");
        text.append("\n\nCatatan pembaruan:");
        JSONArray log = j.optJSONArray("changelog");
        for (int i = 0; log != null && i < log.length(); i++) text.append("\n• ").append(log.optString(i));

        AlertDialog.Builder b = new AlertDialog.Builder(a)
                .setTitle(j.optString("title", "Pembaruan AltoDrum"))
                .setMessage(text)
                .setCancelable(!must)
                .setPositiveButton("Buka Play Store", (d, w) -> openPlay(a))
                .setNeutralButton("Unduh APK", (d, w) -> openUrl(a, apk));
        if (!must) b.setNegativeButton("Nanti", null);
        AlertDialog d = b.create();
        showing = true;
        d.setOnDismissListener(x -> showing = false);
        d.show();
        Frame.apply(d);
    }

    private static void openPlay(Activity a) {
        try {
            a.startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(PLAY)));
        } catch (ActivityNotFoundException e) {
            openUrl(a, PLAY_WEB);
        }
    }

    private static void openUrl(Activity a, String url) {
        try {
            a.startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url)));
        } catch (Exception e) {
            say(a, "Tidak dapat membuka tautan pembaruan.");
        }
    }

    private static void say(Context c, String s) { Toast.makeText(c, s, Toast.LENGTH_LONG).show(); }
}
