package com.sonduduk.hakem;

import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.net.Uri;
import android.widget.RemoteViews;
import org.json.JSONObject;
import java.util.Calendar;
import java.util.TimeZone;

/** Ana ekran widget'ı: Günün pozisyonu numarası ve 3 Saniye serisi. Veriyi Capacitor Preferences'tan okur. */
public class DailyWidget extends AppWidgetProvider {
    @Override
    public void onUpdate(Context ctx, AppWidgetManager mgr, int[] ids) {
        for (int id : ids) mgr.updateAppWidget(id, build(ctx));
    }

    public static void refresh(Context ctx) {
        try {
            AppWidgetManager mgr = AppWidgetManager.getInstance(ctx);
            int[] ids = mgr.getAppWidgetIds(new ComponentName(ctx, DailyWidget.class));
            for (int id : ids) mgr.updateAppWidget(id, build(ctx));
        } catch (Exception ignored) {}
    }

    private static String dayKey(Calendar c) {
        return String.format(java.util.Locale.ROOT, "%04d-%02d-%02d", c.get(Calendar.YEAR), c.get(Calendar.MONTH) + 1, c.get(Calendar.DAY_OF_MONTH));
    }

    static RemoteViews build(Context ctx) {
        SharedPreferences p = ctx.getSharedPreferences("CapacitorStorage", Context.MODE_PRIVATE);
        String lang = p.getString("sonduduk_lang", "tr");
        Calendar now = Calendar.getInstance();
        Calendar u = Calendar.getInstance(TimeZone.getTimeZone("UTC"));
        u.clear(); u.set(now.get(Calendar.YEAR), now.get(Calendar.MONTH), now.get(Calendar.DAY_OF_MONTH));
        Calendar e = Calendar.getInstance(TimeZone.getTimeZone("UTC"));
        e.clear(); e.set(2026, Calendar.NOVEMBER, 19);
        long no = Math.round((u.getTimeInMillis() - e.getTimeInMillis()) / 86400000.0) + 1;
        String today = dayKey(now);
        int streak = 0; boolean played = false; int score = 0;
        try {
            String raw = p.getString("refmania_3sn", null);
            if (raw != null) {
                JSONObject j = new JSONObject(raw);
                streak = j.optInt("streak", 0);
                JSONObject h = j.optJSONObject("hist");
                if (h != null && h.has(today)) { played = true; score = h.getJSONObject(today).optInt("s", 0); }
                String last = j.optString("last", "");
                Calendar y = (Calendar) now.clone(); y.add(Calendar.DAY_OF_MONTH, -1);
                if (!last.equals(today) && !last.equals(dayKey(y))) streak = 0;
            }
        } catch (Exception ignored) {}
        String title, sub, btn;
        switch (lang) {
            case "en": title = "Call of the day #" + no; btn = played ? "OPEN" : "PLAY";
                sub = played ? "3 Seconds today: " + score + "/3 · 🔥 " + streak + "-day streak" : (streak > 0 ? "Keep your 🔥 " + streak + "-day 3 Seconds streak alive" : "Today's 3 incidents are waiting"); break;
            case "de": title = "Szene des Tages #" + no; btn = played ? "ÖFFNEN" : "SPIELEN";
                sub = played ? "3 Sekunden heute: " + score + "/3 · 🔥 " + streak + " Tage" : (streak > 0 ? "Halte deine 🔥 " + streak + "-Tage-Serie am Leben" : "Die 3 Szenen des Tages warten"); break;
            case "es": title = "Jugada del día #" + no; btn = played ? "ABRIR" : "JUGAR";
                sub = played ? "3 Segundos hoy: " + score + "/3 · 🔥 racha de " + streak : (streak > 0 ? "Mantén tu racha 🔥 de " + streak + " días" : "Te esperan las 3 jugadas del día"); break;
            default: title = "Günün pozisyonu #" + no; btn = played ? "AÇ" : "OYNA";
                sub = played ? "3 Saniye bugün: " + score + "/3 · 🔥 " + streak + " günlük seri" : (streak > 0 ? "🔥 " + streak + " günlük 3 Saniye serini koru" : "Bugünün 3 pozisyonu seni bekliyor");
        }
        RemoteViews v = new RemoteViews(ctx.getPackageName(), R.layout.widget_daily);
        v.setTextViewText(R.id.w_title, title);
        v.setTextViewText(R.id.w_sub, sub);
        v.setTextViewText(R.id.w_btn, btn);
        Intent i = new Intent(Intent.ACTION_VIEW, Uri.parse("refmania://3saniye"), ctx, MainActivity.class);
        i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_SINGLE_TOP);
        PendingIntent pi = PendingIntent.getActivity(ctx, 7, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
        v.setOnClickPendingIntent(R.id.w_root, pi);
        return v;
    }
}
