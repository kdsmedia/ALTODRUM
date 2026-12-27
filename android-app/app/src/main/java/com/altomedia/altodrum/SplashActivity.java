package com.altomedia.altodrum;

import android.app.Activity;
import android.content.Intent;
import android.content.res.AssetFileDescriptor;
import android.content.res.Configuration;
import android.graphics.Color;
import android.graphics.SurfaceTexture;
import android.media.MediaPlayer;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.util.Log;
import android.view.Gravity;
import android.view.Surface;
import android.view.TextureView;
import android.view.View;
import android.view.Window;
import android.view.WindowManager;
import android.widget.FrameLayout;

import java.io.File;
import java.io.FileOutputStream;
import java.io.InputStream;

/** Splashscreen video intro (sekitar 5 detik), lalu masuk ke MainActivity. */
public final class SplashActivity extends Activity implements TextureView.SurfaceTextureListener {
    private static final String TAG = "AltoSplash";
    private static final long FALLBACK_MS = 8000L;
    private TextureView texture;
    private MediaPlayer player;
    private Surface surface;
    private File videoFile;
    private boolean resumed, prepared, completed, launched;

    private final Runnable launchRunnable = this::launch;

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        Log.d(TAG, "onCreate");
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        getWindow().setStatusBarColor(Color.BLACK);
        getWindow().setNavigationBarColor(Color.BLACK);
        if (Build.VERSION.SDK_INT >= 28) {
            WindowManager.LayoutParams lp = getWindow().getAttributes();
            lp.layoutInDisplayCutoutMode = WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
            getWindow().setAttributes(lp);
        }
        hideSystemUi();

        videoFile = prepareVideo();

