// Dil: ilk açılışta cihaz diline göre (Türkçe değilse İngilizce), sonra oyuncunun Ayarlar'daki seçimi.
(function(){var C=window.Capacitor;if(!C||!C.isNativePlatform||!C.isNativePlatform())return;try{
var l=localStorage.getItem('kb_lang');if(!l){var d=((navigator.languages&&navigator.languages[0])||navigator.language||'en').toLowerCase();l=d.indexOf('tr')===0?'tr':'en';localStorage.setItem('kb_lang',l)}
var en=/en\.html$/.test(location.pathname);if(l==='en'&&!en)location.replace('en.html');else if(l==='tr'&&en)location.replace('index.html');}catch(e){}})();
// Yerel köprü: açılış ekranı, durum çubuğu, Android geri tuşu. Tarayıcıda zararsız.
(function(){var C=window.Capacitor;if(!C||!C.isNativePlatform||!C.isNativePlatform())return;var P=C.Plugins||{};
document.documentElement.classList.add('native');
window.addEventListener('load',function(){setTimeout(function(){try{P.SplashScreen&&P.SplashScreen.hide({fadeOutDuration:300})}catch(e){}},350)});
try{P.App&&P.App.addListener('backButton',function(){var b=document.getElementById('quit');if(b&&b.offsetParent)return b.click();var h=document.getElementById('cE');if(h&&h.offsetParent)return h.click();P.App.minimizeApp&&P.App.minimizeApp()})}catch(e){}
try{P.App&&P.App.addListener('appStateChange',function(s){if(!s.isActive&&window.__kaydet)window.__kaydet()})}catch(e){}
})();
// Uygulama içi satın alma: RevenueCat (makbuz doğrulama, geri yükleme, gelir takibi). Kimlikler aynı: com.ozsstudio.khanborn.*
// Boynuz keseleri tüketilir; diğer hepsi kalıcı (RevenueCat panelinde de öyle tanımlı).
(function(){var C=window.Capacitor;if(!C||!C.isNativePlatform||!C.isNativePlatform())return;
var RC=(C.Plugins&&C.Plugins.Purchases)||(C.registerPlugin&&C.registerPlugin('Purchases'));if(!RC)return;
var AND=C.getPlatform&&C.getPlatform()==='android';
var hazir=RC.configure({apiKey:AND?'goog_ROGWBWKnJpjDSrIfrjcsXShdizJ':'appl_mTMyoXXfDxSjKipJwWEOpXHubee'}).then(function(){
  try{if(!localStorage.getItem('kb_rc_sync')){return RC.syncPurchases().catch(function(){}).then(function(){localStorage.setItem('kb_rc_sync','1')})}}catch(e){}}).catch(function(){});
var tuk=function(id){return /\.boynuz\d$/.test(id)};
var sahip=function(ci){var o={};((ci&&ci.nonSubscriptionTransactions)||[]).forEach(function(t){var id=t.productIdentifier||t.productId;if(id&&!tuk(id))o[id]=1});((ci&&ci.allPurchasedProductIdentifiers)||[]).forEach(function(id){if(!tuk(id))o[id]=1});return Object.keys(o)};
var urunler={};var hata=function(e){return String((e&&(e.code||e.message))||e||'?').slice(0,60)};
window.KB_IAP={
 products:function(ids){return hazir.then(function(){return RC.getProducts({productIdentifiers:ids,type:'NON_SUBSCRIPTION'})}).then(function(r){var a=(r&&r.products)||[];a.forEach(function(p){urunler[p.identifier]=p});return a}).catch(function(){return[]})},
 owned:function(){return hazir.then(function(){return RC.getCustomerInfo()}).then(function(r){return sahip(r&&r.customerInfo)}).catch(function(){return[]})},
 buy:function(id){return hazir.then(function(){var p=urunler[id];return p?p:RC.getProducts({productIdentifiers:[id],type:'NON_SUBSCRIPTION'}).then(function(r){return((r&&r.products)||[])[0]})}).then(function(p){if(!p)return'error:urun-yok';
   return RC.purchaseStoreProduct({product:p}).then(function(){return'ok'}).catch(function(e){var c=String(e&&e.code),m=(String(e&&e.message)+' '+String(e)).toLowerCase();
    if(e&&e.userCancelled||c==='1'||m.indexOf('cancel')>=0)return'cancel';if(c==='20'||m.indexOf('pending')>=0||m.indexOf('deferred')>=0)return'pending';if(c==='6'||m.indexOf('already')>=0)return'ok';return'error:'+hata(e)})})},
 restore:function(){return hazir.then(function(){return RC.restorePurchases()}).then(function(r){return sahip(r&&r.customerInfo)}).catch(function(){return window.KB_IAP.owned()})}
};
hazir.then(function(){try{RC.addCustomerInfoUpdateListener(function(ci){if(window.KB_IAP_UPDATE)sahip(ci).forEach(function(id){window.KB_IAP_UPDATE(id)})})}catch(e){}});
})();
// Firebase: Analytics olayları (window.KB_LOG) ve Crashlytics (çökme raporları, otomatik).
(function(){var C=window.Capacitor;if(!C||!C.isNativePlatform||!C.isNativePlatform())return;
var FA=(C.Plugins&&C.Plugins.FirebaseAnalytics)||(C.registerPlugin&&C.registerPlugin('FirebaseAnalytics'));
var FC=(C.Plugins&&C.Plugins.FirebaseCrashlytics)||(C.registerPlugin&&C.registerPlugin('FirebaseCrashlytics'));
window.KB_LOG=function(ad,p){try{FA&&FA.logEvent({name:ad,params:p||{}}).catch(function(){})}catch(e){}};
window.addEventListener('error',function(e){try{FC&&FC.log({message:'js: '+String(e.message).slice(0,200)+' @'+String(e.filename||'').split('/').pop()+':'+e.lineno}).catch(function(){})}catch(x){}});
window.addEventListener('unhandledrejection',function(e){try{FC&&FC.log({message:'promise: '+String(e.reason&&e.reason.message||e.reason).slice(0,200)}).catch(function(){})}catch(x){}});
})();
// Reklamlar (AdMob + GDPR onay formu + iOS takip izni). Kimlikler: aşağıdaki KB_AD.
// AdMob (yasinozsesliler2231): uygulama ca-app-pub-6387108639379747~5661184776, ödüllü khanborn_odullu, geçiş khanborn_gecis.
(function(){var C=window.Capacitor;if(!C||!C.isNativePlatform||!C.isNativePlatform())return;
var KB_AND=window.Capacitor&&Capacitor.getPlatform&&Capacitor.getPlatform()==='android';var KB_AD=KB_AND?{testing:false,rewardedId:'ca-app-pub-6387108639379747/4433356870',interstitialId:'ca-app-pub-6387108639379747/5958366542'}:{testing:false,rewardedId:'ca-app-pub-6387108639379747/8462432929',interstitialId:'ca-app-pub-6387108639379747/2396727180'};
var AM=(C.Plugins&&C.Plugins.AdMob)||(C.registerPlugin&&C.registerPlugin('AdMob'));if(!AM)return;
var hazir=null,izin=true,rwYuk=null;
function bas(){return AM.initialize({initializeForTesting:KB_AD.testing}).then(function(){
  return AM.requestConsentInfo().then(function(i){if(i.isConsentFormAvailable&&i.status==='REQUIRED')return AM.showConsentForm().then(function(r){izin=r.canRequestAds!==false});izin=i.canRequestAds!==false}).catch(function(){})
 }).then(function(){return AM.trackingAuthorizationStatus().then(function(t){if(t.status==='notDetermined')return AM.requestTrackingAuthorization()}).catch(function(){})}).then(function(){return true}).catch(function(){return false})}
function sure(p,ms){return Promise.race([p,new Promise(function(r){setTimeout(function(){r(false)},ms)})])}
function yukle(){rwYuk=AM.prepareRewardVideoAd({adId:KB_AD.rewardedId,isTesting:KB_AD.testing}).then(function(){return true}).catch(function(){rwYuk=null;return false});return rwYuk}
function hazirla(){if(!hazir)hazir=bas();return hazir.then(function(ok){return ok&&izin})}
function izlet(){return new Promise(function(res){var got=false,bitti=false,hs=[];function fin(v){if(bitti)return;bitti=true;hs.forEach(function(h){h.then(function(x){x.remove()})});res(v)}
 hs.push(AM.addListener('onRewardedVideoAdReward',function(){got=true}));hs.push(AM.addListener('onRewardedVideoAdDismissed',function(){setTimeout(function(){fin(got)},300)}));hs.push(AM.addListener('onRewardedVideoAdFailedToShow',function(){fin(false)}));
 AM.showRewardVideoAd().then(function(){got=true}).catch(function(){fin(false)})})}
function gecis(){return hazirla().then(function(ok){if(!ok)return false;return AM.prepareInterstitial({adId:KB_AD.interstitialId,isTesting:KB_AD.testing}).then(function(){return new Promise(function(res){var bitti=false,hs=[];function fin(v){if(bitti)return;bitti=true;hs.forEach(function(h){h.then(function(x){x.remove()})});res(v)}
 hs.push(AM.addListener('interstitialAdDismissed',function(){fin(true)}));hs.push(AM.addListener('interstitialAdFailedToShow',function(){fin(false)}));AM.showInterstitial().catch(function(){fin(false)});setTimeout(function(){fin(false)},90000)})}).catch(function(){return false})})}
window.KB_ADS={
 rewarded:function(){return hazirla().then(function(ok){if(!ok)return false;var p=rwYuk?sure(rwYuk,8000):Promise.resolve(false);
  return p.then(function(v){return v||sure(yukle(),8000)}).then(function(v){if(v){rwYuk=null;return izlet()}return gecis()}).then(function(r){setTimeout(yukle,1500);return r})})},
 interstitial:gecis,
 gizlilik:function(){return AM.showPrivacyOptionsForm().catch(function(){})}
};
setTimeout(function(){hazirla().then(function(ok){if(ok&&!rwYuk)yukle()})},4000);
})();
// Titreşim (window.KB_TIT: 0 hafif, 1 orta, 2 ağır, 3 başarı) ve yerel bildirimler (window.KB_BILDIR)
(function(){var C=window.Capacitor;if(!C||!C.isNativePlatform||!C.isNativePlatform())return;
var gp=function(n){return(C.Plugins&&C.Plugins[n])||(C.registerPlugin&&C.registerPlugin(n))};
var HP=gp('Haptics'),son=0;
window.KB_TIT=function(k){var n=Date.now();if(k<2&&n-son<110)return;son=n;try{if(k===3)HP.notification({type:'SUCCESS'}).catch(function(){});else HP.impact({style:k===2?'HEAVY':k===1?'MEDIUM':'LIGHT'}).catch(function(){})}catch(e){}};
var LN=gp('LocalNotifications');if(!LN)return;
var IDS=[1,2,3,4];
window.KB_BILDIR={
 izin:function(){try{return LN.requestPermissions().catch(function(){})}catch(e){}},
 planla:function(L){try{LN.cancel({notifications:IDS.map(function(i){return{id:i}})}).catch(function(){}).then(function(){
   if(!L||!L.length)return;return LN.checkPermissions().then(function(p){if(!p||p.display!=='granted')return;
    return LN.schedule({notifications:L.map(function(q){return{id:q.id,title:q.b,body:q.m,schedule:{at:new Date(q.t),allowWhileIdle:true}}})})})}).catch(function(){})}catch(e){}}
};
try{LN.addListener('localNotificationActionPerformed',function(a){try{window.KB_LOG&&window.KB_LOG('bildirim_ac',{id:String(a&&a.notification&&a.notification.id)})}catch(e){}})}catch(e){}
})();
// Meta (Facebook) SDK: yükleme ölçümü otomatik (activateApp); seçili oyun olayları Meta'ya da gider. Satın almalar SDK tarafından otomatik kaydedilir.
(function(){var C=window.Capacitor;if(!C||!C.isNativePlatform||!C.isNativePlatform()||C.getPlatform()!=='ios')return;
var ME=(C.Plugins&&C.Plugins.MetaEvents)||(C.registerPlugin&&C.registerPlugin('MetaEvents'));if(!ME)return;
var MAP={akin_kazandi:'fb_mobile_level_achieved',talan_basla:'talan_basla',yilbasi_boss:'yilbasi_boss',bulut_yedek:'bulut_yedek'};
var eski=window.KB_LOG;window.KB_LOG=function(n,p){try{eski&&eski(n,p)}catch(e){}try{var m=MAP[n];if(!m)return;var q={};if(p&&p.seviye!=null)q.fb_level=String(p.seviye);if(p&&p.diyar)q.diyar=String(p.diyar);ME.logEvent({name:m,params:q}).catch(function(){})}catch(e){}};
})();
