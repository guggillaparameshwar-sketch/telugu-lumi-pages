package com.param.broadcastatlas;

import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.app.Service;
import android.content.Context;
import android.content.Intent;
import android.net.Uri;
import android.os.Build;
import android.os.IBinder;
import android.view.View;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.JavascriptInterface;
import android.webkit.WebViewClient;

public class RadioService extends Service {
    public static final String ACTION_STOP = "com.param.broadcastatlas.STOP_RADIO";
    private static final String RADIO_URL = "https://broadcastatlas.com/?country=IN&language=tel&type=radio";
    private static final String CH = "radio_playback";

    public static WebView wv;
    public static boolean running = false;
    public static SongErrorListener songErrorListener;

    public interface SongErrorListener { void onSongError(String id); }

    // JS bridge: YouTube embed blocked (error 101/150/152) -> open the song in the YouTube app
    private static class SongBridge {
        @JavascriptInterface
        public void ytError(String id) {
            SongErrorListener l = songErrorListener;
            if (l != null) l.onSongError(id);
        }
    }
    public static final String AUDIO_BASE = "https://github.com/guggillaparameshwar-sketch/telugu-lumi-pages/releases/download/param-songs/";
    public static java.util.ArrayList<String> qIds = null;
    public static java.util.ArrayList<String> qNames = null;
    public static int qIndex = 0;
    public static boolean directMode = false;
    public static SongFallbackListener fallbackListener;
    private static boolean pendingDirect = false;
    private android.media.MediaPlayer mp;
    private final Object audioLock = new Object();

    public interface SongFallbackListener { void onFallbackToIframe(int index); }

    // Native audio chain: hosted song audio, cached on device, autoplay next.
    // If a file is missing or fails, fall back to the in-app YouTube iframe chain.
    public static void playDirect(java.util.ArrayList<String> ids, java.util.ArrayList<String> names, int start) {
        if (ids == null || ids.isEmpty()) return;
        qIds = ids; qNames = names;
        qIndex = Math.max(0, Math.min(start, ids.size() - 1));
        directMode = true;
        if (wv != null) {
            try { wv.stopLoading(); wv.loadUrl("about:blank"); } catch (Exception e) { }
        }
        if (inst != null) {
            new Thread(new Runnable() { public void run() { inst.playCurrent(); } }).start();
        } else {
            pendingDirect = true;
        }
    }

    private void playCurrent() {
        if (!directMode || qIds == null || qIds.isEmpty()) return;
        final String id = qIds.get(qIndex);
        try {
            java.io.File dir = new java.io.File(getCacheDir(), "songs");
            if (!dir.exists()) dir.mkdirs();
            java.io.File f = new java.io.File(dir, id + ".m4a");
            String src = null;
            if (f.exists() && f.length() > 4096) {
                try {
                    java.io.InputStream chk = new java.io.FileInputStream(f);
                    byte[] hb = new byte[12];
                    int got = chk.read(hb);
                    chk.close();
                    if (got >= 8 && "ftyp".equals(new String(hb, 4, 4, "UTF-8"))) src = f.getAbsolutePath();
                } catch (Exception e) { src = null; }
            }
            if (src == null) {
                try { f.delete(); } catch (Exception e) { }
                src = AUDIO_BASE + id + ".m4a";
            }
            synchronized (audioLock) {
                if (!directMode) return;
                if (mp == null) mp = new android.media.MediaPlayer();
                mp.reset();
                mp.setAudioStreamType(android.media.AudioManager.STREAM_MUSIC);
                mp.setDataSource(src);
                mp.setOnCompletionListener(new android.media.MediaPlayer.OnCompletionListener() {
                    public void onCompletion(android.media.MediaPlayer m) { nextSong(); }
                });
                mp.setOnErrorListener(new android.media.MediaPlayer.OnErrorListener() {
                    public boolean onError(android.media.MediaPlayer m, int what, int extra) { songFailed(); return true; }
                });
                mp.prepare();
                mp.start();
                streamErr = 0;
            }
        } catch (Exception e) {
            fallback();
        }
    }

    public static void skipSong() {
        if (inst != null && directMode) inst.nextSong();
    }

    private void nextSong() {
        if (!directMode || qIds == null || qIds.isEmpty()) return;
        qIndex = (qIndex + 1) % qIds.size();
        new Thread(new Runnable() { public void run() { playCurrent(); } }).start();
    }

    private void fallback() {
        boolean was = directMode;
        directMode = false;
        releaseMp();
        if (was && fallbackListener != null) {
            final int idx = qIndex;
            new android.os.Handler(getMainLooper()).post(new Runnable() {
                public void run() {
                    SongFallbackListener l = fallbackListener;
                    if (l != null) l.onFallbackToIframe(idx);
                }
            });
        }
    }

    private int streamErr = 0;

    // A song that will not play tries the NEXT song directly (up to 2) before
    // falling back to the YouTube iframe, so a slow or bad file never leaves
    // the radio silently "playing".
    private void songFailed() {
        if (directMode && qIds != null && qIds.size() > 1 && streamErr < 2) {
            streamErr++;
            qIndex = (qIndex + 1) % qIds.size();
            new Thread(new Runnable() { public void run() { playCurrent(); } }).start();
            return;
        }
        streamErr = 0;
        fallback();
    }

