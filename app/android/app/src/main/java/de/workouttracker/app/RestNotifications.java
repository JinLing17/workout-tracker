package de.workouttracker.app;

import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.util.Log;
import androidx.core.app.NotificationCompat;

/** Benachrichtigungen des Pausen-Timers: stiller Countdown und Hinweis am Ende. Den Ton spielt RestBell. */
final class RestNotifications {

    private static final String COUNTDOWN = "rest_countdown";
    private static final String ALARM = "rest_done";
    /** Kanäle lassen sich nach dem Anlegen nicht mehr ändern, deshalb eine neue Kennung für den Kanal ohne eigenen Ton. */
    private static final String[] OLD_ALARMS = { "rest_alarm", "rest_bell" };
    static final String TICK = "de.workouttracker.app.TICK";
    static final int COUNTDOWN_ID = 1;
    private static final int ALARM_ID = 2;

    private RestNotifications() {}

    /** Merkt sich Sprache, Glocke und Vibration aus den Einstellungen der App, der Alarm kommt auch ohne laufende App. */
    static void remember(Context context, boolean english, boolean bell, boolean pulses) {
        settings(context).edit().putBoolean("english", english).putBoolean("bell", bell).putBoolean("pulses", pulses).apply();
    }

    private static SharedPreferences settings(Context context) {
        return context.getSharedPreferences("rest", Context.MODE_PRIVATE);
    }

    private static String text(Context context, String german, String english) {
        return settings(context).getBoolean("english", false) ? english : german;
    }

    static void showCountdown(Context context, long endAt) {
        manager(context).notify(COUNTDOWN_ID, countdown(context, endAt));
    }

    static Notification countdown(Context context, long endAt) {
        manager(context).cancel(ALARM_ID);
        return new NotificationCompat.Builder(context, COUNTDOWN)
            .setSmallIcon(R.drawable.ic_rest_timer)
            .setContentTitle(text(context, "Pause läuft", "Resting"))
            .setWhen(endAt)
            .setShowWhen(true)
            .setUsesChronometer(true)
            .setChronometerCountDown(true)
            .setTimeoutAfter(Math.max(1, endAt - System.currentTimeMillis()))
            .setOngoing(true)
            .setSilent(true)
            .setForegroundServiceBehavior(NotificationCompat.FOREGROUND_SERVICE_IMMEDIATE)
            .setVisibility(NotificationCompat.VISIBILITY_PUBLIC)
            .setContentIntent(openApp(context))
            .build();
    }

    static void prepareAlarm(Context context) {
        if (settings(context).getBoolean("bell", true)) RestBell.prepare(context);
    }

    /** Ende der Pause: Glocke und langer Impuls im selben Moment, dazu der Hinweis. Nach dem Ton läuft done. */
    static void showAlarm(Context context, Runnable done) {
        int run = RestService.current();
        Runnable end = () -> {
            RestService.stop(context, run);
            done.run();
        };
        boolean bell = settings(context).getBoolean("bell", true);
        if (bell) RestBell.play(context, end);
        if (settings(context).getBoolean("pulses", true)) RestTicks.playEnd(context);
        Log.i("RestTimer", "Glocke um " + System.currentTimeMillis());
        NotificationManager manager = manager(context);
        // Solange die Glocke klingt, muss der Dienst weiterlaufen. Sein Countdown soll dabei nicht ins Minus zählen
        manager.notify(COUNTDOWN_ID, new NotificationCompat.Builder(context, COUNTDOWN).setSmallIcon(R.drawable.ic_rest_timer)
            .setContentTitle(text(context, "Pause vorbei", "Rest is over")).setSilent(true).setTimeoutAfter(3000).build());
        manager.notify(ALARM_ID, new NotificationCompat.Builder(context, ALARM)
            .setSmallIcon(R.drawable.ic_rest_timer)
            .setContentTitle(text(context, "Pause vorbei", "Rest is over"))
            .setContentText(text(context, "Weiter mit dem nächsten Satz", "On to the next set"))
            .setCategory(NotificationCompat.CATEGORY_ALARM)
            .setPriority(NotificationCompat.PRIORITY_HIGH)
            .setVisibility(NotificationCompat.VISIBILITY_PUBLIC)
            .setAutoCancel(true)
            .setTimeoutAfter(60_000)
            .setContentIntent(openApp(context))
            .build());
        if (!bell) end.run();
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
        for (String old : OLD_ALARMS) manager.deleteNotificationChannel(old);
        manager.createNotificationChannel(
            new NotificationChannel(COUNTDOWN, text(context, "Laufende Pause", "Current rest"), NotificationManager.IMPORTANCE_LOW));
        NotificationChannel alarm = new NotificationChannel(ALARM, text(context, "Pause vorbei", "Rest is over"), NotificationManager.IMPORTANCE_HIGH);
        alarm.setSound(null, null);
        alarm.enableVibration(false);
        alarm.setLockscreenVisibility(NotificationCompat.VISIBILITY_PUBLIC);
        manager.createNotificationChannel(alarm);
        return manager;
    }
}
