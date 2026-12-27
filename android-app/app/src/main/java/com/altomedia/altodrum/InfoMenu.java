package com.altomedia.altodrum;

import android.app.Activity;
import android.app.Dialog;
import android.content.ActivityNotFoundException;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageInfo;
import android.content.res.ColorStateList;
import android.graphics.Typeface;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.GradientDrawable;
import android.graphics.drawable.RippleDrawable;
import android.net.Uri;
import android.os.Build;
import android.text.TextUtils;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.view.Window;
import android.view.WindowManager;
import android.widget.FrameLayout;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import android.widget.Toast;

/** Popup pengaturan/info dengan panel gelap, kartu menu, dan dialog teks yang konsisten. */
final class InfoMenu {
    private static final int CYAN = 0xFF5FD4F5;
    private static final int WHITE = 0xFFE8EAED;
    private static final int GREY = 0xFF9AA3AE;
    private static final int DIM = 0xFF7F8A96;
    private static final int PANEL = 0xFF1B1F25;
    private static final int ROW = 0xFF232830;
    private static final int STROKE = 0x335FD4F5;
    private static final String GUIDE_URL =
            "https://github.com/kdsmedia/ALTODRUM/blob/main/TUTORIAL_ESP32_PIEZO.txt";

    private static final String ABOUT = "AltoDrum adalah modul suara drum elektronik dan pengontrol untuk perangkat drum rakitan "
            + "berbasis ESP32.\n\nFitur: 10 drum kit, mixer per pad, trigger setup, dan MIDI Studio "
            + "(MIDI Out/In USB & Bluetooth, note per pad, learn, program change, clock, velocity curve, panic, monitor).\n\n"
            + "Pengembang: ALTOMEDIA INDONESIA.";

    private static final String PRIVACY = "AltoDrum tidak meminta akses kontak, mikrofon, atau penyimpanan, "
            + "dan tidak mengumpulkan atau mengirim data pribadi.\n\n"
            + "Internet hanya dipakai untuk memeriksa pembaruan di GitHub; GitHub dapat mencatat alamat IP Anda "
            + "sesuai kebijakannya.\n\n"
            + "Akses USB dipakai untuk membaca data pukulan dari ESP32 dan, bila Anda mengaktifkan MIDI Studio, "
            + "untuk mengirim/menerima MIDI ke perangkat MIDI USB. Data MIDI tidak disimpan atau dikirim ke server.\n\n"
            + "Bluetooth hanya dipakai saat Anda menekan BT untuk memindai/menyambung perangkat MIDI Bluetooth. "
            + "Pada Android 11 ke bawah, pemindaian BLE memerlukan izin lokasi; aplikasi tidak memakai lokasi "
            + "untuk keperluan lain.\n\n"
            + "Menghubungi admin atau memberi rating akan membuka aplikasi email atau Play Store, yang memiliki "
            + "kebijakan privasi sendiri.";

    private static final String DISCLAIMER = "Aplikasi disediakan apa adanya. Rangkaian elektronik rakitan adalah "
            + "tanggung jawab pengguna. Sambungan piezo atau catu daya yang salah dapat merusak ESP32, ponsel, "
            + "atau amplifier. Latensi dan kestabilan berbeda pada tiap perangkat. Mulailah pengujian audio "
            + "pada volume rendah.";

