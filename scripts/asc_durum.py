# Yeni App Store sürümü açar (ör. 1.1): sürüm kaydı, "Bu sürümde neler var" metni, yayın tipi, inceleme notu.
# python3 scripts/asc_surum.py 1.1
import os,sys,time,json,jwt,requests
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..','store'));import metin as M
KID=os.environ['ASC_KEY_ID'];ISS=os.environ['ASC_ISSUER_ID'];KEY=open(os.environ['ASC_KEY_PATH']).read();B='https://api.appstoreconnect.apple.com'
tok=lambda:jwt.encode({'iss':ISS,'iat':int(time.time()),'exp':int(time.time())+1100,'aud':'appstoreconnect-v1'},KEY,algorithm='ES256',headers={'kid':KID,'typ':'JWT'})
def call(m,p,body=None,params=None):
    for t in range(4):
        r=requests.request(m,B+p,headers={'Authorization':'Bearer '+tok(),'Content-Type':'application/json'},json=body,params=params)
        if r.status_code<500:break
        time.sleep(5)
    if r.status_code>=400:print('HTTP',r.status_code,m,p,r.text[:700])
    return r.json() if r.text else {}
aid=call('GET','/v1/apps',params={'filter[bundleId]':'com.ozsstudio.khanborn'})['data'][0]['id']
for x in call('GET',f'/v1/apps/{aid}/appStoreVersions',params={'limit':5,'include':'build'})['data']:print('sürüm',x['attributes']['versionString'],x['attributes']['appStoreState'],x['id'])
for s in call('GET','/v1/reviewSubmissions',params={'filter[app]':aid,'limit':6})['data']:
    it=call('GET',f"/v1/reviewSubmissions/{s['id']}/items").get('data',[])
    print('gönderim',s['id'][:8],s['attributes'].get('state'),s['attributes'].get('submittedDate'),[(i['attributes'].get('state'),list((i.get('relationships') or {}).keys())) for i in it][:4])
for p in ['premium_hg','pass_s1','boynuz1','boynuz2','boynuz3']:
    r=call('GET',f'/v1/apps/{aid}/inAppPurchasesV2',params={'filter[productId]':'com.ozsstudio.khanborn.'+p}).get('data',[])
    print('ürün',p,r and r[0]['attributes'].get('state'))
if len(sys.argv)>1 and sys.argv[1]=='boynuz':
    for p in ['boynuz1','boynuz2','boynuz3']:
        iid=call('GET',f'/v1/apps/{aid}/inAppPurchasesV2',params={'filter[productId]':'com.ozsstudio.khanborn.'+p})['data'][0]['id']
        r=requests.post(B+'/v1/inAppPurchaseSubmissions',headers={'Authorization':'Bearer '+tok(),'Content-Type':'application/json'},json={'data':{'type':'inAppPurchaseSubmissions','relationships':{'inAppPurchaseV2':{'data':{'type':'inAppPurchases','id':iid}}}}})
        print('BOYNUZ',p,r.status_code,r.text[:1500])
if len(sys.argv)>1 and sys.argv[1]=='taslakbosalt':
    for s in call('GET','/v1/reviewSubmissions',params={'filter[app]':aid,'filter[state]':'READY_FOR_REVIEW'})['data']:
        for it in call('GET',f"/v1/reviewSubmissions/{s['id']}/items")['data']:
            r=requests.delete(B+f"/v1/reviewSubmissionItems/{it['id']}",headers={'Authorization':'Bearer '+tok()});print('KALDIR',it['id'][:10],r.status_code,r.text[:300])
    for x in call('GET',f'/v1/apps/{aid}/appStoreVersions',params={'limit':3})['data']:print('sürüm sonra',x['attributes']['versionString'],x['attributes']['appStoreState'])
if len(sys.argv)>1 and sys.argv[1]=='ekran':
    for x in call('GET',f'/v1/apps/{aid}/appStoreVersions',params={'limit':3})['data']:
        print('== sürüm',x['attributes']['versionString'],x['attributes']['appStoreState'])
        for l in call('GET',f"/v1/appStoreVersions/{x['id']}/appStoreVersionLocalizations")['data']:
            for ss in call('GET',f"/v1/appStoreVersionLocalizations/{l['id']}/appScreenshotSets")['data']:
                sh=call('GET',f"/v1/appScreenshotSets/{ss['id']}/appScreenshots").get('data',[])
                print('  ',l['attributes']['locale'],ss['attributes']['screenshotDisplayType'],len(sh),[ (s['attributes'].get('fileName'),(s['attributes'].get('assetDeliveryState') or {}).get('state')) for s in sh][:7])
    for il in call('GET',f'/v1/apps/{aid}/appInfos')['data']:
        print('appInfo',il['attributes'].get('appStoreState') or il['attributes'].get('state'))
        for l in call('GET',f"/v1/appInfos/{il['id']}/appInfoLocalizations")['data']:print('  ',l['attributes']['locale'],l['attributes'].get('name'),'|',l['attributes'].get('subtitle'))
if len(sys.argv)>1 and sys.argv[1]=='iptal':
    for st in ('WAITING_FOR_REVIEW','IN_REVIEW','UNRESOLVED_ISSUES'):
        for s in call('GET','/v1/reviewSubmissions',params={'filter[app]':aid,'filter[state]':st})['data']:
            r=requests.patch(B+f"/v1/reviewSubmissions/{s['id']}",headers={'Authorization':'Bearer '+tok(),'Content-Type':'application/json'},json={'data':{'type':'reviewSubmissions','id':s['id'],'attributes':{'canceled':True}}})
            print('IPTAL',st,s['id'][:10],r.status_code,r.text[:200])
    import time as _t;_t.sleep(20)
    for x in call('GET',f'/v1/apps/{aid}/appStoreVersions',params={'limit':3})['data']:print('sürüm sonra',x['attributes']['versionString'],x['attributes']['appStoreState'])