        FrameLayout root = new FrameLayout(this);
        root.setBackgroundColor(Color.BLACK);
        texture = new TextureView(this);
        texture.setBackgroundColor(Color.BLACK);
        texture.setSurfaceTextureListener(this);
        root.addView(texture, new FrameLayout.LayoutParams(
                FrameLayout.LayoutParams.MATCH_PARENT, FrameLayout.LayoutParams.MATCH_PARENT));
        setContentView(root);
        sizeTexture();
        texture.postDelayed(launchRunnable, FALLBACK_MS);
    }

    @Override public void onSurfaceTextureAvailable(SurfaceTexture st, int width, int height) {
        if (launched || isFinishing() || isDestroyed() || player != null) return;
        Log.d(TAG, "surface available " + width + "x" + height);
        if (surface != null) surface.release();
        surface = new Surface(st);
        startPlayer();
    }

    @Override public void onSurfaceTextureSizeChanged(SurfaceTexture st, int width, int height) {
        Log.d(TAG, "surface size " + width + "x" + height);
    }

    @Override public boolean onSurfaceTextureDestroyed(SurfaceTexture st) {
        Log.d(TAG, "surface destroyed");
        releasePlayer();
        return true;
    }

    @Override public void onSurfaceTextureUpdated(SurfaceTexture st) { }

    private void startPlayer() {
        if (launched || isFinishing() || isDestroyed()) return;
        if (player != null || surface == null) return;
        MediaPlayer mp = new MediaPlayer();
        player = mp;
        mp.setSurface(surface);
        mp.setOnPreparedListener(p -> {
            if (p != player || launched || isFinishing() || isDestroyed()) return;
            prepared = true;
            Log.d(TAG, "prepared duration=" + p.getDuration() + " video="
                    + p.getVideoWidth() + "x" + p.getVideoHeight());
            p.setLooping(false);
            scheduleFallback(p.getDuration());
            if (resumed) p.start();
        });
        mp.setOnCompletionListener(p -> {
            if (p != player || launched) return;
            Log.d(TAG, "completed");
            completed = true;
            if (resumed) launch();
        });
        mp.setOnErrorListener((p, what, extra) -> {
            if (p != player || launched) return true;
            Log.e(TAG, "video error what=" + what + " extra=" + extra);
            completed = true;
            if (resumed) launch();
            return true;
        });
        try {
            if (videoFile != null) {
                Log.d(TAG, "play file bytes=" + videoFile.length());
                mp.setDataSource(videoFile.getAbsolutePath());
            } else {
                Log.w(TAG, "play raw resource URI");
                mp.setDataSource(this, Uri.parse("android.resource://" + getPackageName() + "/" + R.raw.intro));
            }
            mp.prepareAsync();
        } catch (Exception e) {
            Log.e(TAG, "set data source", e);
            releasePlayer();
            launch();
        }
    }

    private void releasePlayer() {
        prepared = false;
        if (player != null) {
            try { player.reset(); } catch (Exception ignored) { }
            try { player.release(); } catch (Exception ignored) { }
            player = null;
        }
        if (surface != null) {
            try { surface.release(); } catch (Exception ignored) { }
            surface = null;
        }
    }

    private void sizeTexture() {
        int sw = getResources().getDisplayMetrics().widthPixels;
        int sh = getResources().getDisplayMetrics().heightPixels;
        int vw = sw, vh = Math.round(sw * 9f / 16f);
        if (vh > sh) {
            vh = sh;
            vw = Math.round(sh * 16f / 9f);
        }
        texture.setLayoutParams(new FrameLayout.LayoutParams(vw, vh, Gravity.CENTER));
    }

    @Override public void onConfigurationChanged(Configuration newConfig) {
        super.onConfigurationChanged(newConfig);
        if (texture != null) sizeTexture();
    }

    private File prepareVideo() {
        File f = new File(getCacheDir(), "intro.mp4");
        long rawLen = -1;
        try (AssetFileDescriptor afd = getResources().openRawResourceFd(R.raw.intro)) {
            if (afd != null) rawLen = afd.getLength();
        } catch (Exception e) {
            Log.w(TAG, "raw fd", e);
        }
        if (f.length() > 0 && (rawLen <= 0 || f.length() == rawLen)) return f;

        File tmp = new File(getCacheDir(), "intro.tmp");
        try (InputStream in = getResources().openRawResource(R.raw.intro);
             FileOutputStream out = new FileOutputStream(tmp)) {
            byte[] buf = new byte[8192];
            int n;
            while ((n = in.read(buf)) > 0) out.write(buf, 0, n);
        } catch (Exception e) {
            Log.e(TAG, "copy video", e);
            tmp.delete();
            return null;
        }
        if (f.exists() && !f.delete()) {
            Log.e(TAG, "delete old cache video");
            tmp.delete();
            return null;
        }
        if (!tmp.renameTo(f)) {
            Log.e(TAG, "rename cache video");
            tmp.delete();
            return null;
        }
        Log.d(TAG, "copied bytes=" + f.length());
        return f;
    }

    private void scheduleFallback(long durationMs) {
        if (texture == null) return;
        texture.removeCallbacks(launchRunnable);
        long delay = durationMs > 0 ? durationMs + 3000L : FALLBACK_MS;
        texture.postDelayed(launchRunnable, Math.max(1500L, delay));
    }

    private void launch() {
        if (launched) return;
        launched = true;
        Log.d(TAG, "launch main");
        if (texture != null) texture.removeCallbacks(launchRunnable);
        releasePlayer();
        Intent i = new Intent(this, MainActivity.class);
        i.addFlags(Intent.FLAG_ACTIVITY_CLEAR_TOP | Intent.FLAG_ACTIVITY_SINGLE_TOP);
        startActivity(i);
        overridePendingTransition(android.R.anim.fade_in, android.R.anim.fade_out);
        finish();
    }

    @Override protected void onResume() {
        super.onResume();
        resumed = true;
        hideSystemUi();
        if (launched) return;
        if (completed) { launch(); return; }
        if (player != null && prepared) {
            player.start();
            texture.postDelayed(launchRunnable, FALLBACK_MS);
        } else if (texture != null && texture.isAvailable()) {
            startPlayer();
            texture.postDelayed(launchRunnable, FALLBACK_MS);
        }
    }

    @Override protected void onPause() {
        resumed = false;
        if (!launched && player != null && prepared) {
            try { player.pause(); } catch (Exception ignored) { }
        }
        if (texture != null) texture.removeCallbacks(launchRunnable);
        super.onPause();
    }

    @Override protected void onDestroy() {
        if (texture != null) texture.removeCallbacks(launchRunnable);
        releasePlayer();
        super.onDestroy();
    }

    @Override public void onBackPressed() { launch(); }

    @Override public void onWindowFocusChanged(boolean hasFocus) {
        super.onWindowFocusChanged(hasFocus);
        if (hasFocus) hideSystemUi();
    }

    @SuppressWarnings("deprecation")
    private void hideSystemUi() {
        Window w = getWindow();
        w.setFlags(WindowManager.LayoutParams.FLAG_FULLSCREEN, WindowManager.LayoutParams.FLAG_FULLSCREEN);
        w.getDecorView().setSystemUiVisibility(
                View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
                        | View.SYSTEM_UI_FLAG_FULLSCREEN
                        | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
                        | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
                        | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN
                        | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
    }
}
