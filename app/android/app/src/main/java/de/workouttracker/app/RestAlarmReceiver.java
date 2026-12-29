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
        // Keeps the app awake until the bell has faded out
        RestNotifications.showAlarm(context, goAsync()::finish);
    }
}
