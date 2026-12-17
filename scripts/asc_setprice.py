# Kalıcı fiyat değişikliği: taban ABD fiyatı + Türkiye için elle fiyat (diğer ülkeler ABD'den otomatik hesaplanır)
import os, time, jwt, requests
KID=os.environ['ASC_KEY_ID']; ISS=os.environ['ASC_ISSUER_ID']; KEY=open(os.environ['ASC_KEY_PATH']).read()
API='https://api.appstoreconnect.apple.com'
ITEMS={'com.sonduduk.hakem.premium':('1.99','99.99'),'com.sonduduk.hakem.premium_hg':('1.59','79.99')}
def tok(): return jwt.encode({'iss':ISS,'iat':int(time.time()),'exp':int(time.time())+1100,'aud':'appstoreconnect-v1'},KEY,algorithm='ES256',headers={'kid':KID,'typ':'JWT'})
def call(m,path,body=None,params=None):
    r=requests.request(m,API+path,headers={'Authorization':'Bearer '+tok(),'Content-Type':'application/json'},json=body,params=params)
    if r.status_code>=400: print('HTTP',r.status_code,m,path,r.text[:1500])
    return r.json() if r.text else {}
def pages(path,params):
    out=[]; url=path
    while url:
        r=call('GET',url,params=params if url==path else None); out+=r.get('data',[]); nxt=r.get('links',{}).get('next'); url=nxt.replace(API,'') if nxt else None
    return out
aid=call('GET','/v1/apps',params={'filter[bundleId]':'com.sonduduk.hakem'})['data'][0]['id']
iaps={i['attributes']['productId']:i for i in pages(f'/v1/apps/{aid}/inAppPurchasesV2',{'limit':200})}
for pid,(usd,tr) in ITEMS.items():
    if pid not in iaps: print('yok',pid); continue
    iid=iaps[pid]['id']
    pts=lambda t: pages(f'/v2/inAppPurchases/{iid}/pricePoints',{'filter[territory]':t,'limit':200})
    pu=pts('USA'); pt=pts('TUR')
    def pick(lst,target):
        c=[x for x in lst if float(x['attributes']['customerPrice'])<=float(target)+1e-6]
        return max(c,key=lambda x:float(x['attributes']['customerPrice']))
    u=pick(pu,usd); t=pick(pt,tr)
    print(pid,'USA ->',u['attributes']['customerPrice'],'| TUR ->',t['attributes']['customerPrice'])
    inc=[{'type':'inAppPurchasePrices','id':'${p0}','attributes':{'startDate':None},'relationships':{'inAppPurchasePricePoint':{'data':{'type':'inAppPurchasePricePoints','id':u['id']}}}},
         {'type':'inAppPurchasePrices','id':'${p1}','attributes':{'startDate':None},'relationships':{'inAppPurchasePricePoint':{'data':{'type':'inAppPurchasePricePoints','id':t['id']}}}}]
    r=call('POST','/v1/inAppPurchasePriceSchedules',{'data':{'type':'inAppPurchasePriceSchedules','relationships':{
        'inAppPurchase':{'data':{'type':'inAppPurchases','id':iid}},'baseTerritory':{'data':{'type':'territories','id':'USA'}},
        'manualPrices':{'data':[{'type':'inAppPurchasePrices','id':x['id']} for x in inc]}}},'included':inc})
    print('schedule',pid,'ok' if r.get('data') else 'err')
