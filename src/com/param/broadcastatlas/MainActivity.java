package com.param.broadcastatlas;

import android.app.Activity;
import android.content.Intent;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.graphics.RectF;
import android.graphics.Color;
import android.graphics.Typeface;
import android.media.MediaPlayer;
import android.content.pm.ActivityInfo;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Handler;
import android.view.Gravity;
import android.view.GestureDetector;
import android.view.MotionEvent;
import android.view.View;
import android.view.ViewGroup;
import android.webkit.WebChromeClient;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Button;
import android.widget.FrameLayout;
import android.widget.HorizontalScrollView;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.MediaController;
import android.widget.TextView;
import android.widget.VideoView;

public class MainActivity extends Activity {

    private static final String TV_URL = "https://broadcastatlas.com/?country=IN&language=tel&type=television";
    private static final int[] ROW_COLORS = {
        0xFF0F6E5C, 0xFF1565C0, 0xFF6A1B9A, 0xFFAD1457, 0xFFBF360C, 0xFF00695C,
        0xFF283593, 0xFF00838F, 0xFF8D6E63, 0xFF2E7D32, 0xFF7B1FA2, 0xFF37474F
    };
    private static final int[] TAB_COLORS = {
        0xFF1565C0, 0xFFE65100, 0xFFAD1457, 0xFF6A1B9A, 0xFF00695C, 0xFFB71C1C
    };

    private static final String RADIO_LIST_URL = "https://broadcastatlas.com/?country=IN&language=tel&type=radio";
    private static String[][] RADIO_QUICK = {
        {"AR Rahman Telugu", "https://stream.zeno.fm/z78dpahfewzuv"},
        {"Thaman Hits", "https://stream.zeno.fm/tqhegaztqfhvv"},
        {"Ilayaraja Hits", "https://stream.zeno.fm/5bc5hwbsqg8uv"},
        {"Telugu Hits", "https://stream.zeno.fm/ysucrq37uwzuv"},
        {"90s Super Hits Telugu", "https://stream.zeno.fm/zuu89d1pgzzuv"},
        {"Indra Music Masti", "https://stream.zeno.fm/bv9ccpufh5zuv"},
        {"Melody Radio", "https://a1.asurahosting.com/listen/melody_radio/radio.mp3"},
        {"Oye Radio", "https://stream.oye.radio/listen/oye_radio/radio.mp3"},
        {"iLove FM", "https://stream.zeno.fm/43cs967p6rhvv"},
        {"Telugu Junction", "https://stream.zeno.fm/ige35g4gzhhtv"},
        {"Godavari Radio", "https://stream.zeno.fm/xlgwsdncsdptv"},
        {"Fidaa FM", "https://stream.zeno.fm/kvd13ixo31vvv"},
        {"Isha FM", "https://stream.zeno.fm/rs7nybzazaetv"},
        {"Radio Ranjan 90.4", "https://stream.zeno.fm/rfqqoi2w5u0tv"},
        {"Vividh Bharati (AIR)", "https://radio.wavespb.com/live/0beac8e921bbfdbb/0beac8e921bbfdbb.m3u8"},
        {"FM Rainbow Hyderabad (AIR)", "https://radio.wavespb.com/live/3a02c5c035815bb9/3a02c5c035815bb9.m3u8"},
        {"Akashvani Hyderabad (AIR)", "https://radio.wavespb.com/live/1c701f7b70df2568/1c701f7b70df2568.m3u8"},
        {"AIR Telugu", "https://stream-151.zeno.fm/7kbt507d3qzuv"},
        {"SVBC TTD Radio", "https://radio.mslivecdn.com:6278/stream"},
        {"భక్తి రేడియో (సాయి తెలుగు)", "http://stream.radiosai.net:8020/"},
        {"ap 9 FM", "https://stream.ap9fm.in/radio/8000/radio.mp3"},
        {"Hello Telugu Radio", "https://listen.radioking.com/radio/503281/stream/560701"},
        {"Radio Sphoorty", "https://sp14.instainternet.com/8232/stream"},
        {"Radio Sangam", "https://stream.voxx.pro/listen/radio_sangam/radio.mp3"},
        {"Radio Ala 90.8", "https://mahi.radioca.st/stream"}
    };
    private static final String SONGS_URL =
        "https://raw.githubusercontent.com/guggillaparameshwar-sketch/telugu-lumi-pages/main/ishta-patalu.txt";

    private static final String APP_DATA_URL =
        "https://raw.githubusercontent.com/guggillaparameshwar-sketch/telugu-lumi-pages/main/app-data.json";
    private static long lastAppDataAt = 0L;

    private static String[] ENT_NAMES = {
        "ఈటీవీ కామెడీ", "మాంగో మొబైల్ TV", "తోలి TV",
        "ఈటీవీ మ్యూజిక్", "ఈటీవీ బీట్స్", "ఈటీవీ జోష్", "మహా మాక్స్",
        "తెలుగు వన్", "రాజ్ మ్యూజిక్స్ తెలుగు", "స్టూడియో యువ",
        "Vanitha TV",
        "డీడీ జాతీయ", "డీడీ స్పోర్ట్స్"
    };
    private static String[] ENT_URLS = {
        "https://cc-wie8j8y69d2uy.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-wie8j8y69d2uy/WWBI/Amagi/ETV_Comedy_IN/playlist.m3u8",
        "https://amg01911-mangotv-amg01911c1-xiaomi-in-1270.playouts.now.amagi.tv/playlist/amg01911-mangomassmedia-mangotv-xiaomiin/playlist.m3u8",
        "https://streams2.sofast.tv/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/13b5735d-52c3-4be0-853d-e0ec0127e708/manifest.m3u8",
        "https://cc-szivnms4rlah6.akamaized.net/WWBI/Amagi/ETV_Music_IN/playlist.m3u8",
        "https://cc-szivnms4rlah6.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-szivnms4rlah6/WWBI/Amagi/ETV_Music_IN/playlist.m3u8",
        "https://cc-uyh1ow5zouoio.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-uyh1ow5zouoio/WWBI/Amagi/ETV_Josh_IN/playlist.m3u8",
        "https://cdn.pishow.tv/ott/live/1147/master.m3u8",
        "https://vglivessai.akamaized.net/sg/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/4eda1f4a-c0ee-4273-adfe-17afc51977fc/playlist.m3u8",
        "https://cdn.pishow.tv/ott/live/1213/master.m3u8",
        "https://mumt01.tangotv.in/O5aw8Zn3STUDIOYUVA/index.m3u8",
        "https://cdn.pishow.tv/ott/live/393/master.m3u8",
        "https://cdn.pishow.tv/ott/live/11/master.m3u8",
        "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/b17adfe543354fdd8d189b110617cddd/index.m3u8"
    };
    private static String[] VID_NAMES = {
        "T-SAT విద్య & నిపుణ (లైవ్)", "T-SAT విద్య (యూట్యూబ్)", "T-SAT నిపుణ (యూట్యూబ్)",
        "డీడీ సప్తగిరి", "డీడీ యాదగిరి",
        "డీడీ భారతి", "డీడీ కిసాన్", "తెలుగులో వెలుగు (యూట్యూబ్)"
    };
    private static String[] VID_URLS = {
        "https://tsat.tv/",
        "https://www.youtube.com/@TSATVIDYA/live",
        "https://www.youtube.com/@TSATNipuna/live",
        "https://cdn.pishow.tv/ott/live/22/master.m3u8",
        "https://cdn.pishow.tv/ott/live/21/master.m3u8",
        "https://cdn.pishow.tv/ott/live/10/master.m3u8",
        "https://mumbai-edge.smartplaytv.in/DDKisan/index.m3u8",
        "https://www.youtube.com/channel/UCiFQZbNcBtjNnjUmXMswbmQ/live"
    };
    private static String[] NEWS_NAMES = {
        "V6 News", "BIG TV", "ETV Telangana", "ABN Andhra Jyothi",
        "TV9 Telugu", "ETV Andhra Pradesh", "NTV Telugu", "Sakshi TV",
        "10TV Telugu", "6TV Telugu", "T News", "HMTV",
        "Raj News Telugu", "Maha News", "TV5 News", "CVR News",
        "Prime9 News", "I News", "99TV Telugu"
    };
    private static String[] NEWS_URLS = {
        "https://raw.githubusercontent.com/amazeyourself/adaptive-streams/refs/heads/main/streams/in/YuppTV/V6News.m3u8",
        "https://stream.ottlive.co.in/bigtv/index.m3u8",
        "https://livegeoroueu.akamaized.net/120723/smil:etvtelangana.smil/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b",
        "https://stream.ottlive.co.in/abnandhrajyothycdn/index.m3u8",
        "https://amg01106-amg01106c4-amgplt0747.playout.now3.amagi.tv/amg01106c4/hls.m3u8",
        "https://yuppparoriglin.akamaized.net/181224/smil:etvnews.smil/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b",
        "https://cdn.pishow.tv/ott/live/383/master.m3u8",
        "https://cdn.pishow.tv/ott/live/1607/master.m3u8",
        "https://cdn.pishow.tv/ott/live/391/master.m3u8",
        "https://yuppparoriglin.akamaized.net/181224/smil:6tv.smil/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b",
        "https://cdn.pishow.tv/ott/live/385/master.m3u8",
        "https://stream.ottlive.co.in/hmtv/index.m3u8",
        "https://cdn.pishow.tv/ott/live/279/master.m3u8",
        "https://cdn.pishow.tv/ott/live/401/master.m3u8",
        "https://cdn.pishow.tv/ott/live/387/master.m3u8",
        "https://mumbai-edge.smartplaytv.in/CVRNews/index.m3u8",
        "https://vglivessai.akamaized.net/sg/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/25259c4f-6592-4611-b1cd-8955943617c6/index.m3u8",
        "https://cdn.pishow.tv/ott/live/411/master.m3u8",
        "https://cdn.pishow.tv/ott/live/1211/master.m3u8"
    };
    private static String[] concat(String[] a, String[] b) {
        String[] r = new String[a.length + b.length];
        System.arraycopy(a, 0, r, 0, a.length);
        System.arraycopy(b, 0, r, a.length, b.length);
        return r;
    }
    private static String[] TV_ALL_NAMES = concat(NEWS_NAMES, concat(ENT_NAMES, VID_NAMES));
    private static String[] TV_ALL_URLS = concat(NEWS_URLS, concat(ENT_URLS, VID_URLS));
    private static String[] HINDI_NAMES = {
        "డీడీ నేషనల్", "డీడీ భారతి (విద్యా)", "జూమ్",
        "బి4యు మూవీస్", "మస్తీ మ్యూజిక్", "9XM మ్యూజిక్"
    };
    private static String[] HINDI_URLS = {
        "https://cdn.pishow.tv/ott/live/11/master.m3u8",
        "https://cdn.pishow.tv/ott/live/10/master.m3u8",
        "https://cdn.pishow.tv/ott/live/227/master.m3u8",
        "https://cdn.pishow.tv/ott/live/419/master.m3u8",
        "https://mumbai-edge.smartplaytv.in/MastiMusic/index.m3u8",
        "https://wiselp.wiseplayout.com/9XM/master.m3u8"
    };

    private WebView tvWv, chWv;
    private LinearLayout radioBox;
    private FrameLayout radioArea;
    private String pendingRadioUrl = null;
    private ScrollView radioList;
    private FrameLayout videoHolder;
    private VideoView videoView;
    private boolean nativePlay = false;
    private String nativeUrl = null;
    private String lastPlayedUrl = null;
    private String lastRadioLabel = null;
    private String lastTvName = null;
    private boolean tvNotifOn = false;
    private final java.util.HashMap<Button,String> audioSongBtns = new java.util.HashMap<Button,String>();
    private final java.util.HashMap<Button,String> videoSongBtns = new java.util.HashMap<Button,String>();
    private java.util.HashMap<String, Button> tvBtnMap = new java.util.HashMap<String, Button>();
    private java.util.HashMap<String, Button> entBtnMap = new java.util.HashMap<String, Button>();
    private java.util.HashMap<String, Button> newsBtnMap = new java.util.HashMap<String, Button>();
    private java.util.HashMap<String, Button> vidBtnMap = new java.util.HashMap<String, Button>();
    private java.util.HashMap<String, Button> hindBtnMap = new java.util.HashMap<String, Button>();
    private java.util.HashMap<String, Button> radioBtnMap = new java.util.HashMap<String, Button>();
    private LinearLayout favBox;
    private Button favFolderBtn;
    private static class SongFolder {
        String name;
        java.util.ArrayList<String[]> songs = new java.util.ArrayList<String[]>();
        SongFolder(String n) { name = n; }
    }
    private java.util.ArrayList<SongFolder> songFolders = new java.util.ArrayList<SongFolder>();
    private LinearLayout songsBoxRadio, songsBoxEnt;
    private String pendingSongsHtml = null;
    private boolean songPlaying = false;
    private long lastFetchAt = 0;
    private Button fullBtn;
    private boolean nativeFull = false;
    private Runnable hideFullRun;
    private LinearLayout ctrlBar;
    private String lastRadioUrl = null;
    private Button btnRew, btnPP, btnFf;
    private Runnable ctrlHideRun;
    private Button scrBtnRef, gearBtnRef, closeBtnRef;
    private int ctrlIdx = 1;
    private long floatCloseUntil = 0L;
    private boolean floatCloseWasRunning = false;
    private FrameLayout videoWrap;
    private ScrollView tvList;
    private Button tvBtn, radioBtn, entBtn, newsBtn, vidBtn, hindBtn, lockBtn, radioStopBtn, floatCloseBtn;
    private TextView radioLoading;
    private LinearLayout bar, rootView;
    private FrameLayout holder;
    private ScrollView entList, newsList, vidList, hindList;
    private View customView;
    private WebChromeClient.CustomViewCallback customCb;
    private GestureDetector tapDetector;
    private Handler uiHandler;
    private boolean locked = false;
    private int mode = 0; // 0 tv, 1 radio, 2 ent, 3 news, 4 vid, 5 channel
    private int lastList = 2;
    private int attachTries = 0;
    private int screenMode = 0;
    private String masterUrl = null;
    private android.content.SharedPreferences prefs;

