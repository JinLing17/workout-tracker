package de.workouttracker.app;

import android.content.Context;
import android.media.AudioAttributes;
import android.media.AudioFocusRequest;
import android.media.AudioManager;
import android.media.MediaPlayer;
import android.util.Log;

/**
 * Glocke am Ende der Pause. Die App spielt sie selbst, weil Android Töne von Benachrichtigungen erst mit
 * rund einer Sekunde Verspätung startet (im Emulator gemessen) und sie dann nicht zur Vibration passen.
 */
final class RestBell {

    private static final AudioAttributes ALARM = new AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_ALARM)
        .setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION).build();
    private static MediaPlayer player;

    private RestBell() {}

    /** Lädt den Ton vorab, damit er am Ende ohne Verzögerung startet. */
    static synchronized void prepare(Context context) {
        if (player != null) return;
        AudioManager audio = context.getSystemService(AudioManager.class);
        player = MediaPlayer.create(context.getApplicationContext(), R.raw.rest_bell, ALARM, audio.generateAudioSessionId());
    }

    /** Spielt die Glocke, danach läuft done. Musik wird so lange leiser. */
    static synchronized void play(Context context, Runnable done) {
        prepare(context);
        MediaPlayer bell = player;
        player = null;
        if (bell == null) {
            Log.w("RestTimer", "Glocke lässt sich nicht laden");
            done.run();
            return;
        }
        AudioManager audio = context.getSystemService(AudioManager.class);
        AudioFocusRequest focus = new AudioFocusRequest.Builder(AudioManager.AUDIOFOCUS_GAIN_TRANSIENT_MAY_DUCK)
            .setAudioAttributes(ALARM).build();
        bell.setOnCompletionListener(ended -> {
            ended.release();
            audio.abandonAudioFocusRequest(focus);
            done.run();
        });
        bell.start();
        audio.requestAudioFocus(focus);
    }

    static synchronized void release() {
        if (player != null) player.release();
        player = null;
    }
}
