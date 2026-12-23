# App Store Connect: Khanborn uygulama içi ürünlerini oluşturur ya da günceller (tekrar çalıştırmak güvenlidir).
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
NOTE=('Horn Pouches are consumable (horns are the in-game premium currency, first purchase of each pouch gives double). Campaign Pass Season 1 is non-consumable and unlocks the paid reward row in Daily (Günlük). The Welcome offer is a discounted Premium shown only for the first 48 hours after install. The New Year Pack (ev_yil) is non-consumable: Home > New Year Festival button (blue) > New Year Pack, available until 10 January 2027. All other products are one-time non-consumable purchases. Open the Shop (Mağaza) from the Home screen or the gold coin. '
      'Premium skips rewarded ads (rewards are given instantly), lets the storehouse hold 12 hours of income, unlocks the hero Gökbey and includes all seven cosmetic packs. '
      'Cosmetic packs change only looks (outfit, fire, sword trail, wolf or yurt). The Founder Pack adds the hero Asena, two Epic items, 100 horns and 5000 gold. '
      'Restore Purchases is in the Shop and in Settings.')
PRODUCTS=[
 {'pid':'com.ozsstudio.khanborn.premium','ref':'Premium','usd':'7.99','try':'249.99','loc':{'tr':('Premium', 'Reklamsız ödüller, Gökbey, 7 görünüm paketi'),'en-US':('Premium', 'No-ad rewards, Gökbey, all 7 skin packs')}},
 {'pid':'com.ozsstudio.khanborn.kurucu','ref':'Founder Pack','usd':'2.99','try':'79.99','loc':{'tr':('Kurucu Paketi', 'Asena alpi, 2 Destan eşya, 5000 altın'),'en-US':('Founder Pack', 'Asena hero, 2 Epic items, 5000 gold')}},
 {'pid':'com.ozsstudio.khanborn.gok','ref':'Sky Wolf Pack','usd':'2.99','try':'89.99','loc':{'tr':('Gök Börü Paketi', 'Kurt postu, mavi ateş, mavi iz, ak kurt'),'en-US':('Sky Wolf Pack', 'Wolf pelt, blue fire, blue trail, white wolf')}},
 {'pid':'com.ozsstudio.khanborn.altinp','ref':'Golden Yurt Pack','usd':'2.99','try':'89.99','loc':{'tr':('Altın Otağ Paketi', 'Han kostümü, altın ateş, altın iz ve otağ'),'en-US':('Golden Yurt Pack', 'Khan outfit, gold fire, gold trail and yurt')}},
 {'pid':'com.ozsstudio.khanborn.golgep','ref':'Shadow Shaman Pack','usd':'2.99','try':'89.99','loc':{'tr':('Gölge Kam Paketi', 'Gölge kam, mor ateş, mor iz, kara kurt'),'en-US':('Shadow Shaman Pack', 'Shadow shaman, purple fire, trail, black wolf')}},
 {'pid':'com.ozsstudio.khanborn.kuzey','ref':'Valhalla Pack','usd':'2.99','try':'89.99','loc':{'tr':('Valhalla Paketi', 'Viking kostümü, buz ateşi, buz izi, kurt'),'en-US':('Valhalla Pack', 'Viking outfit, ice fire, ice trail, ice wolf')}},
 {'pid':'com.ozsstudio.khanborn.nil','ref':'Pharaoh Pack','usd':'2.99','try':'89.99','loc':{'tr':('Firavun Paketi', 'Firavun kostümü, güneş ateşi, iz, çakal'),'en-US':('Pharaoh Pack', 'Pharaoh outfit, sun fire, trail, gold jackal')}},
 {'pid':'com.ozsstudio.khanborn.olimp','ref':'Olympus Pack','usd':'2.99','try':'89.99','loc':{'tr':('Olimpos Paketi', 'Spartalı, Olimpos ateşi, mermer iz, aslan'),'en-US':('Olympus Pack', 'Spartan, Olympus fire, marble trail, lion')}},
 {'pid':'com.ozsstudio.khanborn.dogu','ref':'Shogun Pack','usd':'2.99','try':'89.99','loc':{'tr':('Şogun Paketi', 'Samuray, kiraz ateşi, kiraz izi, tilki'),'en-US':('Shogun Pack', 'Samurai, cherry fire, petal trail, kitsune')}},
 {'pid':'com.ozsstudio.khanborn.binekp','ref':'Tulpar Pack','usd':'3.99','try':'119.99','loc':{'tr':('Tulpar Paketi', 'Gök ve Gölge Tulparı görünümleri'),'en-US':('Tulpar Pack', 'Sky and Shadow Tulpar mount skins')}},
 {'pid':'com.ozsstudio.khanborn.alpset','ref':'All Hero Costumes','usd':'9.99','try':'299.99','loc':{'tr':('Alp Kostümleri, Hepsi', '10 özel alp kostümü, alpleri de gelir'),'en-US':('All Hero Costumes', '10 special hero costumes, heroes included')}},
 {'pid':'com.ozsstudio.khanborn.s_bryn','ref':'Golden Wing Costume','usd':'1.99','try':'49.99','loc':{'tr':('Altın Kanat Kostümü', 'Özel alp kostümü, alpin yoksa o da gelir'),'en-US':('Golden Wing Costume', 'Special hero costume, hero included')}},
 {'pid':'com.ozsstudio.khanborn.s_akhi','ref':'Conqueror of Troy Costume','usd':'1.99','try':'49.99','loc':{'tr':('Truva Fatihi Kostümü', 'Özel alp kostümü, alpin yoksa o da gelir'),'en-US':('Conqueror of Troy Costume', 'Special hero costume, hero included')}},
 {'pid':'com.ozsstudio.khanborn.s_kaede','ref':'Red Moon Costume','usd':'1.99','try':'49.99','loc':{'tr':('Kızıl Ay Kostümü', 'Özel alp kostümü, alpin yoksa o da gelir'),'en-US':('Red Moon Costume', 'Special hero costume, hero included')}},
 {'pid':'com.ozsstudio.khanborn.s_medj','ref':'Night Falcon Costume','usd':'1.99','try':'49.99','loc':{'tr':('Gece Şahini Kostümü', 'Özel alp kostümü, alpin yoksa o da gelir'),'en-US':('Night Falcon Costume', 'Special hero costume, hero included')}},
 {'pid':'com.ozsstudio.khanborn.s_alp','ref':'Black Helm Costume','usd':'1.99','try':'49.99','loc':{'tr':('Kara Tulga Kostümü', 'Özel alp kostümü, alpin yoksa o da gelir'),'en-US':('Black Helm Costume', 'Special hero costume, hero included')}},
 {'pid':'com.ozsstudio.khanborn.s_okcu','ref':'Moon Hunter Costume','usd':'1.99','try':'49.99','loc':{'tr':('Ay Avcısı Kostümü', 'Özel alp kostümü, alpin yoksa o da gelir'),'en-US':('Moon Hunter Costume', 'Special hero costume, hero included')}},
 {'pid':'com.ozsstudio.khanborn.s_asena','ref':'Sky Asena Costume','usd':'1.99','try':'49.99','loc':{'tr':('Gök Asena Kostümü', 'Özel alp kostümü, alpin yoksa o da gelir'),'en-US':('Sky Asena Costume', 'Special hero costume, hero included')}},
 {'pid':'com.ozsstudio.khanborn.s_kam','ref':'Raven Kam Costume','usd':'1.99','try':'49.99','loc':{'tr':('Kuzgun Kam Kostümü', 'Özel alp kostümü, alpin yoksa o da gelir'),'en-US':('Raven Kam Costume', 'Special hero costume, hero included')}},
 {'pid':'com.ozsstudio.khanborn.s_bamsi','ref':'Grey Stallion Costume','usd':'1.99','try':'49.99','loc':{'tr':('Boz Aygır Kostümü', 'Özel alp kostümü, alpin yoksa o da gelir'),'en-US':('Grey Stallion Costume', 'Special hero costume, hero included')}},
 {'pid':'com.ozsstudio.khanborn.s_tomris','ref':'Golden Tomris Costume','usd':'1.99','try':'49.99','loc':{'tr':('Altın Tomris Kostümü', 'Özel alp kostümü, alpin yoksa o da gelir'),'en-US':('Golden Tomris Costume', 'Special hero costume, hero included')}},
 {'pid':'com.ozsstudio.khanborn.premium_hg','ref':'Premium Welcome Offer','usd':'5.99','try':'199.99','loc':{'tr':('Premium · Hoş geldin', 'Premium ile aynı, ilk 48 saate özel fiyat'),'en-US':('Premium · Welcome', 'Same as Premium, first 48 hours price')}},
 {'pid':'com.ozsstudio.khanborn.pass_s1','ref':'Campaign Pass Season 1','usd':'4.99','try':'149.99','loc':{'tr':('Sefer Pass · Sezon 1', '30 kademelik altın ödül yolunu açar'),'en-US':('Campaign Pass · Season 1', 'Unlocks the 30-tier gold reward track')}},
 {'pid':'com.ozsstudio.khanborn.pass_s2','ref':'Campaign Pass Season 2','usd':'4.99','try':'149.99','loc':{'tr':('Sefer Pass · Sezon 2', '30 kademelik altın ödül yolunu açar'),'en-US':('Campaign Pass · Season 2', 'Unlocks the 30-tier gold reward track')}},
 {'pid':'com.ozsstudio.khanborn.pass_s3','ref':'Campaign Pass Season 3','usd':'4.99','try':'149.99','loc':{'tr':('Sefer Pass · Sezon 3', '30 kademelik altın ödül yolunu açar'),'en-US':('Campaign Pass · Season 3', 'Unlocks the 30-tier gold reward track')}},
 {'pid':'com.ozsstudio.khanborn.boynuz1','ref':'Horn Pouch Small','typ':'CONSUMABLE','usd':'0.99','try':'29.99','loc':{'tr':('Küçük Boynuz Kesesi', '100 boynuz, ilk alımda 200'),'en-US':('Small Horn Pouch', '100 horns, 200 on first buy')}},
 {'pid':'com.ozsstudio.khanborn.boynuz2','ref':'Horn Pouch Medium','typ':'CONSUMABLE','usd':'2.99','try':'89.99','loc':{'tr':('Orta Boynuz Kesesi', '350 boynuz, ilk alımda 700'),'en-US':('Medium Horn Pouch', '350 horns, 700 on first buy')}},
 {'pid':'com.ozsstudio.khanborn.boynuz3','ref':'Horn Pouch Large','typ':'CONSUMABLE','usd':'6.99','try':'199.99','loc':{'tr':('Büyük Boynuz Kesesi', '1000 boynuz, ilk alımda 2000'),'en-US':('Large Horn Pouch', '1000 horns, 2000 on first buy')}},
 {'pid':'com.ozsstudio.khanborn.ev_yil','ref':'New Year Pack 2027','usd':'2.99','try':'99.99','loc':{'tr':('Yılbaşı Paketi', 'Ayaz Ata kürkü, Kar ateşi, Kar izi ve hediyeler'),'en-US':('New Year Pack', 'Frost Father coat, Snow fire, Snow trail, gifts')}},
]

