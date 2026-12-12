# Eksik App Store ekran görüntülerini tamamla (silmeden): python3 scripts/asc_shots.py <surum>
import os, sys, time, json, hashlib, glob, jwt, requests
KID=os.environ['ASC_KEY_ID']; ISS=os.environ['ASC_ISSUER_ID']; KEY=open(os.environ['ASC_KEY_PATH']).read()
API='https://api.appstoreconnect.apple.com/v1'
def tok(): return jwt.encode({'iss':ISS,'iat':int(time.time()),'exp':int(time.time())+1100,'aud':'appstoreconnect-v1'},KEY,algorithm='ES256',headers={'kid':KID,'typ':'JWT'})
def call(m,path,body=None,params=None):
    for t in range(4):
        r=requests.request(m,API+path,headers={'Authorization':'Bearer '+tok(),'Content-Type':'application/json'},json=body,params=params)
        if r.status_code<500: break
        time.sleep(5)
    if r.status_code>=400: print('HTTP',r.status_code,m,path,r.text[:500])
    return r.json() if r.text else {}
ver=sys.argv[1]
aid=call('GET','/apps',params={'filter[bundleId]':'com.sonduduk.hakem'})['data'][0]['id']
v=[x for x in call('GET',f'/apps/{aid}/appStoreVersions',params={'limit':10})['data'] if x['attributes']['versionString']==ver][0]
SRC={'tr':'tr','en-US':'en','en-GB':'en','de-DE':'de','es-ES':'es','es-MX':'es'}
KIND={'APP_IPHONE_67':'iphone_*.png','APP_IPAD_PRO_3GEN_129':'ipad_*.png'}
num=lambda p:int(''.join(c for c in os.path.basename(p) if c.isdigit()) or 0)
for L in call('GET',f"/appStoreVersions/{v['id']}/appStoreVersionLocalizations")['data']:
    loc=L['attributes']['locale']; src=SRC.get(loc)
    if not src: continue
    sets={s['attributes']['screenshotDisplayType']:s for s in call('GET',f"/appStoreVersionLocalizations/{L['id']}/appScreenshotSets")['data']}
    for kind,pat in KIND.items():
        files=sorted(glob.glob(f'store/screenshots/{src}/{pat}'),key=num)[:10]
        if not files: continue
        if kind in sets: sid=sets[kind]['id']
        else: sid=call('POST','/appScreenshotSets',{'data':{'type':'appScreenshotSets','attributes':{'screenshotDisplayType':kind},'relationships':{'appStoreVersionLocalization':{'data':{'type':'appStoreVersionLocalizations','id':L['id']}}}}})['data']['id']
        have={}
        for sh in call('GET',f'/appScreenshotSets/{sid}/appScreenshots',params={'limit':50})['data']:
            st=(sh['attributes'].get('assetDeliveryState') or {}).get('state')
            if st in ('COMPLETE','UPLOAD_COMPLETE'): have[sh['attributes']['fileName']]=sh['id']
            else: call('DELETE',f"/appScreenshots/{sh['id']}"); print('removed',loc,kind,sh['attributes']['fileName'],st)
        for f in files:
            fn=os.path.basename(f)
            if fn in have: continue
            data=open(f,'rb').read()
            r=call('POST','/appScreenshots',{'data':{'type':'appScreenshots','attributes':{'fileName':fn,'fileSize':len(data)},'relationships':{'appScreenshotSet':{'data':{'type':'appScreenshotSets','id':sid}}}}})
            if 'data' not in r: continue
            x=r['data']
            for op in x['attributes'].get('uploadOperations',[]):
                requests.request(op['method'],op['url'],headers={h['name']:h['value'] for h in op.get('requestHeaders',[])},data=data[op['offset']:op['offset']+op['length']])
            call('PATCH',f"/appScreenshots/{x['id']}",{'data':{'type':'appScreenshots','id':x['id'],'attributes':{'uploaded':True,'sourceFileChecksum':hashlib.md5(data).hexdigest()}}})
            print('uploaded',loc,kind,fn)
        print('set',loc,kind,'files',len(files),'had',len(have))
time.sleep(30)
for L in call('GET',f"/appStoreVersions/{v['id']}/appStoreVersionLocalizations")['data']:
    for s in call('GET',f"/appStoreVersionLocalizations/{L['id']}/appScreenshotSets")['data']:
        sts=[(sh['attributes'].get('assetDeliveryState') or {}).get('state') for sh in call('GET',f"/appScreenshotSets/{s['id']}/appScreenshots",params={'limit':50})['data']]
        print('final',L['attributes']['locale'],s['attributes']['screenshotDisplayType'],len(sts),{k:sts.count(k) for k in set(sts)})
