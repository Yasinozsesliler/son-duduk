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
NEW=M.NEWS
ver=sys.argv[1]
aid=call('GET','/v1/apps',params={'filter[bundleId]':'com.ozsstudio.khanborn'})['data'][0]['id']
vs=call('GET',f'/v1/apps/{aid}/appStoreVersions',params={'limit':20})['data']
for x in vs:print('mevcut',x['attributes']['versionString'],x['attributes']['appStoreState'])
v=[x for x in vs if x['attributes']['versionString']==ver]
vid=v[0]['id'] if v else call('POST','/v1/appStoreVersions',{'data':{'type':'appStoreVersions','attributes':{'platform':'IOS','versionString':ver,'releaseType':'AFTER_APPROVAL','copyright':'2026 OZS Studio'},'relationships':{'app':{'data':{'type':'apps','id':aid}}}}})['data']['id']
print('sürüm',ver,vid)
call('PATCH',f'/v1/appStoreVersions/{vid}',{'data':{'type':'appStoreVersions','id':vid,'attributes':{'releaseType':'AFTER_APPROVAL','copyright':'2026 OZS Studio'}}})
time.sleep(5)
have={l['attributes']['locale']:l for l in call('GET',f'/v1/appStoreVersions/{vid}/appStoreVersionLocalizations')['data']}
print('diller',list(have))
for loc in M.LOCS:
    t=NEW[loc]
    at={'whatsNew':t}
    if loc not in have: at.update({'description':M.DESC[loc],'keywords':M.KEYWORDS[loc],'promotionalText':M.PROMO[loc],'supportUrl':'https://ozsstudio.vercel.app/khanborn/support.html'})
    r=call('PATCH',f"/v1/appStoreVersionLocalizations/{have[loc]['id']}",{'data':{'type':'appStoreVersionLocalizations','id':have[loc]['id'],'attributes':at}}) if loc in have else call('POST','/v1/appStoreVersionLocalizations',{'data':{'type':'appStoreVersionLocalizations','attributes':{'locale':loc,**at},'relationships':{'appStoreVersion':{'data':{'type':'appStoreVersions','id':vid}}}}})
    print('yenilikler',loc,'ok' if r.get('data') else 'err')
d=call('GET',f'/v1/appStoreVersions/{vid}/appStoreReviewDetail').get('data')
print('inceleme bilgisi',bool(d),d and d['attributes'].get('contactEmail'))
if d:call('PATCH',f"/v1/appStoreReviewDetails/{d['id']}",{'data':{'type':'appStoreReviewDetails','id':d['id'],'attributes':{'notes':M.NOTES}}})
for L in call('GET',f'/v1/appStoreVersions/{vid}/appStoreVersionLocalizations')['data']:
    for s in call('GET',f"/v1/appStoreVersionLocalizations/{L['id']}/appScreenshotSets")['data']:
        print('ekran görüntüsü',L['attributes']['locale'],s['attributes']['screenshotDisplayType'],len(call('GET',f"/v1/appScreenshotSets/{s['id']}/appScreenshots")['data']))