app=call('GET','/v1/apps',params={'filter[bundleId]':'com.ozsstudio.khanborn'})['data'][0]; aid=app['id']
existing={x['attributes']['productId']:x for x in all_pages(f'/v1/apps/{aid}/inAppPurchasesV2')}
territories=[t['id'] for t in all_pages('/v1/territories')]
print('territories',len(territories),'existing',list(existing))

def ensure(p):
    iap=existing.get(p['pid'])
    if not iap:
        r=call('POST','/v2/inAppPurchases',{'data':{'type':'inAppPurchases','attributes':{'name':p['ref'],'productId':p['pid'],'inAppPurchaseType':p.get('typ','NON_CONSUMABLE'),'reviewNote':NOTE,'familySharable':False},'relationships':{'app':{'data':{'type':'apps','id':aid}}}}})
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
    if cur and (cur['attributes'].get('assetDeliveryState') or {}).get('state')!='COMPLETE':
        print('review screenshot state',(cur['attributes'].get('assetDeliveryState') or {}).get('state'),'-> yeniden yükleniyor')
        call('DELETE',f"/v1/inAppPurchaseAppStoreReviewScreenshots/{cur['id']}"); cur=None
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
    time.sleep(20); st=call('GET',f'/v2/inAppPurchases/{iid}').get('data',{}).get('attributes',{}).get('state')
    sh=call('GET',f'/v2/inAppPurchases/{iid}/appStoreReviewScreenshot').get('data')
    print('STATE',p['pid'],st,'screenshot',sh and (sh['attributes'].get('assetDeliveryState') or {}).get('state'))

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
    # yalnızca adı verilen ürünleri oluşturur/ayarlar: python3 scripts/asc_iap.py yeni com.ozsstudio.khanborn.premium
    for p in PRODUCTS:
        if p['pid'] in sys.argv[2:]: ensure(p)
