# Khanborn App Store sayfası: metinler, kategori, yaş derecelendirmesi, içerik hakları, inceleme bilgisi, ekran görüntüleri.
# python3 scripts/asc_meta.py meta | submit <surum> <build>
import os,sys,time,json,hashlib,glob,jwt,requests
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
V=[x for x in call('GET',f'/v1/apps/{aid}/appStoreVersions',params={'limit':10})['data'] if x['attributes']['appStoreState'] in('PREPARE_FOR_SUBMISSION','READY_FOR_REVIEW','DEVELOPER_REJECTED','REJECTED','METADATA_REJECTED')][0];vid=V['id'];print('version',V['attributes']['versionString'],V['attributes']['appStoreState'])
PRIV='https://ozsstudio.vercel.app/khanborn/privacy.html';SUP='https://ozsstudio.vercel.app/khanborn/support.html'
cmd=sys.argv[1] if len(sys.argv)>1 else 'meta'
if cmd=='meta':
    call('PATCH',f'/v1/apps/{aid}',{'data':{'type':'apps','id':aid,'attributes':{'contentRightsDeclaration':'USES_THIRD_PARTY_CONTENT'}}});print('content rights ok')
    info=[i for i in call('GET',f'/v1/apps/{aid}/appInfos')['data'] if (i['attributes'].get('appStoreState') or i['attributes'].get('state')) not in('READY_FOR_SALE','READY_FOR_DISTRIBUTION')][0];iid=info['id']
    r=call('PATCH',f'/v1/appInfos/{iid}',{'data':{'type':'appInfos','id':iid,'relationships':{'primaryCategory':{'data':{'type':'appCategories','id':'GAMES'}},'primarySubcategoryOne':{'data':{'type':'appCategories','id':'GAMES_ROLE_PLAYING'}},'primarySubcategoryTwo':{'data':{'type':'appCategories','id':'GAMES_ACTION'}}}}});print('category','ok' if r.get('data') else 'err')
    have={l['attributes']['locale']:l for l in call('GET',f'/v1/appInfos/{iid}/appInfoLocalizations')['data']}
    for loc in M.LOCS:
        at={'name':M.NAME[loc],'subtitle':M.SUBTITLE[loc],'privacyPolicyUrl':PRIV}
        if loc in have:r=call('PATCH',f"/v1/appInfoLocalizations/{have[loc]['id']}",{'data':{'type':'appInfoLocalizations','id':have[loc]['id'],'attributes':at}})
        else:r=call('POST','/v1/appInfoLocalizations',{'data':{'type':'appInfoLocalizations','attributes':{'locale':loc,**at},'relationships':{'appInfo':{'data':{'type':'appInfos','id':iid}}}}})
        print('appinfo',loc,'ok' if r.get('data') else 'err')
    ar=call('GET',f'/v1/appInfos/{iid}/ageRatingDeclaration')['data'];keys=set(ar['attributes']);print('age keys',sorted(keys))
    want={'alcoholTobaccoOrDrugUseOrReferences':'NONE','contests':'NONE','gamblingSimulated':'NONE','horrorOrFearThemes':'INFREQUENT_OR_MILD','matureOrSuggestiveThemes':'NONE','medicalOrTreatmentInformation':'NONE','profanityOrCrudeHumor':'NONE','sexualContentGraphicAndNudity':'NONE','sexualContentOrNudity':'NONE','violenceCartoonOrFantasy':'FREQUENT_OR_INTENSE','violenceRealistic':'NONE','violenceRealisticProlongedGraphicOrSadistic':'NONE','gunsOrOtherWeapons':'NONE',
      'gambling':False,'socialMedia':False,'sharedLocation':False,'datingAndRelationships':False,'unrestrictedWebAccess':False,'lootBox':True,'advertising':True,'ageAssurance':False,'healthOrWellnessTopics':False,'messagingAndChat':False,'parentalControls':False,'userGeneratedContent':False,'kidsAgeBand':None}
    at={k:v for k,v in want.items() if k in keys}
    r=call('PATCH',f"/v1/ageRatingDeclarations/{ar['id']}",{'data':{'type':'ageRatingDeclarations','id':ar['id'],'attributes':at}});print('age','ok' if r.get('data') else 'err',json.dumps(r.get('data',{}).get('attributes',{}))[:600])
    r=call('PATCH',f'/v1/appStoreVersions/{vid}',{'data':{'type':'appStoreVersions','id':vid,'attributes':{'copyright':'2026 OZS Studio','releaseType':'AFTER_APPROVAL'}}});print('version attrs','ok' if r.get('data') else 'err')
    have={l['attributes']['locale']:l for l in call('GET',f'/v1/appStoreVersions/{vid}/appStoreVersionLocalizations')['data']}
    for loc in M.LOCS:
        at={'description':M.DESC[loc],'keywords':M.KEYWORDS[loc],'promotionalText':M.PROMO[loc],'supportUrl':SUP,'marketingUrl':'https://ozsstudio.vercel.app/','whatsNew':M.NEWS[loc]}
        if loc in have:r=call('PATCH',f"/v1/appStoreVersionLocalizations/{have[loc]['id']}",{'data':{'type':'appStoreVersionLocalizations','id':have[loc]['id'],'attributes':at}})
        else:r=call('POST','/v1/appStoreVersionLocalizations',{'data':{'type':'appStoreVersionLocalizations','attributes':{'locale':loc,**at},'relationships':{'appStoreVersion':{'data':{'type':'appStoreVersions','id':vid}}}}})
        print('version loc',loc,'ok' if r.get('data') else 'err')
    # inceleme iletişim bilgisi: Refmania'dakinin aynısı
    ra=call('GET','/v1/apps',params={'filter[bundleId]':'com.sonduduk.hakem'})['data'][0]['id'];c=None
    for v in call('GET',f'/v1/apps/{ra}/appStoreVersions',params={'limit':10})['data']:
        d=call('GET',f"/v1/appStoreVersions/{v['id']}/appStoreReviewDetail").get('data')
        if d and d['attributes'].get('contactPhone'):c=d['attributes'];break
    at={'contactFirstName':c['contactFirstName'],'contactLastName':c['contactLastName'],'contactPhone':c['contactPhone'],'contactEmail':c['contactEmail'],'demoAccountRequired':False,'notes':M.NOTES}
    d=call('GET',f'/v1/appStoreVersions/{vid}/appStoreReviewDetail').get('data')
    if d:r=call('PATCH',f"/v1/appStoreReviewDetails/{d['id']}",{'data':{'type':'appStoreReviewDetails','id':d['id'],'attributes':at}})
    else:r=call('POST','/v1/appStoreReviewDetails',{'data':{'type':'appStoreReviewDetails','attributes':at,'relationships':{'appStoreVersion':{'data':{'type':'appStoreVersions','id':vid}}}}})
    print('review detail','ok' if r.get('data') else 'err',c['contactFirstName'],c['contactEmail'])
    # ekran görüntüleri
    SRC={'tr':'tr','en-US':'en','en-GB':'en','es-MX':'en'}
    for L in call('GET',f'/v1/appStoreVersions/{vid}/appStoreVersionLocalizations')['data']:
        loc=L['attributes']['locale'];src=SRC.get(loc)
        if not src:continue
        sets={s['attributes']['screenshotDisplayType']:s for s in call('GET',f"/v1/appStoreVersionLocalizations/{L['id']}/appScreenshotSets")['data']}
        kind='APP_IPHONE_67'
        sid=sets[kind]['id'] if kind in sets else call('POST','/v1/appScreenshotSets',{'data':{'type':'appScreenshotSets','attributes':{'screenshotDisplayType':kind},'relationships':{'appStoreVersionLocalization':{'data':{'type':'appStoreVersionLocalizations','id':L['id']}}}}})['data']['id']
        old=call('GET',f'/v1/appScreenshotSets/{sid}/appScreenshots',params={'limit':50})['data']
        want=[hashlib.md5(open(f,'rb').read()).hexdigest() for f in sorted(glob.glob(f'store/screenshots/{src}/iphone_*.png'))]
        if [x['attributes'].get('sourceFileChecksum') for x in old]==want and all((x['attributes'].get('assetDeliveryState') or {}).get('state')=='COMPLETE' for x in old):print('screenshots already ok',loc);continue
        for sh in old:call('DELETE',f"/v1/appScreenshots/{sh['id']}")
        for f in sorted(glob.glob(f'store/screenshots/{src}/iphone_*.png')):
            data=open(f,'rb').read();fn=os.path.basename(f)
            x=call('POST','/v1/appScreenshots',{'data':{'type':'appScreenshots','attributes':{'fileName':fn,'fileSize':len(data)},'relationships':{'appScreenshotSet':{'data':{'type':'appScreenshotSets','id':sid}}}}}).get('data')
            if not x:continue
            for op in x['attributes'].get('uploadOperations',[]):requests.request(op['method'],op['url'],headers={h['name']:h['value'] for h in op.get('requestHeaders',[])},data=data[op['offset']:op['offset']+op['length']])
            call('PATCH',f"/v1/appScreenshots/{x['id']}",{'data':{'type':'appScreenshots','id':x['id'],'attributes':{'uploaded':True,'sourceFileChecksum':hashlib.md5(data).hexdigest()}}})
            print('uploaded',loc,fn)
    time.sleep(40)
    for L in call('GET',f'/v1/appStoreVersions/{vid}/appStoreVersionLocalizations')['data']:
        for s in call('GET',f"/v1/appStoreVersionLocalizations/{L['id']}/appScreenshotSets")['data']:
            sts=[(sh['attributes'].get('assetDeliveryState') or {}).get('state') for sh in call('GET',f"/v1/appScreenshotSets/{s['id']}/appScreenshots",params={'limit':50})['data']]
            print('final',L['attributes']['locale'],s['attributes']['screenshotDisplayType'],{k:sts.count(k) for k in set(sts)})
if cmd=='submit':
    subs=call('GET','/v1/reviewSubmissions',params={'filter[app]':aid,'filter[state]':'READY_FOR_REVIEW'}).get('data',[])
    if not subs:print('taslak gönderim yok');sys.exit(1)
    sid=subs[0]['id'];print('items',json.dumps(call('GET',f'/v1/reviewSubmissions/{sid}/items').get('data',[]))[:600])
    r=call('PATCH',f'/v1/reviewSubmissions/{sid}',{'data':{'type':'reviewSubmissions','id':sid,'attributes':{'submitted':True}}})
    print('GÖNDERİLDİ',json.dumps(r.get('data',{}).get('attributes',{})))
if cmd=='durum':
    for L in call('GET',f'/v1/appStoreVersions/{vid}/appStoreVersionLocalizations')['data']:print('loc',L['attributes']['locale'],len(L['attributes'].get('description') or ''))
    print('build',call('GET',f'/v1/appStoreVersions/{vid}/build').get('data'))
    for s in call('GET','/v1/reviewSubmissions',params={'filter[app]':aid,'limit':5})['data']:print('submission',s['id'],s['attributes'].get('state'))
