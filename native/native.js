/* Son Düdük — yerel köprü (Capacitor): dil seçimi, AdMob reklamları, uygulama içi satın alma.
   Tarayıcıda her şey sessizce devre dışı kalır. www/native.js olarak paketlenir (scripts/build-web.mjs). */
import { Capacitor, registerPlugin } from "@capacitor/core";
import { Preferences } from "@capacitor/preferences";
import { Device } from "@capacitor/device";
import { AdMob, AdmobConsentStatus } from "@capacitor-community/admob";
import { NativePurchases, PURCHASE_TYPE } from "@capgo/native-purchases";
import { Purchases, PURCHASES_ARE_COMPLETED_BY_TYPE, STOREKIT_VERSION, PRODUCT_CATEGORY } from "@revenuecat/purchases-capacitor";
import { LocalNotifications } from "@capacitor/local-notifications";
import { App } from "@capacitor/app";
import { FirebaseAnalytics } from "@capacitor-firebase/analytics";
import { ADS } from "./ads.config.js";

const isNative = Capacitor.isNativePlatform();
const platform = Capacitor.getPlatform();
const isIOS = platform === "ios";
const AD = isIOS ? ADS.ios : ADS.android;
const N = { isNative, platform, adsEnabled: !!AD.enabled };
window.NATIVE = N;

/* ---------- Dil: ilk açılışta cihaz diline göre (tr/en/de/es), sonra oyuncunun seçimi ---------- */
const LANGS = ["tr", "en", "de", "es"];
const LANG_KEY = "sonduduk_lang";
const SAVE_KEYS = ["sonduduk_save_v1", "sonduduk_slot_1", "sonduduk_slot_2", "sonduduk_slot_3", "sonduduk_slot_4"];
N.lang = LANGS.includes(document.documentElement.lang) ? document.documentElement.lang : "tr";
const fileOf = (l) => (l === "tr" ? "index.html" : l + ".html");
async function wantLang() {
  let l = null;
  try { l = localStorage.getItem(LANG_KEY); } catch (e) {}
  if (!l && isNative) { try { l = (await Preferences.get({ key: LANG_KEY })).value; } catch (e) {} }
  if (LANGS.includes(l)) return l;
  /* 1.0'dan gelen (kaydı olan) oyuncular Türkçe'de kalır */
  let had = false;
  try { had = SAVE_KEYS.some((k) => localStorage.getItem(k)); } catch (e) {}
  if (!had && isNative) { for (const k of SAVE_KEYS) { try { if ((await Preferences.get({ key: k })).value) { had = true; break; } } catch (e) {} } }
  if (had) l = "tr";
  else {
    let code = "";
    try { code = (await Device.getLanguageCode()).value || ""; } catch (e) { code = navigator.language || ""; }
    code = code.slice(0, 2).toLowerCase();
    l = LANGS.includes(code) ? code : "en";
  }
  try { localStorage.setItem(LANG_KEY, l); } catch (e) {}
  if (isNative) { try { await Preferences.set({ key: LANG_KEY, value: l }); } catch (e) {} }
  return l;
}
window.__SD_PRE = (async () => {
  const want = await wantLang();
  if (want !== N.lang) { location.replace(fileOf(want)); await new Promise(() => {}); }
})();

/* ---------- Reklamlar (AdMob + UMP/GDPR onayı + iOS takip izni) ---------- */
let adsReady = null, canAds = true;
async function initAds() {
  if (!AD.enabled) return false;
  try {
    await AdMob.initialize({ initializeForTesting: AD.testing });
    try {
      const info = await AdMob.requestConsentInfo();
      if (info.isConsentFormAvailable && info.status === AdmobConsentStatus.REQUIRED) {
        const r = await AdMob.showConsentForm();
        canAds = r.canRequestAds !== false;
      } else canAds = info.canRequestAds !== false;
    } catch (e) {}
    if (isIOS) {
      try {
        const t = await AdMob.trackingAuthorizationStatus();
        if (t.status === "notDetermined") await AdMob.requestTrackingAuthorization();
      } catch (e) {}
    }
    return true;
  } catch (e) { return false; }
}
N.privacyOptions = async () => { try { await AdMob.showPrivacyOptionsForm(); } catch (e) {} };
/* 1.25: ödüllü reklam önceden yüklenir (istendiği anda yüklemek çoğu kez boş dönüyordu: 49 istekten 16'sı).
   Yüklenemezse bir kez daha denenir, yine olmazsa geçiş reklamı gösterilir ve ödül yine verilir. */
