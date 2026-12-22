# Paket kimliği com.ozsstudio.khanborn yoksa kaydeder; App Store Connect'teki uygulamayı ve ürünleri listeler.
import os,time,jwt,requests
KID=os.environ['ASC_KEY_ID'];ISS=os.environ['ASC_ISSUER_ID'];KEY=open(os.environ['ASC_KEY_PATH']).read();B='https://api.appstoreconnect.apple.com'
tok=lambda:jwt.encode({'iss':ISS,'iat':int(time.time()),'exp':int(time.time())+1100,'aud':'appstoreconnect-v1'},KEY,algorithm='ES256',headers={'kid':KID,'typ':'JWT'})
def call(m,p,body=None,params=None):
    r=requests.request(m,B+p,headers={'Authorization':'Bearer '+tok()},json=body,params=params)
    if r.status_code>=400:print('HTTP',r.status_code,m,p,r.text[:600])
    return r.json() if r.text else {}
BID='com.ozsstudio.khanborn'
b=call('GET','/v1/bundleIds',params={'filter[identifier]':BID}).get('data',[])
b=[x for x in b if x['attributes']['identifier']==BID]
if not b:
    r=call('POST','/v1/bundleIds',{'data':{'type':'bundleIds','attributes':{'identifier':BID,'name':'Khanborn','platform':'IOS'}}})
    print('PAKET KİMLİĞİ KAYDEDİLDİ' if r.get('data') else 'paket kimliği kaydedilemedi')
else: print('paket kimliği var:',b[0]['id'])
a=call('GET','/v1/apps',params={'filter[bundleId]':BID}).get('data',[])
if not a: print('UYGULAMA YOK: App Store Connect sitesinden oluşturulmalı')
else:
    x=a[0];print('UYGULAMA:',x['id'],x['attributes']['name'],x['attributes'].get('sku'))
    i=call('GET',f"/v1/apps/{x['id']}/inAppPurchasesV2",params={'limit':200}).get('data',[])
    print('ürün sayısı',len(i));[print(' ',q['attributes']['productId'],q['attributes']['state']) for q in i]
    v=call('GET',f"/v1/apps/{x['id']}/appStoreVersions",params={'limit':5}).get('data',[])
    [print('sürüm',q['attributes']['versionString'],q['attributes']['appStoreState']) for q in v]
    bl=call('GET','/v1/builds',params={'filter[app]':x['id'],'limit':5,'sort':'-uploadedDate'}).get('data',[])
    [print('build',q['attributes']['version'],q['attributes']['processingState']) for q in bl]
