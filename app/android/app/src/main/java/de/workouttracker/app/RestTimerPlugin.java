package de.workouttracker.app;

import android.Manifest;
import android.app.AlarmManager;
import android.app.AlarmManager.AlarmClockInfo;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.os.Build;
import android.os.Handler;
import android.os.Looper;
import android.provider.Settings;
import android.util.Log;
import androidx.core.app.NotificationManagerCompat;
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

    /** Android verschiebt Alarme, die weniger als 5 s in der Zukunft liegen, auf 5 s. */
    private static final long MIN_ALARM = 5500;
    private final Handler handler = new Handler(Looper.getMainLooper());

    /** Fragt bei Bedarf die Erlaubnis für Benachrichtigungen ab. */
    @PluginMethod
    public void prepare(PluginCall call) {
        if (Build.VERSION.SDK_INT < 33 || getPermissionState("notifications") == PermissionState.GRANTED) {
            resolvePermission(call, true);
        } else {
            requestPermissionForAlias("notifications", call, "onPermission");
        }
    }

    /** Sagt ohne Rückfrage, ob Android Benachrichtigungen der App zeigt. */
    @PluginMethod
    public void check(PluginCall call) {
        resolvePermission(call, NotificationManagerCompat.from(getContext()).areNotificationsEnabled());
    }

    /** Öffnet die Benachrichtigungen der App in den Android-Einstellungen. */
    @PluginMethod
    public void openSettings(PluginCall call) {
        getActivity().startActivity(new Intent(Settings.ACTION_APP_NOTIFICATION_SETTINGS)
            .putExtra(Settings.EXTRA_APP_PACKAGE, getContext().getPackageName()));
        call.resolve();
    }

    @PermissionCallback
    private void onPermission(PluginCall call) {
        resolvePermission(call, getPermissionState("notifications") == PermissionState.GRANTED);
    }

    private void resolvePermission(PluginCall call, boolean granted) {
        JSObject result = new JSObject();
        result.put("notifications", granted);
        // Noch nie gefragt. Steht nur auf diesem Gerät, nach einer Wiederherstellung wird also neu gefragt
        result.put("neu", Build.VERSION.SDK_INT >= 33 && getPermissionState("notifications") == PermissionState.PROMPT);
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
        boolean ticks = call.getBoolean("impuls", true);
        RestNotifications.remember(context, call.getBoolean("englisch", false), call.getBoolean("glocke", true), ticks);
        stop(context);
        long now = System.currentTimeMillis();
        if (endAt - now > MIN_ALARM) {
            setAlarm(endAt, RestNotifications.alarmIntent(context));
        } else {
            handler.postDelayed(() -> RestNotifications.showAlarm(context, () -> {}), Math.max(0, endAt - now));
        }
        long tickAt = endAt - RestTicks.LEAD;
        if (!ticks) {
            Log.i("RestTimer", "Impulse aus");
        } else if (tickAt - now > MIN_ALARM) {
            setAlarm(tickAt, RestNotifications.tickIntent(context, endAt));
        } else {
            // Erst kurz vorher starten: Bildschirm aus bricht eine laufende Vibration ab
            handler.postDelayed(() -> {
                RestNotifications.prepareAlarm(context);
                RestTicks.play(context, endAt);
            }, Math.max(0, tickAt - now));
        }
        RestService.start(context, endAt);
        call.resolve();
    }

    @PluginMethod
    public void cancel(PluginCall call) {
        stop(getContext());
        RestService.stop(getContext(), RestService.current());
        RestNotifications.clear(getContext());
        call.resolve();
    }

    private void setAlarm(long at, PendingIntent intent) {
        alarmManager().setAlarmClock(new AlarmClockInfo(at, RestNotifications.openApp(getContext())), intent);
    }

    private void stop(Context context) {
        handler.removeCallbacksAndMessages(null);
        alarmManager().cancel(RestNotifications.alarmIntent(context));
        alarmManager().cancel(RestNotifications.tickIntent(context, 0));
        RestTicks.stop(context);
        RestBell.release();
    }

    private AlarmManager alarmManager() {
        return (AlarmManager) getContext().getSystemService(Context.ALARM_SERVICE);
    }
}
