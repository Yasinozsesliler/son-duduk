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
 buy:function(id){return NP.purchaseProduct({productIdentifier:id,productType:T,quantity:1}).then(function(t){return bek(t)?'pending':ok(t)?'ok':'error:tx'}).catch(function(e){var m=(String(e&&e.message)+' '+String(e&&e.code)+' '+String(e)).toLowerCase();
  if(m.indexOf('cancel')>=0)return'cancel';if(m.indexOf('pending')>=0||m.indexOf('deferred')>=0)return'pending';if(m.indexOf('already')>=0&&m.indexOf('own')>=0)return'ok';return'error:'+hata(e)})},
 restore:function(){var me=this;return NP.restorePurchases().catch(function(){}).then(function(){return me.owned()})}
};
try{NP.addListener('transactionUpdated',function(t){if(ok(t)&&window.KB_IAP_UPDATE)window.KB_IAP_UPDATE(t.productIdentifier)})}catch(e){}
})();
