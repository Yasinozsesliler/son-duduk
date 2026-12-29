# App Store uygulama içi etkinliği (In-App Event): oluştur, yerelleştir, görselleri yükle.
# python3 scripts/asc_event.py   (incelemeye gönderme asc.py submit içinde, sürümle birlikte)
import os, sys, time, json, hashlib, jwt, requests
KID=os.environ['ASC_KEY_ID']; ISS=os.environ['ASC_ISSUER_ID']; KEY=open(os.environ['ASC_KEY_PATH']).read()
API='https://api.appstoreconnect.apple.com/v1'
def tok(): return jwt.encode({'iss':ISS,'iat':int(time.time()),'exp':int(time.time())+1100,'aud':'appstoreconnect-v1'},KEY,algorithm='ES256',headers={'kid':KID,'typ':'JWT'})
def call(m,path,body=None,params=None):
    r=requests.request(m,API+path,headers={'Authorization':'Bearer '+tok(),'Content-Type':'application/json'},json=body,params=params)
    if r.status_code>=400: print('HTTP',r.status_code,m,path,r.text[:1500])
    return r.json() if r.text else {}
REF='3 Saniye Meydan Okumasi 2026-12'
EV={'badge':'CHALLENGE','priority':'HIGH','purpose':'APPROPRIATE_FOR_ALL_USERS','primaryLocale':'tr',
    'publishStart':'2026-12-04T09:00:00Z','eventStart':'2026-12-05T06:00:00Z','eventEnd':'2027-01-04T20:00:00Z'}
LOC={
 'tr':('3 Saniye Meydan Okuması','Her gün 3 pozisyon, karar için 3 saniye','Herkes aynı 3 pozisyonu görüyor. Görüntü temas anında donuyor: 3 saniyede karar ver, skorunu paylaş, serini koru.'),
 'en-US':('3 Seconds Challenge','3 incidents a day, 3 seconds to decide','Everyone gets the same 3 incidents. The replay freezes on contact: decide in 3 seconds and share your score.'),
 'en-GB':('3 Seconds Challenge','3 incidents a day, 3 seconds to decide','Everyone gets the same 3 incidents. The replay freezes on contact: decide in 3 seconds and share your score.'),
 'de-DE':('3-Sekunden-Challenge','Täglich 3 Szenen, 3 Sekunden zum Entscheiden','Alle sehen dieselben 3 Szenen. Das Bild friert beim Kontakt ein: Entscheide in 3 Sekunden und teile dein Ergebnis.'),
 'es-ES':('Reto 3 Segundos','3 jugadas al día, 3 segundos para decidir','Todos ven las mismas 3 jugadas. La imagen se congela en el contacto: decide en 3 segundos y comparte tu resultado.'),
 'es-MX':('Reto 3 Segundos','3 jugadas al día, 3 segundos para decidir','Todos ven las mismas 3 jugadas. La imagen se congela en el contacto: decide en 3 segundos y comparte tu resultado.')}
IMG={'EVENT_CARD':'store/event/event_card.png','EVENT_DETAILS_PAGE':'store/event/event_details.png'}
DEEP='refmania://3saniye'
if os.environ.get('EVENT_CFG')=='haftalik':
    REF='Haftanin Tartismasi 2027-01'; DEEP='refmania://haftalik'
    EV={'badge':'CHALLENGE','priority':'HIGH','purpose':'APPROPRIATE_FOR_ALL_USERS','primaryLocale':'tr',
        'publishStart':'2026-12-28T09:00:00Z','eventStart':'2027-01-04T06:00:00Z','eventEnd':'2027-01-31T20:00:00Z'}
    LOC={
     'tr':('Haftanın Tartışması','Her hafta en çok tartışılan 5 pozisyon','Her pazartesi yeni paket: herkes aynı 5 pozisyonu oynar. Kararını ver, skorunu paylaş, haftalık serini koru.'),
     'en-US':('Debate of the Week','The 5 most debated calls, every week','A new pack every Monday: everyone plays the same 5 incidents. Make your call, share your score, keep your streak.'),
     'en-GB':('Debate of the Week','The 5 most debated calls, every week','A new pack every Monday: everyone plays the same 5 incidents. Make your call, share your score, keep your streak.'),
     'de-DE':('Diskussion der Woche','Jede Woche die 5 strittigsten Szenen','Jeden Montag ein neues Paket: Alle spielen dieselben 5 Szenen. Entscheide, teile dein Ergebnis, halte die Serie.'),
     'es-ES':('Polémica de la Semana','Las 5 jugadas más polémicas, cada semana','Cada lunes un pack nuevo: todos juegan las mismas 5 jugadas. Decide, comparte tu puntuación y mantén la racha.'),
     'es-MX':('Polémica de la Semana','Las 5 jugadas más polémicas, cada semana','Cada lunes un pack nuevo: todos juegan las mismas 5 jugadas. Decide, comparte tu puntuación y mantén la racha.')}
    IMG={'EVENT_CARD':'store/event/haftalik_card.png','EVENT_DETAILS_PAGE':'store/event/haftalik_details.png'}