elif len(sys.argv)>1 and sys.argv[1]=='submit':
    # İlk ürünler sürümle birlikte incelenir: önce sürümü içeren taslak inceleme gönderimi hazırlanır.
    ver=sys.argv[2] if len(sys.argv)>2 else '1.0'; bnum=sys.argv[3] if len(sys.argv)>3 else ''
    v=[x for x in call('GET',f'/v1/apps/{aid}/appStoreVersions',params={'limit':10})['data'] if x['attributes']['versionString']==ver][0]; vid=v['id']
    if bnum:
        for i in range(40):
            bl=call('GET','/v1/builds',params={'filter[app]':aid,'filter[version]':bnum,'filter[preReleaseVersion.version]':ver}).get('data',[])
            if bl and bl[0]['attributes']['processingState']=='VALID': break
            print('build bekleniyor',bnum,bl and bl[0]['attributes']['processingState']); time.sleep(30)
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
        if (iap.get('attributes') or {}).get('state') not in ('READY_TO_SUBMIT',None): continue
        time.sleep(2)
        r=call('POST','/v1/inAppPurchaseSubmissions',{'data':{'type':'inAppPurchaseSubmissions','relationships':{'inAppPurchaseV2':{'data':{'type':'inAppPurchases','id':iap['id']}}}}})
        st=call('GET',f"/v2/inAppPurchases/{iap['id']}").get('data',{}).get('attributes',{}).get('state')
        print('SUBMIT',p['pid'],'ok' if r.get('data') else 'err',st)
else:
    for p in PRODUCTS: ensure(p)
