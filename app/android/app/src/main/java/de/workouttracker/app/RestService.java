package de.workouttracker.app;

import android.app.Service;
import android.content.Context;
import android.content.Intent;
import android.content.pm.ServiceInfo;
import android.os.Build;
import android.os.IBinder;
import android.util.Log;
import androidx.core.app.ServiceCompat;

/**
 * Läuft nur während der Pause und zeigt den Countdown. Ab Android 17 bleibt Ton aus dem Hintergrund ohne einen
 * solchen Dienst stumm, die Glocke käme bei gesperrtem Handy also nicht.
 */
public class RestService extends Service {

    /** Zählt die Pausen, damit eine ausklingende Glocke nicht den Dienst der nächsten Pause beendet. */
    private static int run;

    static void start(Context context, long endAt) {
        run++;
        try {
            context.startService(new Intent(context, RestService.class).putExtra("endAt", endAt));
        } catch (IllegalStateException background) {
            Log.w("RestTimer", "Dienst nicht gestartet", background);
            RestNotifications.showCountdown(context, endAt);
        }
    }

    static int current() {
        return run;
    }

    static void stop(Context context, int only) {
        if (only == run) context.stopService(new Intent(context, RestService.class));
    }

    @Override
    public int onStartCommand(Intent intent, int flags, int startId) {
        long endAt = intent == null ? 0 : intent.getLongExtra("endAt", 0);
        int type = Build.VERSION.SDK_INT >= 34 ? ServiceInfo.FOREGROUND_SERVICE_TYPE_SPECIAL_USE : 0;
        ServiceCompat.startForeground(this, RestNotifications.COUNTDOWN_ID, RestNotifications.countdown(this, endAt), type);
        return START_NOT_STICKY;
    }

    @Override
    public IBinder onBind(Intent intent) {
        return null;
    }
}
