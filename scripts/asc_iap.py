# App Store Connect: Refmania uygulama içi ürünlerini oluşturur ya da günceller (tekrar çalıştırmak güvenlidir).
# Hepsi tüketilmeyen (NON_CONSUMABLE). Fiyat: ABD taban fiyatı, diğer ülkeler App Store'un otomatik kur karşılığı (her yerde aynı fiyat).
import os, sys, time, json, hashlib, jwt, requests
KID=os.environ['ASC_KEY_ID']; ISS=os.environ['ASC_ISSUER_ID']; KEY=open(os.environ['ASC_KEY_PATH']).read()
B='https://api.appstoreconnect.apple.com'
def tok(): return jwt.encode({'iss':ISS,'iat':int(time.time()),'exp':int(time.time())+1100,'aud':'appstoreconnect-v1'},KEY,algorithm='ES256',headers={'kid':KID,'typ':'JWT'})
def call(m,path,body=None,params=None):
    r=requests.request(m,B+path,headers={'Authorization':'Bearer '+tok(),'Content-Type':'application/json'},json=body,params=params)
    if r.status_code>=400: print('HTTP',r.status_code,m,path,r.text[:900])
    return r.json() if r.text else {}
def all_pages(path,params=None):
    out=[]; p=dict(params or {}); p.setdefault('limit',200); url=path
    while url:
        r=call('GET',url,params=p if url==path else None); out+=r.get('data',[])
        nxt=r.get('links',{}).get('next'); url=nxt.replace(B,'') if nxt else None
    return out

REVIEW_SHOT=os.path.join(os.path.dirname(__file__),'..','store','iap_review.png')
NOTE=('Packs are one-time non-consumable purchases. Open Shop (Mağaza) > Packs (Paketler) or tap the crown row on Home. '
      'Premium removes interstitial ads, makes rewarded bonuses instant and unlocks the detailed Referee Report (Development tab), the Call of the Day archive, '
      'a 4th career slot and extra whistle tones (Settings). The Complete Pack includes Premium plus Legendary Matches (Laws Academy; the first match is free for everyone) and cosmetic items. '
      'The Complete Pack Offer is the same content at a discount, shown only during limited-time windows. The Upgrade is offered only to Premium owners. '
      'Time Travel is a separate pack (not part of Premium or the Complete Pack): Laws Academy > Time Travel, five historical eras refereed with the laws of their time.')
