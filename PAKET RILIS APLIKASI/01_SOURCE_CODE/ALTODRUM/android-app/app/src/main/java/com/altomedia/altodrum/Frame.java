package com.altomedia.altodrum;

import android.app.Dialog;
import android.content.Context;
import android.graphics.*;
import android.graphics.drawable.Drawable;

/** Bingkai dari gambar desain, direntang 9 bagian agar sudutnya tidak gepeng. */
final class Frame extends Drawable {
    private static final int SLICE = 60;   // ukuran sudut pada gambar sumber
    private final Bitmap bmp;
    private final float corner;
    private final Paint paint = new Paint(Paint.FILTER_BITMAP_FLAG | Paint.ANTI_ALIAS_FLAG);

    Frame(Context c, float corner) {
        bmp = BitmapFactory.decodeResource(c.getResources(), R.drawable.frame_lcd);
        this.corner = corner;
    }

    static void apply(Dialog d) {
        float dp = d.getContext().getResources().getDisplayMetrics().density;
        if (d.getWindow() != null) d.getWindow().setBackgroundDrawable(new Frame(d.getContext(), 30 * dp));
    }

    void draw(Canvas c, float l, float t, float r, float b) {
        int[] sx = {0, SLICE, bmp.getWidth() - SLICE, bmp.getWidth()};
        int[] sy = {0, SLICE, bmp.getHeight() - SLICE, bmp.getHeight()};
        float[] x = {l, l + corner, r - corner, r}, y = {t, t + corner, b - corner, b};
        for (int i = 0; i < 3; i++)
            for (int j = 0; j < 3; j++)
                c.drawBitmap(bmp, new Rect(sx[i], sy[j], sx[i + 1], sy[j + 1]), new RectF(x[i], y[j], x[i + 1], y[j + 1]), paint);
    }

    @Override public void draw(Canvas c) { Rect r = getBounds(); draw(c, r.left, r.top, r.right, r.bottom); }
    @Override public boolean getPadding(Rect out) { int p = Math.round(corner * .75f); out.set(p, p, p, p); return true; }
    @Override public void setAlpha(int a) { paint.setAlpha(a); }
    @Override public void setColorFilter(ColorFilter f) { paint.setColorFilter(f); }
    @Override public int getOpacity() { return PixelFormat.TRANSLUCENT; }
}