let rwLoad = null, rwAt = 0;
N.rwWhy = "";
const withTimeout = (p, ms) => Promise.race([p, new Promise((r) => setTimeout(() => r(false), ms))]);
function preloadRewarded() {
  if (!isNative || !AD.rewardedId) return Promise.resolve(false);
  rwLoad = AdMob.prepareRewardVideoAd({ adId: AD.rewardedId, isTesting: AD.testing })
    .then(() => { rwAt = Date.now(); return true; })
    .catch((e) => { N.rwWhy = "load:" + String((e && (e.code || e.message)) || e).slice(0, 50); rwLoad = null; return false; });
  return rwLoad;
}
N.preloadAds = async () => { if (!adsReady) adsReady = initAds(); if ((await adsReady) && canAds && !rwLoad) preloadRewarded(); };
function showLoadedRewarded() {
  return new Promise((resolve) => {
    let got = false, done = false;
    const fin = (v) => { if (done) return; done = true; hs.forEach((h) => h.then((x) => x.remove())); resolve(v); };
    const hs = [
      AdMob.addListener("onRewardedVideoAdReward", () => { got = true; }),
      AdMob.addListener("onRewardedVideoAdDismissed", () => setTimeout(() => { if (!got) N.rwWhy = "closed"; fin(got); }, 300)),
      AdMob.addListener("onRewardedVideoAdFailedToShow", () => { N.rwWhy = "show"; fin(false); }),
    ];
    AdMob.showRewardVideoAd().then(() => { got = true; }).catch(() => { N.rwWhy = "show"; fin(false); });
  });
}
N.rewarded = async () => {
  N.rwWhy = "";
  if (!isNative) return false;
  if (!adsReady) adsReady = initAds();
  if (!(await adsReady)) { N.rwWhy = "init"; return false; }
  if (!canAds) { N.rwWhy = "consent"; return false; }
  if (rwLoad && rwAt && Date.now() - rwAt > 50 * 60000) rwLoad = null; /* 1.31: bekleyen reklam ~1 saatte bayatlar, gösterilemiyordu */
  let ok = rwLoad ? await withTimeout(rwLoad, 8000) : false;
  if (!ok) { ok = await withTimeout(preloadRewarded(), 8000); }
  if (!ok) { await new Promise((r) => setTimeout(r, 1200)); ok = await withTimeout(preloadRewarded(), 8000); }
  let res = false;
  if (ok) {
    rwLoad = null; res = await showLoadedRewarded();
    if (!res && N.rwWhy === "show") { /* gösterilemediyse taze reklamla bir kez daha */
      if (await withTimeout(preloadRewarded(), 8000)) { rwLoad = null; N.rwWhy = ""; res = await showLoadedRewarded(); }
    }
  }
  else if (AD.interstitialId) { // yedek: geçiş reklamı izlendiyse ödül verilir
    res = await N.interstitial(true);
    N.rwWhy = res ? "fallback" : (N.rwWhy || "nofill");
  }
  setTimeout(() => preloadRewarded(), 1500); // sıradakini hazırla
  return res;
};
N.interstitial = async (strict) => {
  if (!isNative || !AD.interstitialId) return false;
  let shown = true;
  try {
    if (!adsReady) adsReady = initAds();
    if (!(await adsReady) || !canAds) return false;
    await AdMob.prepareInterstitial({ adId: AD.interstitialId, isTesting: AD.testing });
    await new Promise((resolve) => {
      let done = false;
      const fin = () => { if (done) return; done = true; hs.forEach((h) => h.then((x) => x.remove())); resolve(); };
      const hs = [
        AdMob.addListener("interstitialAdDismissed", fin),
        AdMob.addListener("interstitialAdFailedToShow", () => { shown = false; fin(); }),
      ];
      AdMob.showInterstitial().catch(() => { shown = false; fin(); });
      setTimeout(fin, 90000);
    });
    return strict ? shown : true;
  } catch (e) { return false; }
};

