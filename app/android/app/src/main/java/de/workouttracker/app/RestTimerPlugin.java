package de.workouttracker.app;

import android.Manifest;
import android.app.AlarmManager;
import android.app.AlarmManager.AlarmClockInfo;
import android.content.Context;
import android.os.Build;
import com.getcapacitor.JSObject;
import com.getcapacitor.PermissionState;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import com.getcapacitor.annotation.Permission;
import com.getcapacitor.annotation.PermissionCallback;

/** Pausen-Timer: setAlarmClock wird vom System nie verschoben und weckt auch aus dem Ruhezustand. */
@CapacitorPlugin(
    name = "RestTimer",
    permissions = @Permission(alias = "notifications", strings = { Manifest.permission.POST_NOTIFICATIONS })
)
public class RestTimerPlugin extends Plugin {

    /** Fragt bei Bedarf die Erlaubnis für Benachrichtigungen ab. */
    @PluginMethod
    public void prepare(PluginCall call) {
        if (Build.VERSION.SDK_INT < 33 || getPermissionState("notifications") == PermissionState.GRANTED) {
            resolvePermission(call, true);
        } else {
            requestPermissionForAlias("notifications", call, "onPermission");
        }
    }

    @PermissionCallback
    private void onPermission(PluginCall call) {
        resolvePermission(call, getPermissionState("notifications") == PermissionState.GRANTED);
    }

    private void resolvePermission(PluginCall call, boolean granted) {
        JSObject result = new JSObject();
        result.put("notifications", granted);
        call.resolve(result);
    }

    @PluginMethod
    public void start(PluginCall call) {
        Long endAt = call.getLong("endAt");
        if (endAt == null) {
            call.reject("endAt fehlt");
            return;
        }
        Context context = getContext();
        alarmManager().setAlarmClock(
            new AlarmClockInfo(endAt, RestNotifications.openApp(context)),
            RestNotifications.alarmIntent(context)
        );
        RestNotifications.showCountdown(context, endAt);
        call.resolve();
    }

    @PluginMethod
    public void cancel(PluginCall call) {
        alarmManager().cancel(RestNotifications.alarmIntent(getContext()));
        RestNotifications.clear(getContext());
        call.resolve();
    }

    private AlarmManager alarmManager() {
        return (AlarmManager) getContext().getSystemService(Context.ALARM_SERVICE);
    }
}
