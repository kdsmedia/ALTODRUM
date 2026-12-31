package com.altomedia.altodrum;

import android.app.*;
import android.content.*;
import android.content.pm.PackageInfo;
import android.content.pm.PackageManager;
import android.content.pm.Signature;
import android.database.Cursor;
import android.net.Uri;
import android.os.*;
import android.provider.Settings;
import android.widget.*;
import androidx.core.content.FileProvider;
import java.io.*;
import java.net.HttpURLConnection;
import java.net.URL;
import java.security.MessageDigest;
import java.util.Arrays;
import java.util.Scanner;
import org.json.JSONArray;
import org.json.JSONObject;

/** OTA AltoDrum: version.json, unduh, verifikasi SHA-256, lalu pasang. */
final class Updater {
    private static final String BASE = "https://raw.githubusercontent.com/kdsmedia/ALTODRUM/main/ALTOMEDIA/";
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
                if (!j.getString("apk_url").startsWith(BASE)) throw new IOException("URL tidak diizinkan");
                long mine = installed(a);
                a.runOnUiThread(() -> {
                    if (a.isFinishing() || a.isDestroyed()) return;
                    if (j.optLong("version_code") > mine) show(a, j, mine);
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

    private static void show(Activity a, JSONObject j, long mine) {
        if (showing) return;
        boolean must = j.optBoolean("mandatory") || mine < j.optLong("minimum_version_code");
        StringBuilder text = new StringBuilder(j.optString("description"))
                .append("\n\nVersi terbaru: ").append(j.optString("version_name"))
                .append("  (").append(j.optString("release_date")).append(")\nBuild terpasang: ").append(mine);
        if (must) text.append("\n\nPembaruan ini WAJIB untuk melanjutkan.");
        text.append("\n\nCatatan pembaruan:");
        JSONArray log = j.optJSONArray("changelog");
        for (int i = 0; log != null && i < log.length(); i++) text.append("\n• ").append(log.optString(i));

        LinearLayout box = new LinearLayout(a);
        box.setOrientation(LinearLayout.VERTICAL);
        box.setPadding(48, 24, 48, 0);
        TextView info = new TextView(a), status = new TextView(a);
        info.setText(text);
        ProgressBar bar = new ProgressBar(a, null, android.R.attr.progressBarStyleHorizontal);
        box.addView(info); box.addView(bar); box.addView(status);
        ScrollView scroll = new ScrollView(a);
        scroll.addView(box);

        AlertDialog.Builder b = new AlertDialog.Builder(a).setTitle(j.optString("title", "Pembaruan AltoDrum"))
                .setView(scroll).setCancelable(false).setPositiveButton("Unduh APK", null);
        if (!must) b.setNegativeButton("Nanti", null);
        if (Build.VERSION.SDK_INT >= 33) b.setNeutralButton("Aktifkan Notifikasi", null);
        AlertDialog d = b.create();
        showing = true;
        d.setOnDismissListener(x -> showing = false);
        d.show();
        Frame.apply(d);

        File dir = a.getExternalFilesDir(Environment.DIRECTORY_DOWNLOADS);
        if (dir == null) dir = a.getCacheDir();
        File apk = new File(dir, "altodrum-" + j.optLong("version_code") + ".apk");
        String sha = j.optString("sha256");
        Button main = d.getButton(AlertDialog.BUTTON_POSITIVE);
        boolean[] ready = {false};
        Runnable done = () -> { ready[0] = true; bar.setProgress(100); status.setText("Unduhan terverifikasi. Siap dipasang.");
            main.setText("Pasang Pembaruan"); main.setEnabled(true); };
        if (apk.exists()) verify(a, apk, sha, done, () -> apk.delete());
        main.setOnClickListener(v -> {
            if (ready[0]) install(a, apk);
            else download(a, j.optString("apk_url"), apk, sha, bar, status, main, done, d);
        });
        Button notify = d.getButton(AlertDialog.BUTTON_NEUTRAL);
        if (notify != null) notify.setOnClickListener(v ->
                a.requestPermissions(new String[] {"android.permission.POST_NOTIFICATIONS"}, 1));
        NotificationManager nm = a.getSystemService(NotificationManager.class);
        nm.createNotificationChannel(new NotificationChannel("update", "Pembaruan", NotificationManager.IMPORTANCE_DEFAULT));
        if (Build.VERSION.SDK_INT < 33
                || a.checkSelfPermission("android.permission.POST_NOTIFICATIONS") == android.content.pm.PackageManager.PERMISSION_GRANTED) {
            try {
                nm.notify(1, new Notification.Builder(a, "update").setSmallIcon(android.R.drawable.stat_sys_download_done)
                        .setContentTitle("Pembaruan AltoDrum tersedia")
                        .setContentText("Versi " + j.optString("version_name") + " siap diunduh.").build());
            } catch (SecurityException ignored) { }
        }
    }

    private static void download(Activity a, String url, File apk, String sha, ProgressBar bar, TextView status,
            Button main, Runnable done, Dialog d) {
        DownloadManager dm = (DownloadManager) a.getSystemService(Context.DOWNLOAD_SERVICE);
        Runnable fail = () -> { apk.delete(); status.setText("Unduhan atau verifikasi gagal. Periksa jaringan.");
            main.setText("Coba Lagi"); main.setEnabled(true); };
        try {
            apk.delete();
            long id = dm.enqueue(new DownloadManager.Request(Uri.parse(url))
                    .setTitle("Pembaruan AltoDrum").setDestinationUri(Uri.fromFile(apk))
                    .setNotificationVisibility(DownloadManager.Request.VISIBILITY_VISIBLE_NOTIFY_COMPLETED));
            main.setEnabled(false);
            status.setText("Mengunduh pembaruan...");
            Handler h = new Handler(Looper.getMainLooper());
            h.post(new Runnable() {
                @Override public void run() {
                    if (!d.isShowing()) return;
                    int state = DownloadManager.STATUS_FAILED;
                    try (Cursor c = dm.query(new DownloadManager.Query().setFilterById(id))) {
                        if (c.moveToFirst()) {
                            state = c.getInt(c.getColumnIndexOrThrow(DownloadManager.COLUMN_STATUS));
                            long got = c.getLong(c.getColumnIndexOrThrow(DownloadManager.COLUMN_BYTES_DOWNLOADED_SO_FAR));
                            long all = c.getLong(c.getColumnIndexOrThrow(DownloadManager.COLUMN_TOTAL_SIZE_BYTES));
                            if (all > 0) bar.setProgress((int) (got * 100 / all));
                        }
                    }
                    if (state == DownloadManager.STATUS_SUCCESSFUL) verify(a, apk, sha, done, fail);
                    else if (state == DownloadManager.STATUS_FAILED) fail.run();
                    else h.postDelayed(this, 700);
                }
            });
        } catch (Exception e) { fail.run(); }
    }

    @SuppressWarnings("deprecation")
    private static void verify(Activity a, File apk, String sha, Runnable ok, Runnable bad) {
        new Thread(() -> {
            boolean good = false;
            try (InputStream in = new FileInputStream(apk)) {
                MessageDigest md = MessageDigest.getInstance("SHA-256");
                byte[] buf = new byte[8192];
                for (int n; (n = in.read(buf)) > 0; ) md.update(buf, 0, n);
                StringBuilder s = new StringBuilder();
                for (byte x : md.digest()) s.append(String.format("%02x", x));
                PackageInfo p = a.getPackageManager().getPackageArchiveInfo(apk.getPath(), PackageManager.GET_SIGNATURES);
                good = s.toString().equalsIgnoreCase(sha) && p != null
                        && p.packageName.equals(a.getPackageName()) && sameSignature(a, p);
            } catch (Exception ignored) { }
            a.runOnUiThread(good ? ok : bad);
        }).start();
    }

    @SuppressWarnings("deprecation")
    private static boolean sameSignature(Context c, PackageInfo archive) {
        try {
            PackageInfo installed = c.getPackageManager().getPackageInfo(c.getPackageName(), PackageManager.GET_SIGNATURES);
            Signature[] current = installed.signatures;
            Signature[] candidate = archive.signatures;
            if (current == null || candidate == null || current.length == 0 || current.length != candidate.length) return false;
            for (int i = 0; i < current.length; i++)
                if (!Arrays.equals(current[i].toByteArray(), candidate[i].toByteArray())) return false;
            return true;
        } catch (Exception e) {
            return false;
        }
    }

    private static void install(Activity a, File apk) {
        try {
            if (!a.getPackageManager().canRequestPackageInstalls()) {
                say(a, "Izinkan AltoDrum memasang aplikasi, lalu kembali dan tekan Pasang.");
                a.startActivity(new Intent(Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES, Uri.parse("package:" + a.getPackageName())));
                return;
            }
            Uri uri = FileProvider.getUriForFile(a, a.getPackageName() + ".provider", apk);
            a.startActivity(new Intent(Intent.ACTION_VIEW).setDataAndType(uri, "application/vnd.android.package-archive")
                    .addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION));
        } catch (Exception e) { say(a, "Tidak dapat membuka pemasang: " + e.getMessage()); }
    }

    private static void say(Context c, String s) { Toast.makeText(c, s, Toast.LENGTH_LONG).show(); }
}