if os.environ.get('EVENT_CFG')=='altin':
    REF='Altin Duduk Yarisi 2026-12'; DEEP='refmania://altinduduk'
    EV={'badge':'COMPETITION','priority':'HIGH','purpose':'APPROPRIATE_FOR_ALL_USERS','primaryLocale':'tr',
        'publishStart':'2026-12-18T09:00:00Z','eventStart':'2026-12-19T06:00:00Z','eventEnd':'2027-01-18T20:00:00Z'}
    LOC={
     'tr':('Altın Düdük Yarışı','Rakibini geç, sezonun en iyi hakemi ol','Her sezon bir rakip hakem seni bekliyor. Ortalamada onu geç, ligi zirvede bitir ve Altın Düdük’ü kazan.'),
     'en-US':('Golden Whistle Race','Beat your rival, be the season’s best ref','Every season a rival referee awaits. Beat their average, finish top of the league and win the Golden Whistle.'),
     'en-GB':('Golden Whistle Race','Beat your rival, be the season’s best ref','Every season a rival referee awaits. Beat their average, finish top of the league and win the Golden Whistle.'),
     'de-DE':('Rennen um die Goldene Pfeife','Schlag deinen Rivalen, werde bester Schiri','Jede Saison wartet ein Rivale. Übertriff seinen Schnitt, werde Erster der Liga und hol die Goldene Pfeife.'),
     'es-ES':('Carrera al Silbato de Oro','Supera a tu rival, sé el mejor árbitro','Cada temporada te espera un árbitro rival. Supera su media, termina líder y gana el Silbato de Oro.'),
     'es-MX':('Carrera al Silbato de Oro','Supera a tu rival, sé el mejor árbitro','Cada temporada te espera un árbitro rival. Supera su media, termina líder y gana el Silbato de Oro.')}
    IMG={'EVENT_CARD':'store/event/altin_card.png','EVENT_DETAILS_PAGE':'store/event/altin_details.png'}

if os.environ.get('EVENT_CFG')=='yeni':
    REF='Yeni Grafikler 1.32'; DEEP='refmania://yeni'
    EV={'badge':'MAJOR_UPDATE','priority':'HIGH','purpose':'APPROPRIATE_FOR_ALL_USERS','primaryLocale':'tr',
        'publishStart':'2026-12-30T09:00:00Z','eventStart':'2026-12-31T06:00:00Z','eventEnd':'2027-01-30T20:00:00Z'}
    _tr=('Yepyeni 3D Grafikler','Gerçekçi oyuncular, dolu tribünler, yeni çim','Büyük güncelleme: yeni oyuncu modelleri, taraftarla dolu tribünler ve yenilenen karar ekranı. Düdük sende!')
    _en=('All-New 3D Graphics','Realistic players, packed stands, fresh pitch','Big update: new player models, stands packed with fans and a redesigned decision screen. The whistle is yours!')
    _de=('Brandneue 3D-Grafik','Echte Spieler, volle Tribünen, neuer Rasen','Großes Update: neue Spielermodelle, volle Tribünen und ein neuer Entscheidungsbildschirm. Du hast die Pfeife!')
    _es=('Nuevos gráficos 3D','Jugadores realistas, gradas llenas, césped nuevo','Gran actualización: nuevos jugadores, gradas llenas de aficionados y nueva pantalla de decisión. ¡Tú pitas!')
    LOC={'tr':_tr,'en-US':_en,'en-GB':_en,'de-DE':_de,'es-ES':_es,'es-MX':_es}
    IMG={'EVENT_CARD':'store/event/yeni_card.png','EVENT_DETAILS_PAGE':'store/event/yeni_details.png'}

for l,(n,s_,d) in LOC.items(): assert len(n)<=30 and len(s_)<=50 and len(d)<=120,(l,len(n),len(s_),len(d))
aid=call('GET','/apps',params={'filter[bundleId]':'com.sonduduk.hakem'})['data'][0]['id']
evs=call('GET',f'/apps/{aid}/appEvents',params={'limit':50}).get('data',[])
for e in evs: print('event',e['id'],e['attributes'].get('referenceName'),e['attributes'].get('eventState'))
ev=[e for e in evs if e['attributes'].get('referenceName')==REF]
if os.environ.get('EVENT_REMOVE')=='remove':
    for e in evs:
        if e['attributes'].get('referenceName')==REF: continue
        r=requests.delete(API+f"/appEvents/{e['id']}",headers={'Authorization':'Bearer '+tok()})
        print('delete',e['attributes'].get('referenceName'),e['attributes'].get('eventState'),r.status_code,r.text[:400])