/* ---------- RevenueCat: yalnızca gözlemci ----------
   Satın almayı StoreKit 2 / Google Play Billing (@capgo/native-purchases) yapar; RevenueCat satışları ve iadeleri raporlar (iOS ve Android).
   Gözlemci çağrıları satın alma akışını bekletmez ya da bozmaz (hata ve zaman aşımı sessizce yutulur). */
const RC_KEY_IOS = "appl_eBgQhOtRwbFcSZVutLEBAEogEuR"; // açık SDK anahtarı (gizli değildir)
let rcReady = false;
const rcQuick = (p) => Promise.race([p, new Promise((r) => setTimeout(r, 4000))]).catch(() => undefined);
const RC_KEY_ANDROID = "goog_slydLRurgiOzwLNqCEtqhIQJfBR"; // açık SDK anahtarı (gizli değildir)
/* 1.27: Android'de RevenueCat kendi satın almasını da tamamlayabilir (YOL'daki gibi yedek yol). Play'e asıl bağlantı
   (@capgo/native-purchases) ulaşamazsa (NETWORK_ERROR, fiyat gelmiyor vb.) aynı ürün RevenueCat'in Play bağlantısıyla alınır.
   Ürünler RevenueCat'te "Non-consumable" tanımlı (21 Ara 2026); tanım değişirse RevenueCat ürünü tüketir, oyuncu hakkını kaybeder.
   iOS'ta RevenueCat yalnızca gözlemci kalır. */
if (isIOS) {
  Purchases.configure({
    apiKey: RC_KEY_IOS,
    purchasesAreCompletedBy: { type: PURCHASES_ARE_COMPLETED_BY_TYPE.MY_APP, storeKitVersion: STOREKIT_VERSION.STOREKIT_2 },
  }).then(() => { rcReady = true; }).catch(() => {});
} else if (platform === "android") {
  Purchases.configure({ apiKey: RC_KEY_ANDROID }).then(() => { rcReady = true; }).catch(() => {});
}
const rcWait = async (ms) => { const t0 = Date.now(); while (!rcReady && Date.now() - t0 < ms) await new Promise((r) => setTimeout(r, 150)); return rcReady; };
/* Android yedek: ürün bilgisi ve fiyatlar RevenueCat üzerinden */
async function rcProducts(ids) {
  if (platform !== "android" || !(await rcWait(4000))) return [];
  try { const r = await Purchases.getProducts({ productIdentifiers: ids, type: PRODUCT_CATEGORY.NON_SUBSCRIPTION }); return r.products || []; }
  catch (e) { return []; }
}
/* Android yedek satın alma: "ok" | "cancel" | "error:rc:..." */
async function rcBuy(id) {
  if (platform !== "android" || !(await rcWait(5000))) return "error:rc:notready";
  try {
    const [p] = await rcProducts([id]);
    if (!p) return "error:rc:noproduct";
    const r = await Purchases.purchaseStoreProduct({ product: p });
    const ci = r && r.customerInfo;
    return (r && r.productIdentifier === id) || (ci && (ci.allPurchasedProductIdentifiers || []).includes(id)) ? "ok" : "error:rc:tx";
  } catch (e) {
    if (e && (e.userCancelled || String(e.code) === "1")) return "cancel";
    return "error:rc:" + String((e && (e.code || e.message)) || "?").slice(0, 40);
  }
}
/* iOS: tek işlemi bildirir. Android: Google Play'deki satın almaları RevenueCat'e eşitler. */
const rcRecord = (id) => (!rcReady ? undefined
  : isIOS ? rcQuick(Purchases.recordPurchase({ productID: id }))
  : rcQuick(Purchases.syncPurchases()));
const rcSync = () => (rcReady ? rcQuick(Purchases.syncPurchases()) : undefined);

