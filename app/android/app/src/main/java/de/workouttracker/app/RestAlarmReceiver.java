package de.workouttracker.app;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.util.Log;

public class RestAlarmReceiver extends BroadcastReceiver {

    @Override
    public void onReceive(Context context, Intent intent) {
        if (RestNotifications.TICK.equals(intent.getAction())) {
            Log.i("RestTimer", "Impulse gestartet um " + System.currentTimeMillis());
            RestNotifications.prepareAlarm(context);
            RestTicks.play(context, intent.getLongExtra("endAt", 0));
            return;
        }
        Log.i("RestTimer", "Alarm ausgelöst um " + System.currentTimeMillis());
        // Hält die App wach, bis die Glocke verklungen ist
        RestNotifications.showAlarm(context, goAsync()::finish);
    }
}