PRODUCTS=[
 {'pid':'com.sonduduk.hakem.premium','ref':'Premium','usd':'3.99','loc':{
   'en-US':('Premium','Ad-free, Referee Report, archive, ₺250k'),
   'tr':('Premium','Reklamsız, Hakem Raporu, arşiv, 250 bin ₺'),
   'de-DE':('Premium','Werbefrei, Schiri-Bericht, Archiv, 250k'),
   'es-ES':('Premium','Sin anuncios, informe, archivo, 250k')}},
 {'pid':'com.sonduduk.hakem.tampaket','ref':'Complete Pack','usd':'5.99','loc':{
   'en-US':('Complete Pack','Premium + Legendary Matches, luxury, ₺750k'),
   'tr':('Tam Paket','Premium + Efsane Maçlar, lüks, 750 bin ₺'),
   'de-DE':('Komplettpaket','Premium + Legendäre Spiele, Luxus, 750k'),
   'es-ES':('Pack Completo','Premium + Partidos Legendarios, lujo, 750k')}},
 {'pid':'com.sonduduk.hakem.firsat','ref':'Complete Pack Offer','usd':'2.99','loc':{
   'en-US':('Complete Pack Offer','Limited-time Complete Pack at half price'),
   'tr':('Tam Paket Fırsatı','Süreli fırsat: Tam Paket yarı fiyatına'),
   'de-DE':('Komplettpaket-Angebot','Komplettpaket zeitlich begrenzt, halber Preis'[:45]),
   'es-ES':('Oferta Pack Completo','Pack Completo a mitad de precio, por tiempo')}},
 {'pid':'com.sonduduk.hakem.yukseltme','ref':'Complete Pack Upgrade','usd':'2.99','loc':{
   'en-US':('Complete Pack Upgrade','Legendary Matches, luxury items, gold kits'),
   'tr':('Tam Paket Yükseltmesi','Efsane Maçlar, lüks koleksiyon, altın forma'),
   'de-DE':('Upgrade Komplettpaket','Legendäre Spiele, Luxus, goldene Trikots'),
   'es-ES':('Mejora a Pack Completo','Partidos Legendarios, lujo, uniformes oro')}},
 {'pid':'com.sonduduk.hakem.zaman','ref':'Time Travel','usd':'1.99','try':'99.99','loc':{
   'en-US':('Time Travel','5 eras of football, refereed by old laws'),
   'tr':('Zaman Yolculuğu','5 dönem, o yılların kurallarıyla düdük'),
   'de-DE':('Zeitreise','5 Epochen, gepfiffen nach alten Regeln'),
   'es-ES':('Viaje en el Tiempo','5 épocas, arbitradas con reglas antiguas')}},
 {'pid':'com.sonduduk.hakem.hizlandirici','ref':'Career Booster','usd':'2.99','loc':{
   'en-US':('Career Booster','+10 skill points, +40 energy, pass boost'),
   'tr':('Kariyer Hızlandırıcı','+10 yetenek puanı, +40 enerji, kart bonusu'),
   'de-DE':('Karriere-Booster','+10 Fähigkeitspunkte, +40 Energie'),
   'es-ES':('Acelerador de carrera','+10 puntos, +40 energía, pase más rápido')}},
 {'pid':'com.sonduduk.hakem.varoda','ref':'VAR Room Unlimited','usd':'1.99','loc':{
   'en-US':('VAR Room Unlimited','As many VAR shifts as you like'),
   'tr':('VAR Odası Sınırsız','İstediğin kadar VAR vardiyası'),
   'de-DE':('VAR-Raum Unbegrenzt','Beliebig viele VAR-Schichten'),
   'es-ES':('Sala VAR Ilimitada','Todos los turnos VAR que quieras')}},
 {'pid':'com.sonduduk.hakem.premium_hg','ref':'Premium Welcome','usd':'3.19','loc':{
   'en-US':('Premium · Welcome offer','Premium 20% off, first 48 hours only'),
   'tr':('Premium · Hoş geldin','İlk 48 saate özel %20 indirimli Premium'),
   'de-DE':('Premium · Willkommen','Premium 20 % günstiger, nur 48 Stunden'),
   'es-ES':('Premium · Bienvenida','Premium con 20 % dto., solo 48 horas')}},
 {'pid':'com.sonduduk.hakem.tam_hg','ref':'Complete Pack Welcome','usd':'4.79','loc':{
   'en-US':('Complete Pack · Welcome','Complete Pack 20% off, first 48 hours'),
   'tr':('Tam Paket · Hoş geldin','İlk 48 saate özel %20 indirimli Tam Paket'),
   'de-DE':('Komplettpaket · Willkommen','Komplettpaket 20 % günstiger, 48 Std.'),
   'es-ES':('Pack Completo · Bienvenida','Pack Completo con 20 % dto., 48 horas')}},
 {'pid':'com.sonduduk.hakem.derbipaketi','ref':'Derby Pack','usd':'1.99','loc':{'en-US': ('Derby Pack', '10 fierce derby scenarios'), 'tr': ('Derbi Paketi', 'En sert 10 derbi senaryosu'), 'de-DE': ('Derby-Paket', '10 harte Derby-Szenarien'), 'es-ES': ('Pack Derbi', '10 derbis de máxima tensión')}},
 {'pid':'com.sonduduk.hakem.finalgecesi','ref':'Final Night','usd':'1.99','loc':{'en-US': ('Final Night', '8 big finals with extra time'), 'tr': ('Final Gecesi', 'Uzatmalı 8 büyük final'), 'de-DE': ('Finalnacht', '8 große Finals mit Verlängerung'), 'es-ES': ('Noche de Finales', '8 grandes finales con prórroga')}},
 {'pid':'com.sonduduk.hakem.efsanehakem','ref':'Legendary Referees','usd':'2.99','loc':{'en-US': ('Legendary Referees', '3 legendary referee careers'), 'tr': ('Efsane Hakemler', '3 efsane hakemle yeni kariyer'), 'de-DE': ('Legendäre Schiedsrichter', '3 legendäre Schiri-Karrieren'), 'es-ES': ('Árbitros Legendarios', '3 carreras de árbitros leyenda')}},
 {'pid':'com.sonduduk.hakem.kuralustasi','ref':'Laws Master','usd':'1.99','loc':{'en-US': ('Laws Master', '200 cases and a certificate'), 'tr': ('Kural Ustası', '200 vaka ve sertifika'), 'de-DE': ('Regelmeister', '200 Fälle und ein Zertifikat'), 'es-ES': ('Maestro del Reglamento', '200 casos y un certificado')}},
 {'pid':'com.sonduduk.hakem.kasaseti','ref':'Phone Cases','usd':'0.99','loc':{'en-US': ('Phone Cases', '6 special phone cases'), 'tr': ('Telefon Kasaları', '6 özel telefon kasası'), 'de-DE': ('Handyhüllen', '6 besondere Handyhüllen'), 'es-ES': ('Fundas de móvil', '6 fundas de móvil especiales')}},
 {'pid':'com.sonduduk.hakem.kiskoleksiyonu','ref':'Winter Collection','usd':'1.99','loc':{'en-US': ('Winter Collection', '4 winter referee kits and boots'), 'tr': ('Kış Koleksiyonu', '4 kış forması ve krampon'), 'de-DE': ('Winterkollektion', '4 Wintertrikots und Schuhe'), 'es-ES': ('Colección de Invierno', '4 equipaciones de invierno y botas')}},
 {'pid':'com.sonduduk.hakem.hizlisim','ref':'Quick Simulation','usd':'1.99','loc':{'en-US': ('Quick Simulation', 'Simulate weeks and whole seasons'), 'tr': ('Hızlı Simülasyon', 'Haftaları ve sezonu hızla ilerlet'), 'de-DE': ('Schnellsimulation', 'Wochen und Saisons simulieren'), 'es-ES': ('Simulación rápida', 'Simula semanas y temporadas')}},
]

