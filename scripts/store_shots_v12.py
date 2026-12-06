#!/usr/bin/env python3
"""1.11 mağaza görüntüleri (ham): yeni özellikleri gösteren 10 kare.
Kullanım: python3 scripts/store_shots_v12.py   (npm run build sonrası)
Çıktı: store/raw/<dil>/<cihaz>_<anahtar>.png  ->  node scripts/store-frame.js
"""
import asyncio, os, sys
from playwright.async_api import async_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS=(os.environ.get('LANGS') or 'tr,en,de,es').split(',')
DEVS=[('iphone',{'width':390,'height':844},3),('ipad',{'width':1032,'height':1376},2)]
SETUP="""(()=>{ const m=document.querySelector('#modal'); if(m&&!m.hidden){ m.hidden=true; m.innerHTML=''; FIRST_W=false; } render(); })()"""
CLOSE="(()=>{ try{ replayStop(); stopTimer(); }catch(e){} const m=document.querySelector('#modal'); m.hidden=true; m.innerHTML=''; m.classList.remove('incfx','varfx'); if(M) M.modal=false; document.querySelectorAll('.ln-ov,.cer,#toasts,.toast').forEach(e=>e.remove()); })()"
CLEAN="document.querySelectorAll('#toast>*,.radio,.cburst,.sale-b,#banner,.banner').forEach(e=>e.remove())"
async def run(b,lang,dev,vp,dpr):
    out=os.path.join(ROOT,'store','raw',lang); os.makedirs(out,exist_ok=True)
    ctx=await b.new_context(viewport=vp,device_scale_factor=dpr,is_mobile=True,has_touch=True)
    await ctx.add_init_script(f"try{{localStorage.setItem('sonduduk_lang','{lang}')}}catch(e){{}}")
    pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    ev=pg.evaluate; W=pg.wait_for_timeout
    async def shot(k): await ev(CLEAN); await W(120); await pg.screenshot(path=os.path.join(out,f'{dev}_{k}.png')); print(lang,dev,k)
    await pg.goto('file://'+os.path.join(ROOT,'www','index.html' if lang=='tr' else lang+'.html')); await W(800)
    await pg.click('[data-new="1"]'); await pg.click('#wQuick'); await W(3600); await ev(SETUP); await W(300)
    await ev("S.v12=S.v12||{}; S.v12.sp=5; ['goz1','goz2','goz3','kon1','kon2','oto1','ile1','ile2','ile3'].forEach(k=>{ v12S().tree[k]=1; }); Object.assign(v12S().c,{m:42,ok:180,clean:16,bestStreak:7,r9:11,big:6,bigClean:3,adv:16,ofs:31,dive:5,newT:15,reds:15,var:25,press:10,seffaf3:3,dosHit:10,duel:10,duelWin:5,cetvel:5,cer:1}); passXP(1750,null,true); v12AchCheck(); render()")
    await W(600); await ev("v12S().sp=5; v12S().pass.xp=1460; v12S().passSeen=1; v12S().duSeen=1; window.confettiBurst=()=>{}; window.toast=()=>{}; render()")
    # canlı maç
    await ev("document.querySelector('[data-play]').click()"); await W(1200)
    for i in range(4):
        if await pg.query_selector('#bKick'): break
        bs=await pg.query_selector_all('#modal .btn.primary')
        if bs: await bs[-1].click(); await W(900)
    await pg.click('#bKick'); await W(2600)
    await ev("M.score=[1,0]; M.min=63; M.temp=58; updateBoard(); tensUpdate&&tensUpdate(); window.scrollTo(0,0); document.querySelectorAll('#overlay,.ov-in').forEach(e=>e.scrollTop=0)")
    await W(500); await shot('k1_live')
    await ev("clearInterval(LOOP); M.queue=[]; M.schedule=[]; M.fx.vr=true"); await W(2500); await ev(CLOSE)
    # pozisyon
    await ev("window.__i=(()=>{ let i; for(let k=0;k<20;k++){ const c=ctxFor(M,0); i=GEN.penalti_temas(c); if(i.sx.kind==='faul') break; } i.minute=M.minLabel(); i.posQ='best'; return i; })(); incidentMain(window.__i)")
    await W(2400); await shot('k2_incident')
    # VAR monitörü
    await ev("stopTimer(); const i=window.__i; ofrUI(i,{d:'devam',c:'yok'},'yanlis',a=>{})"); await W(3400); await shot('k3_var')
    await ev(CLOSE); await W(500)
    # kırmızı kart sahnesi
    await ev("M._cineY=0; showCardFx(true,false,'4 · '+squad(M.H).pl[3].name,M.H.name)"); await W(1300); await shot('k4_cine'); await W(2500)
    # ofsayt çizgisi
    await ev("window.__o=(()=>{ let i; for(let k=0;k<60;k++){ const c=ctxFor(M,0); i=GEN.ofsayt_gol(c); if(i.sx.posKey==='on30') break; } i.minute=M.minLabel(); i.posQ='best'; return i; })(); incidentMain(window.__o)"); await W(1200)
    await pg.click('#bLine'); await W(500)
    g=await ev("lnSetup(window.__o)"); svg=await pg.query_selector('#lnSvg'); bb=await svg.bounding_box()
    y=lambda m: bb['y']+(380*.52+m*95)/380*bb['height']
    await pg.mouse.click(bb['x']+bb['width']/2,y(g['dLine'])); await W(200); await pg.click('#lnOk'); await W(200)
    await pg.mouse.click(bb['x']+bb['width']/2,y(g['aLine'])); await W(200); await pg.click('#lnOk'); await W(500); await shot('k5_line')
    await ev(CLOSE); await W(300)
    # yetenek ağacı
    await ev("treeOpen()"); await W(600); await shot('k6_tree'); await ev("modalX()")
    # basın toplantısı
    await ev("pressOpen({pressCtx:{errs:[],reds:2,big:true,derby:true,club:null,rating:9.1,var:1,H:M.H.name,A:M.A.name}})"); await W(700); await shot('k7_press'); await ev("modalX()")
    # düello
    await ev("duStart('K7Q2X',{s:3,t:13.4,n:'Ahmet'})")
    for k in range(5):
        await pg.wait_for_selector('.bz-o:not([disabled])',timeout=20000); await W(150)
        await ev("(()=>{ const c=DU.cases[DU.i]; const b=[...document.querySelectorAll('.bz-o')].find(x=>okDec(c.inc,x.dataset.o))||document.querySelector('.bz-o'); b.click(); })()"); await W(300)
        await ev("document.querySelector('#bzNext')&&document.querySelector('#bzNext').click()"); await W(450)
    await W(900); await shot('k8_duel'); await ev("modalX()")
    # sezon kartı
    await ev("v12S().pass.xp=1460; for(let l=1;l<=12;l++){ passClaim(l,false); passClaim(l,true); } passOpen()"); await W(600); await shot('k9_pass'); await ev("modalX()")
    # merkez (yeni satır)
    await ev(CLOSE); await ev("M=null; SC=null; const o=document.querySelector('#overlay'); o.hidden=true; o.innerHTML=''; document.body.style.overflow=''; render()"); await W(500)
    await ev("const r=document.querySelector('.t-modes'); if(r) window.scrollTo(0,r.getBoundingClientRect().top+scrollY-110)"); await W(400); await shot('k10_hub')
    if errs: print('ERR',lang,dev,errs[:3])
    await ctx.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox'])
        for lang in LANGS:
            for dev,vp,dpr in DEVS:
                if os.environ.get('DEV') and os.environ['DEV']!=dev: continue
                await run(b,lang,dev,vp,dpr)
        await b.close()
asyncio.run(main())