    static void show(Activity a) {
        Dialog d = new Dialog(a);
        d.requestWindowFeature(Window.FEATURE_NO_TITLE);
        d.setCanceledOnTouchOutside(true);

        LinearLayout panel = panel(a);
        panel.addView(header(a, d));

        MaxHeightScrollView scroll = new MaxHeightScrollView(a);
        scroll.setMaxHeight(Math.round(a.getResources().getDisplayMetrics().heightPixels * .45f));
        LinearLayout list = new LinearLayout(a);
        list.setOrientation(LinearLayout.VERTICAL);
        scroll.addView(list, new ScrollView.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        panel.addView(scroll, new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));

        section(a, list, "APLIKASI");
        row(a, list, "i", CYAN, "Tentang", "Tentang aplikasi dan fitur", () -> {
            d.dismiss();
            text(a, "Tentang", ABOUT);
        });
        row(a, list, "#", 0xFFB794FF, "Versi Aplikasi", versionShort(a), () -> {
            d.dismiss();
            text(a, "Versi Aplikasi", version(a));
        });
        row(a, list, "U", 0xFF46E08A, "Periksa Pembaruan", "Cek rilis terbaru di GitHub", () -> {
            d.dismiss();
            Updater.check(a, true);
        });

        section(a, list, "PANDUAN");
        row(a, list, "?", 0xFFFFC24D, "Panduan ESP32 + Piezo", "Wiring, upload firmware, kalibrasi", () -> {
            d.dismiss();
            open(a, new Intent(Intent.ACTION_VIEW, Uri.parse(GUIDE_URL)), "Browser tidak ditemukan.");
        });

        section(a, list, "DUKUNGAN");
        row(a, list, "@", 0xFFFF7AC6, "Hubungi Admin", "Email dukungan ALTOMEDIA", () -> {
            d.dismiss();
            open(a, new Intent(Intent.ACTION_SENDTO, Uri.parse("mailto:"))
                    .putExtra(Intent.EXTRA_EMAIL, new String[]{"altomediaindonesia@gmail.com"})
                    .putExtra(Intent.EXTRA_SUBJECT, "AltoDrum"), "Aplikasi email tidak ditemukan.");
        });
        row(a, list, "*", 0xFFFFA23A, "Beri Rating", "Dukung di Play Store", () -> {
            d.dismiss();
            rate(a);
        });

        section(a, list, "LEGAL");
        row(a, list, "P", CYAN, "Kebijakan Privasi", "Data, izin, USB, dan Bluetooth", () -> {
            d.dismiss();
            text(a, "Kebijakan Privasi", PRIVACY);
        });
        row(a, list, "!", 0xFFFF5A36, "Disclaimer", "Batasan dan keamanan perangkat", () -> {
            d.dismiss();
            text(a, "Disclaimer", DISCLAIMER);
        });

        panel.addView(footer(a));

        FrameLayout shell = new FrameLayout(a);
        shell.setPadding(dp(a, 8), dp(a, 8), dp(a, 8), dp(a, 8));
        shell.addView(panel, new FrameLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        d.setContentView(shell);
        Frame.apply(d);
        d.show();
        Window w = d.getWindow();
        if (w != null) {
            w.setLayout(dialogWidth(a), ViewGroup.LayoutParams.WRAP_CONTENT);
            w.setDimAmount(.62f);
            w.addFlags(WindowManager.LayoutParams.FLAG_DIM_BEHIND);
        }
    }

    private static LinearLayout panel(Activity a) {
        LinearLayout p = new LinearLayout(a);
        p.setOrientation(LinearLayout.VERTICAL);
        p.setPadding(dp(a, 16), dp(a, 14), dp(a, 16), dp(a, 12));
        p.setBackground(panelBg(a, PANEL, 16, STROKE, 1));
        return p;
    }

    private static View header(Activity a, Dialog d) {
        LinearLayout h = new LinearLayout(a);
        h.setOrientation(LinearLayout.HORIZONTAL);
        h.setGravity(Gravity.CENTER_VERTICAL);
        h.setPadding(dp(a, 4), 0, 0, dp(a, 10));

        ImageView icon = new ImageView(a);
        icon.setImageResource(R.mipmap.ic_launcher);
        icon.setScaleType(ImageView.ScaleType.CENTER_CROP);
        LinearLayout.LayoutParams ilp = new LinearLayout.LayoutParams(dp(a, 44), dp(a, 44));
        ilp.rightMargin = dp(a, 12);
        h.addView(icon, ilp);

        LinearLayout col = new LinearLayout(a);
        col.setOrientation(LinearLayout.VERTICAL);
        TextView title = new TextView(a);
        title.setText("PENGATURAN");
        title.setTextColor(WHITE);
        title.setTextSize(20);
        title.setTypeface(Typeface.DEFAULT_BOLD);
        TextView sub = new TextView(a);
        sub.setText("AltoDrum  •  ALTOMEDIA INDONESIA");
        sub.setTextColor(DIM);
        sub.setTextSize(11);
        sub.setPadding(0, dp(a, 2), 0, 0);
        col.addView(title);
        col.addView(sub);
        h.addView(col, new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1));

        TextView close = new TextView(a);
        close.setText("×");
        close.setTextColor(GREY);
        close.setTextSize(26);
        close.setGravity(Gravity.CENTER);
        close.setContentDescription("Tutup");
        close.setBackground(ripple(a, panelBg(a, 0x00000000, 20, 0, 0)));
        close.setOnClickListener(v -> d.dismiss());
        h.addView(close, new LinearLayout.LayoutParams(dp(a, 40), dp(a, 40)));
        return h;
    }

