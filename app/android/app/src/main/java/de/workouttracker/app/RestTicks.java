package de.workouttracker.app;

import android.content.Context;
import android.media.AudioAttributes;
import android.os.Build;
import android.os.VibrationAttributes;
import android.os.VibrationEffect;
import android.os.Vibrator;

/** Vibration at the end of the rest: two short pulses two and one second before, a long one together with the bell. */
final class RestTicks {

    /** Clearly earlier than two seconds because Android can deliver the alarm late. */
    static final long LEAD = 3500;
    private static final int COUNT = 2;
    private static final int LENGTH = 45;
    private static final int STRENGTH = 90;
    private static final int LONG = 450;
    private static final int LONG_STRENGTH = 140;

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
        vibrate(vibrator, VibrationEffect.createWaveform(timings, strengths, -1));
    }

    /** The long pulse only starts with the bell itself. That keeps both together, even if Android delays the alarm. */
    static void playEnd(Context context) {
        Vibrator vibrator = context.getSystemService(Vibrator.class);
        if (vibrator == null || !vibrator.hasVibrator()) return;
        vibrate(vibrator, VibrationEffect.createOneShot(LONG, vibrator.hasAmplitudeControl() ? LONG_STRENGTH : VibrationEffect.DEFAULT_AMPLITUDE));
    }

    private static void vibrate(Vibrator vibrator, VibrationEffect effect) {
        // Marked as an alarm, otherwise Android suppresses the vibration on a locked phone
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