    private void releaseMp() {
        synchronized (audioLock) {
            if (mp != null) {
                try { mp.stop(); } catch (Exception e) { }
                try { mp.release(); } catch (Exception e) { }
                mp = null;
            }
        }
    }

    private static boolean stopPending = false;
    private static RadioService inst;
    private android.os.PowerManager.WakeLock wl;
    private android.net.wifi.WifiManager.WifiLock fl;

    // Radio WebView that keeps playing even with no window (background)
    private static class AudioWebView extends WebView {
        AudioWebView(Context c) { super(c); }
        @Override
        public void onWindowVisibilityChanged(int visibility) {
            super.onWindowVisibilityChanged(View.VISIBLE);
        }
    }

    @Override
    public void onCreate() {
        super.onCreate();
        inst = this;
        running = true;
        if (Build.VERSION.SDK_INT >= 26) {
            NotificationManager nm = (NotificationManager) getSystemService(NOTIFICATION_SERVICE);
            nm.createNotificationChannel(new NotificationChannel(CH, "రేడియో", NotificationManager.IMPORTANCE_LOW));
        }
        try {
            android.os.PowerManager pm = (android.os.PowerManager) getSystemService(POWER_SERVICE);
            wl = pm.newWakeLock(android.os.PowerManager.PARTIAL_WAKE_LOCK, "param:radio");
            wl.setReferenceCounted(false);
            android.net.wifi.WifiManager wm2 = (android.net.wifi.WifiManager) getApplicationContext().getSystemService(Context.WIFI_SERVICE);
            fl = wm2.createWifiLock(3, "param:radio");
            fl.setReferenceCounted(false);
        } catch (Exception e) { }
        Context ctx = new android.view.ContextThemeWrapper(this, android.R.style.Theme_Material_Light_NoActionBar);
        wv = new AudioWebView(ctx);
        WebSettings s = wv.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setLoadWithOverviewMode(true);
        s.setUseWideViewPort(true);
        s.setUserAgentString("Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Mobile Safari/537.36");
        wv.addJavascriptInterface(new SongBridge(), "paramapp");
        wv.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView view, String url) {
                Uri u = Uri.parse(url);
                String host = u.getHost();
                boolean internal = host != null && (
                    host.equals("broadcastatlas.com") || host.endsWith(".broadcastatlas.com") ||
                    host.equals("tsat.tv") || host.endsWith(".tsat.tv") ||
                    host.equals("teluguradio.in") || host.endsWith(".teluguradio.in") ||
                    host.equals("youtube.com") || host.equals("youtu.be") ||
                    host.equals("m.youtube.com") || host.endsWith(".youtube.com"));
                if (internal) return false;
                try {
                    Intent i2 = new Intent(Intent.ACTION_VIEW, u);
                    i2.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
                    startActivity(i2);
                } catch (Exception e) {
                }
                return true;
            }
        });
        wv.loadUrl("about:blank");
    }

    public static void stopRadio() {
        directMode = false;
        if (inst != null) inst.releaseMp();
        if (wv != null) {
            try {
                wv.stopLoading();
                wv.onPause();
                wv.loadUrl("about:blank");
            } catch (Exception e) {
            }
        }
        if (inst != null) {
            inst.stopSelf();
        } else {
            stopPending = true;
        }
    }

    @Override
    public int onStartCommand(Intent intent, int flags, int startId) {
        if (intent != null && ACTION_STOP.equals(intent.getAction())) {
            stopRadio();
            return START_NOT_STICKY;
        }
        Intent open = new Intent(this, MainActivity.class);
        open.setFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_SINGLE_TOP);
        PendingIntent pi = PendingIntent.getActivity(this, 0, open, PendingIntent.FLAG_IMMUTABLE);
        Intent stop = new Intent(this, RadioService.class);
        stop.setAction(ACTION_STOP);
        PendingIntent spi = PendingIntent.getService(this, 1, stop, PendingIntent.FLAG_IMMUTABLE);
        Notification.Builder b = Build.VERSION.SDK_INT >= 26
                ? new Notification.Builder(this, CH) : new Notification.Builder(this);
        b.setContentTitle("తెలుగులోవెలుగు-టీవీ & రేడియో")
                .setContentText("రేడియో ప్లే అవుతోంది")
                .setSmallIcon(android.R.drawable.ic_media_play)
                .setContentIntent(pi)
                .addAction(0, "ఆపు", spi)
                .setOngoing(true);
        startForeground(1, b.build());
        try { if (wl != null) wl.acquire(); } catch (Exception e) { }
        try { if (fl != null) fl.acquire(); } catch (Exception e) { }
        if (stopPending) { stopPending = false; stopSelf(); return START_NOT_STICKY; }
        if (pendingDirect && directMode) {
            pendingDirect = false;
            new Thread(new Runnable() { public void run() { playCurrent(); } }).start();
        }
        return START_NOT_STICKY;
    }

    @Override
    public void onDestroy() {
        running = false;
        directMode = false;
        releaseMp();
        inst = null;
        try { if (wl != null) wl.release(); } catch (Exception e) { }
        try { if (fl != null) fl.release(); } catch (Exception e) { }
        if (wv != null) {
            try { wv.destroy(); } catch (Exception e) { }
            wv = null;
        }
        super.onDestroy();
    }

    @Override
    public IBinder onBind(Intent intent) { return null; }
}
