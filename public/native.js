// Yerel köprü: açılış ekranı, durum çubuğu, Android geri tuşu. Tarayıcıda zararsız.
(function(){var C=window.Capacitor;if(!C||!C.isNativePlatform||!C.isNativePlatform())return;var P=C.Plugins||{};
document.documentElement.classList.add('native');
window.addEventListener('load',function(){setTimeout(function(){try{P.SplashScreen&&P.SplashScreen.hide({fadeOutDuration:300})}catch(e){}},350)});
try{P.App&&P.App.addListener('backButton',function(){var b=document.getElementById('quit');if(b&&b.offsetParent)return b.click();var h=document.getElementById('cE');if(h&&h.offsetParent)return h.click();P.App.minimizeApp&&P.App.minimizeApp()})}catch(e){}
try{P.App&&P.App.addListener('appStateChange',function(s){if(!s.isActive&&window.__kaydet)window.__kaydet()})}catch(e){}
})();