/* ---------- Uygulama içi satın alma (iOS: StoreKit 2, Android: Google Play Billing) ---------- */
const INAPP = PURCHASE_TYPE.INAPP;
/* Android: purchaseState "1" = ödendi, "0" = ödeme bekliyor (ör. operatör/havale) */
const okTx = (t) => t && !t.revocationDate && (t.purchaseState === undefined || t.purchaseState === null || String(t.purchaseState) === "1");
const isPend = (t) => t && t.purchaseState !== undefined && t.purchaseState !== null && String(t.purchaseState) === "0";
N.iapOn = isIOS || platform === "android";
N.iap = {
  /* 1.25: toplu sorgu boş/hatalı dönerse ürünler tek tek sorgulanır; bozuk tek bir ürün diğerlerini engellemez */
  async products(ids) {
    if (!N.iapOn) return [];
    N.priceWhy = "";
    try {
      const r = await NativePurchases.getProducts({ productIdentifiers: ids, productType: INAPP });
      if (r.products && r.products.length) return r.products;
      N.priceWhy = "empty";
    } catch (e) { N.priceWhy = "all:" + String((e && (e.code || e.message)) || e).slice(0, 50); }
    const one = await Promise.all(ids.map((id) => NativePurchases.getProducts({ productIdentifiers: [id], productType: INAPP })
      .then((r) => (r.products || [])[0]).catch((e) => { N.priceWhy = N.priceWhy || ("one:" + String((e && (e.code || e.message)) || e).slice(0, 50)); return null; })));
    const got = one.filter(Boolean);
    if (got.length || platform !== "android") return got;
    const rc = await rcProducts(ids); // Android: asıl bağlantı fiyat getiremediyse RevenueCat'ten
    if (rc.length) N.priceWhy = (N.priceWhy || "") + "|rc";
    return rc;
  },
  async owned() {
    if (!N.iapOn) return [];
    let ids = [];
    try { const r = await NativePurchases.getPurchases({ productType: INAPP, onlyCurrentEntitlements: true }); ids = (r.purchases || []).filter(okTx).map((p) => p.productIdentifier); } catch (e) {}
    if (platform === "android" && rcReady) { // yedek yoldan alınanlar ve Play'e ulaşılamayan cihazlar
      try { const ci = await rcQuick(Purchases.getCustomerInfo()); const all = (ci && ci.customerInfo && ci.customerInfo.allPurchasedProductIdentifiers) || []; all.forEach((x) => { if (!ids.includes(x)) ids.push(x); }); } catch (e) {}
    }
    return ids;
  },
  /* "ok" | "cancel" | "pending" | "error" */
  async buy(id) {
    if (!N.iapOn) return "error";
    N.lastBuyPath = "";
    try {
      const t = await NativePurchases.purchaseProduct({ productIdentifier: id, productType: INAPP, quantity: 1 });
      if (isPend(t)) return "pending";
      if (okTx(t)) { await rcRecord(id); return "ok"; }
      return "error:tx";
    } catch (e) {
      const m = (String((e && e.message) || "") + " " + String((e && e.code) || "") + " " + String(e || "")).toLowerCase();
      if (m.includes("cancel")) return "cancel";
      if (m.includes("pending") || m.includes("deferred")) return "pending";
      const err = "error:" + String((e && (e.code || e.message)) || "?").slice(0, 60);
      if (m.includes("already") && m.includes("own")) return "ok"; // zaten sahip: hakkı aç
      if (platform === "android" && !m.includes("developer_error")) { // yedek yol (YOL'daki gibi)
        const r = await rcBuy(id);
        N.lastBuyPath = "rc:" + r + "|" + err;
        return r === "ok" || r === "cancel" ? r : err + "|" + r;
      }
      return err;
    }
  },
  async restore() {
    if (!N.iapOn) return [];
    try { await NativePurchases.restorePurchases(); } catch (e) {}
    await rcSync();
    return N.iap.owned();
  },
};
if (N.iapOn) {
  NativePurchases.addListener("transactionUpdated", (t) => {
    try { window.SD_IAP_UPDATE && window.SD_IAP_UPDATE(t.productIdentifier, okTx(t)); } catch (e) {}
    if (okTx(t)) rcRecord(t.productIdentifier);
  }).catch(() => {});
}
if (isNative && AD.enabled) setTimeout(() => { adsReady = adsReady || initAds(); N.preloadAds(); }, 5000);

