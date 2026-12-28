package de.workouttracker.app;

import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.media.AudioAttributes;
import android.net.Uri;
import android.util.Log;
import androidx.core.app.NotificationCompat;

/** Benachrichtigungen des Pausen-Timers: stiller Countdown und Glocke am Ende. */
final class RestNotifications {

    private static final String COUNTDOWN = "rest_countdown";
    private static final String ALARM = "rest_bell";
    /** Kanäle lassen sich nach dem Anlegen nicht mehr ändern, deshalb ersetzt die Glocke den alten Kanal. */
    private static final String OLD_ALARM = "rest_alarm";
    static final String TICK = "de.workouttracker.app.TICK";
    private static final int COUNTDOWN_ID = 1;
    private static final int ALARM_ID = 2;

    private RestNotifications() {}

    /** Merkt sich Sprache und Glocke aus den Einstellungen der App, der Alarm kommt auch ohne laufende App. */
    static void remember(Context context, boolean english, boolean bell) {
        settings(context).edit().putBoolean("english", english).putBoolean("bell", bell).apply();
    }

    private static SharedPreferences settings(Context context) {
        return context.getSharedPreferences("rest", Context.MODE_PRIVATE);
    }

    private static String text(Context context, String german, String english) {
        return settings(context).getBoolean("english", false) ? english : german;
    }

    static void showCountdown(Context context, long endAt) {
        NotificationManager manager = manager(context);
        manager.cancel(ALARM_ID);
        manager.notify(COUNTDOWN_ID, new NotificationCompat.Builder(context, COUNTDOWN)
            .setSmallIcon(R.drawable.ic_rest_timer)
            .setContentTitle(text(context, "Pause läuft", "Resting"))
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
        Log.i("RestTimer", "Glocke um " + System.currentTimeMillis());
        NotificationManager manager = manager(context);
        manager.cancel(COUNTDOWN_ID);
        manager.notify(ALARM_ID, new NotificationCompat.Builder(context, ALARM)
            .setSmallIcon(R.drawable.ic_rest_timer)
            .setContentTitle(text(context, "Pause vorbei", "Rest is over"))
            .setContentText(text(context, "Weiter mit dem nächsten Satz", "On to the next set"))
            .setSilent(!settings(context).getBoolean("bell", true))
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

    static PendingIntent tickIntent(Context context, long endAt) {
        return PendingIntent.getBroadcast(context, 1, new Intent(context, RestAlarmReceiver.class).setAction(TICK).putExtra("endAt", endAt),
            PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
    }

    private static NotificationManager manager(Context context) {
        NotificationManager manager = context.getSystemService(NotificationManager.class);
        manager.deleteNotificationChannel(OLD_ALARM);
        manager.createNotificationChannel(
            new NotificationChannel(COUNTDOWN, text(context, "Laufende Pause", "Current rest"), NotificationManager.IMPORTANCE_LOW));
        NotificationChannel alarm = new NotificationChannel(ALARM, text(context, "Pause vorbei", "Rest is over"), NotificationManager.IMPORTANCE_HIGH);
        alarm.setSound(Uri.parse("android.resource://" + context.getPackageName() + "/" + R.raw.rest_bell),
            new AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_ALARM)
                .setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION).build());
        alarm.enableVibration(false);
        alarm.setLockscreenVisibility(NotificationCompat.VISIBILITY_PUBLIC);
        manager.createNotificationChannel(alarm);
        return manager;
    }
}
