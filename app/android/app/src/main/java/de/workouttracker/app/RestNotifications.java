package de.workouttracker.app;

import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.media.AudioAttributes;
import android.media.RingtoneManager;
import androidx.core.app.NotificationCompat;

/** Benachrichtigungen des Pausen-Timers: stiller Countdown und lauter Alarm am Ende. */
final class RestNotifications {

    private static final String COUNTDOWN = "rest_countdown";
    private static final String ALARM = "rest_alarm";
    private static final int COUNTDOWN_ID = 1;
    private static final int ALARM_ID = 2;
    private static final long[] PATTERN = { 0, 300, 150, 300, 150, 500 };

    private RestNotifications() {}

    static void showCountdown(Context context, long endAt) {
        NotificationManager manager = manager(context);
        manager.cancel(ALARM_ID);
        manager.notify(COUNTDOWN_ID, new NotificationCompat.Builder(context, COUNTDOWN)
            .setSmallIcon(R.drawable.ic_rest_timer)
            .setContentTitle("Pause läuft")
            .setWhen(endAt)
            .setShowWhen(true)
            .setUsesChronometer(true)
            .setChronometerCountDown(true)
            .setTimeoutAfter(Math.max(1, endAt - System.currentTimeMillis()))
            .setOngoing(true)
            .setSilent(true)
            .setVisibility(NotificationCompat.VISIBILITY_PUBLIC)
            .setContentIntent(openApp(context))
            .build());
    }

    static void showAlarm(Context context) {
        NotificationManager manager = manager(context);
        manager.cancel(COUNTDOWN_ID);
        manager.notify(ALARM_ID, new NotificationCompat.Builder(context, ALARM)
            .setSmallIcon(R.drawable.ic_rest_timer)
            .setContentTitle("Pause vorbei")
            .setContentText("Weiter mit dem nächsten Satz")
            .setCategory(NotificationCompat.CATEGORY_ALARM)
            .setPriority(NotificationCompat.PRIORITY_HIGH)
            .setVisibility(NotificationCompat.VISIBILITY_PUBLIC)
            .setAutoCancel(true)
            .setTimeoutAfter(60_000)
            .setContentIntent(openApp(context))
            .build());
    }

    static void clear(Context context) {
        NotificationManager manager = manager(context);
        manager.cancel(COUNTDOWN_ID);
        manager.cancel(ALARM_ID);
    }

    static PendingIntent openApp(Context context) {
        Intent intent = new Intent(context, MainActivity.class).setFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP);
        return PendingIntent.getActivity(context, 0, intent, PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
    }

    static PendingIntent alarmIntent(Context context) {
        return PendingIntent.getBroadcast(context, 0, new Intent(context, RestAlarmReceiver.class),
            PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
    }

    private static NotificationManager manager(Context context) {
        NotificationManager manager = context.getSystemService(NotificationManager.class);
        manager.createNotificationChannel(
            new NotificationChannel(COUNTDOWN, "Laufende Pause", NotificationManager.IMPORTANCE_LOW));
        NotificationChannel alarm = new NotificationChannel(ALARM, "Pause vorbei", NotificationManager.IMPORTANCE_HIGH);
        alarm.setSound(RingtoneManager.getDefaultUri(RingtoneManager.TYPE_NOTIFICATION),
            new AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_ALARM)
                .setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION).build());
        alarm.enableVibration(true);
        alarm.setVibrationPattern(PATTERN);
        alarm.setLockscreenVisibility(NotificationCompat.VISIBILITY_PUBLIC);
        manager.createNotificationChannel(alarm);
        return manager;
    }
}