    private static void section(Activity a, LinearLayout parent, String label) {
        TextView t = new TextView(a);
        t.setText(label);
        t.setTextColor(DIM);
        t.setTextSize(10);
        t.setTypeface(Typeface.DEFAULT_BOLD);
        t.setLetterSpacing(.12f);
        t.setPadding(dp(a, 6), dp(a, 14), dp(a, 6), dp(a, 6));
        parent.addView(t);
    }

    private static void row(Activity a, LinearLayout parent, String glyph, int accent,
                            String title, String subtitle, Runnable action) {
        LinearLayout row = new LinearLayout(a);
        row.setOrientation(LinearLayout.HORIZONTAL);
        row.setGravity(Gravity.CENTER_VERTICAL);
        row.setMinimumHeight(dp(a, 58));
        row.setPadding(dp(a, 12), dp(a, 10), dp(a, 10), dp(a, 10));
        row.setBackground(ripple(a, panelBg(a, ROW, 12, 0, 0)));
        row.setClickable(true);
        row.setFocusable(true);
        row.setContentDescription(title + ". " + subtitle);
        row.setOnClickListener(v -> action.run());

        TextView icon = new TextView(a);
        icon.setText(glyph);
        icon.setTextColor(accent);
        icon.setTextSize(16);
        icon.setTypeface(Typeface.DEFAULT_BOLD);
        icon.setGravity(Gravity.CENTER);
        GradientDrawable circle = new GradientDrawable();
        circle.setShape(GradientDrawable.OVAL);
        circle.setColor((accent & 0x00FFFFFF) | 0x22000000);
        icon.setBackground(circle);
        LinearLayout.LayoutParams ilp = new LinearLayout.LayoutParams(dp(a, 36), dp(a, 36));
        ilp.rightMargin = dp(a, 12);
        row.addView(icon, ilp);

        LinearLayout col = new LinearLayout(a);
        col.setOrientation(LinearLayout.VERTICAL);
        TextView t = new TextView(a);
        t.setText(title);
        t.setTextColor(WHITE);
        t.setTextSize(15);
        t.setTypeface(Typeface.DEFAULT_BOLD);
        t.setMaxLines(2);
        t.setEllipsize(TextUtils.TruncateAt.END);
        TextView s = new TextView(a);
        s.setText(subtitle);
        s.setTextColor(GREY);
        s.setTextSize(11);
        s.setPadding(0, dp(a, 2), 0, 0);
        s.setMaxLines(2);
        s.setEllipsize(TextUtils.TruncateAt.END);
        col.addView(t);
        col.addView(s);
        row.addView(col, new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1));

