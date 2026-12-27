package de.workouttracker.app;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.util.Log;

public class RestAlarmReceiver extends BroadcastReceiver {

    @Override
    public void onReceive(Context context, Intent intent) {
        Log.i("RestTimer", "Alarm ausgelöst um " + System.currentTimeMillis());
        RestNotifications.showAlarm(context);
    }
}
