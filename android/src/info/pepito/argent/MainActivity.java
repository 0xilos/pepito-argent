package info.pepito.argent;

import android.app.Activity;
import android.content.Intent;
import android.content.res.Configuration;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.view.View;
import android.view.Window;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

public class MainActivity extends Activity {
    private WebView web;

    public class Bridge {
        // Version installée (android:versionName), pour savoir si une mise à jour existe.
        @JavascriptInterface
        public String version() {
            try {
                return getPackageManager().getPackageInfo(getPackageName(), 0).versionName;
            } catch (Exception e) {
                return "";
            }
        }

        // Ouvre le téléchargement de la nouvelle version dans le navigateur (GitHub de Pépito uniquement).
        @JavascriptInterface
        public void openUrl(String url) {
            if (url == null || !url.startsWith("https://github.com/0xilos/")) return;
            try {
                startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url)));
            } catch (Exception e) { }
        }
    }

    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        boolean nuit = (getResources().getConfiguration().uiMode & Configuration.UI_MODE_NIGHT_MASK)
            == Configuration.UI_MODE_NIGHT_YES;
        int fond = getResources().getColor(R.color.fond);
        web = new WebView(this);
        web.setBackgroundColor(fond);
        Window w = getWindow();
        // Avant Android 6, les icônes de la barre d'état sont toujours blanches : barre foncée.
        w.setStatusBarColor(nuit || Build.VERSION.SDK_INT >= 23 ? fond : 0xff13242e);
        w.setNavigationBarColor(0xff13242e);
        if (!nuit && Build.VERSION.SDK_INT >= 23)
            web.setSystemUiVisibility(View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setTextZoom(100);
        web.addJavascriptInterface(new Bridge(), "AndroidApp");
        web.setWebViewClient(new WebViewClient());
        setContentView(web);
        web.loadUrl("file:///android_asset/index.html");
    }

    // Retour : étape précédente du questionnaire, sinon on quitte.
    @Override
    public void onBackPressed() {
        web.evaluateJavascript("(function(){var w=document.getElementById('wiz'),b=document.getElementById('back');if(w&&!w.hidden&&b&&!b.hidden){b.click();return 'x';}return '';})()",
            new ValueCallback<String>() {
                public void onReceiveValue(String r) { if (r == null || !r.contains("x")) finish(); }
            });
    }
}