        TextView arrow = new TextView(a);
        arrow.setText("›");
        arrow.setTextColor(DIM);
        arrow.setTextSize(22);
        arrow.setGravity(Gravity.CENTER);
        row.addView(arrow, new LinearLayout.LayoutParams(dp(a, 24), dp(a, 36)));

        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        lp.bottomMargin = dp(a, 8);
        parent.addView(row, lp);
    }

    private static View footer(Activity a) {
        LinearLayout f = new LinearLayout(a);
        f.setOrientation(LinearLayout.VERTICAL);
        f.setPadding(dp(a, 6), dp(a, 10), dp(a, 6), 0);
        View line = new View(a);
        line.setBackgroundColor(0x1FFFFFFF);
        f.addView(line, new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, dp(a, 1)));
        TextView t = new TextView(a);
        t.setText("ALTOMEDIA INDONESIA  •  " + versionShort(a));
        t.setTextColor(DIM);
        t.setTextSize(10);
        t.setGravity(Gravity.CENTER);
        t.setPadding(0, dp(a, 8), 0, 0);
        f.addView(t);
        return f;
    }

    private static void text(Activity a, String title, String body) {
        Dialog d = new Dialog(a);
        d.requestWindowFeature(Window.FEATURE_NO_TITLE);
        d.setCanceledOnTouchOutside(true);

        LinearLayout panel = panel(a);
        TextView t = new TextView(a);
        t.setText(title);
        t.setTextColor(CYAN);
        t.setTextSize(18);
        t.setTypeface(Typeface.DEFAULT_BOLD);
        t.setPadding(dp(a, 4), 0, dp(a, 4), dp(a, 8));
        panel.addView(t);

        MaxHeightScrollView scroll = new MaxHeightScrollView(a);
        scroll.setMaxHeight(Math.round(a.getResources().getDisplayMetrics().heightPixels * .45f));
        TextView bodyView = new TextView(a);
        bodyView.setText(body);
        bodyView.setTextColor(0xFFD7DCE2);
        bodyView.setTextSize(14);
        bodyView.setLineSpacing(dp(a, 4), 1.15f);
        bodyView.setTextIsSelectable(true);
        bodyView.setPadding(dp(a, 4), 0, dp(a, 4), dp(a, 6));
        scroll.addView(bodyView, new ScrollView.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        panel.addView(scroll, new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));

        TextView close = new TextView(a);
        close.setText("TUTUP");
        close.setTextColor(0xFF101216);
        close.setTextSize(13);
        close.setTypeface(Typeface.DEFAULT_BOLD);
        close.setGravity(Gravity.CENTER);
        close.setPadding(dp(a, 16), dp(a, 10), dp(a, 16), dp(a, 10));
        close.setBackground(ripple(a, panelBg(a, CYAN, 10, 0, 0)));
        close.setOnClickListener(v -> d.dismiss());
        LinearLayout.LayoutParams clp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        clp.topMargin = dp(a, 10);
        panel.addView(close, clp);

        FrameLayout shell = new FrameLayout(a);
        shell.setPadding(dp(a, 8), dp(a, 8), dp(a, 8), dp(a, 8));
        shell.addView(panel, new FrameLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        d.setContentView(shell);
        Frame.apply(d);
        d.show();
        Window w = d.getWindow();
        if (w != null) {
            w.setLayout(dialogWidth(a), ViewGroup.LayoutParams.WRAP_CONTENT);
            w.setDimAmount(.62f);
            w.addFlags(WindowManager.LayoutParams.FLAG_DIM_BEHIND);
        }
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
            String name = p.versionName == null ? "?" : p.versionName;
            return "Versi " + name + "\nBuild " + code + "\n" + p.packageName;
        } catch (Exception e) { return "Versi tidak diketahui"; }
    }

    @SuppressWarnings("deprecation")
    private static String versionShort(Context c) {
        try {
            PackageInfo p = c.getPackageManager().getPackageInfo(c.getPackageName(), 0);
            long code = Build.VERSION.SDK_INT >= 28 ? p.getLongVersionCode() : p.versionCode;
            String name = p.versionName == null ? "?" : p.versionName;
            return "v" + name + " (" + code + ")";
        } catch (Exception e) { return "v?"; }
    }

    private static int dialogWidth(Context c) {
        int screen = c.getResources().getDisplayMetrics().widthPixels;
        return Math.min(screen - dp(c, 24), dp(c, 560));
    }

    private static int dp(Context c, float v) {
        return Math.round(v * c.getResources().getDisplayMetrics().density);
    }

    private static GradientDrawable panelBg(Context c, int color, float radiusDp, int strokeColor, float strokeDp) {
        GradientDrawable g = new GradientDrawable();
        g.setColor(color);
        g.setCornerRadius(dp(c, radiusDp));
        if (strokeDp > 0) g.setStroke(dp(c, strokeDp), strokeColor);
        return g;
    }

    private static Drawable ripple(Context c, Drawable content) {
        return new RippleDrawable(ColorStateList.valueOf(0x33FFFFFF), content, null);
    }

    /** ScrollView yang tidak pernah melebihi tinggi tertentu, supaya dialog tetap muat. */
    private static final class MaxHeightScrollView extends ScrollView {
        private int maxHeight;

        MaxHeightScrollView(Context c) { super(c); }

        void setMaxHeight(int h) { maxHeight = h; }

        @Override protected void onMeasure(int widthSpec, int heightSpec) {
            if (maxHeight > 0) {
                int mode = MeasureSpec.getMode(heightSpec);
                int size = MeasureSpec.getSize(heightSpec);
                if (mode == MeasureSpec.UNSPECIFIED || size > maxHeight) {
                    heightSpec = MeasureSpec.makeMeasureSpec(maxHeight, MeasureSpec.AT_MOST);
                }
            }
            super.onMeasure(widthSpec, heightSpec);
        }
    }
}
