# Yeni App Store sürümü aç (önceki sürümün metin ve görselleri otomatik kopyalanır), sürüm notlarını yaz:
# python3 scripts/asc_newver.py <surum>
import os, sys, time, json, jwt, requests
KID=os.environ['ASC_KEY_ID']; ISS=os.environ['ASC_ISSUER_ID']; KEY=open(os.environ['ASC_KEY_PATH']).read()
API='https://api.appstoreconnect.apple.com/v1'
def tok(): return jwt.encode({'iss':ISS,'iat':int(time.time()),'exp':int(time.time())+1100,'aud':'appstoreconnect-v1'},KEY,algorithm='ES256',headers={'kid':KID,'typ':'JWT'})
def call(m,path,body=None,params=None):
    r=requests.request(m,API+path,headers={'Authorization':'Bearer '+tok(),'Content-Type':'application/json'},json=body,params=params)
    print('->',m,path,r.status_code,'' if r.status_code<400 else r.text[:600]); return r.json() if r.text else {}
ver=sys.argv[1]
aid=call('GET','/apps',params={'filter[bundleId]':'com.sonduduk.hakem'})['data'][0]['id']
vs=call('GET',f'/apps/{aid}/appStoreVersions',params={'limit':5})['data']
v=[x for x in vs if x['attributes']['versionString']==ver]
if v: v=v[0]
else: v=call('POST','/appStoreVersions',{'data':{'type':'appStoreVersions','attributes':{'platform':'IOS','versionString':ver,'releaseType':'AFTER_APPROVAL'},'relationships':{'app':{'data':{'type':'apps','id':aid}}}}})['data']
vid=v['id']; time.sleep(5)
for L in call('GET',f'/appStoreVersions/{vid}/appStoreVersionLocalizations')['data']:
    loc=L['attributes']['locale']; f=f'fastlane/metadata/{loc}/release_notes.txt'
    if os.path.exists(f):
        call('PATCH',f"/appStoreVersionLocalizations/{L['id']}",{'data':{'type':'appStoreVersionLocalizations','id':L['id'],'attributes':{'whatsNew':open(f).read().strip()}}}); print('notes',loc)
for x in call('GET',f'/apps/{aid}/appStoreVersions',params={'limit':3})['data']: print('version',x['attributes']['versionString'],x['attributes']['appStoreState'],x['attributes'].get('releaseType'))