app=call('GET','/v1/apps',params={'filter[bundleId]':'com.sonduduk.hakem'})['data'][0]; aid=app['id']
existing={x['attributes']['productId']:x for x in all_pages(f'/v1/apps/{aid}/inAppPurchasesV2')}
territories=[t['id'] for t in all_pages('/v1/territories')]
print('territories',len(territories),'existing',list(existing))

def ensure(p):
    iap=existing.get(p['pid'])
    if not iap:
        r=call('POST','/v2/inAppPurchases',{'data':{'type':'inAppPurchases','attributes':{'name':p['ref'],'productId':p['pid'],'inAppPurchaseType':'NON_CONSUMABLE','reviewNote':NOTE,'familySharable':False},'relationships':{'app':{'data':{'type':'apps','id':aid}}}}})
        iap=r.get('data')
        if not iap: return
        print('created',p['pid'],iap['id'])
    else:
        call('PATCH',f"/v2/inAppPurchases/{iap['id']}",{'data':{'type':'inAppPurchases','id':iap['id'],'attributes':{'reviewNote':NOTE}}})
    iid=iap['id']
    # yerelleştirmeler
    have={l['attributes']['locale']:l for l in call('GET',f'/v2/inAppPurchases/{iid}/inAppPurchaseLocalizations').get('data',[])}
    for loc,(nm,ds) in p['loc'].items():
        nm=nm[:30]; ds=ds[:45]
        if loc in have:
            call('PATCH',f"/v1/inAppPurchaseLocalizations/{have[loc]['id']}",{'data':{'type':'inAppPurchaseLocalizations','id':have[loc]['id'],'attributes':{'name':nm,'description':ds}}})
        else:
            call('POST','/v1/inAppPurchaseLocalizations',{'data':{'type':'inAppPurchaseLocalizations','attributes':{'locale':loc,'name':nm,'description':ds},'relationships':{'inAppPurchaseV2':{'data':{'type':'inAppPurchases','id':iid}}}}})
    # fiyat (ABD taban; diğerleri otomatik kur karşılığı)
    pts=all_pages(f'/v2/inAppPurchases/{iid}/pricePoints',{'filter[territory]':'USA','limit':200})
    pt=[x for x in pts if x['attributes']['customerPrice']==p['usd']]
    if pt:
        manual=[{'type':'inAppPurchasePrices','id':'${p0}'}]
        inc=[{'type':'inAppPurchasePrices','id':'${p0}','attributes':{'startDate':None},'relationships':{'inAppPurchasePricePoint':{'data':{'type':'inAppPurchasePricePoints','id':pt[0]['id']}}}}]
        if p.get('try'):  # Türkiye için elle fiyat (ör. 99,99 ₺)
            tp=[x for x in all_pages(f'/v2/inAppPurchases/{iid}/pricePoints',{'filter[territory]':'TUR','limit':200}) if x['attributes']['customerPrice']==p['try']]
            if tp:
                manual.append({'type':'inAppPurchasePrices','id':'${p1}'})
                inc.append({'type':'inAppPurchasePrices','id':'${p1}','attributes':{'startDate':None},'relationships':{'inAppPurchasePricePoint':{'data':{'type':'inAppPurchasePricePoints','id':tp[0]['id']}}}})
            else: print('TR price point not found',p['try'])
        r=call('POST','/v1/inAppPurchasePriceSchedules',{'data':{'type':'inAppPurchasePriceSchedules','relationships':{
            'inAppPurchase':{'data':{'type':'inAppPurchases','id':iid}},
            'baseTerritory':{'data':{'type':'territories','id':'USA'}},
            'manualPrices':{'data':manual}}},
            'included':inc})
        print('price',p['usd'],'ok' if r.get('data') else 'err')
    else: print('price point not found',p['usd'])
    # bütün ülkelerde satışta
    r=call('POST','/v1/inAppPurchaseAvailabilities',{'data':{'type':'inAppPurchaseAvailabilities','attributes':{'availableInNewTerritories':True},'relationships':{
        'inAppPurchase':{'data':{'type':'inAppPurchases','id':iid}},
        'availableTerritories':{'data':[{'type':'territories','id':t} for t in territories]}}}})
    print('availability','ok' if r.get('data') else 'err')
    # inceleme ekran görüntüsü
    cur=call('GET',f'/v2/inAppPurchases/{iid}/appStoreReviewScreenshot').get('data')
    if not cur and os.path.exists(REVIEW_SHOT):
        data=open(REVIEW_SHOT,'rb').read()
        r=call('POST','/v1/inAppPurchaseAppStoreReviewScreenshots',{'data':{'type':'inAppPurchaseAppStoreReviewScreenshots','attributes':{'fileName':'iap_review.png','fileSize':len(data)},'relationships':{'inAppPurchaseV2':{'data':{'type':'inAppPurchases','id':iid}}}}})
        sh=r.get('data')
        if sh:
            for op in sh['attributes']['uploadOperations']:
                part=data[op['offset']:op['offset']+op['length']]
                requests.request(op['method'],op['url'],headers={h['name']:h['value'] for h in op['requestHeaders']},data=part)
            call('PATCH',f"/v1/inAppPurchaseAppStoreReviewScreenshots/{sh['id']}",{'data':{'type':'inAppPurchaseAppStoreReviewScreenshots','id':sh['id'],'attributes':{'uploaded':True,'sourceFileChecksum':hashlib.md5(data).hexdigest()}}})
            print('review screenshot uploaded')
    st=call('GET',f'/v2/inAppPurchases/{iid}').get('data',{}).get('attributes',{}).get('state')
    print('STATE',p['pid'],st)

