package de.workouttracker.app;

import android.app.Activity;
import android.content.Intent;
import androidx.activity.result.ActivityResult;
import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.ActivityCallback;
import com.getcapacitor.annotation.CapacitorPlugin;
import java.io.IOException;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;

/** Speichert den Export als Datei. Den Ort wählt der Nutzer im Dialog von Android, daher braucht es keine Berechtigung. */
@CapacitorPlugin(name = "Export")
public class ExportPlugin extends Plugin {

    /** name: vorgeschlagener Dateiname, data: Inhalt. Antwort: saved = false, wenn abgebrochen. */
    @PluginMethod
    public void save(PluginCall call) {
        Intent intent = new Intent(Intent.ACTION_CREATE_DOCUMENT)
            .addCategory(Intent.CATEGORY_OPENABLE)
            .setType("application/json")
            .putExtra(Intent.EXTRA_TITLE, call.getString("name", "export.json"));
        startActivityForResult(call, intent, "written");
    }

    @ActivityCallback
    private void written(PluginCall call, ActivityResult result) {
        if (call == null) return;
        JSObject answer = new JSObject();
        Intent data = result.getData();
        if (result.getResultCode() != Activity.RESULT_OK || data == null || data.getData() == null) {
            call.resolve(answer.put("saved", false));
            return;
        }
        try (OutputStream out = getContext().getContentResolver().openOutputStream(data.getData(), "wt")) {
            if (out == null) throw new IOException("Datei nicht beschreibbar");
            out.write(call.getString("data", "").getBytes(StandardCharsets.UTF_8));
            call.resolve(answer.put("saved", true));
        } catch (IOException e) {
            call.reject(e.getMessage(), e);
        }
    }
}
