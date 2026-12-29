package de.workouttracker.app;

import android.content.Context;
import android.media.AudioAttributes;
import android.media.AudioFocusRequest;
import android.media.AudioManager;
import android.media.MediaPlayer;
import android.util.Log;

/**
 * Bell at the end of the rest. The app plays it itself because Android starts notification sounds only with
 * about one second of delay (measured in the emulator), and then they do not match the vibration.
 */
final class RestBell {

    /** If nothing else is playing: alarm sound that also comes through on a muted phone. */
    private static final AudioAttributes ALARM = attributes(AudioAttributes.USAGE_ALARM);
    /**
     * If music is playing: an announcement like a navigation app. Android always also plays an alarm sound through the speaker
     * and mutes the music on the headphones completely for it instead of only turning it down (measured in the emulator).
     */
    private static final AudioAttributes OVER_MUSIC = attributes(AudioAttributes.USAGE_ASSISTANCE_NAVIGATION_GUIDANCE);
    private static AudioAttributes current;
    private static MediaPlayer player;
    /** Holds on to the bell while it is ringing. Otherwise Android could clear it away earlier, and the music would stay quiet. */
    private static MediaPlayer ringing;

    private RestBell() {}

    /** Loads the sound in advance so that it starts without delay at the end. */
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

    /** Plays the bell, then runs done. Music is turned down for that long. */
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
