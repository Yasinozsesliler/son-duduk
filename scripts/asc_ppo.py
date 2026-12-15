# Ürün sayfası optimizasyonu (ikon A/B testi): python3 scripts/asc_ppo.py create|start|status
import os, sys, json, time, jwt, requests
KID=os.environ['ASC_KEY_ID']; ISS=os.environ['ASC_ISSUER_ID']; KEY=open(os.environ['ASC_KEY_PATH']).read()
def tok(): return jwt.encode({'iss':ISS,'iat':int(time.time()),'exp':int(time.time())+1100,'aud':'appstoreconnect-v1'},KEY,algorithm='ES256',headers={'kid':KID,'typ':'JWT'})
def call(m,path,body=None,params=None,v='v1'):
    r=requests.request(m,f'https://api.appstoreconnect.apple.com/{v}'+path,headers={'Authorization':'Bearer '+tok(),'Content-Type':'application/json'},json=body,params=params)
    if r.status_code>=400: print('HTTP',r.status_code,m,path,r.text[:1200])
    return r.json() if r.text else {}
aid=call('GET','/apps',params={'filter[bundleId]':'com.sonduduk.hakem'})['data'][0]['id']
cmd=sys.argv[1] if len(sys.argv)>1 else 'status'
NAME='Ikon testi: Saha vs Hakem'
exps=call('GET',f'/apps/{aid}/appStoreVersionExperimentsV2',params={'limit':20}).get('data',[])
for e in exps: print('exp',e['id'],json.dumps(e['attributes']))
ex=[e for e in exps if e['attributes'].get('name')==NAME]
if cmd=='create':
    if ex: eid=ex[0]['id']; print('exists',eid)
    else:
        r=call('POST','/appStoreVersionExperiments',{'data':{'type':'appStoreVersionExperiments','attributes':{'name':NAME,'trafficProportion':66,'platform':'IOS'},'relationships':{'app':{'data':{'type':'apps','id':aid}}}}},v='v2')
        print('create',json.dumps(r)[:800]); eid=r['data']['id']
    have=[t['attributes'].get('appIconName') for t in call('GET',f'/appStoreVersionExperiments/{eid}/appStoreVersionExperimentTreatments',v='v2').get('data',[])]
    for nm,ic in (('Saha ikonu','AppIcon-Saha'),('Hakem ikonu','AppIcon-Hakem')):
        if ic in have: continue
        r=call('POST','/appStoreVersionExperimentTreatments',{'data':{'type':'appStoreVersionExperimentTreatments','attributes':{'name':nm,'appIconName':ic},'relationships':{'appStoreVersionExperimentV2':{'data':{'type':'appStoreVersionExperiments','id':eid}}}}})
        print('treatment',ic,json.dumps(r)[:600])
    if len(sys.argv)>2 and sys.argv[2]=='submit':
        subs=call('GET','/reviewSubmissions',params={'filter[app]':aid,'filter[state]':'READY_FOR_REVIEW,WAITING_FOR_REVIEW'}).get('data',[])
        print('subs',[(s['id'],s['attributes'].get('state')) for s in subs])
        ready=[s for s in subs if s['attributes'].get('state')=='READY_FOR_REVIEW']
        sid=ready[0]['id'] if ready else call('POST','/reviewSubmissions',{'data':{'type':'reviewSubmissions','attributes':{'platform':'IOS'},'relationships':{'app':{'data':{'type':'apps','id':aid}}}}})['data']['id']
        r=call('POST','/reviewSubmissionItems',{'data':{'type':'reviewSubmissionItems','relationships':{'reviewSubmission':{'data':{'type':'reviewSubmissions','id':sid}},'appStoreVersionExperimentV2':{'data':{'type':'appStoreVersionExperiments','id':eid}}}}})
        print('item',json.dumps(r)[:800]); print('submission',sid)
if cmd=='start' and ex:
    r=call('PATCH',f"/appStoreVersionExperiments/{ex[0]['id']}",{'data':{'type':'appStoreVersionExperiments','id':ex[0]['id'],'attributes':{'started':True}}},v='v2')
    print('start',json.dumps(r)[:600])
