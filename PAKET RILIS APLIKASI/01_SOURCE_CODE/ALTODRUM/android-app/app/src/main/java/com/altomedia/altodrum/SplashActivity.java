package com.altomedia.altodrum;

import android.annotation.SuppressLint;
import android.content.Intent;
import android.content.res.AssetFileDescriptor;
import android.graphics.Color;
import android.media.MediaPlayer;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.util.Log;
import android.view.Gravity;
import android.view.View;
import android.view.Window;
import android.view.WindowManager;
import android.widget.FrameLayout;

import androidx.activity.ComponentActivity;
import androidx.activity.OnBackPressedCallback;

import java.io.File;
import java.io.FileOutputStream;
import java.io.InputStream;

/** Splashscreen video intro (sekitar 5 detik), lalu masuk ke MainActivity. */
@SuppressLint("CustomSplashScreen")
public final class SplashActivity extends ComponentActivity {
    private static final String TAG = "AltoSplash";
    private static final long FALLBACK_MS = 8000L;
    private FullScreenVideoView video;
    private boolean resumed, completed, launched;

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

        FrameLayout root = new FrameLayout(this);
        root.setBackgroundColor(Color.BLACK);
        video = new FullScreenVideoView(this);
        video.setBackgroundColor(Color.BLACK);
        video.setKeepScreenOn(true);
        // SurfaceView default z-order is behind the window; keep the video
        // above the black window background so it cannot be covered.
        video.setZOrderOnTop(true);
        root.addView(video, new FrameLayout.LayoutParams(
                FrameLayout.LayoutParams.MATCH_PARENT, FrameLayout.LayoutParams.MATCH_PARENT, Gravity.CENTER));
        setContentView(root);
        getOnBackPressedDispatcher().addCallback(this, new OnBackPressedCallback(true) {
            @Override public void handleOnBackPressed() { launch(); }
        });

        video.setOnPreparedListener(mp -> {
            if (launched || isFinishing() || isDestroyed()) return;
            Log.d(TAG, "prepared duration=" + mp.getDuration() + " video="
                    + mp.getVideoWidth() + "x" + mp.getVideoHeight());
            mp.setLooping(false);
            try {
                mp.setVideoScalingMode(MediaPlayer.VIDEO_SCALING_MODE_SCALE_TO_FIT_WITH_CROPPING);
            } catch (Exception e) {
                Log.w(TAG, "scaling mode", e);
            }
            scheduleFallback(mp.getDuration());
            if (resumed) video.start();
        });
        video.setOnCompletionListener(mp -> {
            Log.d(TAG, "completed");
            completed = true;
            if (resumed) launch();
        });
        video.setOnErrorListener((mp, what, extra) -> {
            Log.e(TAG, "video error what=" + what + " extra=" + extra);
            completed = true;
            if (resumed) launch();
            return true;
        });

        File cached = prepareVideo();
        try {
            if (cached != null) {
                Log.d(TAG, "play file bytes=" + cached.length());
                video.setVideoPath(cached.getAbsolutePath());
            } else {
                Log.w(TAG, "cache copy failed; trying raw resource URI");
                video.setVideoURI(Uri.parse("android.resource://" + getPackageName() + "/" + R.raw.intro));
            }
        } catch (Exception e) {
            Log.e(TAG, "set video", e);
            launch();
            return;
        }
        video.postDelayed(launchRunnable, FALLBACK_MS);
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
        if (video == null) return;
        video.removeCallbacks(launchRunnable);
        long delay = durationMs > 0 ? durationMs + 3000L : FALLBACK_MS;
        video.postDelayed(launchRunnable, Math.max(1500L, delay));
    }

    private void launch() {
        if (launched) return;
        launched = true;
        Log.d(TAG, "launch main");
        if (video != null) {
            video.removeCallbacks(launchRunnable);
            video.stopPlayback();
        }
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
        if (video != null) {
            video.start();
            video.removeCallbacks(launchRunnable);
            video.postDelayed(launchRunnable, FALLBACK_MS);
        }
    }

    @Override protected void onPause() {
        resumed = false;
        if (!launched && video != null) {
            video.pause();
            video.removeCallbacks(launchRunnable);
        }
        super.onPause();
    }

    @Override protected void onDestroy() {
        if (video != null) {
            video.removeCallbacks(launchRunnable);
            video.stopPlayback();
        }
        super.onDestroy();
    }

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