def texts(p):
    # yalnızca metinler: ürün adı, açıklama ve inceleme notu (fiyat ve ülkelere dokunmaz)
    iap=existing.get(p['pid'])
    if not iap: print('missing',p['pid']); return
    iid=iap['id']
    call('PATCH',f"/v2/inAppPurchases/{iid}",{'data':{'type':'inAppPurchases','id':iid,'attributes':{'reviewNote':NOTE}}})
    have={l['attributes']['locale']:l for l in call('GET',f'/v2/inAppPurchases/{iid}/inAppPurchaseLocalizations').get('data',[])}
    for loc,(nm,ds) in p['loc'].items():
        assert len(nm)<=30 and len(ds)<=45,(p['pid'],loc,len(nm),len(ds))
        if loc in have:
            call('PATCH',f"/v1/inAppPurchaseLocalizations/{have[loc]['id']}",{'data':{'type':'inAppPurchaseLocalizations','id':have[loc]['id'],'attributes':{'name':nm,'description':ds}}})
        else:
            call('POST','/v1/inAppPurchaseLocalizations',{'data':{'type':'inAppPurchaseLocalizations','attributes':{'locale':loc,'name':nm,'description':ds},'relationships':{'inAppPurchaseV2':{'data':{'type':'inAppPurchases','id':iid}}}}})
    print('texts ok',p['pid'])

