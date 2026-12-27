package de.workouttracker.app;

import android.content.Context;
import android.media.AudioAttributes;
import android.os.Build;
import android.os.VibrationAttributes;
import android.os.VibrationEffect;
import android.os.Vibrator;

/** Drei leichte Impulse in den letzten drei Sekunden der Pause. */
final class RestTicks {

    /** Etwas früher als drei Sekunden, weil Android den Alarm verspätet zustellen kann. */
    static final long LEAD = 3500;
    private static final int COUNT = 3;
    private static final int LENGTH = 45;
    private static final int STRENGTH = 90;

    private RestTicks() {}

    static void play(Context context, long endAt) {
        Vibrator vibrator = context.getSystemService(Vibrator.class);
        long now = System.currentTimeMillis();
        int left = (int) Math.min(COUNT, (endAt - now + 200) / 1000);
        if (vibrator == null || !vibrator.hasVibrator() || left < 1) return;
        long[] timings = new long[left * 2];
        int[] strengths = new int[left * 2];
        for (int i = 0; i < left; i++) {
            timings[2 * i] = i == 0 ? Math.max(0, endAt - left * 1000L - now) : 1000 - LENGTH;
            timings[2 * i + 1] = LENGTH;
            strengths[2 * i + 1] = vibrator.hasAmplitudeControl() ? STRENGTH : VibrationEffect.DEFAULT_AMPLITUDE;
        }
        VibrationEffect effect = VibrationEffect.createWaveform(timings, strengths, -1);
        // Als Alarm gekennzeichnet, sonst unterdrückt Android das Vibrieren bei gesperrtem Handy
        if (Build.VERSION.SDK_INT >= 33) {
            vibrator.vibrate(effect, VibrationAttributes.createForUsage(VibrationAttributes.USAGE_ALARM));
        } else {
            vibrator.vibrate(effect, new AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_ALARM).build());
        }
    }

    static void stop(Context context) {
        Vibrator vibrator = context.getSystemService(Vibrator.class);
        if (vibrator != null) vibrator.cancel();
    }
}