/* ---------- Puan isteme (iOS: StoreKit, Android: Play In-App Review) ----------
   Yerel eklenti: ios/App/App/InAppReviewPlugin.swift, android/.../InAppReviewPlugin.java.
   Pencerenin gerçekten çıkıp çıkmayacağına Apple/Google karar verir; sonuç bildirilmez. */
const InAppReview = registerPlugin("InAppReview");
N.review = isNative ? () => InAppReview.requestReview() : null;

/* ---------- Klip paylaşma (Premium tekrar stüdyosu): yerel paylaşım sayfası ----------
   Yerel eklenti: ios/App/App/ClipSharePlugin.swift, android/.../ClipSharePlugin.java */
const ClipShare = registerPlugin("ClipShare");
N.shareFile = isNative ? (o) => ClipShare.share(o) : null;

/* ---------- Yerel bildirimler (fırsat hatırlatmaları) ---------- */
N.notify = {
  async perm(ask) {
    if (!isNative) return false;
    try {
      let p = await LocalNotifications.checkPermissions();
      if (p.display !== "granted" && ask) p = await LocalNotifications.requestPermissions();
      return p.display === "granted";
    } catch (e) { return false; }
  },
  async schedule(list) {
    if (!isNative || !list.length) return;
    try {
      await LocalNotifications.schedule({ notifications: list.map((n) => ({ id: n.id, title: n.title, body: n.body, schedule: { at: new Date(n.at) }, extra: n.url ? { url: n.url } : undefined })) });
    } catch (e) {}
  },
  async cancel(ids) {
    if (!isNative || !ids.length) return;
    try { await LocalNotifications.cancel({ notifications: ids.map((id) => ({ id })) }); } catch (e) {}
  },
};

/* ---------- Derin bağlantı: refmania://3saniye (App Store etkinliği, bildirim dokunuşu) ---------- */
const openUrl = (u) => { try { if (!u) return; if (typeof window.onRefmaniaUrl === "function") window.onRefmaniaUrl(u); else window.__pendingUrl = u; } catch (e) {} };
if (isNative) {
  try { App.addListener("appUrlOpen", (e) => openUrl(e && e.url)); } catch (e) {}
  try { App.getLaunchUrl().then((r) => { if (r && r.url) openUrl(r.url); }).catch(() => {}); } catch (e) {}
  try { LocalNotifications.addListener("localNotificationActionPerformed", (a) => openUrl(a && a.notification && a.notification.extra && a.notification.extra.url)); } catch (e) {}
}

/* ---------- Firebase Analytics (yalnızca telefonda; tarayıcıda sessiz) ---------- */
N.track = (name, params) => {
  if (!N.isNative) return;
  try { FirebaseAnalytics.logEvent({ name, params: params || {} }).catch(() => {}); } catch (e) {}
};
N.userProp = (key, value) => {
  if (!N.isNative) return;
  try { FirebaseAnalytics.setUserProperty({ key, value: String(value) }).catch(() => {}); } catch (e) {}
};
N.screen = (name) => {
  if (!N.isNative) return;
  try { FirebaseAnalytics.setCurrentScreen({ screenName: name }).catch(() => {}); } catch (e) {}
};
/* satın alma sonucu Firebase'e (hata kodlarıyla) */
(() => {
  const _buy = N.iap.buy.bind(N.iap);
  N.iap.buy = async (id) => {
    const t0 = Date.now();
    let r;
    try { r = await _buy(id); } catch (e) { r = "error:" + String((e && (e.code || e.message)) || "throw").slice(0, 60); }
    N.track("purchase_result", { sku: String(id), res: String(r).slice(0, 90), ok: r === "ok" ? 1 : 0, via: String(N.lastBuyPath || "").slice(0, 90), secs: Math.round((Date.now() - t0) / 1000), platform });
    return r;
  };
})();
