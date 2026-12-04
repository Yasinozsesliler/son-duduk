# Uygulama içi ürünlerin güncel fiyatlarını listele (TR ve ABD) - salt okunur
import os, time, jwt, requests
KID=os.environ['ASC_KEY_ID']; ISS=os.environ['ASC_ISSUER_ID']; KEY=open(os.environ['ASC_KEY_PATH']).read()
API='https://api.appstoreconnect.apple.com'
def tok(): return jwt.encode({'iss':ISS,'iat':int(time.time()),'exp':int(time.time())+1100,'aud':'appstoreconnect-v1'},KEY,algorithm='ES256',headers={'kid':KID,'typ':'JWT'})
def get(path,params=None):
    r=requests.get(API+path,headers={'Authorization':'Bearer '+tok()},params=params)
    if r.status_code>=400: print('HTTP',r.status_code,path,r.text[:400]); return {}
    return r.json()
aid=get('/v1/apps',{'filter[bundleId]':'com.sonduduk.hakem'})['data'][0]['id']
for i in get(f'/v1/apps/{aid}/inAppPurchasesV2',{'limit':50}).get('data',[]):
    a=i['attributes']; sid=i['id']; out=[]
    for kind in ('manualPrices','automaticPrices'):
        for terr in ('TUR','USA'):
            r=get(f'/v1/inAppPurchasePriceSchedules/{sid}/{kind}',{'filter[territory]':terr,'include':'inAppPurchasePricePoint','limit':5})
            pts={x['id']:x['attributes'] for x in r.get('included',[]) if x['type']=='inAppPurchasePricePoints'}
            for d in r.get('data',[]):
                pp=(d.get('relationships',{}).get('inAppPurchasePricePoint',{}).get('data') or {}).get('id')
                if pp in pts: out.append(f"{terr}:{pts[pp].get('customerPrice')}({kind[:4]})")
    print('IAP',a.get('productId'),a.get('state'),'|',' '.join(out))
for e in get(f'/v1/apps/{aid}/appEvents',{'limit':20}).get('data',[]): print('EVENT',e['attributes'].get('referenceName'),e['attributes'].get('eventState'))
