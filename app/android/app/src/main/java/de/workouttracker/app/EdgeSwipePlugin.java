package de.workouttracker.app;

import android.graphics.Rect;
import android.view.View;
import androidx.core.view.ViewCompat;
import com.getcapacitor.JSArray;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import java.util.ArrayList;
import java.util.List;
import org.json.JSONArray;
import org.json.JSONException;

/** Excludes places at the right edge from the back gesture. Android respects at most 200 dp per edge. */
@CapacitorPlugin(name = "EdgeSwipe")
public class EdgeSwipePlugin extends Plugin {

    /** rows: list of [top, bottom] in WebView pixels, width: width of the strip in pixels. */
    @PluginMethod
    public void set(PluginCall call) {
        JSArray rows = call.getArray("rows", new JSArray());
        int width = call.getInt("width", 0);
        View view = getBridge().getWebView();
        List<Rect> rects = new ArrayList<>();
        try {
            for (int i = 0; i < rows.length(); i++) {
                JSONArray row = rows.getJSONArray(i);
                rects.add(new Rect(view.getWidth() - width, row.getInt(0), view.getWidth(), row.getInt(1)));
            }
        } catch (JSONException e) {
            call.reject("rows ungültig", e);
            return;
        }
        view.post(() -> ViewCompat.setSystemGestureExclusionRects(view, rects));
        call.resolve();
    }
}