terr=[t['id'] for t in call('GET','/territories',params={'limit':200}).get('data',[])]
print('territories',len(terr))
sched=[{'territories':terr,'publishStart':EV['publishStart'],'eventStart':EV['eventStart'],'eventEnd':EV['eventEnd']}]
attrs={'purchaseRequirement':'NO_COST_ASSOCIATED',**({'deepLink':DEEP} if DEEP else {}),'referenceName':REF,'badge':EV['badge'],'priority':EV['priority'],'purpose':EV['purpose'],'primaryLocale':EV['primaryLocale'],'territorySchedules':sched}
if ev:
    eid=ev[0]['id']; print('exists',eid,ev[0]['attributes'].get('eventState'))
    call('PATCH',f'/appEvents/{eid}',{'data':{'type':'appEvents','id':eid,'attributes':{**({'deepLink':DEEP} if DEEP else {}),'purchaseRequirement':'NO_COST_ASSOCIATED'}}})
else:
    r=call('POST','/appEvents',{'data':{'type':'appEvents','attributes':attrs,'relationships':{'app':{'data':{'type':'apps','id':aid}}}}})
    if 'data' not in r:
        a2=dict(attrs); a2['purchaseRequirement']='NO_COST_ASSOCIATED'
        r=call('POST','/appEvents',{'data':{'type':'appEvents','attributes':a2,'relationships':{'app':{'data':{'type':'apps','id':aid}}}}})
    eid=r['data']['id']; print('created',eid)
locs={L['attributes']['locale']:L for L in call('GET',f'/appEvents/{eid}/localizations',params={'limit':50}).get('data',[])}
for l,(n,s,d) in LOC.items():
    a={'name':n,'shortDescription':s,'longDescription':d}
    if l in locs: call('PATCH',f"/appEventLocalizations/{locs[l]['id']}",{'data':{'type':'appEventLocalizations','id':locs[l]['id'],'attributes':a}}); lid=locs[l]['id']
    else:
        r=call('POST','/appEventLocalizations',{'data':{'type':'appEventLocalizations','attributes':dict(a,locale=l),'relationships':{'appEvent':{'data':{'type':'appEvents','id':eid}}}}})
        if 'data' not in r: continue
        lid=r['data']['id']
    have=[]
    for x in call('GET',f'/appEventLocalizations/{lid}/appEventScreenshots').get('data',[]):
        st=(x['attributes'].get('assetDeliveryState') or {}).get('state')
        if st in ('COMPLETE','UPLOAD_COMPLETE'): have.append(x['attributes'].get('appEventAssetType'))
        else: call('DELETE',f"/appEventScreenshots/{x['id']}"); print('removed stale',l,x['attributes'].get('appEventAssetType'),st)
    for kind,path in IMG.items():
        if kind in have: continue
        data=open(path,'rb').read()
        r=call('POST','/appEventScreenshots',{'data':{'type':'appEventScreenshots','attributes':{'fileName':os.path.basename(path),'fileSize':len(data),'appEventAssetType':kind},'relationships':{'appEventLocalization':{'data':{'type':'appEventLocalizations','id':lid}}}}})
        if 'data' not in r: continue
        sid=r['data']['id']
        for op in r['data']['attributes'].get('uploadOperations',[]):
            chunk=data[op['offset']:op['offset']+op['length']]
            requests.request(op['method'],op['url'],headers={h['name']:h['value'] for h in op.get('requestHeaders',[])},data=chunk)
        call('PATCH',f'/appEventScreenshots/{sid}',{'data':{'type':'appEventScreenshots','id':sid,'attributes':{'uploaded':True}}})
        print('uploaded',l,kind)
time.sleep(25)
for L in call('GET',f'/appEvents/{eid}/localizations',params={'limit':50}).get('data',[]):
    for x in call('GET',f"/appEventLocalizations/{L['id']}/appEventScreenshots").get('data',[]): print('asset',L['attributes']['locale'],x['attributes'].get('appEventAssetType'),(x['attributes'].get('assetDeliveryState') or {}).get('state'))
e=call('GET',f'/appEvents/{eid}')['data']; print('state',e['attributes'].get('eventState'))

# etkinliği tek başına incelemeye gönder (sürüm incelemesi sürerken de denenir)
if os.environ.get('EVENT_SUBMIT')=='1':
    subs=call('GET','/reviewSubmissions',params={'filter[app]':aid,'filter[platform]':'IOS','limit':20}).get('data',[])
    for x in subs: print('submission',x['id'],x['attributes'].get('state'))
    open_=[x for x in subs if x['attributes'].get('state')=='READY_FOR_REVIEW']
    sid=open_[0]['id'] if open_ else call('POST','/reviewSubmissions',{'data':{'type':'reviewSubmissions','attributes':{'platform':'IOS'},'relationships':{'app':{'data':{'type':'apps','id':aid}}}}}).get('data',{}).get('id')
    print('sid',sid)
    if sid:
        r=call('POST','/reviewSubmissionItems',{'data':{'type':'reviewSubmissionItems','relationships':{'reviewSubmission':{'data':{'type':'reviewSubmissions','id':sid}},'appEvent':{'data':{'type':'appEvents','id':eid}}}}})
        print('item',json.dumps(r)[:600])
        r=call('PATCH',f'/reviewSubmissions/{sid}',{'data':{'type':'reviewSubmissions','id':sid,'attributes':{'submitted':True}}})
        print('submitted',json.dumps(r.get('data',{}).get('attributes',{}))[:300])
