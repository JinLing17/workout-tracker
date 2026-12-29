package de.workouttracker.app;

import android.graphics.Color;
import android.graphics.drawable.ColorDrawable;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

/** Colors the strips behind the status and navigation bar like the page, even if the app is light or dark in a different way than the phone. */
@CapacitorPlugin(name = "Appearance")
public class AppearancePlugin extends Plugin {

    @PluginMethod
    public void background(PluginCall call) {
        Integer red = call.getInt("red"), green = call.getInt("green"), blue = call.getInt("blue");
        if (red == null || green == null || blue == null) {
            call.reject("Farbe fehlt");
            return;
        }
        getActivity().runOnUiThread(() -> {
            getActivity().getWindow().setBackgroundDrawable(new ColorDrawable(Color.rgb(red, green, blue)));
            call.resolve();
        });
    }
}
