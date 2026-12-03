# Bekleyen iOS inceleme gönderimini geri çek (yeni derlemeyle yeniden göndermek için)
import os, time, json, jwt, requests
KID=os.environ['ASC_KEY_ID']; ISS=os.environ['ASC_ISSUER_ID']; KEY=open(os.environ['ASC_KEY_PATH']).read()
API='https://api.appstoreconnect.apple.com/v1'
def tok(): return jwt.encode({'iss':ISS,'iat':int(time.time()),'exp':int(time.time())+1100,'aud':'appstoreconnect-v1'},KEY,algorithm='ES256',headers={'kid':KID,'typ':'JWT'})
def call(m,path,body=None,params=None):
    r=requests.request(m,API+path,headers={'Authorization':'Bearer '+tok(),'Content-Type':'application/json'},json=body,params=params)
    if r.status_code>=400: print('HTTP',r.status_code,m,path,r.text[:1200])
    return r.json() if r.text else {}
aid=call('GET','/apps',params={'filter[bundleId]':'com.sonduduk.hakem'})['data'][0]['id']
for s in call('GET','/reviewSubmissions',params={'filter[app]':aid,'filter[platform]':'IOS','limit':20}).get('data',[]):
    st=s['attributes'].get('state'); print('submission',s['id'],st)
    if st in ('WAITING_FOR_REVIEW','READY_FOR_REVIEW'):
        items=call('GET',f"/reviewSubmissions/{s['id']}/items",params={'limit':20}).get('data',[])
        kinds=[k for i in items for k,v in (i.get('relationships') or {}).items() if (v.get('data') if isinstance(v,dict) else None)]
        print('items',kinds)
        only=os.environ.get('CANCEL_ID')
        if only and s['id']!=only: print('skip (başka gönderim)'); continue
        if not only and not any('appStoreVersion' in k for k in kinds) and items: print('skip (sürüm içermiyor)'); continue
        r=call('PATCH',f"/reviewSubmissions/{s['id']}",{'data':{'type':'reviewSubmissions','id':s['id'],'attributes':{'canceled':True}}})
        print('canceled',json.dumps(r.get('data',{}).get('attributes',{}))[:300])
time.sleep(20)
for s in call('GET','/reviewSubmissions',params={'filter[app]':aid,'filter[platform]':'IOS','limit':5}).get('data',[]): print('now',s['id'],s['attributes'].get('state'))
