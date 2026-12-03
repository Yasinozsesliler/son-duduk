# Süreli indirim: Premium ve Tam Paket için ABD (taban) ve Türkiye'de geçici fiyat. Kalıcı fiyat aynı kalır.
import os, sys, time, json, jwt, requests
KID=os.environ['ASC_KEY_ID']; ISS=os.environ['ASC_ISSUER_ID']; KEY=open(os.environ['ASC_KEY_PATH']).read()
API='https://api.appstoreconnect.apple.com'
START,END,PCT='2026-12-04','2026-12-11',20
ITEMS={'com.sonduduk.hakem.premium':('3.99','249.99'),'com.sonduduk.hakem.tampaket':('5.99','399.99')}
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
iaps={i['attributes']['productId']:i for i in call('GET',f'/v1/apps/{aid}/inAppPurchasesV2',params={'limit':50}).get('data',[])}
for pid,(usd,tr) in ITEMS.items():
    iid=iaps[pid]['id']
    def pts(t): return pages(f'/v2/inAppPurchases/{iid}/pricePoints',{'filter[territory]':t,'limit':200})
    pu=pts('USA'); pt=pts('TUR')
    base=[x for x in pu if x['attributes']['customerPrice']==usd][0]
    def below(lst,target): c=[x for x in lst if float(x['attributes']['customerPrice'])<=target+1e-6]; return max(c,key=lambda x:float(x['attributes']['customerPrice']))
    su=below(pu,float(usd)*(100-PCT)/100); st=below(pt,float(tr)*(100-PCT)/100)
    print(pid,'USA',usd,'->',su['attributes']['customerPrice'],'| TUR',tr,'->',st['attributes']['customerPrice'])
    inc=[{'type':'inAppPurchasePrices','id':'${p0}','attributes':{'startDate':None,'endDate':START},'relationships':{'inAppPurchasePricePoint':{'data':{'type':'inAppPurchasePricePoints','id':base['id']}}}},
         {'type':'inAppPurchasePrices','id':'${p3}','attributes':{'startDate':END,'endDate':None},'relationships':{'inAppPurchasePricePoint':{'data':{'type':'inAppPurchasePricePoints','id':base['id']}}}},
         {'type':'inAppPurchasePrices','id':'${p1}','attributes':{'startDate':START,'endDate':END},'relationships':{'inAppPurchasePricePoint':{'data':{'type':'inAppPurchasePricePoints','id':su['id']}}}},
         {'type':'inAppPurchasePrices','id':'${p2}','attributes':{'startDate':START,'endDate':END},'relationships':{'inAppPurchasePricePoint':{'data':{'type':'inAppPurchasePricePoints','id':st['id']}}}}]
    r=call('POST','/v1/inAppPurchasePriceSchedules',{'data':{'type':'inAppPurchasePriceSchedules','relationships':{
        'inAppPurchase':{'data':{'type':'inAppPurchases','id':iid}},'baseTerritory':{'data':{'type':'territories','id':'USA'}},
        'manualPrices':{'data':[{'type':'inAppPurchasePrices','id':x['id']} for x in inc]}}},'included':inc})
    print('schedule',pid,'ok' if r.get('data') else 'err')
