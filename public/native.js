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
// Uygulama içi satın alma (StoreKit 2): @capgo/native-purchases. Hepsi tüketilmeyen (non-consumable) ürün.
(function(){var C=window.Capacitor;if(!C||!C.isNativePlatform||!C.isNativePlatform())return;
var NP=(C.Plugins&&C.Plugins.NativePurchases)||(C.registerPlugin&&C.registerPlugin('NativePurchases'));if(!NP)return;
var T='inapp',ok=function(t){return t&&!t.revocationDate&&(t.purchaseState==null||String(t.purchaseState)==='1')},bek=function(t){return t&&t.purchaseState!=null&&String(t.purchaseState)==='0'};
var hata=function(e){return String((e&&(e.code||e.message))||e||'?').slice(0,60)};
window.KB_IAP={
 products:function(ids){return NP.getProducts({productIdentifiers:ids,productType:T}).then(function(r){return r.products||[]}).catch(function(){
  return Promise.all(ids.map(function(id){return NP.getProducts({productIdentifiers:[id],productType:T}).then(function(r){return(r.products||[])[0]}).catch(function(){return null})})).then(function(a){return a.filter(Boolean)})})},
 owned:function(){return NP.getPurchases({productType:T,onlyCurrentEntitlements:true}).then(function(r){return(r.purchases||[]).filter(ok).map(function(p){return p.productIdentifier})}).catch(function(){return[]})},
 buy:function(id){return NP.purchaseProduct({productIdentifier:id,productType:T,quantity:1,isConsumable:/\.boynuz\d$/.test(id)}).then(function(t){return bek(t)?'pending':ok(t)?'ok':'error:tx'}).catch(function(e){var m=(String(e&&e.message)+' '+String(e&&e.code)+' '+String(e)).toLowerCase();
  if(m.indexOf('cancel')>=0)return'cancel';if(m.indexOf('pending')>=0||m.indexOf('deferred')>=0)return'pending';if(m.indexOf('already')>=0&&m.indexOf('own')>=0)return'ok';return'error:'+hata(e)})},
 restore:function(){var me=this;return NP.restorePurchases().catch(function(){}).then(function(){return me.owned()})}
};
try{NP.addListener('transactionUpdated',function(t){if(ok(t)&&window.KB_IAP_UPDATE)window.KB_IAP_UPDATE(t.productIdentifier)})}catch(e){}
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
