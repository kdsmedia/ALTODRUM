package com.altomedia.altodrum;

import android.app.Activity;
import android.content.Intent;
import android.graphics.Color;
import android.media.MediaPlayer;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.view.View;
import android.view.Window;
import android.view.WindowManager;
import android.widget.FrameLayout;
import android.widget.VideoView;

/** Splashscreen video intro (sekitar 5 detik), lalu masuk ke MainActivity. */
public final class SplashActivity extends Activity {
    private static final long FALLBACK_MS = 8000L;
    private VideoView video;
    private boolean resumed, completed, launched;

    private final Runnable launchRunnable = this::launch;

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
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
        video = new VideoView(this);
        video.setBackgroundColor(Color.BLACK);
        video.setKeepScreenOn(true);
        root.addView(video, new FrameLayout.LayoutParams(
                FrameLayout.LayoutParams.MATCH_PARENT, FrameLayout.LayoutParams.MATCH_PARENT));
        setContentView(root);

        video.setOnPreparedListener(mp -> {
            if (launched || isFinishing() || isDestroyed()) return;
            mp.setLooping(false);
            mp.setVolume(0f, 0f);
            try {
                int w = mp.getVideoWidth(), h = mp.getVideoHeight();
                if (w > 0 && h > 0) {
                    float va = w / (float) h;
                    float sa = getResources().getDisplayMetrics().widthPixels
                            / (float) getResources().getDisplayMetrics().heightPixels;
                    boolean close = Math.abs(va - sa) <= .25f;
                    mp.setVideoScalingMode(close
                            ? MediaPlayer.VIDEO_SCALING_MODE_SCALE_TO_FIT_WITH_CROPPING
                            : MediaPlayer.VIDEO_SCALING_MODE_SCALE_TO_FIT);
                }
            } catch (Exception ignored) { }
            scheduleFallback(mp.getDuration());
            if (resumed) video.start();
        });
        video.setOnCompletionListener(mp -> {
            completed = true;
            if (resumed) launch();
        });
        video.setOnErrorListener((mp, what, extra) -> {
            completed = true;
            if (resumed) launch();
            return true;
        });
        try {
            video.setVideoURI(Uri.parse("android.resource://" + getPackageName() + "/" + R.raw.intro));
        } catch (Exception e) {
            launch();
            return;
        }
        video.postDelayed(launchRunnable, FALLBACK_MS);
    }

    private void scheduleFallback(long durationMs) {
        if (video == null) return;
        video.removeCallbacks(launchRunnable);
        long delay = durationMs > 0 ? durationMs + 1500L : FALLBACK_MS;
        video.postDelayed(launchRunnable, Math.max(1500L, delay));
    }

    private void launch() {
        if (launched) return;
        launched = true;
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
