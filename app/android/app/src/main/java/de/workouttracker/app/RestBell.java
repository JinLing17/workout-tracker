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

    /** Wenn sonst nichts läuft: Weckerton, der auch bei stummem Handy kommt. */
    private static final AudioAttributes ALARM = attributes(AudioAttributes.USAGE_ALARM);
    /**
     * Wenn Musik läuft: Ansage wie bei einem Navi. Einen Weckerton gibt Android immer auch über den Lautsprecher aus
     * und schaltet dafür die Musik auf dem Kopfhörer ganz stumm, statt sie nur leiser zu machen (im Emulator gemessen).
     */
    private static final AudioAttributes OVER_MUSIC = attributes(AudioAttributes.USAGE_ASSISTANCE_NAVIGATION_GUIDANCE);
    private static AudioAttributes current;
    private static MediaPlayer player;
    /** Hält die Glocke fest, solange sie klingt. Sonst könnte Android sie vorher wegräumen, und die Musik bliebe leise. */
    private static MediaPlayer ringing;

    private RestBell() {}

    /** Lädt den Ton vorab, damit er am Ende ohne Verzögerung startet. */
    static synchronized void prepare(Context context) {
        if (player != null) return;
        AudioManager audio = context.getSystemService(AudioManager.class);
        boolean music = audio.isMusicActive() && audio.getStreamVolume(AudioManager.STREAM_MUSIC) > 0;
        current = music ? OVER_MUSIC : ALARM;
        player = MediaPlayer.create(context.getApplicationContext(), R.raw.rest_bell, current, audio.generateAudioSessionId());
    }

    private static AudioAttributes attributes(int usage) {
        return new AudioAttributes.Builder().setUsage(usage).setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION).build();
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
            .setAudioAttributes(current).build();
        bell.setOnCompletionListener(ended -> {
            if (ringing == ended) ringing = null;
            ended.release();
            audio.abandonAudioFocusRequest(focus);
            done.run();
        });
        ringing = bell;
        audio.requestAudioFocus(focus);
        bell.start();
    }

    static synchronized void release() {
        if (player != null) player.release();
        player = null;
    }
}