    private WebView makeWebView() {
        WebView wv = new WebView(this);
        wv.setFocusable(true);
        WebSettings s = wv.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setLoadWithOverviewMode(true);
        s.setUseWideViewPort(true);
        s.setUserAgentString("Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Mobile Safari/537.36");
        wv.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView view, String url) {
                Uri u = Uri.parse(url);
                String host = u.getHost();
                boolean internal = host != null && (
                    host.equals("broadcastatlas.com") || host.endsWith(".broadcastatlas.com") ||
                    host.equals("tsat.tv") || host.endsWith(".tsat.tv") ||
                    host.equals("youtube.com") || host.equals("youtu.be") ||
                    host.equals("m.youtube.com") || host.endsWith(".youtube.com"));
                if (internal) return false;
                try {
                    startActivity(new Intent(Intent.ACTION_VIEW, u));
                } catch (Exception e) {
                }
                return true;
            }
        });
        wv.setWebChromeClient(new WebChromeClient() {
            @Override
            public void onShowCustomView(View view, CustomViewCallback callback) {
                if (customView != null) { callback.onCustomViewHidden(); return; }
                customView = view;
                customCb = callback;
                FrameLayout full = new FrameLayout(MainActivity.this);
                full.setBackgroundColor(Color.BLACK);
                full.addView(view, new FrameLayout.LayoutParams(
                        ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
                setContentView(full);
                enterImmersive();
            }
            @Override
            public void onHideCustomView() {
                if (customView == null) return;
                setContentView(rootView);
                exitImmersive();
                customView = null;
                if (customCb != null) { customCb.onCustomViewHidden(); customCb = null; }
            }
        });
        return wv;
    }

    private String playerHtml(String url) {
        return "<!DOCTYPE html><html><head><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
            + "<style>html,body{margin:0;padding:0;background:#000;height:100%;overflow:hidden}"
            + "video{width:100%;height:100%;background:#000;object-fit:contain}"
            + "#ov{position:fixed;inset:0;background:#000;display:flex;align-items:center;justify-content:center;color:#fff;font-family:sans-serif;z-index:9}"
            + "#fsb{position:fixed;bottom:14px;right:14px;z-index:12;background:rgba(0,0,0,.45);color:#fff;border:0;font-size:20px;padding:6px 10px;border-radius:8px}</style></head><body>"
            + "<video id=\"v\" controls playsinline webkit-playsinline></video>"
            + "<div id=\"ov\"><div style=\"font-size:64px\">&#9654;</div></div>"
            + "<button id=\"fsb\">\u26f6</button>"
            + "<script src=\"https://cdn.jsdelivr.net/npm/hls.js@1\"></script>"
            + "<script>"
            + "var v=document.getElementById('v');var src='" + url + "';"
            + "function startStream(){"
            + "var n=v.canPlayType('application/vnd.apple.mpegurl');"
            + "if(n){if(!v.src)v.src=src;}"
            + "else if(window.Hls&&Hls.isSupported()){if(!window._h){window._h=new Hls();window._h.loadSource(src);window._h.attachMedia(v);}}"
            + "var p=v.play();if(p&&p.catch)p.catch(function(){});}"
            + "function go(){var o=document.getElementById('ov');if(o)o.style.display='none';"
            + "if(v.paused){startStream();}"
            + "else if(v.videoWidth===0){v.pause();startStream();}}"
            + "document.addEventListener('touchstart',go);document.addEventListener('click',go);"
            + "v.addEventListener('loadeddata',function(){if(v.videoWidth>0){var o=document.getElementById('ov');if(o)o.style.display='none';}});"
            + "var fsb=document.getElementById('fsb');"
            + "function fsGo(){try{if(v.webkitEnterFullscreen){v.webkitEnterFullscreen();}else if(v.requestFullscreen){v.requestFullscreen();}else if(document.documentElement.requestFullscreen){document.documentElement.requestFullscreen();}}catch(e){}}"
            + "fsb.addEventListener('click',function(e){e.stopPropagation();fsGo();});"
            + "var fsT=null;function fsShow(){fsb.style.display='block';if(fsT)clearTimeout(fsT);fsT=setTimeout(function(){fsb.style.display='none';},2500);}"
            + "fsShow();document.addEventListener('touchstart',fsShow);"
            + "function fitMode(){v.style.objectFit='contain';}"
            + "window.addEventListener('resize',fitMode);fitMode();"
            + "startStream();"
            + "</script></body></html>";
    }

    private String radioPlayerHtml(String url) {
        return "<!DOCTYPE html><html><head><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
            + "<style>body{margin:0;background:#0B2E27;height:100%;display:flex;align-items:center;justify-content:center}</style></head><body>"
            + "<div style=\"text-align:center;color:#fff;font-family:sans-serif\">"
            + "<div style=\"font-size:20px;margin-bottom:16px\">రేడియో ప్లే అవుతోంది</div>"
            + "<audio autoplay controls src=\"" + url + "\" style=\"width:300px\"></audio>"
            + "</div></body></html>";
    }

    private void loadRadioUrl(String url) {
        songPlaying = false;
        lastRadioUrl = url;
        if (RadioService.wv == null) { pendingRadioUrl = url; return; }
        if (url.endsWith(".m3u8")) {
            RadioService.wv.loadDataWithBaseURL(null, radioHlsHtml(url), "text/html", "UTF-8", null);
        } else if (url.contains("teluguradio.in") || url.contains("broadcastatlas.com")) {
            RadioService.wv.loadUrl(url);
        } else {
            RadioService.wv.loadDataWithBaseURL(null, radioPlayerHtml(url), "text/html", "UTF-8", null);
        }
        RadioService.setNowPlaying(lastRadioLabel != null ? lastRadioLabel : "రేడియో");
    }

    private String radioHlsHtml(String url) {
        return "<!DOCTYPE html><html><head><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
            + "<style>body{margin:0;background:#0B2E27;display:flex;align-items:center;justify-content:center;height:100%}</style></head><body>"
            + "<div style=\"text-align:center;color:#fff;font-family:sans-serif\">"
            + "<div style=\"font-size:18px;margin-bottom:12px\">రేడియో ప్లే అవుతోంది</div>"
            + "<audio id=\"a\" autoplay controls style=\"width:300px\"></audio></div>"
            + "<script src=\"https://cdn.jsdelivr.net/npm/hls.js@1\"></script>"
            + "<script>var a=document.getElementById('a');"
            + "if(window.Hls&&Hls.isSupported()){var h=new Hls();h.loadSource('" + url + "');h.attachMedia(a);"
            + "h.on(Hls.Events.MANIFEST_PARSED,function(){var p=a.play();if(p&&p.catch)p.catch(function(){});});}"
            + "else{a.src='" + url + "';var p2=a.play();if(p2&&p2.catch)p2.catch(function(){});}</script>"
            + "</body></html>";
    }

    private void playQuickRadio(String label) {
        String url = null;
        for (String[] r : RADIO_QUICK) if (r[0].equals(label)) url = r[1];
        if (url == null) return;
        lastRadioLabel = label;
        startRadioPlay();
        loadRadioUrl(url);
        radioStopBtn.setText("OFF");
        showRadioPopup(label, url, null);
    }

    private int dip(int v) {
        return Math.round(v * getResources().getDisplayMetrics().density);
    }

    private void showRadioPopup(String label, String url, Runnable resume) {
        final android.app.Dialog dlg = new android.app.Dialog(this);
        dlg.requestWindowFeature(android.view.Window.FEATURE_NO_TITLE);
        final RadioPopupView pv = new RadioPopupView(this, label, url, dlg, resume);
        dlg.setContentView(pv, new android.view.ViewGroup.LayoutParams(dip(340), dip(300)));
        pv.showOptsTemp();
        dlg.setOnKeyListener(new android.content.DialogInterface.OnKeyListener() {
            public boolean onKey(android.content.DialogInterface di, int keyCode, android.view.KeyEvent ev) {
                if (ev.getAction() == android.view.KeyEvent.ACTION_DOWN
                        && keyCode != android.view.KeyEvent.KEYCODE_BACK) {
                    boolean eat = keyCode == android.view.KeyEvent.KEYCODE_DPAD_CENTER
                            || keyCode == android.view.KeyEvent.KEYCODE_DPAD_LEFT
                            || keyCode == android.view.KeyEvent.KEYCODE_DPAD_RIGHT
                            || keyCode == android.view.KeyEvent.KEYCODE_DPAD_UP
                            || keyCode == android.view.KeyEvent.KEYCODE_DPAD_DOWN;
                    pv.remoteKey(keyCode);
                    return eat;
                }
                return false;
            }
        });
        dlg.setOnDismissListener(new android.content.DialogInterface.OnDismissListener() {
            public void onDismiss(android.content.DialogInterface di) {
                if (mode == 1 && lastRadioLabel != null) {
                    final Button fb = radioBtnMap.get(lastRadioLabel);
                    if (fb != null) fb.post(new Runnable() {
                        public void run() { fb.requestFocus(); }
                    });
                }
            }
        });
        dlg.show();
        pv.post(new Runnable() { public void run() { pv.requestFocus(); } });
    }

    private class RadioPopupView extends View {
        private String chName;
        private String chUrl;
        private android.app.Dialog dlg;
        private Runnable resumeAction;
        private Paint pWood, pWoodDark, pPanel, pGrill, pGold, pWave, pBtn, pIcon, pText, pDial, pSel;
        private RectF tmp = new RectF();
        private long closeUntil = 0;
        private long optsUntil = 0;
        private int popupSel = 1;
        private float btnX, btnY, btnR, clsX, clsY;
        private float prevX, prevY, nextX, nextY;
        private float seekL, seekR, seekY;
        private float scrubF = -1f;
        public RadioPopupView(android.content.Context c, String name, String url, android.app.Dialog d) {
            super(c);
            chName = name;
            chUrl = url;
            dlg = d;
            pWood = mkPaint(0xFF7A4A22, Paint.Style.FILL);
            pWoodDark = mkPaint(0xFF4A2C12, Paint.Style.FILL);
            pPanel = mkPaint(0xFFA9743C, Paint.Style.FILL);
            pGrill = mkPaint(0xFF33200E, Paint.Style.FILL);
            pGold = mkPaint(0xFFFFD977, Paint.Style.STROKE);
            pWave = mkPaint(0xFFFFD977, Paint.Style.STROKE);
            pBtn = mkPaint(0xFF2E7D32, Paint.Style.FILL);
            pIcon = mkPaint(Color.WHITE, Paint.Style.FILL);
            pDial = mkPaint(0xFFF5E6C8, Paint.Style.FILL);
            pText = new Paint(Paint.ANTI_ALIAS_FLAG);
            pText.setColor(Color.WHITE);
            pText.setTextAlign(Paint.Align.CENTER);
            pText.setFakeBoldText(true);
            pSel = mkPaint(0xFFFFD977, Paint.Style.STROKE);
            setClickable(true);
            setFocusable(true);
            setFocusableInTouchMode(true);
        }
        public RadioPopupView(android.content.Context c, String name, String url, android.app.Dialog d, Runnable resume) {
            this(c, name, url, d);
            resumeAction = resume;
        }
        private Paint mkPaint(int color, Paint.Style style) {
            Paint pp = new Paint(Paint.ANTI_ALIAS_FLAG);
            pp.setColor(color);
            pp.setStyle(style);
            return pp;
        }
        void showOptsTemp() {
            optsUntil = android.os.SystemClock.elapsedRealtime() + 2500;
            invalidate();
        }
        void remoteKey(int kc) {
            if (kc == android.view.KeyEvent.KEYCODE_DPAD_LEFT || kc == android.view.KeyEvent.KEYCODE_DPAD_RIGHT) {
                popupSel = (popupSel + (kc == android.view.KeyEvent.KEYCODE_DPAD_RIGHT ? 1 : -1) + 4) % 4;
            } else if (kc == android.view.KeyEvent.KEYCODE_DPAD_CENTER) {
                activateSel();
            }
            showOptsTemp();
        }
        private void activateSel() {
            if (popupSel == 0) doPrev();
            else if (popupSel == 1) toggle();
            else if (popupSel == 2) doNext();
            else closeAll();
        }
        private void doPrev() {
            if (RadioService.mpReady()) { RadioService.prevSong(); return; }
            if (RadioService.qIds != null && !RadioService.qIds.isEmpty()) { jumpTo(-1); return; }
            switchChannel(-1);
        }
        private void doNext() {
            if (RadioService.mpReady()) { RadioService.skipSong(); return; }
            if (RadioService.qIds != null && !RadioService.qIds.isEmpty()) { jumpTo(1); return; }
            switchChannel(1);
        }
        private void jumpTo(int dir) {
            if (!RadioService.running) startRadioPlay();
            int n = RadioService.qIds.size();
            int t = (RadioService.qIndex + dir + n) % n;
            RadioService.playDirect(RadioService.qIds, RadioService.qNames, t);
        }
        private void switchChannel(int dir) {
            int idx = -1;
            for (int i = 0; i < RADIO_QUICK.length; i++) {
                if (RADIO_QUICK[i][0].equals(chName)) { idx = i; break; }
            }
            if (idx < 0) return;
            int ni = (idx + dir + RADIO_QUICK.length) % RADIO_QUICK.length;
            chName = RADIO_QUICK[ni][0];
            chUrl = RADIO_QUICK[ni][1];
            startRadioPlay();
            loadRadioUrl(chUrl);
            radioStopBtn.setText("OFF");
            lastRadioLabel = chName;
        }
        private boolean playing() {
            if (RadioService.directMode) return RadioService.mpIsPlaying() || RadioService.loadingSong;
            return RadioService.running;
        }
        @Override
        protected void onDraw(Canvas cv) {
            int w = getWidth(), h = getHeight();
            float d = getResources().getDisplayMetrics().density;
            cv.drawColor(0xFF0B2E27);
            pText.setTextSize(16 * d);
            pText.setTextAlign(Paint.Align.LEFT);
            pText.setColor(Color.WHITE);
            String dispName = chName;
            if (RadioService.directMode) {
                String cn = RadioService.currentSongName();
                if (cn != null) dispName = cn;
            }
            android.text.TextPaint tp = new android.text.TextPaint(pText);
            CharSequence en = android.text.TextUtils.ellipsize(dispName, tp, w - 70 * d, android.text.TextUtils.TruncateAt.END);
            cv.drawText(en.toString(), 40 * d, 26 * d, pText);
            if (RadioService.loadingSong) {
                pText.setTextAlign(Paint.Align.CENTER);
                pText.setTextSize(12 * d);
                pText.setColor(0xFFFFD977);
                cv.drawText("కొత్త పాట లోడ్ అవుతోంది...", w / 2f, 46 * d, pText);
            }
            pText.setTextAlign(Paint.Align.CENTER);
            tmp.set(w * 0.06f, h * 0.26f, w * 0.94f, h * 0.90f);
            cv.drawRoundRect(tmp, 16 * d, 16 * d, pWood);
            tmp.set(tmp.left + 8 * d, tmp.top + 8 * d, tmp.right - 8 * d, tmp.bottom - 8 * d);
            cv.drawRoundRect(tmp, 12 * d, 12 * d, pPanel);
            float bodyL = w * 0.06f + 8 * d, bodyT = h * 0.26f + 8 * d;
            float bodyR = w * 0.94f - 8 * d, bodyB = h * 0.90f - 8 * d;
            float bodyCy = (bodyT + bodyB) / 2f;
            float sx = bodyL + (bodyR - bodyL) * 0.26f;
            float sy = bodyT + (bodyB - bodyT) * 0.42f;
            float sr = (bodyB - bodyT) * 0.24f;
            cv.drawCircle(sx, sy, sr, pGrill);
            long now = System.currentTimeMillis();
            float pulse = playing() ? 1f + 0.035f * (float) Math.sin(now / 260.0) : 1f;
            pGold.setStrokeWidth(2 * d);
            pGold.setAlpha(230);
            for (int i = 1; i <= 4; i++) {
                cv.drawCircle(sx, sy, sr * i / 4.6f * pulse, pGold);
            }
            if (playing()) {
                float phase = (now % 1600) / 1600f;
                float glow = 0.5f + 0.5f * (float) Math.sin(now / 300.0);
                Paint pGlow = mkPaint(0x22FFD977, Paint.Style.FILL);
                cv.drawCircle(sx, sy, sr * (1.03f + 0.07f * glow), pGlow);
                pWave.setStrokeWidth(3 * d);
                for (int i = 0; i < 4; i++) {
                    float ph = phase - i * 0.25f;
                    if (ph < 0) ph += 1f;
                    float rr = sr * (1.15f + ph * 0.95f);
                    pWave.setAlpha((int) (190 * (1 - ph)));
                    pWave.setStrokeWidth((3 - i * 0.4f) * d);
                    tmp.set(sx - rr, sy - rr, sx + rr, sy + rr);
                    cv.drawArc(tmp, -55, 110, false, pWave);
                    cv.drawArc(tmp, 125, 110, false, pWave);
                }
                float qx1 = bodyL + (bodyR - bodyL) * 0.55f, qx2 = bodyL + (bodyR - bodyL) * 0.86f;
                float qy1 = bodyT + (bodyB - bodyT) * 0.20f, qy2 = bodyT + (bodyB - bodyT) * 0.48f;
                Paint pScr = mkPaint(0xFF26150A, Paint.Style.FILL);
                tmp.set(qx1, qy1, qx2, qy2);
                cv.drawRoundRect(tmp, 5 * d, 5 * d, pScr);
                Paint pEq = mkPaint(0xFF66BB6A, Paint.Style.FILL);
                int nb = 6;
                float bw = (qx2 - qx1) / (nb * 2f - 1f);
                for (int bi = 0; bi < nb; bi++) {
                    float fr = (now % 800) / 800f + bi * 0.13f;
                    float maxh = (qy2 - qy1) - 8 * d;
                    float bh2 = (float) (Math.abs(Math.sin(fr * Math.PI)) * maxh) + 2 * d;
                    float bx = qx1 + bw * (bi * 2 + 0.5f);
                    tmp.set(bx, qy2 - 4 * d - bh2, bx + bw, qy2 - 4 * d);
                    cv.drawRoundRect(tmp, 2 * d, 2 * d, pEq);
                }
            }
            tmp.set(bodyL + (bodyR - bodyL) * 0.50f, bodyT + 12 * d,
                    bodyR - 10 * d, bodyT + 12 * d + 15 * d);
            cv.drawRoundRect(tmp, 4 * d, 4 * d, pDial);
            Paint pNeedle = mkPaint(0xFFC62828, Paint.Style.FILL);
            pNeedle.setStrokeWidth(2 * d);
            float nx = playing()
                    ? tmp.left + tmp.width() * (((now / 40) % 100) / 100f)
                    : tmp.left + tmp.width() * 0.6f;
            cv.drawLine(nx, tmp.top, nx, tmp.bottom, pNeedle);
            Paint pKnob = mkPaint(0xFF33200E, Paint.Style.FILL);
            float kr = 9 * d;
            float ky = bodyT + (bodyB - bodyT) * 0.56f;
            float kx1 = bodyL + (bodyR - bodyL) * 0.60f;
            float kx2 = bodyL + (bodyR - bodyL) * 0.80f;
            cv.drawCircle(kx1, ky, kr, pKnob);
            cv.drawCircle(kx2, ky, kr, pKnob);
            pGold.setAlpha(255);
            float ang = playing() ? ((now % 2200) / 2200f) * 360f : 30f;
            cv.drawLine(kx1, ky, kx1 + kr * (float) Math.cos(Math.toRadians(ang)),
                    ky + kr * (float) Math.sin(Math.toRadians(ang)), pGold);
            cv.drawLine(kx2, ky, kx2 + kr * (float) Math.cos(Math.toRadians(ang + 120)),
                    ky + kr * (float) Math.sin(Math.toRadians(ang + 120)), pGold);
            boolean chain = RadioService.mpReady();
            btnR = 12 * d;
            btnY = bodyT + (bodyB - bodyT) * 0.88f;
            btnX = w * 0.50f;
            prevX = w * 0.38f;
            nextX = w * 0.62f;
            prevY = nextY = btnY;
            if (chain) {
                seekL = bodyL + 24 * d;
                seekR = bodyR - 24 * d;
                seekY = bodyT + (bodyB - bodyT) * 0.74f;
                int durMs2 = RadioService.durMs();
                int posMs2 = RadioService.posMs();
                float frac = durMs2 > 0 ? Math.max(0f, Math.min(1f, (scrubF >= 0f ? scrubF : posMs2 / (float) durMs2))) : 0f;
                Paint pTrack = mkPaint(0x66331F0E, Paint.Style.FILL);
                tmp.set(seekL, seekY - 2.5f * d, seekR, seekY + 2.5f * d);
                cv.drawRoundRect(tmp, 2.5f * d, 2.5f * d, pTrack);
                if (frac > 0.003f) {
                    pGold.setStyle(Paint.Style.FILL);
                    pGold.setAlpha(255);
                    tmp.set(seekL, seekY - 2.5f * d, seekL + (seekR - seekL) * frac, seekY + 2.5f * d);
                    cv.drawRoundRect(tmp, 2.5f * d, 2.5f * d, pGold);
                    pGold.setStyle(Paint.Style.STROKE);
                }
                pGold.setStyle(Paint.Style.STROKE);
                pGold.setAlpha(255);
                cv.drawCircle(seekL + (seekR - seekL) * frac, seekY, 7 * d, pGold);
                if (durMs2 > 0) {
                    pText.setTextAlign(Paint.Align.LEFT);
                    pText.setTextSize(10 * d);
                    pText.setColor(0xFFCFE8DF);
                    cv.drawText(fmtT(posMs2), seekL, seekY + 15 * d, pText);
                    pText.setTextAlign(Paint.Align.RIGHT);
                    cv.drawText("-" + fmtT(Math.max(0, durMs2 - posMs2)), seekR, seekY + 15 * d, pText);
                    pText.setTextAlign(Paint.Align.CENTER);
                }
            }
            boolean stopping = now < closeUntil;
            pBtn.setColor(playing() ? 0xFFC62828 : 0xFF2E7D32);
            cv.drawCircle(btnX, btnY, btnR, pBtn);
            pIcon.setStyle(Paint.Style.STROKE);
            pIcon.setStrokeWidth(2.5f * d);
            pIcon.setColor(Color.WHITE);
            if (stopping) {
                cv.drawLine(btnX - 4 * d, btnY - 4 * d, btnX + 4 * d, btnY + 4 * d, pIcon);
                cv.drawLine(btnX + 4 * d, btnY - 4 * d, btnX - 4 * d, btnY + 4 * d, pIcon);
            } else if (playing()) {
                pIcon.setStyle(Paint.Style.FILL);
                cv.drawRect(btnX - 3.5f * d, btnY - 3.5f * d, btnX + 3.5f * d, btnY + 3.5f * d, pIcon);
            } else {
                pIcon.setStyle(Paint.Style.FILL);
                android.graphics.Path tri = new android.graphics.Path();
                tri.moveTo(btnX - 3 * d, btnY - 5 * d);
                tri.lineTo(btnX - 3 * d, btnY + 5 * d);
                tri.lineTo(btnX + 6 * d, btnY);
                tri.close();
                cv.drawPath(tri, pIcon);
            }
            pBtn.setColor(0xFF6D4C41);
            cv.drawCircle(prevX, prevY, btnR, pBtn);
            cv.drawCircle(nextX, nextY, btnR, pBtn);
            pIcon.setStyle(Paint.Style.FILL);
            pIcon.setColor(Color.WHITE);
            android.graphics.Path pb = new android.graphics.Path();
            pb.moveTo(prevX - 4 * d, prevY - 5 * d);
            pb.lineTo(prevX - 4 * d, prevY + 5 * d);
            pb.lineTo(prevX + 4 * d, prevY);
            pb.close();
            cv.drawPath(pb, pIcon);
            cv.drawRect(prevX - 6.5f * d, prevY - 5 * d, prevX - 4.5f * d, prevY + 5 * d, pIcon);
            android.graphics.Path nb = new android.graphics.Path();
            nb.moveTo(nextX + 4 * d, nextY - 5 * d);
            nb.lineTo(nextX + 4 * d, nextY + 5 * d);
            nb.lineTo(nextX - 4 * d, nextY);
            nb.close();
            cv.drawPath(nb, pIcon);
            cv.drawRect(nextX + 4.5f * d, nextY - 5 * d, nextX + 6.5f * d, nextY + 5 * d, pIcon);
            float clsR = 9 * d;
            clsX = 14 * d + clsR;
            clsY = 16 * d;
            pBtn.setColor(0xFFB3261E);
            cv.drawCircle(clsX, clsY, clsR, pBtn);
            pIcon.setStyle(Paint.Style.STROKE);
            pIcon.setStrokeWidth(2.5f * d);
            pIcon.setColor(Color.WHITE);
            cv.drawLine(clsX - 4 * d, clsY - 4 * d, clsX + 4 * d, clsY + 4 * d, pIcon);
            cv.drawLine(clsX + 4 * d, clsY - 4 * d, clsX - 4 * d, clsY + 4 * d, pIcon);
            pSel.setStrokeWidth(3 * d);
            float hx = btnX, hy = btnY;
            float selR = btnR;
            if (popupSel == 0) { hx = prevX; hy = prevY; }
            else if (popupSel == 1) { hx = btnX; hy = btnY; }
            else if (popupSel == 2) { hx = nextX; hy = nextY; }
            else { hx = clsX; hy = clsY; selR = clsR; }
            cv.drawCircle(hx, hy, selR + 4 * d, pSel);
            pText.setTextSize(12 * d);
            pText.setColor(0xFFCFE8DF);
            cv.drawText(playing() ? "ఆగించడానికి నొక్కండి" : "ప్లే చేయడానికి నొక్కండి",
                    w / 2f, h - 12 * d, pText);
            postInvalidateDelayed(40);
        }
        @Override
        public boolean onTouchEvent(android.view.MotionEvent ev) {
            float td = getResources().getDisplayMetrics().density;
            int act = ev.getActionMasked();
            float px = ev.getX(), py = ev.getY();
            if (act == android.view.MotionEvent.ACTION_DOWN) {
                if (RadioService.mpReady() && seekR > seekL
                        && py > seekY - 20 * td && py < seekY + 20 * td
                        && px > seekL - 12 * td && px < seekR + 12 * td) {
                    scrubF = Math.max(0f, Math.min(1f, (px - seekL) / (seekR - seekL)));
                    return true;
                }
                if (hitC(px, py, clsX, clsY, td)) { closeAll(); return true; }
                if (hitC(px, py, prevX, prevY, td)) { doPrev(); return true; }
                if (hitC(px, py, btnX, btnY, td)) { toggle(); return true; }
                if (hitC(px, py, nextX, nextY, td)) { doNext(); return true; }
                return true;
            }
            if (act == android.view.MotionEvent.ACTION_MOVE && scrubF >= 0f) {
                scrubF = Math.max(0f, Math.min(1f, (px - seekL) / (seekR - seekL)));
                return true;
            }
            if ((act == android.view.MotionEvent.ACTION_UP || act == android.view.MotionEvent.ACTION_CANCEL) && scrubF >= 0f) {
                int dur2 = RadioService.durMs();
                if (dur2 > 0) RadioService.seekTo((int) (scrubF * dur2));
                scrubF = -1f;
                return true;
            }
            return false;
        }
        private boolean hitC(float px, float py, float tx, float ty, float td) {
            float dx = px - tx, dy = py - ty;
            return dx * dx + dy * dy <= 24 * td * 24 * td;
        }
        private String fmtT(int ms) {
            int sec = Math.max(0, ms) / 1000;
            return (sec / 60) + ":" + (sec % 60 < 10 ? "0" : "") + (sec % 60);
        }
        @Override
        public boolean onKeyDown(int keyCode, android.view.KeyEvent event) {
            if (keyCode == android.view.KeyEvent.KEYCODE_DPAD_LEFT
                    || keyCode == android.view.KeyEvent.KEYCODE_DPAD_RIGHT) {
                popupSel = (popupSel + (keyCode == android.view.KeyEvent.KEYCODE_DPAD_RIGHT ? 1 : -1) + 4) % 4;
                showOptsTemp();
                return true;
            }
            if (keyCode == android.view.KeyEvent.KEYCODE_DPAD_CENTER
                    || keyCode == android.view.KeyEvent.KEYCODE_ENTER) {
                showOptsTemp();
                activateSel();
                return true;
            }
            if (keyCode == android.view.KeyEvent.KEYCODE_BACK) {
                if (dlg != null) dlg.dismiss();
                return true;
            }
            return super.onKeyDown(keyCode, event);
        }
        private void toggle() {
            if (RadioService.mpReady()) {
                RadioService.togglePlay();
                invalidate();
                return;
            }
            if (RadioService.running) {
                if (RadioService.wv != null && RadioService.wv.getParent() instanceof android.view.ViewGroup) {
                    ((android.view.ViewGroup) RadioService.wv.getParent()).removeView(RadioService.wv);
                }
                RadioService.stopRadio();
                songPlaying = false;
                radioStopBtn.setText("ON");
                radioLoading.setVisibility(View.GONE);
                closeUntil = System.currentTimeMillis() + 800;
            } else {
                startRadioPlay();
                if (RadioService.directMode && RadioService.qIds != null && !RadioService.qIds.isEmpty()) {
                    RadioService.playDirect(RadioService.qIds, RadioService.qNames, RadioService.qIndex);
                    radioStopBtn.setText("OFF");
                } else if (resumeAction != null) {
                    resumeAction.run();
                    radioStopBtn.setText("OFF");
                } else if (chUrl != null) {
                    loadRadioUrl(chUrl);
                    radioStopBtn.setText("OFF");
                }
            }
            invalidate();
        }
        private void closeAll() {
            if (RadioService.running) {
                if (RadioService.wv != null && RadioService.wv.getParent() instanceof android.view.ViewGroup) {
                    ((android.view.ViewGroup) RadioService.wv.getParent()).removeView(RadioService.wv);
                }
                RadioService.stopRadio();
                songPlaying = false;
                radioStopBtn.setText("ON");
                radioLoading.setVisibility(View.GONE);
                updateFloatClose();
            }
            if (dlg != null) dlg.dismiss();
        }
    }

    private Button makeTab(String label, int idx) {
        Button b = new Button(this);
        b.setText(label);
        b.setAllCaps(false);
        b.setTextSize(13);
        b.setPadding(0, Math.round(4 * getResources().getDisplayMetrics().density),
                0, Math.round(4 * getResources().getDisplayMetrics().density));
        b.setTypeface(Typeface.DEFAULT_BOLD);
        b.setTextColor(Color.WHITE);
        LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f);
        b.setLayoutParams(p);
        b.setBackground(tabBg(TAB_COLORS[idx], false));
        focusify(b);
        return b;
    }

    private int shade(int c, float f) {
        int r = Color.red(c), g = Color.green(c), bl = Color.blue(c);
        r = Math.min(255, Math.round(r * f));
        g = Math.min(255, Math.round(g * f));
        bl = Math.min(255, Math.round(bl * f));
        return Color.rgb(r, g, bl);
    }

    private android.graphics.drawable.Drawable tabBg(int base, boolean active) {
        float d = getResources().getDisplayMetrics().density;
        float r = 6 * d;
        android.graphics.drawable.GradientDrawable n = new android.graphics.drawable.GradientDrawable();
        n.setColor(active ? base : shade(base, 0.55f));
        n.setCornerRadius(r);
        android.graphics.drawable.GradientDrawable f = new android.graphics.drawable.GradientDrawable();
        f.setColor(active ? base : shade(base, 1.35f));
        f.setCornerRadius(r);
        f.setStroke(Math.round(4 * d), Color.parseColor("#FFD977"));
        android.graphics.drawable.StateListDrawable sl = new android.graphics.drawable.StateListDrawable();
        sl.addState(new int[]{android.R.attr.state_focused}, f);
        sl.addState(new int[]{android.R.attr.state_pressed}, f);
        sl.addState(new int[0], n);
        return sl;
    }

    private android.graphics.drawable.Drawable focusBg(int baseColor) {
        float d = getResources().getDisplayMetrics().density;
        float r = 6 * d;
        android.graphics.drawable.GradientDrawable n = new android.graphics.drawable.GradientDrawable();
        n.setColor(baseColor);
        n.setCornerRadius(r);
        android.graphics.drawable.GradientDrawable f = new android.graphics.drawable.GradientDrawable();
        f.setColor(baseColor);
        f.setCornerRadius(r);
        f.setStroke(Math.round(3 * d), Color.parseColor("#FFD977"));
        android.graphics.drawable.StateListDrawable sl = new android.graphics.drawable.StateListDrawable();
        sl.addState(new int[]{android.R.attr.state_focused}, f);
        sl.addState(new int[0], n);
        return sl;
    }

    private void focusify(View v) {
        v.setFocusable(true);
        v.setOnFocusChangeListener(new View.OnFocusChangeListener() {
            public void onFocusChange(View view, boolean has) {
                float sc = has ? 1.07f : 1f;
                view.animate().scaleX(sc).scaleY(sc).setDuration(90).start();
            }
        });
    }

    private Button makeChannelRow(String label, int color) {
        Button b = new Button(this);
        b.setText(label);
        b.setAllCaps(false);
        b.setTextSize(11);
        b.setTypeface(Typeface.DEFAULT_BOLD);
        b.setTextColor(Color.WHITE);
        b.setShadowLayer(2.5f, 0f, 0f, Color.BLACK);
        b.setBackground(focusBg(color));
        focusify(b);
        LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
        p.setMargins(24, 8, 24, 8);
        b.setLayoutParams(p);
        return b;
    }

    private Button makeSongRow(String label, int color) {
        Button b = new Button(this);
        b.setText(label);
        b.setAllCaps(false);
        b.setSingleLine(true);
        b.setEllipsize(android.text.TextUtils.TruncateAt.END);
        b.setTextSize(11);
        b.setTypeface(Typeface.DEFAULT_BOLD);
        b.setTextColor(Color.WHITE);
        b.setShadowLayer(2.5f, 0f, 0f, Color.BLACK);
        b.setBackground(focusBg(color));
        b.setMinimumHeight(0);
        b.setMinWidth(0);
        b.setPadding(dip(10), dip(3), dip(10), dip(3));
        focusify(b);
        LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
        p.setMargins(24, 4, 24, 4);
        b.setLayoutParams(p);
        return b;
    }

    private ScrollView makeList(String[] names, String[] urls, String header) {
        return makeList(names, urls, header, null);
    }

    private ScrollView makeList(String[] names, String[] urls, String header, java.util.HashMap<String, Button> btnMap) {
        ScrollView sc = new ScrollView(this);
        sc.setBackgroundColor(Color.parseColor("#0F3D33"));
        LinearLayout col = new LinearLayout(this);
        col.setOrientation(LinearLayout.VERTICAL);
        if (header != null && header.length() > 0) {
            TextView h = new TextView(this);
            h.setText(header);
            h.setTextColor(Color.parseColor("#FFD977"));
            h.setTextSize(20);
            h.setTypeface(Typeface.DEFAULT_BOLD);
            h.setGravity(Gravity.CENTER);
            h.setPadding(0, 24, 0, 8);
            col.addView(h);
        }
        Button firstB = null;
        for (int i = 0; i < names.length; i += 4) {
            LinearLayout row = new LinearLayout(this);
            row.setOrientation(LinearLayout.HORIZONTAL);
            for (int k = 0; k < 4; k++) {
                final int idx = i + k;
                if (idx < names.length) {
                    final String url = urls[idx];
                    Button b = makeChannelRow(names[idx], ROW_COLORS[idx % ROW_COLORS.length]);
                    b.setOnClickListener(new View.OnClickListener() {
                        public void onClick(View v) { openChannel(names[idx], url); }
                    });
                    if (btnMap != null) btnMap.put(url, b);
                    if (firstB == null) firstB = b;
                    LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                            0, dip(52), 1f);
                    lp.setMargins(12, 8, 12, 8);
                    row.addView(b, lp);
                } else {
                    row.addView(new View(this), new LinearLayout.LayoutParams(0, 0, 1f));
                }
            }
            col.addView(row);
        }
        Button gear = makeChannelRow("⚙", 0xFFB3352A);
        gear.setTextSize(20);
        gear.setOnClickListener(new View.OnClickListener() {
            public void onClick(View v) { openSiteList(); }
        });
        LinearLayout.LayoutParams gp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
        gp.setMargins(24, 8, 24, 24);
        col.addView(gear, gp);
        sc.setTag(firstB);
        sc.addView(col);
        return sc;
    }

    private ScrollView makeRadioList() {
        return makeRadioList(null);
    }

    private ScrollView makeRadioList(java.util.HashMap<String, Button> btnMap) {
        ScrollView sc = new ScrollView(this);
        LinearLayout col = new LinearLayout(this);
        col.setOrientation(LinearLayout.VERTICAL);
        col.setPadding(0, 8, 0, 16);
        Button firstR = null;
        addVideoFolders(col, true);
        for (int i = 0; i < RADIO_QUICK.length; i += 2) {
            LinearLayout row = new LinearLayout(this);
            row.setOrientation(LinearLayout.HORIZONTAL);
            for (int k = 0; k < 2; k++) {
                final int idx = i + k;
                if (idx < RADIO_QUICK.length) {
                    final String label = RADIO_QUICK[idx][0];
                    Button b = makeChannelRow(label, ROW_COLORS[idx % ROW_COLORS.length]);
                    b.setOnClickListener(new View.OnClickListener() {
                        public void onClick(View v) { playQuickRadio(label); }
                    });
                    if (btnMap != null) btnMap.put(label, b);
                    if (firstR == null) firstR = b;
                    LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                            0, dip(52), 1f);
                    lp.setMargins(12, 8, 12, 8);
                    row.addView(b, lp);
                } else {
                    row.addView(new View(this), new LinearLayout.LayoutParams(0, 0, 1f));
                }
            }
            col.addView(row);
        }
        Button gear = makeChannelRow("⚙", 0xFFB3352A);
        gear.setTextSize(20);
        gear.setOnClickListener(new View.OnClickListener() {
            public void onClick(View v) { toggleRadioSite(); }
        });
        LinearLayout.LayoutParams gp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
        gp.setMargins(24, 8, 24, 24);
        col.addView(gear, gp);
        sc.setTag(firstR);
        sc.addView(col);
        return sc;
    }

    private void loadAppData() {
        if (System.currentTimeMillis() - lastAppDataAt < 300000L) return;
        lastAppDataAt = System.currentTimeMillis();
        new Thread(new Runnable() {
            public void run() {
                String raw = null;
                try {
                    java.net.HttpURLConnection c = (java.net.HttpURLConnection) new java.net.URL(APP_DATA_URL).openConnection();
                    c.setConnectTimeout(8000);
                    c.setReadTimeout(8000);
                    c.setRequestProperty("User-Agent", "Mozilla/5.0");
                    java.io.BufferedReader r = new java.io.BufferedReader(new java.io.InputStreamReader(c.getInputStream(), "UTF-8"));
                    StringBuilder sb = new StringBuilder();
                    String line;
                    while ((line = r.readLine()) != null) sb.append(line).append('\n');
                    r.close();
                    if (sb.length() > 10) raw = sb.toString();
                } catch (Exception e) {
                }
                if (raw != null) {
                    try {
                        java.io.FileOutputStream fo = new java.io.FileOutputStream(new java.io.File(getFilesDir(), "app-data.json"));
                        fo.write(raw.getBytes("UTF-8"));
                        fo.close();
                    } catch (Exception e2) {
                    }
                } else {
                    try {
                        java.io.File f = new java.io.File(getFilesDir(), "app-data.json");
                        if (f.exists()) {
                            java.io.BufferedReader r2 = new java.io.BufferedReader(new java.io.InputStreamReader(new java.io.FileInputStream(f), "UTF-8"));
                            StringBuilder sb2 = new StringBuilder();
                            String l2;
                            while ((l2 = r2.readLine()) != null) sb2.append(l2).append('\n');
                            r2.close();
                            if (sb2.length() > 10) raw = sb2.toString();
                        }
                    } catch (Exception e3) {
                    }
                }
                boolean changed = false;
                if (raw != null) {
                    try {
                        changed = applyAppData(new org.json.JSONObject(raw));
                    } catch (Exception e4) {
                    }
                }
                final boolean ch = changed;
                if (ch) uiHandler.post(new Runnable() {
                    public void run() { rebuildDataLists(); }
                });
            }
        }).start();
    }

    private boolean applyAppData(org.json.JSONObject o) {
        boolean any = false;
        String[][] t = pairArr(o, "news");
        if (t != null) { NEWS_NAMES = col(t, 0); NEWS_URLS = col(t, 1); any = true; }
        t = pairArr(o, "ent");
        if (t != null) { ENT_NAMES = col(t, 0); ENT_URLS = col(t, 1); any = true; }
        t = pairArr(o, "vid");
        if (t != null) { VID_NAMES = col(t, 0); VID_URLS = col(t, 1); any = true; }
        t = pairArr(o, "hindi");
        if (t != null) { HINDI_NAMES = col(t, 0); HINDI_URLS = col(t, 1); any = true; }
        t = pairArr(o, "radio");
        if (t != null) { RADIO_QUICK = t; any = true; }
        if (any) {
            TV_ALL_NAMES = concat(NEWS_NAMES, concat(ENT_NAMES, VID_NAMES));
            TV_ALL_URLS = concat(NEWS_URLS, concat(ENT_URLS, VID_URLS));
        }
        return any;
    }

    private String[][] pairArr(org.json.JSONObject o, String key) {
        try {
            org.json.JSONArray a = o.getJSONArray(key);
            if (a == null || a.length() == 0) return null;
            String[][] out = new String[a.length()][];
            for (int i = 0; i < a.length(); i++) {
                org.json.JSONArray p = a.getJSONArray(i);
                String n = p.getString(0);
                String u = p.getString(1);
                if (n == null || u == null || n.length() == 0) return null;
                if (!(u.startsWith("http://") || u.startsWith("https://"))) return null;
                out[i] = new String[]{n, u};
            }
            return out;
        } catch (Exception e) {
            return null;
        }
    }

    private String[] col(String[][] a, int i) {
        String[] r = new String[a.length];
        for (int k = 0; k < a.length; k++) r[k] = a[k][i];
        return r;
    }

    private void swapList(FrameLayout parent, View oldV, View newV, int visMode) {
        int idx = parent.indexOfChild(oldV);
        if (idx < 0) return;
        parent.removeView(oldV);
        newV.setVisibility(visMode == mode ? View.VISIBLE : View.GONE);
        parent.addView(newV, idx);
    }

    private void rebuildDataLists() {
        if (holder == null) return;
        tvBtnMap.clear(); entBtnMap.clear(); newsBtnMap.clear(); vidBtnMap.clear(); hindBtnMap.clear(); radioBtnMap.clear();
        ScrollView ne = makeEntListWithFolders(entBtnMap);
        swapList(holder, entList, ne, 2);
        entList = ne;
        ScrollView nn = makeList(NEWS_NAMES, NEWS_URLS, null, newsBtnMap);
        swapList(holder, newsList, nn, 3);
        newsList = nn;
        ScrollView nv = makeList(VID_NAMES, VID_URLS, "\u0c35\u0c3f\u0c26\u0c4d\u0c2f\u0c3e \u0c1b\u0c3e\u0c28\u0c32\u0c4d\u0c38\u0c4d", vidBtnMap);
        swapList(holder, vidList, nv, 4);
        vidList = nv;
        ScrollView nh = makeList(HINDI_NAMES, HINDI_URLS, "\u0c39\u0c3f\u0c02\u0c26\u0c40 \u0c1b\u0c3e\u0c28\u0c32\u0c4d\u0c38\u0c4d (\u0c2b\u0c4d\u0c30\u0c40 \u0c0e\u0c2f\u0c2f\u0c3f\u0c0f\u0c30\u0c4d)", hindBtnMap);
        swapList(holder, hindList, nh, 6);
        hindList = nh;
        ScrollView nt = makeList(TV_ALL_NAMES, TV_ALL_URLS, null, tvBtnMap);
        swapList(holder, tvList, nt, 0);
        tvList = nt;
        if (radioBox != null && radioList != null) {
            LinearLayout.LayoutParams lp = (LinearLayout.LayoutParams) radioList.getLayoutParams();
            int rIdx = radioBox.indexOfChild(radioList);
            radioBox.removeView(radioList);
            radioList = makeRadioList(radioBtnMap);
            radioBox.addView(radioList, rIdx, lp);
        }
    }

    private void fetchFavSongs() {
        if (System.currentTimeMillis() - lastFetchAt < 60000) return;
        lastFetchAt = System.currentTimeMillis();
        new Thread(new Runnable() {
            public void run() {
                String raw = null;
                try {
                    java.net.HttpURLConnection c = (java.net.HttpURLConnection) new java.net.URL(SONGS_URL).openConnection();
                    c.setConnectTimeout(8000);
                    c.setReadTimeout(8000);
                    c.setRequestProperty("User-Agent", "Mozilla/5.0");
                    java.io.BufferedReader r = new java.io.BufferedReader(new java.io.InputStreamReader(c.getInputStream(), "UTF-8"));
                    StringBuilder sb = new StringBuilder();
                    String line;
                    while ((line = r.readLine()) != null) sb.append(line).append('\n');
                    r.close();
                    raw = sb.toString();
                } catch (Exception e) {
                }
                if (raw != null && prefs != null) prefs.edit().putString("fav_songs_raw", raw).apply();
                if (raw == null && prefs != null) raw = prefs.getString("fav_songs_raw", null);
                final java.util.ArrayList<SongFolder> out = new java.util.ArrayList<SongFolder>();
                if (raw != null) parseFavRaw(raw, out);
                final boolean got = !out.isEmpty();
                uiHandler.post(new Runnable() {
                    public void run() {
                        if (got) songFolders = out;
                        fillSongBoxes(songsBoxRadio, true);
                        fillSongBoxes(songsBoxEnt, false);
                    }
                });
            }
        }).start();
    }

    private void parseFavRaw(String raw, java.util.ArrayList<SongFolder> out) {
        SongFolder cur = null;
        for (String line : raw.split("\n")) {
            line = line.trim();
            if (line.length() == 0) continue;
            if (line.startsWith("##")) {
                String nm = line.substring(2).trim();
                if (nm.length() > 0) { cur = new SongFolder(nm); out.add(cur); }
                continue;
            }
            if (line.startsWith("#")) continue;
            if (cur == null) continue;
            int p = line.indexOf('|');
            if (p <= 0) continue;
            String t = line.substring(0, p).trim();
            String u = line.substring(p + 1).trim();
            if (t.length() > 0 && u.length() > 0) cur.songs.add(new String[]{t, u});
        }
    }

    private String ytId(String url) {
        if (url == null) return null;
        java.util.regex.Matcher m = java.util.regex.Pattern
                .compile("(?:v=|youtu\\.be/|embed/|shorts/)([A-Za-z0-9_-]{6,})").matcher(url);
        return m.find() ? m.group(1) : null;
    }

    private void playSongs(int fi, int si, boolean audio) {
        if (fi < 0 || fi >= songFolders.size()) return;
        SongFolder sf = songFolders.get(fi);
        java.util.ArrayList<String> ids = new java.util.ArrayList<String>();
        java.util.ArrayList<String> names = new java.util.ArrayList<String>();
        for (String[] s2 : sf.songs) {
            String id = ytId(s2[1]);
            if (id != null) { ids.add(id); names.add(s2[0]); }
        }
        if (ids.isEmpty()) return;
        if (si >= ids.size()) si = 0;
        String html = songsHtml(ids, names, si, audio);
        if (audio) {
            nativeStop();
            if (chWv != null) {
                try { chWv.stopLoading(); chWv.loadUrl("about:blank"); } catch (Exception e) { }
                chWv.onPause();
                chWv.setVisibility(View.GONE);
            }
            songPlaying = true;
            startRadioPlay();
            RadioService.playDirect(ids, names, si);
            refreshSongMarks();
            radioStopBtn.setText("OFF");
            final int fFi = fi, fSi = si;
            showRadioPopup(names.get(fSi), null, new Runnable() {
                public void run() { playSongs(fFi, fSi, true); }
            });
        } else {
            if (songPlaying) { RadioService.stopRadio(); songPlaying = false; radioStopBtn.setText("ON"); }
            openVideoDirect(ids, names, si);
        }
    }

    private void openYtExternal(String id, boolean stopRadio) {
        if (id == null || id.length() < 6) return;
        if (stopRadio && songPlaying) {
            RadioService.stopRadio();
            songPlaying = false;
            radioStopBtn.setText("ON");
        }
        try {
            startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse("vnd.youtube:" + id)));
        } catch (Exception e) {
            try {
                startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse("https://www.youtube.com/watch?v=" + id)));
            } catch (Exception e2) {
            }
        }
    }

    private static final String VIDEO_BASE = "https://github.com/guggillaparameshwar-sketch/telugu-lumi-pages/releases/download/param-songs/";

    // In-app fullscreen video player for hosted song videos; falls back to the YouTube app if the file is missing.
    private void openVideoDirect(java.util.ArrayList<String> ids, java.util.ArrayList<String> names, int start) {
        if (ids == null || ids.isEmpty()) return;
        int i = Math.max(0, Math.min(start, ids.size() - 1));
        mode = 5;
        if (songPlaying) { RadioService.stopRadio(); songPlaying = false; radioStopBtn.setText("ON"); }
        ensureMediaService();
        RadioService.setNowPlaying(names.get(i));
        entList.setVisibility(View.GONE);
        newsList.setVisibility(View.GONE);
        vidList.setVisibility(View.GONE);
        radioBox.setVisibility(View.GONE);
        tvList.setVisibility(View.GONE);
        tvWv.onPause();
        tvWv.setVisibility(View.GONE);
        setRadioViewVisible(false);
        radioLoading.setVisibility(View.GONE);
        nativeStop();
        if (closeBtnRef != null) { closeBtnRef.setVisibility(View.VISIBLE); if (uiHandler != null) { uiHandler.removeCallbacks(hideBarRun); uiHandler.postDelayed(hideBarRun, 2500); } }
        lockBtn.setVisibility(View.GONE);
        try { chWv.getSettings().setMediaPlaybackRequiresUserGesture(false); } catch (Exception e) { }
        StringBuilder isb = new StringBuilder();
        for (int k = 0; k < ids.size(); k++) {
            if (k > 0) isb.append(",");
            isb.append("'").append(ids.get(k)).append("'");
        }
        StringBuilder nsb = new StringBuilder();
        for (int k = 0; k < names.size(); k++) {
            if (k > 0) nsb.append(",");
            nsb.append("'").append(names.get(k).replace("\\", "\\\\").replace("'", "\\'")).append("'");
        }
        String title0 = names.get(i).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;");
        StringBuilder sb = new StringBuilder();
        sb.append("<!DOCTYPE html><html><head><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">");
        sb.append("<style>html,body{margin:0;padding:0;background:#000;height:100%;overflow:hidden;-webkit-user-select:none;user-select:none}");
        sb.append("video{position:absolute;left:0;top:0;width:100vw;height:100vh;object-fit:contain;background:#000}");
        sb.append("#ti{position:fixed;top:16px;left:0;right:0;text-align:center;color:#fff;font-family:sans-serif;font-size:17px;font-weight:bold;text-shadow:0 1px 5px #000;z-index:5;transition:opacity .5s;opacity:0;pointer-events:none}");
        sb.append("#ctl{position:fixed;left:0;right:0;bottom:0;z-index:6;display:flex;align-items:center;gap:6px;padding:12px 14px;background:linear-gradient(transparent,rgba(0,0,0,.85));transition:opacity .35s;opacity:0}");
        sb.append("button{background:none;border:0;color:#fff;font-size:28px;padding:0 10px}");
        sb.append("input[type=range]{-webkit-appearance:none;flex:1;height:4px;background:rgba(255,255,255,.35);border-radius:2px;outline:none}");
        sb.append("input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:14px;height:14px;border-radius:50%;background:#fff}");
        sb.append("#tm{color:#e6e6e6;font-size:13px;font-family:sans-serif;min-width:90px;text-align:center}</style></head><body>");
        sb.append("<video id=\"v\" src=\"").append(VIDEO_BASE).append(ids.get(i)).append(".mp4\" autoplay playsinline onended=\"next()\" onerror=\"err()\"></video>");
        sb.append("<div id=\"ti\">").append(title0).append("</div>");
        sb.append("<div id=\"ctl\"><button id=\"pp\">\u23f8</button><input id=\"sk\" type=\"range\" min=\"0\" max=\"1000\" value=\"0\"><span id=\"tm\">0:00 / 0:00</span><button id=\"nx\">\u23ed</button></div>");
        sb.append("<script>var ids=[").append(isb).append("];var i=").append(i).append(";");
        sb.append("var ns=[").append(nsb).append("];");
        sb.append("var B=\"").append(VIDEO_BASE).append("\";");
        sb.append("var v=document.getElementById('v'),pp=document.getElementById('pp'),sk=document.getElementById('sk'),tm=document.getElementById('tm'),ct=document.getElementById('ctl'),ti=document.getElementById('ti');");
        sb.append("function fmt(s){if(!isFinite(s))s=0;s=Math.max(0,Math.floor(s));var m=Math.floor(s/60);s=s%60;return m+':'+(s<10?'0':'')+s;}");
        sb.append("function upT(){tm.textContent=fmt(v.currentTime)+' / '+fmt(v.duration);if(v.duration>0)sk.value=Math.floor(v.currentTime/v.duration*1000);}");
        sb.append("function show(){ct.style.opacity=1;ti.style.opacity=1;clearTimeout(window._t);window._t=setTimeout(function(){if(!v.paused){ct.style.opacity=0;ti.style.opacity=0;}},3000);}");
        sb.append("pp.onclick=function(ev){ev.stopPropagation();if(v.paused){v.play();pp.textContent='\u23f8';}else{v.pause();pp.textContent='\u25b6';}show();};");
        sb.append("nx.onclick=function(ev){ev.stopPropagation();next();};");
        sb.append("sk.oninput=function(ev){ev.stopPropagation();if(v.duration>0)v.currentTime=v.duration*(sk.value/1000);};");
        sb.append("v.addEventListener('timeupdate',upT);v.addEventListener('play',show);v.addEventListener('pause',show);");
        sb.append("document.addEventListener('click',function(ev){if(ev.target.tagName!=='INPUT'&&ev.target.tagName!=='BUTTON')show();});");
        sb.append("document.addEventListener('touchstart',function(){show();});");
        sb.append("function next(){i=(i+1)%ids.length;ti.textContent=ns[i];try{paramapp.vidTitle(ns[i]);}catch(e){}v.src=B+ids[i]+'.mp4';v.play();show();}");
        sb.append("function err(){try{paramapp.vidError(ids[i]);}catch(e){}}");
        sb.append("show();</script></body></html>");
        chWv.loadDataWithBaseURL("https://www.youtube.com/", sb.toString(), "text/html", "UTF-8", null);
        chWv.onResume();
        chWv.setVisibility(View.VISIBLE);
        enterImmersive();
        showBarTemp();
    }

    private class VideoBridge {
        @android.webkit.JavascriptInterface
        public void vidError(String id) {
            final String f = id;
            runOnUiThread(new Runnable() {
                public void run() { openYtExternal(f, true); }
            });
        }
        @android.webkit.JavascriptInterface
        public void vidTitle(final String n) {
            if (n == null || n.length() == 0) return;
            runOnUiThread(new Runnable() {
                public void run() { RadioService.setNowPlaying(n); }
            });
        }
    }

    private void openSongsVideo(String html) {
        mode = 5;
        if (songPlaying) { RadioService.stopRadio();
 songPlaying = false; songPlaying = false; }
        entList.setVisibility(View.GONE);
        newsList.setVisibility(View.GONE);
        vidList.setVisibility(View.GONE);
        radioBox.setVisibility(View.GONE);
        tvList.setVisibility(View.GONE);
        tvWv.onPause();
        tvWv.setVisibility(View.GONE);
        setRadioViewVisible(false);
        radioLoading.setVisibility(View.GONE);
        nativeStop();
        lockBtn.setVisibility(View.GONE);
        try { chWv.getSettings().setMediaPlaybackRequiresUserGesture(false); } catch (Exception e) { }
        chWv.loadDataWithBaseURL("https://www.youtube.com/", html, "text/html", "UTF-8", null);
        chWv.onResume();
        chWv.setVisibility(View.VISIBLE);
        showBarTemp();
    }

    private String songsHtml(java.util.ArrayList<String> ids, java.util.ArrayList<String> names, int start, boolean audio) {
        StringBuilder idsb = new StringBuilder();
        StringBuilder nmsb = new StringBuilder();
        for (int i = 0; i < ids.size(); i++) {
            if (i > 0) { idsb.append(","); nmsb.append(","); }
            idsb.append("'").append(ids.get(i)).append("'");
            String n = names.get(i).replace("\\", "").replace("'", "").replace("\"", "");
            nmsb.append("'").append(n).append("'");
        }
        StringBuilder sb = new StringBuilder();
        sb.append("<!DOCTYPE html><html><head><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">");
        sb.append("<style>body{margin:0;background:#0B2E27;height:100%;overflow:hidden;font-family:sans-serif}");
        sb.append("#p{position:absolute;");
        if (audio) sb.append("right:6px;top:6px;width:140px;height:79px;border:0;");
        else sb.append("left:0;top:0;width:100vw;height:100vh;border:0;");
        sb.append("}</style></head><body><div id=\"p\"></div>");
        if (audio) {
            sb.append("<div style=\"position:absolute;left:0;top:0;width:100%;padding-top:130px;text-align:center;color:#fff\">");
            sb.append("<div style=\"font-size:22px\">పాటలు ఆడుతున్నాయి</div>");
            sb.append("<div id=\"t\" style=\"font-size:17px;color:#FFD977;margin-top:10px\"></div></div>");
        }
        sb.append("<script>var ids=[").append(idsb).append("];var names=[").append(nmsb).append("];var i=").append(start).append(";var pl;var errs=0;");
        sb.append("function upd(){var t=document.getElementById('t');if(t)t.textContent=names[i];}");
        sb.append("window.onYouTubeIframeAPIReady=function(){pl=new YT.Player('p',{videoId:ids[i],playerVars:{autoplay:1,playsinline:1,rel:0");
        sb.append(audio ? ",controls:0" : ",controls:1");
        sb.append("},events:{onReady:function(e){e.target.playVideo();upd();},");
        sb.append("onStateChange:function(e){if(e.data===0){i=(i+1)%ids.length;pl.loadVideoById(ids[i]);upd();}else if(e.data===1){errs=0;}},");
        sb.append("onError:function(e){errs++;if(errs>=3){var t=document.getElementById('t');if(t)t.textContent='\u0c06\u0c21\u0c3f\u0c2f\u0c4b \u0c2a\u0c4d\u0c32\u0c47 \u0c15\u0c3e\u0c32\u0c47\u0c26\u0c41';return;}i=(i+1)%ids.length;pl.loadVideoById(ids[i]);upd();}}");
        sb.append("});}");
        sb.append("</script><script src=\"https://www.youtube.com/iframe_api\"></script></body></html>");
        return sb.toString();
    }

    private Button addVideoFolders(LinearLayout col, boolean audio) {
        LinearLayout wrap = new LinearLayout(this);
        wrap.setOrientation(LinearLayout.VERTICAL);
        col.addView(wrap);
        if (audio) songsBoxRadio = wrap; else songsBoxEnt = wrap;
        return fillSongBoxes(wrap, audio);
    }

    private Button fillSongBoxes(LinearLayout target, final boolean audio) {
        if (target == null) return null;
        target.removeAllViews();
        if (audio) audioSongBtns.clear(); else videoSongBtns.clear();
        if (songFolders.isEmpty()) {
            TextView t = new TextView(this);
            t.setText("పాటల జాబితా లోడ్ అవుతోంది...");
            t.setTextColor(Color.WHITE);
            t.setPadding(dip(24), dip(8), dip(24), dip(8));
            target.addView(t);
            return null;
        }
        Button firstFolderBtn = null;
        for (int fi = 0; fi < songFolders.size(); fi++) {
            final int fIdx = fi;
            final SongFolder sf = songFolders.get(fi);
            final LinearLayout box = new LinearLayout(this);
            box.setOrientation(LinearLayout.VERTICAL);
            box.setVisibility(View.GONE);
            if (sf.songs.isEmpty()) {
                TextView t = new TextView(this);
                t.setText("ఇంకా లింకులు లేవు. యూట్యూబ్ పాటల లింకులు పంపితే ఇక్కడ కనిపిస్తాయి.");
                t.setTextColor(Color.WHITE);
                t.setPadding(dip(24), dip(8), dip(24), dip(8));
                box.addView(t);
            } else {
                int per = audio ? 3 : 4;
                for (int i = 0; i < sf.songs.size(); i += per) {
                    LinearLayout row = new LinearLayout(this);
                    row.setOrientation(LinearLayout.HORIZONTAL);
                    for (int k = 0; k < per; k++) {
                        final int idx = i + k;
                        if (idx < sf.songs.size()) {
                            final String sname = sf.songs.get(idx)[0];
                            Button b = makeSongRow(sname, ROW_COLORS[idx % ROW_COLORS.length]);
                            b.setOnClickListener(new View.OnClickListener() {
                                public void onClick(View v) { playSongs(fIdx, idx, audio); }
                            });
                            if (audio) audioSongBtns.put(b, sname); else videoSongBtns.put(b, sname);
                            LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                                    0, dip(34), 1f);
                            lp.setMargins(12, 8, 12, 8);
                            row.addView(b, lp);
                        } else {
                            row.addView(new View(this), new LinearLayout.LayoutParams(0, 0, 1f));
                        }
                    }
                    box.addView(row);
                }
            }
            final Button fb = makeChannelRow(sf.name + " ▸",
                    fi == 0 ? 0xFF6A1B9A : (fi == 1 ? 0xFF00695C : 0xFF8D6E00));
            LinearLayout.LayoutParams fp = new LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
            fp.setMargins(24, fi == 0 ? 16 : 8, 24, 0);
            target.addView(fb, fp);
            target.addView(box);
            fb.setOnClickListener(new View.OnClickListener() {
                public void onClick(View v) {
                    boolean show = box.getVisibility() != View.VISIBLE;
                    box.setVisibility(show ? View.VISIBLE : View.GONE);
                    fb.setText(sf.name + (show ? " ▾" : " ▸"));
                }
            });
            if (fi == 0) firstFolderBtn = fb;
        }
        return firstFolderBtn;
    }

    private ScrollView makeEntListWithFolders(java.util.HashMap<String, Button> btnMap) {
        ScrollView sc = new ScrollView(this);
        sc.setBackgroundColor(Color.parseColor("#0F3D33"));
        LinearLayout col = new LinearLayout(this);
        col.setOrientation(LinearLayout.VERTICAL);
        Button firstB = addVideoFolders(col, false);
        for (int i = 0; i < ENT_NAMES.length; i += 4) {
            LinearLayout row = new LinearLayout(this);
            row.setOrientation(LinearLayout.HORIZONTAL);
            for (int k = 0; k < 4; k++) {
                final int idx = i + k;
                if (idx < ENT_NAMES.length) {
                    final String url = ENT_URLS[idx];
                    Button b = makeChannelRow(ENT_NAMES[idx], ROW_COLORS[idx % ROW_COLORS.length]);
                    b.setOnClickListener(new View.OnClickListener() {
                        public void onClick(View v) { openChannel(ENT_NAMES[idx], url); }
                    });
                    if (btnMap != null) btnMap.put(url, b);
                    LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                            0, dip(52), 1f);
                    lp.setMargins(12, 8, 12, 8);
                    row.addView(b, lp);
                } else {
                    row.addView(new View(this), new LinearLayout.LayoutParams(0, 0, 1f));
                }
            }
            col.addView(row);
        }
        Button gear = makeChannelRow("⚙", 0xFFB3352A);
        gear.setTextSize(20);
        gear.setOnClickListener(new View.OnClickListener() {
            public void onClick(View v) { openSiteList(); }
        });
        LinearLayout.LayoutParams gp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
        gp.setMargins(24, 8, 24, 24);
        col.addView(gear, gp);
        sc.setTag(firstB);
        sc.addView(col);
        return sc;
    }

    private void setTabColors(int active) {
        Button[] tabs = {tvBtn, radioBtn, entBtn, newsBtn, vidBtn};
        for (int i = 0; i < 5; i++) {
            tabs[i].setBackground(tabBg(TAB_COLORS[i], i == active));
            tabs[i].setTextColor(Color.WHITE);
        }
    }

    private void showBarTemp() {
        bar.setVisibility(View.VISIBLE);
        if (closeBtnRef != null) closeBtnRef.setVisibility(View.VISIBLE);
        setCloseCorner(116);
        uiHandler.removeCallbacks(hideBarRun);
        uiHandler.postDelayed(hideBarRun, 2500);
    }

    private final Runnable hideBarRun = new Runnable() {
        public void run() {
            if (mode == 5) { bar.setVisibility(View.GONE); if (closeBtnRef != null) closeBtnRef.setVisibility(View.GONE); }
        }
    };

    private void setRadioViewVisible(boolean vis) {
        if (RadioService.wv != null) {
            RadioService.wv.setVisibility(vis ? View.VISIBLE : View.GONE);
        }
    }

    private final Runnable attachRadioRun = new Runnable() {
        public void run() {
            if (mode != 1) return;
            if (RadioService.wv != null) {
                WebView w = RadioService.wv;
                if (w.getParent() instanceof ViewGroup) {
                    ((ViewGroup) w.getParent()).removeView(w);
                }
                radioArea.addView(w, new FrameLayout.LayoutParams(
                        FrameLayout.LayoutParams.MATCH_PARENT, FrameLayout.LayoutParams.MATCH_PARENT));
                w.setVisibility(View.VISIBLE);
                w.setFocusable(true);
                radioLoading.setVisibility(View.GONE);
                attachTries = 0;
                if (pendingRadioUrl != null) {
                    String pu = pendingRadioUrl;
                    pendingRadioUrl = null;
                    loadRadioUrl(pu);
                }
                if (pendingSongsHtml != null) {
                    String ph = pendingSongsHtml;
                    pendingSongsHtml = null;
                    RadioService.wv.loadDataWithBaseURL("https://www.youtube.com/", ph, "text/html", "UTF-8", null);
                }
            } else if (attachTries < 25) {
                attachTries++;
                radioLoading.setVisibility(View.VISIBLE);
                uiHandler.postDelayed(this, 200);
            } else {
                radioLoading.setText("రేడియో లోడ్ కాలేదు. మళ్ళీ రేడియో ట్యాబ్ నొక్కండి.");
                attachTries = 0;
            }
        }
    };

    private void startRadioPlay() {
        if (!RadioService.running) {
            Intent i = new Intent(this, RadioService.class);
            if (Build.VERSION.SDK_INT >= 26) startForegroundService(i);
            else startService(i);
        }
        attachTries = 0;
        uiHandler.removeCallbacks(attachRadioRun);
        uiHandler.post(attachRadioRun);
    }

    private void ensureMediaService() {
        if (!RadioService.running) {
            Intent i = new Intent(this, RadioService.class);
            if (Build.VERSION.SDK_INT >= 26) startForegroundService(i);
            else startService(i);
        }
    }

    private void showMode(int m) {
        mode = m;
        if (nativePlay) nativeStop();
        exitImmersive();
        locked = false;
        uiHandler.removeCallbacks(hideBarRun);
        bar.setVisibility(View.VISIBLE);
        lockBtn.setVisibility(View.GONE);
        radioStopBtn.setVisibility(m == 1 ? View.VISIBLE : View.GONE);
        setTabColors(m);
        tvList.setVisibility(m == 0 ? View.VISIBLE : View.GONE);
        entList.setVisibility(m == 2 ? View.VISIBLE : View.GONE);
        newsList.setVisibility(m == 3 ? View.VISIBLE : View.GONE);
        vidList.setVisibility(m == 4 ? View.VISIBLE : View.GONE);
        hindList.setVisibility(m == 6 ? View.VISIBLE : View.GONE);
        radioLoading.setVisibility(View.GONE);
        if (m == 0) {
            chWv.onPause();
            tvWv.onPause();
            tvWv.setVisibility(View.GONE);
            chWv.setVisibility(View.GONE);
            setRadioViewVisible(false);
        } else if (m == 1) {
            tvWv.onPause(); chWv.onPause();
            tvWv.setVisibility(View.GONE); chWv.setVisibility(View.GONE);
            startRadioPlay();
            if (songPlaying) { radioStopBtn.setText("OFF"); }
            else if (lastRadioUrl != null) { loadRadioUrl(lastRadioUrl); radioStopBtn.setText("OFF"); }
            else radioStopBtn.setText("ON");
        } else {
            tvWv.onPause(); chWv.onPause();
            tvWv.setVisibility(View.GONE); chWv.setVisibility(View.GONE);
            setRadioViewVisible(false);
        }
        radioBox.setVisibility(m == 1 ? View.VISIBLE : View.GONE);
        if (m == 1 || m == 2) fetchFavSongs();
        if (m == 2) lastList = 2;
        if (m == 3) lastList = 3;
        if (m == 4) lastList = 4;
        if (m == 6) lastList = 6;
        final ScrollView cur = (m == 0) ? tvList : (m == 1) ? radioList
                : (m == 2) ? entList : (m == 3) ? newsList : (m == 6) ? hindList : vidList;
        if (cur != null) cur.postDelayed(new Runnable() {
            public void run() {
                Button fb = null;
                if (lastPlayedUrl == null && prefs != null) lastPlayedUrl = prefs.getString("last_tv", null);
                if (lastRadioLabel == null && prefs != null) lastRadioLabel = prefs.getString("last_radio", null);
                if (cur == tvList && lastPlayedUrl != null) fb = tvBtnMap.get(lastPlayedUrl);
                else if (cur == entList && lastPlayedUrl != null) fb = entBtnMap.get(lastPlayedUrl);
                else if (cur == newsList && lastPlayedUrl != null) fb = newsBtnMap.get(lastPlayedUrl);
                else if (cur == vidList && lastPlayedUrl != null) fb = vidBtnMap.get(lastPlayedUrl);
                else if (cur == hindList && lastPlayedUrl != null) fb = hindBtnMap.get(lastPlayedUrl);
                else if (cur == radioList && lastRadioLabel != null) fb = radioBtnMap.get(lastRadioLabel);
                if (fb == null) {
                    Object t = cur.getTag();
                    if (t instanceof View) fb = (Button) t;
                }
                if (fb != null) fb.requestFocus();
            }
        }, 150);
    }

    @Override
    public boolean dispatchKeyEvent(android.view.KeyEvent event) {
        if (event.getAction() == android.view.KeyEvent.ACTION_DOWN && mode == 5) {
            int kc = event.getKeyCode();
            boolean handled = false;
            if (kc == android.view.KeyEvent.KEYCODE_DPAD_UP || kc == android.view.KeyEvent.KEYCODE_DPAD_DOWN) {
                if (ctrlBar != null && ctrlBar.getVisibility() == View.VISIBLE) cycleCtrl(kc == android.view.KeyEvent.KEYCODE_DPAD_DOWN ? 1 : -1);
                handled = true;
            }
            else if (kc == android.view.KeyEvent.KEYCODE_DPAD_LEFT || kc == android.view.KeyEvent.KEYCODE_DPAD_RIGHT) {
                if (ctrlBar != null && ctrlBar.getVisibility() == View.VISIBLE) cycleCtrl(kc == android.view.KeyEvent.KEYCODE_DPAD_LEFT ? -1 : 1);
                handled = true;
            } else if (kc == android.view.KeyEvent.KEYCODE_DPAD_CENTER) {
                if (ctrlBar != null && ctrlBar.getVisibility() == View.VISIBLE) {
                    Button b = curCtrlBtn();
                    if (b != null) { b.requestFocus(); b.performClick(); }
                } else if (btnPP != null) btnPP.performClick();
                handled = true;
            } else if (kc == android.view.KeyEvent.KEYCODE_BACK) {
                if (ctrlBar != null && ctrlBar.getVisibility() == View.VISIBLE) {
                    if (uiHandler != null) { uiHandler.removeCallbacks(ctrlHideRun); uiHandler.post(ctrlHideRun); }
                } else if (closeBtnRef != null) closeBtnRef.performClick();
                handled = true;
            } else if (kc == android.view.KeyEvent.KEYCODE_MEDIA_PLAY_PAUSE || kc == android.view.KeyEvent.KEYCODE_HEADSETHOOK) {
                if (btnPP != null) btnPP.performClick();
                handled = true;
            } else if (kc == android.view.KeyEvent.KEYCODE_MEDIA_STOP) {
                if (closeBtnRef != null) closeBtnRef.performClick();
                handled = true;
            }
            if (handled) {
                showCtrlTemp();
                return true;
            }
        }
        return super.dispatchKeyEvent(event);
    }

    private Button[] ctrlBtns() {
        java.util.ArrayList<Button> ls = new java.util.ArrayList<Button>();
        if (btnRew != null) ls.add(btnRew);
        if (btnPP != null) ls.add(btnPP);
        if (btnFf != null) ls.add(btnFf);
        if (fullBtn != null) ls.add(fullBtn);
        if (scrBtnRef != null) ls.add(scrBtnRef);
        if (gearBtnRef != null) ls.add(gearBtnRef);
        if (closeBtnRef != null) ls.add(closeBtnRef);
        if (floatCloseBtn != null && RadioService.running) ls.add(floatCloseBtn);
        return ls.toArray(new Button[0]);
    }

    private void cycleCtrl(int dir) {
        Button[] bs = ctrlBtns();
        if (bs.length == 0) return;
        if (ctrlIdx < 0 || ctrlIdx >= bs.length) ctrlIdx = 1 % bs.length;
        ctrlIdx = (ctrlIdx + dir + bs.length) % bs.length;
        bs[ctrlIdx].requestFocus();
    }

    private Button curCtrlBtn() {
        Button[] bs = ctrlBtns();
        if (bs.length == 0) return null;
        if (ctrlIdx < 0 || ctrlIdx >= bs.length) ctrlIdx = 1 % bs.length;
        return bs[ctrlIdx];
    }

    @Override
    public boolean onKeyDown(int keyCode, android.view.KeyEvent event) {
        if (keyCode == android.view.KeyEvent.KEYCODE_DPAD_UP
                || keyCode == android.view.KeyEvent.KEYCODE_DPAD_DOWN
                || keyCode == android.view.KeyEvent.KEYCODE_DPAD_LEFT
                || keyCode == android.view.KeyEvent.KEYCODE_DPAD_RIGHT) {
            if (videoHolder != null && videoHolder.getVisibility() == View.VISIBLE) showCtrlTemp();
            if (mode == 5) showBarTemp();
        }
        if (keyCode == android.view.KeyEvent.KEYCODE_DPAD_CENTER
                && videoHolder != null && videoHolder.getVisibility() == View.VISIBLE
                && (getCurrentFocus() == null || getCurrentFocus() == videoView)) {
            try {
                if (videoView.isPlaying()) { videoView.pause(); btnPP.setText("\u25b6"); }
                else { videoView.start(); btnPP.setText("\u23f8"); }
            } catch (Exception e) { }
            showCtrlTemp();
            return true;
        }
        return super.onKeyDown(keyCode, event);
    }

    private void openChannel(String name, String url) {
        mode = 5;
        lastPlayedUrl = url;
        lastTvName = name;
        if (prefs != null) prefs.edit().putString("last_tv", url).apply();
        if (RadioService.running) {
            RadioService.stopRadio();
            songPlaying = false;
            radioStopBtn.setText("ON");
            updateFloatClose();
        }
        nativeStop();
        if (chWv != null) {
            try { chWv.stopLoading(); chWv.loadUrl("about:blank"); } catch (Exception e) { }
            chWv.onPause();
            chWv.setVisibility(View.GONE);
        }
        if (TV_URL.equals(url)) lastList = 0;
        locked = false;
        ensureMediaService();
        RadioService.setNowPlaying(name != null ? name : "టీవీ");
        tvNotifOn = true;
        entList.setVisibility(View.GONE);
        newsList.setVisibility(View.GONE);
        vidList.setVisibility(View.GONE);
        radioBox.setVisibility(View.GONE);
        tvList.setVisibility(View.GONE);
        tvWv.onPause();
        tvWv.setVisibility(View.GONE);
        setRadioViewVisible(false);
        radioLoading.setVisibility(View.GONE);
        if (url.endsWith(".m3u8")) {
            masterUrl = url;
            playNative(url);
            return;
        }
        if (url.contains("youtube.com") || url.contains("youtu.be")) {
            nativeStop();
            lockBtn.setVisibility(View.GONE);
            chWv.loadUrl(url);
            chWv.onResume();
            chWv.setVisibility(View.VISIBLE);
            enterImmersive();
            showBarTemp();
            return;
        }
        nativeStop();
        lockBtn.setText("లాక్");
        lockBtn.setVisibility(View.VISIBLE);
        chWv.loadDataWithBaseURL("https://broadcastatlas.com/", playerHtml(url), "text/html", "UTF-8", null);
        chWv.onResume();
        chWv.setVisibility(View.VISIBLE);
        enterImmersive();
        showBarTemp();
    }

    private void openSiteList() {
        mode = 5;
        lastList = 0;
        locked = false;
        entList.setVisibility(View.GONE);
        newsList.setVisibility(View.GONE);
        vidList.setVisibility(View.GONE);
        radioBox.setVisibility(View.GONE);
        tvList.setVisibility(View.GONE);
        nativeStop();
        lockBtn.setText("లాక్");
        lockBtn.setVisibility(View.VISIBLE);
        tvWv.onResume();
        tvWv.loadUrl(TV_URL);
        tvWv.setVisibility(View.VISIBLE);
        showBarTemp();
    }

    private void toggleRadioSite() {
        boolean show = radioArea.getVisibility() != View.VISIBLE;
        LinearLayout.LayoutParams lpList = (LinearLayout.LayoutParams) radioList.getLayoutParams();
        LinearLayout.LayoutParams lpArea = (LinearLayout.LayoutParams) radioArea.getLayoutParams();
        if (show) {
            radioArea.setVisibility(View.VISIBLE);
            lpList.weight = 0.58f;
            lpArea.weight = 0.42f;
            startRadioPlay();
            loadRadioUrl(RADIO_LIST_URL);
            radioStopBtn.setText("OFF");
        } else {
            radioArea.setVisibility(View.GONE);
            lpList.weight = 1f;
            lpArea.weight = 0f;
        }
        radioList.setLayoutParams(lpList);
        radioArea.setLayoutParams(lpArea);
    }

    private void playNative(String url) {
        nativePlay = true;
        nativeUrl = url;
        ensureMediaService();
        RadioService.setNowPlaying(lastTvName != null ? lastTvName : "టీవీ");
        tvNotifOn = true;
        bar.setVisibility(View.GONE);
        lockBtn.setVisibility(View.GONE);
        radioStopBtn.setVisibility(View.GONE);
        videoHolder.setVisibility(View.VISIBLE);
        videoHolder.setKeepScreenOn(true);
        if (closeBtnRef != null) { closeBtnRef.setVisibility(View.VISIBLE); if (uiHandler != null) { uiHandler.removeCallbacks(hideBarRun); uiHandler.postDelayed(hideBarRun, 2500); } }
        videoView.stopPlayback();
        if (videoView instanceof FillVideoView) ((FillVideoView) videoView).setScreenMode(0);
        videoView.setVideoURI(Uri.parse(url));
        videoView.setOnPreparedListener(new MediaPlayer.OnPreparedListener() {
            public void onPrepared(MediaPlayer mp) {
                mp.setLooping(true);
                if (videoView instanceof FillVideoView) {
                    ((FillVideoView) videoView).vW = mp.getVideoWidth();
                    ((FillVideoView) videoView).vH = mp.getVideoHeight();
                    ((FillVideoView) videoView).requestLayout();
                }
                videoView.start();
            }
        });
        videoView.setOnErrorListener(new MediaPlayer.OnErrorListener() {
            public boolean onError(MediaPlayer mp, int what, int extra) {
                fallbackWeb(nativeUrl);
                return true;
            }
        });
        if (btnPP != null) btnPP.setText("\u23f8");
        videoView.start();
        applyVideoLayout(true);
    }

    private void applyVideoLayout(boolean full) {
        applyVideoLayout(full, false);
    }

    private void applyVideoLayout(boolean full, boolean fromRotation) {
        nativeFull = full;
        FrameLayout.LayoutParams lp;
        if (full) {
            lp = new FrameLayout.LayoutParams(
                    FrameLayout.LayoutParams.MATCH_PARENT, FrameLayout.LayoutParams.MATCH_PARENT);
            if (!fromRotation) setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE);
            enterImmersive();
            fullBtn.setText("⤢");
        } else {
            int w = holder.getWidth();
            if (w <= 0) w = getResources().getDisplayMetrics().widthPixels;
            lp = new FrameLayout.LayoutParams(FrameLayout.LayoutParams.MATCH_PARENT,
                    Math.max(1, w * 9 / 16), Gravity.CENTER);
            if (!fromRotation) setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_UNSPECIFIED);
            exitImmersive();
            fullBtn.setText("\u26f6");
        }
        if (videoView instanceof FillVideoView) ((FillVideoView) videoView).setFill(full);
        if (videoView != null) {
            FrameLayout.LayoutParams vlp = (FrameLayout.LayoutParams) videoView.getLayoutParams();
            if (vlp != null) {
                vlp.width = full ? FrameLayout.LayoutParams.WRAP_CONTENT : FrameLayout.LayoutParams.MATCH_PARENT;
                vlp.height = full ? FrameLayout.LayoutParams.WRAP_CONTENT : FrameLayout.LayoutParams.MATCH_PARENT;
                vlp.gravity = Gravity.CENTER;
                videoView.setLayoutParams(vlp);
            }
        }
        videoWrap.setLayoutParams(lp);
        showCtrlTemp();
    }

    private java.util.ArrayList<String[]> streamVariants = null;
    private static final String[] Q_LEVELS = {"240p", "360p", "480p", "720p (HD)", "1080p (FHD)", "4K (UHD)"};
    private static final int[] Q_HEIGHTS = {240, 360, 480, 720, 1080, 2160};

    private void setScreenMode(int m) {
        screenMode = m;
        if (prefs != null) prefs.edit().putInt("screen_mode", m).apply();
        if (videoView instanceof FillVideoView) ((FillVideoView) videoView).setScreenMode(m);
        showCtrlTemp();
    }

    private void toast(String t) {
        android.widget.Toast.makeText(this, t, android.widget.Toast.LENGTH_SHORT).show();
    }

    private void openScreenSettings() {
        if (videoHolder == null || videoHolder.getVisibility() != View.VISIBLE) {
            toast("స్క్రీన్ సెట్టింగ్స్ ఛానల్ ప్లే అవుతున్నప్పుడు మాత్రమే ఓపెన్ అవుతాయి");
            return;
        }
        final android.app.Dialog dlg = new android.app.Dialog(this);
        dlg.setTitle("స్క్రీన్ సెట్టింగ్స్");
        ScrollView sc = new ScrollView(this);
        sc.setBackgroundColor(Color.parseColor("#0F3D33"));
        LinearLayout col = new LinearLayout(this);
        col.setOrientation(LinearLayout.VERTICAL);
        col.setPadding(24, 24, 24, 24);
        TextView h = new TextView(this);
        h.setText("స్క్రీన్ సెట్టింగ్స్");
        h.setTextColor(Color.parseColor("#FFD977"));
        h.setTextSize(20);
        h.setTypeface(Typeface.DEFAULT_BOLD);
        h.setGravity(Gravity.CENTER);
        h.setPadding(0, 0, 0, 16);
        col.addView(h);
        TextView qh = new TextView(this);
        qh.setText("క్వాలిటీ");
        qh.setTextColor(Color.WHITE);
        qh.setTextSize(16);
        qh.setTypeface(Typeface.DEFAULT_BOLD);
        qh.setPadding(0, 0, 0, 8);
        col.addView(qh);
        Button autoB = makeChannelRow("ఆటో (స్ట్రీమ్ ప్రకారం)", 0xFF1565C0);
        autoB.setOnClickListener(new View.OnClickListener() {
            public void onClick(View v) {
                if (masterUrl == null) {
                    toast("ఈ ఛానల్ వెబ్ ప్లేయర్ ద్వారా వస్తోంది; క్వాలిటీ ఆ ప్లేయర్‌లోనే మారుతుంది");
                    return;
                }
                switchQuality(masterUrl, "ఆటో");
                dlg.dismiss();
            }
        });
        col.addView(autoB);
        for (int i = 0; i < Q_LEVELS.length; i++) {
            final int hgt = Q_HEIGHTS[i];
            Button qb = makeChannelRow(Q_LEVELS[i], 0xFF00695C);
            qb.setOnClickListener(new View.OnClickListener() {
                public void onClick(View v) { pickQuality(hgt, dlg); }
            });
            col.addView(qb);
        }
        final TextView status = new TextView(this);
        status.setText("స్ట్రీమ్ క్వాలిటీలు చూస్తున్నాను...");
        status.setTextColor(Color.parseColor("#CFE8DF"));
        status.setTextSize(13);
        status.setPadding(8, 8, 8, 16);
        col.addView(status);
        TextView mh = new TextView(this);
        mh.setText("స్క్రీన్ మోడ్");
        mh.setTextColor(Color.WHITE);
        mh.setTextSize(16);
        mh.setTypeface(Typeface.DEFAULT_BOLD);
        mh.setPadding(0, 8, 0, 8);
        col.addView(mh);
        Button first = null;
        final String[] modes = {"మూవీ మోడ్ (సిఫార్సు)", "ఫుల్ జూమ్", "స్ట్రెచ్", "16:9", "4:3"};
        for (int i = 0; i < modes.length; i++) {
            final int mi = i;
            Button b = makeChannelRow((screenMode == i ? "\u2714 " : "") + modes[i], TAB_COLORS[i % TAB_COLORS.length]);
            if (first == null) first = b;
            b.setOnClickListener(new View.OnClickListener() {
                public void onClick(View v) { setScreenMode(mi); dlg.dismiss(); }
            });
            col.addView(b);
        }
        TextView note = new TextView(this);
        note.setText("మూవీ మోడ్‌లో పైనా కిందా నల్ల పట్టీలతో ఛానల్ మధ్యలో ప్లే అవుతుంది. క్వాలిటీ ఎంపిక ఛానల్‌లో ఉన్న దగ్గరి క్వాలిటీకి మారుతుంది.");
        note.setTextColor(Color.parseColor("#CFE8DF"));
        note.setTextSize(13);
        note.setGravity(Gravity.CENTER);
        note.setPadding(0, 16, 0, 0);
        col.addView(note);
        sc.addView(col);
        dlg.setContentView(sc);
        dlg.show();
        if (autoB != null) autoB.postDelayed(new Runnable() {
            public void run() { autoB.requestFocus(); }
        }, 250);
        fetchVariants(status, dlg);
    }

    private void fetchVariants(final TextView status, final android.app.Dialog dlg) {
        final String base = masterUrl;
        new Thread(new Runnable() {
            public void run() {
                String body = null;
                try {
                    java.net.URL u = new java.net.URL(base);
                    java.net.HttpURLConnection c = (java.net.HttpURLConnection) u.openConnection();
                    c.setConnectTimeout(6000);
                    c.setReadTimeout(6000);
                    c.setRequestProperty("User-Agent", "Mozilla/5.0");
                    java.io.BufferedReader r = new java.io.BufferedReader(
                            new java.io.InputStreamReader(c.getInputStream()));
                    StringBuilder sb = new StringBuilder();
                    String line;
                    while ((line = r.readLine()) != null) sb.append(line).append('\n');
                    r.close();
                    body = sb.toString();
                } catch (Exception e) {
                    body = null;
                }
                java.util.ArrayList<String[]> vars = new java.util.ArrayList<String[]>();
                java.util.ArrayList<String> seen = new java.util.ArrayList<String>();
                if (body != null && body.contains("#EXT-X-STREAM-INF")) {
                    String[] lines = body.split("\n");
                    for (int i = 0; i < lines.length - 1; i++) {
                        String L = lines[i].trim();
                        if (!L.startsWith("#EXT-X-STREAM-INF")) continue;
                        String vu = lines[i + 1].trim();
                        if (vu.length() == 0 || vu.startsWith("#")) continue;
                        String label = null;
                        int ht = -1;
                        java.util.regex.Matcher m = java.util.regex.Pattern
                                .compile("RESOLUTION=(\\d+)x(\\d+)").matcher(L);
                        if (m.find()) {
                            ht = Integer.parseInt(m.group(2));
                            label = ht + "p";
                        }
                        if (label == null) {
                            java.util.regex.Matcher bw = java.util.regex.Pattern
                                    .compile("BANDWIDTH=(\\d+)").matcher(L);
                            if (bw.find()) label = (Integer.parseInt(bw.group(1)) / 1000) + " kbps";
                        }
                        if (label == null) label = "క్వాలిటీ";
                        if (seen.contains(label)) continue;
                        seen.add(label);
                        vars.add(new String[]{label, resolveUrl(base, vu), String.valueOf(ht)});
                    }
                }
                final java.util.ArrayList<String[]> fVars = vars;
                uiHandler.post(new Runnable() {
                    public void run() {
                        if (dlg == null || !dlg.isShowing() || status == null) return;
                        if (fVars.isEmpty()) {
                            status.setText("ఈ ఛానల్ స్ట్రీమ్‌లో ఒకే క్వాలిటీ ఉంది.");
                        } else {
                            StringBuilder sb = new StringBuilder("స్ట్రీమ్‌లో ఉన్నవి: ");
                            for (int i = 0; i < fVars.size(); i++) {
                                if (i > 0) sb.append(", ");
                                sb.append(fVars.get(i)[0]);
                            }
                            status.setText(sb.toString());
                        }
                        streamVariants = fVars;
                    }
                });
            }
        }).start();
    }

    private void pickQuality(int h, final android.app.Dialog dlg) {
        if (masterUrl == null) {
            toast("ఈ ఛానల్ వెబ్ ప్లేయర్ ద్వారా వస్తోంది; క్వాలిటీ ఆ ప్లేయర్‌లోనే మారుతుంది");
            return;
        }
        if (streamVariants == null || streamVariants.isEmpty()) {
            toast("స్ట్రీమ్ ఇంకా చదవడం అయిలేదు. కొన్ని క్షణాల తర్వాత మళ్లీ టాప్ చేయండి");
            return;
        }
        int best = -1;
        int bestD = Integer.MAX_VALUE;
        for (int i = 0; i < streamVariants.size(); i++) {
            int vh;
            try { vh = Integer.parseInt(streamVariants.get(i)[2]); } catch (Exception e) { vh = -1; }
            if (vh <= 0) continue;
            int d = Math.abs(vh - h);
            if (d < bestD) { bestD = d; best = i; }
        }
        if (best < 0) best = 0;
        String[] v = streamVariants.get(best);
        switchQuality(v[1], v[0]);
        dlg.dismiss();
    }

    private String resolveUrl(String base, String rel) {
        if (rel.startsWith("http://") || rel.startsWith("https://")) return rel;
        try {
            java.net.URL b = new java.net.URL(base);
            String p = b.getPath();
            String dir = p.substring(0, p.lastIndexOf('/') + 1);
            String port = (b.getPort() > 0) ? ":" + b.getPort() : "";
            return b.getProtocol() + "://" + b.getHost() + port
                    + (rel.startsWith("/") ? rel : dir + rel);
        } catch (Exception e) {
            return rel;
        }
    }

    private void switchQuality(String u, String label) {
        if (u == null) return;
        boolean wasFull = nativeFull;
        playNative(u);
        if (wasFull) applyVideoLayout(true);
        toast("క్వాలిటీ: " + label + " పెట్టాను");
    }

    private void stopRadioEverywhere() {
        if (RadioService.wv != null && RadioService.wv.getParent() instanceof android.view.ViewGroup) {
            ((android.view.ViewGroup) RadioService.wv.getParent()).removeView(RadioService.wv);
        }
        RadioService.stopRadio();
        songPlaying = false;
        radioStopBtn.setText("ON");
        radioLoading.setVisibility(View.GONE);
        updateFloatClose();
    }

    // The lock-screen/notification close button: stop everything that is
    // playing (native TV, WebView channels, songs) and return to the TV tab.
    private void stopFromNotification() {
        try {
            if (nativePlay) nativeStop();
            if (customView != null) {
                exitImmersive();
                setContentView(rootView);
                View v = customView; customView = null;
                ViewGroup parent = (ViewGroup) v.getParent();
                if (parent != null) parent.removeView(v);
                if (customCb != null) { customCb.onCustomViewHidden(); customCb = null; }
            }
            if (chWv != null) {
                try { chWv.stopLoading(); chWv.loadUrl("about:blank"); } catch (Exception e) { }
                chWv.onPause();
                chWv.setVisibility(View.GONE);
            }
            if (tvWv != null) tvWv.onPause();
            exitImmersive();
            songPlaying = false;
            RadioService.setNowPlaying(null);
            if (mode == 5 || nativePlay) showMode(0);
            else if (mode == 1) radioStopBtn.setText("ON");
            updateFloatClose();
        } catch (Exception e) { }
        if (RadioService.running) RadioService.stopRadio(); else RadioService.clearState();
    }

    // Put a play/pause mark beside the song that is playing right now,
    // in both the radio (audio) and the video song lists.
    private void refreshSongMarks() {
        String cur = null;
        boolean playing = false;
        if (RadioService.directMode) {
            cur = RadioService.currentSongName();
            playing = RadioService.mpIsPlaying() || RadioService.loadingSong;
        } else if (RadioService.running && RadioService.nowTitle != null) {
            cur = RadioService.nowTitle;
            playing = true;
        }
        markList(audioSongBtns, cur, playing);
        markList(videoSongBtns, cur, playing);
    }

    private void markList(java.util.HashMap<Button,String> map, String cur, boolean playing) {
        for (java.util.Map.Entry<Button,String> e : map.entrySet()) {
            Button b = e.getKey();
            String n = e.getValue();
            if (b == null || n == null) continue;
            String want = (cur != null && n.equals(cur))
                    ? ((playing ? "\u25B6\uFE0F " : "\u23F8\uFE0F ") + n) : n;
            if (!want.contentEquals(b.getText())) b.setText(want);
        }
    }

    private void updateFloatClose() {
        if (floatCloseBtn == null) return;
        boolean show = RadioService.running
                && android.os.SystemClock.elapsedRealtime() < floatCloseUntil;
        floatCloseBtn.setVisibility(show ? View.VISIBLE : View.GONE);
    }

    private void armFloatClose() {
        if (RadioService.running) {
            floatCloseUntil = android.os.SystemClock.elapsedRealtime() + 2500;
            updateFloatClose();
        }
    }

    private void setCloseCorner(int bottomDp) {
        if (closeBtnRef == null) return;
        FrameLayout.LayoutParams lp = (FrameLayout.LayoutParams) closeBtnRef.getLayoutParams();
        lp.setMargins(0, 0, dip(24), dip(bottomDp));
        closeBtnRef.setLayoutParams(lp);
    }

    private void showCtrlTemp() {
        if (ctrlBar == null) return;
        ctrlBar.setVisibility(View.VISIBLE);
        if (closeBtnRef != null) { closeBtnRef.setVisibility(View.VISIBLE); setCloseCorner(116); }
        if (uiHandler != null) {
            uiHandler.removeCallbacks(ctrlHideRun);
            uiHandler.postDelayed(ctrlHideRun, 2500);
        }
        Button curB = curCtrlBtn();
        if (curB != null) curB.requestFocus();
        armFloatClose();
    }

    private Button ctrlBtn(String t) {
        Button b = new Button(this);
        b.setText(t);
        b.setAllCaps(false);
        b.setTextSize(14);
        b.setTextColor(Color.WHITE);
        b.setBackground(ctrlFocusBg());
        b.setPadding(0, 8, 0, 8);
        b.setMinimumWidth(0);
        b.setMinWidth(0);
        b.setMinimumHeight(0);
        focusify(b);
        return b;
    }

    private android.graphics.drawable.Drawable ctrlFocusBg() {
        float d = getResources().getDisplayMetrics().density;
        android.graphics.drawable.GradientDrawable n = new android.graphics.drawable.GradientDrawable();
        n.setColor(0x40000000);
        n.setCornerRadius(6 * d);
        android.graphics.drawable.GradientDrawable f = new android.graphics.drawable.GradientDrawable();
        f.setColor(0x66FFD977);
        f.setCornerRadius(6 * d);
        f.setStroke(Math.round(4 * d), Color.parseColor("#FFD977"));
        android.graphics.drawable.StateListDrawable sl = new android.graphics.drawable.StateListDrawable();
        sl.addState(new int[]{android.R.attr.state_focused}, f);
        sl.addState(new int[0], n);
        return sl;
    }

    private void nativeStop() {
        if (videoView != null && videoView.isPlaying()) videoView.stopPlayback();
        if (videoView != null) videoView.setMediaController(null);
        if (videoHolder != null) videoHolder.setVisibility(View.GONE);
        if (nativePlay) {
            setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_UNSPECIFIED);
            exitImmersive();
        }
        nativePlay = false;
        nativeFull = false;
        tvNotifOn = false;
        if (uiHandler != null) uiHandler.removeCallbacks(hideFullRun);
        if (closeBtnRef != null) closeBtnRef.setVisibility(View.GONE);
    }

    private void fallbackWeb(String url) {
        nativeStop();
        lockBtn.setText("లాక్");
        lockBtn.setVisibility(View.VISIBLE);
        chWv.loadDataWithBaseURL("https://broadcastatlas.com/", playerHtml(url), "text/html", "UTF-8", null);
        chWv.onResume();
        chWv.setVisibility(View.VISIBLE);
        if (closeBtnRef != null) closeBtnRef.setVisibility(View.VISIBLE);
        RadioService.setNowPlaying(lastTvName != null ? lastTvName : "టీవీ");
        showBarTemp();
    }

    private void enterImmersive() {
        getWindow().getDecorView().setSystemUiVisibility(
            View.SYSTEM_UI_FLAG_LAYOUT_STABLE | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION
            | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
            | View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY);
    }

    private void exitImmersive() {
        getWindow().getDecorView().setSystemUiVisibility(0);
    }

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        uiHandler = new Handler();
        prefs = getSharedPreferences("tlv_prefs", MODE_PRIVATE);
        RadioService.songErrorListener = new RadioService.SongErrorListener() {
            public void onSongError(final String id) {
                uiHandler.post(new Runnable() {
                    public void run() { if (RadioService.directMode) RadioService.skipSong(); }
                });
            }
        };
        RadioService.fallbackListener = new RadioService.SongFallbackListener() {
            public void onFallbackToIframe(final int index) {
                uiHandler.post(new Runnable() {
                    public void run() {
                        if (RadioService.qIds == null || RadioService.qNames == null) return;
                        String html = songsHtml(RadioService.qIds, RadioService.qNames, index, true);
                        if (RadioService.wv != null) {
                            RadioService.wv.loadDataWithBaseURL("https://www.youtube.com/", html, "text/html", "UTF-8", null);
                        } else {
                            pendingSongsHtml = html;
                            startRadioPlay();
                        }
                        radioStopBtn.setText("OFF");
                    }
                });
            }
        };
        RadioService.uiStopListener = new Runnable() {
            public void run() { stopFromNotification(); }
        };
        if (Build.VERSION.SDK_INT >= 33) {
            try {
                if (checkSelfPermission(android.Manifest.permission.POST_NOTIFICATIONS)
                        != android.content.pm.PackageManager.PERMISSION_GRANTED) {
                    requestPermissions(new String[]{android.Manifest.permission.POST_NOTIFICATIONS}, 701);
                }
            } catch (Exception e) { }
        }
        screenMode = prefs.getInt("screen_mode", 0);

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        rootView = root;

        bar = new LinearLayout(this);
        bar.setOrientation(LinearLayout.HORIZONTAL);
        tvBtn = makeTab("టీవీ", 0);
        radioBtn = makeTab("రేడియో", 1);
        entBtn = makeTab("వినోదం", 2);
        newsBtn = makeTab("న్యూస్", 3);
        vidBtn = makeTab("విద్య", 4);
        hindBtn = makeTab("హిందీ", 5);
        bar.addView(tvBtn); bar.addView(radioBtn); bar.addView(entBtn); bar.addView(newsBtn); bar.addView(vidBtn); bar.addView(hindBtn);

        holder = new FrameLayout(this);
        tvWv = makeWebView();
        chWv = makeWebView();
        chWv.addJavascriptInterface(new VideoBridge(), "paramapp");
        entList = makeEntListWithFolders(entBtnMap);
        vidList = makeList(VID_NAMES, VID_URLS, "విద్యా ఛానల్స్", vidBtnMap);
        newsList = makeList(NEWS_NAMES, NEWS_URLS, null, newsBtnMap);
        hindList = makeList(HINDI_NAMES, HINDI_URLS, "హిందీ ఛానల్స్ (ఫ్రీ ఎయిర్)", hindBtnMap);
        holder.addView(tvWv);
        holder.addView(chWv);
        holder.addView(entList);
        holder.addView(newsList);
        holder.addView(vidList);
        holder.addView(hindList);

        tvList = makeList(TV_ALL_NAMES, TV_ALL_URLS, null, tvBtnMap);
        holder.addView(tvList);

        radioBox = new LinearLayout(this);
        radioBox.setOrientation(LinearLayout.VERTICAL);
        radioBox.setBackgroundColor(Color.parseColor("#0B2E27"));
        radioList = makeRadioList(radioBtnMap);
        radioBox.addView(radioList, new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, 0, 1f));
        radioArea = new FrameLayout(this);
        LinearLayout.LayoutParams raLp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, 0, 0f);
        radioBox.addView(radioArea, raLp);
        radioArea.setVisibility(View.GONE);
        radioBox.setVisibility(View.GONE);
        holder.addView(radioBox);

        videoHolder = new FrameLayout(this);
        videoHolder.setBackgroundColor(Color.BLACK);
        videoHolder.setVisibility(View.GONE);
        videoWrap = new FrameLayout(this);
        videoHolder.addView(videoWrap, new FrameLayout.LayoutParams(
                FrameLayout.LayoutParams.MATCH_PARENT, FrameLayout.LayoutParams.MATCH_PARENT));
        videoView = new FillVideoView(this);
        videoWrap.addView(videoView, new FrameLayout.LayoutParams(
                FrameLayout.LayoutParams.MATCH_PARENT, FrameLayout.LayoutParams.MATCH_PARENT,
                Gravity.CENTER));
        fullBtn = new Button(this);
        fullBtn.setText("⛶");
        fullBtn.setAllCaps(false);
        fullBtn.setTextSize(16);
        fullBtn.setTextColor(Color.WHITE);
        fullBtn.setBackground(focusBg(0x5A000000));
        fullBtn.setPadding(10, 2, 10, 2);
        fullBtn.setMinimumWidth(0);
        fullBtn.setMinWidth(0);
        fullBtn.setMinimumHeight(0);
        focusify(fullBtn);
        ctrlBar = new LinearLayout(this);
        ctrlBar.setOrientation(LinearLayout.HORIZONTAL);
        ctrlBar.setGravity(Gravity.CENTER);
        ctrlBar.setBackgroundColor(0x99000000);
        ctrlBar.setVisibility(View.GONE);
        btnRew = ctrlBtn("\u23ea");
        btnPP = ctrlBtn("\u23f8");
        btnFf = ctrlBtn("\u23e9");
        fullBtn.setText("\u26f6");
        LinearLayout.LayoutParams cbp = new LinearLayout.LayoutParams(
                0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f);
        ctrlBar.addView(btnRew, new LinearLayout.LayoutParams(cbp));
        ctrlBar.addView(btnPP, new LinearLayout.LayoutParams(cbp));
        ctrlBar.addView(btnFf, new LinearLayout.LayoutParams(cbp));
        ctrlBar.addView(fullBtn, new LinearLayout.LayoutParams(cbp));
        Button scrBtn = ctrlBtn("\u25a4");
        scrBtnRef = scrBtn;
        LinearLayout.LayoutParams cbp2 = new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1.35f);
        ctrlBar.addView(scrBtn, cbp2);
        scrBtn.setOnClickListener(new View.OnClickListener() {
            public void onClick(View v) { openScreenSettings(); }
        });
        Button gearBtn = ctrlBtn("\u2699");
        gearBtnRef = gearBtn;
        ctrlBar.addView(gearBtn, new LinearLayout.LayoutParams(cbp));
        gearBtn.setOnClickListener(new View.OnClickListener() {
            public void onClick(View v) { openSiteList(); }
        });
                closeBtnRef = new Button(this);
        closeBtnRef.setText("\u2715");
        closeBtnRef.setTextSize(20);
        closeBtnRef.setTypeface(Typeface.DEFAULT_BOLD);
        closeBtnRef.setTextColor(Color.WHITE);
        focusify(closeBtnRef);
        android.graphics.drawable.GradientDrawable cbg = new android.graphics.drawable.GradientDrawable();
        cbg.setShape(android.graphics.drawable.GradientDrawable.RECTANGLE);
        cbg.setCornerRadius(dip(14));
        cbg.setColor(Color.parseColor("#D32F2F"));
        cbg.setStroke(Math.round(2 * getResources().getDisplayMetrics().density), 0x88FFFFFF);
        closeBtnRef.setBackground(cbg);
        closeBtnRef.setOnClickListener(new View.OnClickListener() {
            public void onClick(View v) {
                nativeStop();
                if (chWv != null) {
                    try { chWv.stopLoading(); chWv.loadUrl("about:blank"); } catch (Exception e) { }
                    chWv.onPause();
                    chWv.setVisibility(View.GONE);
                }
                showMode(lastList);
            }
        });
        closeBtnRef.setVisibility(View.GONE);
        FrameLayout.LayoutParams cxp = new FrameLayout.LayoutParams(dip(52), dip(52), Gravity.BOTTOM | Gravity.END);
        cxp.setMargins(0, 0, dip(24), dip(24));
        videoWrap.addView(closeBtnRef, cxp);
        FrameLayout.LayoutParams clp = new FrameLayout.LayoutParams(
                FrameLayout.LayoutParams.MATCH_PARENT, FrameLayout.LayoutParams.WRAP_CONTENT,
                Gravity.BOTTOM);
        clp.setMargins(0, 0, 0, dip(44));
        videoWrap.addView(ctrlBar, clp);
        btnRew.setOnClickListener(new View.OnClickListener() {
            public void onClick(View v) {
                try {
                    if (videoView.getDuration() <= 0) toast("ఇది లైవ్ చానెల్, వెనక్కి వెళ్ళడం సాధ్యం కాదు");
                    else { int p = videoView.getCurrentPosition(); if (p > 10000) videoView.seekTo(p - 10000); }
                } catch (Exception e) { }
                showCtrlTemp();
            }
        });
        btnPP.setOnClickListener(new View.OnClickListener() {
            public void onClick(View v) {
                try {
                    if (videoView.isPlaying()) { videoView.pause(); btnPP.setText("\u25b6"); }
                    else { videoView.start(); btnPP.setText("\u23f8"); }
                } catch (Exception e) { }
                showCtrlTemp();
            }
        });
        btnFf.setOnClickListener(new View.OnClickListener() {
            public void onClick(View v) {
                try {
                    if (videoView.getDuration() <= 0) toast("ఇది లైవ్ చానెల్, ముందుకు వెళ్ళడం సాధ్యం కాదు");
                    else videoView.seekTo(videoView.getCurrentPosition() + 10000);
                } catch (Exception e) { }
                showCtrlTemp();
            }
        });
        fullBtn.setOnClickListener(new View.OnClickListener() {
            public void onClick(View v) { applyVideoLayout(!nativeFull); }
        });
        ctrlHideRun = new Runnable() {
            public void run() {
                ctrlBar.setVisibility(View.GONE);
                if (closeBtnRef != null) { closeBtnRef.setVisibility(View.GONE); setCloseCorner(24); }
            }
        };
        videoView.setOnTouchListener(new View.OnTouchListener() {
            public boolean onTouch(View v, android.view.MotionEvent ev) {
                if (ev.getAction() == android.view.MotionEvent.ACTION_DOWN) showCtrlTemp();
                return false;
            }
        });
        holder.addView(videoHolder);

        radioLoading = new TextView(this);
        radioLoading.setText("రేడియో లోడ్ అవుతోంది...");
        radioLoading.setTextColor(Color.WHITE);
        radioLoading.setTextSize(16);
        radioLoading.setGravity(Gravity.CENTER);
        radioLoading.setBackgroundColor(Color.parseColor("#0F3D33"));
        radioArea.addView(radioLoading, new FrameLayout.LayoutParams(
                FrameLayout.LayoutParams.MATCH_PARENT, FrameLayout.LayoutParams.MATCH_PARENT));
        radioLoading.setVisibility(View.GONE);

        lockBtn = new Button(this);
        lockBtn.setText("లాక్");
        lockBtn.setTextSize(12);
        lockBtn.setTextColor(Color.WHITE);
        focusify(lockBtn);
        lockBtn.setBackground(focusBg(Color.parseColor("#B3541E")));
        FrameLayout.LayoutParams lockP = new FrameLayout.LayoutParams(
                ViewGroup.LayoutParams.WRAP_CONTENT, ViewGroup.LayoutParams.WRAP_CONTENT,
                Gravity.BOTTOM | Gravity.END);
        lockP.setMargins(0, 0, 24, 24);
        holder.addView(lockBtn, lockP);
        lockBtn.setVisibility(View.GONE);
        floatCloseBtn = new Button(this);
        floatCloseBtn.setText("\u2715");
        floatCloseBtn.setTextSize(12);
        floatCloseBtn.setTypeface(Typeface.DEFAULT_BOLD);
        floatCloseBtn.setTextColor(Color.WHITE);
        floatCloseBtn.setBackground(focusBg(Color.parseColor("#B3261E")));
        focusify(floatCloseBtn);
        FrameLayout.LayoutParams fcp = new FrameLayout.LayoutParams(
                ViewGroup.LayoutParams.WRAP_CONTENT, ViewGroup.LayoutParams.WRAP_CONTENT,
                Gravity.TOP | Gravity.END);
        fcp.setMargins(0, dip(52), dip(10), 0);
        holder.addView(floatCloseBtn, fcp);
        floatCloseBtn.bringToFront();
        floatCloseBtn.setVisibility(View.GONE);
        floatCloseBtn.setOnClickListener(new View.OnClickListener() {
            public void onClick(View v) { stopRadioEverywhere(); }
        });
        lockBtn.setOnClickListener(new View.OnClickListener() {
            public void onClick(View v) {
                locked = !locked;
                if (locked) {
                    lockBtn.setText("అన్‌లాక్");
                    bar.setVisibility(View.GONE);
                    uiHandler.removeCallbacks(hideBarRun);
                } else {
                    lockBtn.setText("లాక్");
                    showBarTemp();
                }
            }
        });

        radioStopBtn = new Button(this);
        radioStopBtn.setText("OFF");
        radioStopBtn.setTextSize(12);
        radioStopBtn.setTextColor(Color.WHITE);
        focusify(radioStopBtn);
        radioStopBtn.setBackground(focusBg(Color.parseColor("#8A1E3C")));
        FrameLayout.LayoutParams rsP = new FrameLayout.LayoutParams(
                ViewGroup.LayoutParams.WRAP_CONTENT, ViewGroup.LayoutParams.WRAP_CONTENT,
                Gravity.BOTTOM | Gravity.START);
        rsP.setMargins(24, 0, 0, 24);
        holder.addView(radioStopBtn, rsP);
        radioStopBtn.setVisibility(View.GONE);
        radioStopBtn.setOnClickListener(new View.OnClickListener() {
            public void onClick(View v) {
                if (RadioService.running) {
                    if (RadioService.wv != null && RadioService.wv.getParent() instanceof ViewGroup) {
                        ((ViewGroup) RadioService.wv.getParent()).removeView(RadioService.wv);
                    }
                    RadioService.stopRadio();
                    songPlaying = false;
                    radioStopBtn.setText("ON");
                    radioLoading.setVisibility(View.GONE);
                } else {
                    startRadioPlay();
                    if (lastRadioUrl != null) {
                        loadRadioUrl(lastRadioUrl);
                        radioStopBtn.setText("OFF");
                    } else {
                        radioStopBtn.setText("ON");
                    }
                }
            }
        });

        tapDetector = new GestureDetector(this, new GestureDetector.SimpleOnGestureListener() {
            @Override
            public boolean onSingleTapUp(MotionEvent e) {
                if (mode == 5 && !locked) showBarTemp();
                return false;
            }
        });
        chWv.setOnTouchListener(new View.OnTouchListener() {
            public boolean onTouch(View v, MotionEvent e) {
                tapDetector.onTouchEvent(e);
                return false;
            }
        });

        root.addView(bar);
        root.addView(holder, new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, 0, 1f));
        setContentView(root);

        View.OnClickListener switcher = new View.OnClickListener() {
            public void onClick(View v) {
                if (v == tvBtn) showMode(0);
                else if (v == radioBtn) showMode(1);
                else if (v == entBtn) showMode(2);
                else if (v == newsBtn) showMode(3);
                else if (v == hindBtn) showMode(6);
                else showMode(4);
            }
        };
        tvBtn.setOnClickListener(switcher);
        radioBtn.setOnClickListener(switcher);
        entBtn.setOnClickListener(switcher);
        newsBtn.setOnClickListener(switcher);
        vidBtn.setOnClickListener(switcher);
        hindBtn.setOnClickListener(switcher);
        showMode(0);
        loadAppData();
        uiHandler.postDelayed(new Runnable() {
            public void run() {
                if (RadioService.running && !floatCloseWasRunning) { floatCloseWasRunning = true; armFloatClose(); }
                else if (!RadioService.running) floatCloseWasRunning = false;
                updateFloatClose();
                refreshSongMarks();
                uiHandler.postDelayed(this, 1000);
            }
        }, 1000);
    }

    @Override
    protected void onDestroy() {
        if (RadioService.wv != null && RadioService.wv.getParent() instanceof ViewGroup) {
            ((ViewGroup) RadioService.wv.getParent()).removeView(RadioService.wv);
        }
        super.onDestroy();
    }

    @Override
    protected void onPause() {
        super.onPause();
        if (nativePlay && videoView != null && videoView.isPlaying() && !tvNotifOn) videoView.pause();
    }

    @Override
    protected void onResume() {
        super.onResume();
        if (nativePlay && videoView != null) {
            videoView.start();
            enterImmersive();
        }
    }

    public void onBackPressed() {
        if (customView != null) {
            exitImmersive();
            setContentView(rootView);
            View v = customView; customView = null;
            ViewGroup parent = (ViewGroup) v.getParent();
            if (parent != null) parent.removeView(v);
            if (customCb != null) { customCb.onCustomViewHidden(); customCb = null; }
            return;
        }
        if (nativePlay) {
            if (nativeFull) { applyVideoLayout(false); return; }
            nativeStop();
            showMode(lastList);
            return;
        }
        if (mode == 5) {
            if (chWv.getVisibility() == View.VISIBLE && chWv.canGoBack()) { chWv.goBack(); return; }
            if (tvWv.getVisibility() == View.VISIBLE && tvWv.canGoBack()) { tvWv.goBack(); return; }
            exitImmersive();
            showMode(lastList);
            return;
        }
        if (mode == 2 || mode == 3 || mode == 4 || mode == 6) {
            showMode(0);
            return;
        }
        if (mode == 1) {
            if (RadioService.wv != null && RadioService.wv.canGoBack()) {
                RadioService.wv.goBack();
                return;
            }
            if (RadioService.running) moveTaskToBack(true);
            else finish();
            return;
        }
        if (tvWv != null && tvWv.canGoBack()) tvWv.goBack();
        else if (RadioService.running) moveTaskToBack(true);
        else super.onBackPressed();
    }
    private class FillVideoView extends VideoView {
        private boolean fill = false;
        private int screenMode = 0;
        public int vW = 0, vH = 0;
        public FillVideoView(android.content.Context c) { super(c); }
        public void setFill(boolean f) { if (fill != f) { fill = f; requestLayout(); } }
        public void setScreenMode(int m) { if (screenMode != m) { screenMode = m; requestLayout(); } }
        @Override
        protected void onMeasure(int wms, int hms) {
            super.onMeasure(wms, hms);
            if (!fill) return;
            int pw = View.MeasureSpec.getSize(wms), ph = View.MeasureSpec.getSize(hms);
            int vw = vW, vh = vH;
            if (pw <= 0 || ph <= 0 || vw <= 0 || vh <= 0) return;
            if (screenMode == 2) { setMeasuredDimension(pw, ph); return; }
            double ar = (double) vw / vh;
            if (screenMode == 3) ar = 16.0 / 9.0;
            else if (screenMode == 4) ar = 4.0 / 3.0;
            double boxar = (double) pw / ph;
            int w, h;
            if (screenMode == 0) {
                if (boxar > ar) { w = pw; h = (int) Math.round(pw / ar); }
                else { h = ph; w = (int) Math.round(ph * ar); }
            } else {
                if (boxar > ar) { h = ph; w = (int) Math.round(ph * ar); }
                else { w = pw; h = (int) Math.round(pw / ar); }
            }
            setMeasuredDimension(w, h);
        }
    }

    @Override
    public void onConfigurationChanged(android.content.res.Configuration newConfig) {
        super.onConfigurationChanged(newConfig);
        if (mode == 5 && nativePlay && videoHolder != null
                && videoHolder.getVisibility() == View.VISIBLE) {
            boolean land = newConfig.orientation
                    == android.content.res.Configuration.ORIENTATION_LANDSCAPE;
            if (land != nativeFull) applyVideoLayout(land, true);
        }
    }

}