if len(sys.argv)>1 and sys.argv[1]=='metin':
    for p in PRODUCTS: texts(p)
elif len(sys.argv)>2 and sys.argv[1]=='yeni':
    # yalnızca adı verilen ürünleri oluşturur/ayarlar: python3 scripts/asc_iap.py yeni com.sonduduk.hakem.zaman
    for p in PRODUCTS:
        if p['pid'] in sys.argv[2:]: ensure(p)
elif len(sys.argv)>1 and sys.argv[1]=='submit':
    # İlk ürünler sürümle birlikte incelenir: önce sürümü içeren taslak inceleme gönderimi hazırlanır.
    ver=sys.argv[2] if len(sys.argv)>2 else '1.2.0'; bnum=sys.argv[3] if len(sys.argv)>3 else ''
    v=[x for x in call('GET',f'/v1/apps/{aid}/appStoreVersions',params={'limit':10})['data'] if x['attributes']['versionString']==ver][0]; vid=v['id']
    if bnum:
        bl=call('GET','/v1/builds',params={'filter[app]':aid,'filter[version]':bnum,'filter[preReleaseVersion.version]':ver}).get('data',[])
        if bl: call('PATCH',f'/v1/appStoreVersions/{vid}/relationships/build',{'data':{'type':'builds','id':bl[0]['id']}}); print('build attached',bnum)
    subs=call('GET','/v1/reviewSubmissions',params={'filter[app]':aid,'filter[state]':'READY_FOR_REVIEW'}).get('data',[])
    sid=subs[0]['id'] if subs else call('POST','/v1/reviewSubmissions',{'data':{'type':'reviewSubmissions','attributes':{'platform':'IOS'},'relationships':{'app':{'data':{'type':'apps','id':aid}}}}})['data']['id']
    items=call('GET',f'/v1/reviewSubmissions/{sid}/items',params={'include':'appStoreVersion'}).get('data',[])
    print('draft items',[ (i.get('relationships',{}).get('appStoreVersion',{}).get('data') or {}).get('id') for i in items])
    if not any((i.get('relationships',{}).get('appStoreVersion',{}).get('data') or {}).get('id')==vid for i in items): print('item',json.dumps(call('POST','/v1/reviewSubmissionItems',{'data':{'type':'reviewSubmissionItems','relationships':{'reviewSubmission':{'data':{'type':'reviewSubmissions','id':sid}},'appStoreVersion':{'data':{'type':'appStoreVersions','id':vid}}}}}))[:300])
    print('draft submission',sid)
    for p in PRODUCTS:
        iap=existing.get(p['pid'])
        if not iap: print('missing',p['pid']); continue
        r=call('POST','/v1/inAppPurchaseSubmissions',{'data':{'type':'inAppPurchaseSubmissions','relationships':{'inAppPurchaseV2':{'data':{'type':'inAppPurchases','id':iap['id']}}}}})
        st=call('GET',f"/v2/inAppPurchases/{iap['id']}").get('data',{}).get('attributes',{}).get('state')
        print('SUBMIT',p['pid'],'ok' if r.get('data') else 'err',st)
else:
    for p in PRODUCTS: ensure(p)
