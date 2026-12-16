// Turns raw captures (store/raw) into captioned App Store screenshots (store/screenshots).
// Usage: node scripts/store-frame.js   (run scripts/store-shots.js first)
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
const ROOT = path.resolve(__dirname, '..');
// 1.24 (3D): ilk üç kare yeni 3D tekrarlar (store/raw/<dil>/<cihaz>_h*.png, /tmp/shots/hero.py ile üretildi)
const KEYS = ['h1_temas', 'h2_dusus', 'k2_incident', 'h3_hava', 'k3_var', 'k4_cine', 'k5_line', 'k1_live', 'k8_duel', 'k6_tree'];
const CAPS0 = {
  tr: [["Hakem [sensin]", "Canlı 3D maç, yeni skor tabelası ve saha tansiyonu"], ["Penaltı mı, [değil mi?]", "Tekrarı izle, olguları oku, kararı ver"], ["VAR seni [çağırıyor]", "Monitöre git: kararı onayla ya da değiştir"], ["Kartın [sahneye çıksın]", "Sarı, kırmızı ve penaltı anları tam ekran"], ["Ofsayt çizgisini [sen çek]", "Milim milim ölç; kol ofsayta dahil değil"], ["Hakemini [geliştir]", "Göz, kondisyon, otorite, iletişim: 20 yetenek"], ["Basın [seni bekliyor]", "Her cevap itibarını ve kurulun güvenini etkiler"], ["Arkadaşına [meydan oku]", "Aynı 5 pozisyon, 4 saniye: kim daha iyi hakem?"], ["Sezon kartı ve [başarımlar]", "Her 30 günde yeni ödüller ve özel formalar"], ["Amatörden [dünya finaline]", "Derbi haftaları, 3 Saniye, VAR odası ve hakem dolabı"]],
  en: [["You are [the referee]", "Live 3D football, new scoreboards and match temperature"], ["Penalty [or not?]", "Watch the replay, read the facts, make the call"], ["VAR is [calling you]", "Go to the monitor: confirm or change your decision"], ["Your cards take [centre stage]", "Yellow, red and penalty moments in full screen"], ["Draw the [offside line]", "Measure to the centimetre; arms don’t count"], ["Grow [your referee]", "Eye, fitness, authority, communication: 20 skills"], ["The press [is waiting]", "Every answer shapes your reputation and the board’s trust"], ["Challenge [a friend]", "Same 5 incidents, 4 seconds: who’s the better ref?"], ["Season pass & [achievements]", "New rewards every 30 days and exclusive kits"], ["From amateur to [the world final]", "Derby weeks, 3 Seconds, VAR room and the referee locker"]],
  de: [["Du bist [der Schiri]", "Live-3D-Fußball, neue Anzeigetafeln und Spielhitze"], ["Elfmeter [oder nicht?]", "Wiederholung ansehen, Fakten lesen, entscheiden"], ["Der VAR [ruft dich]", "Zum Monitor: Entscheidung bestätigen oder ändern"], ["Karten [im Rampenlicht]", "Gelb, Rot und Elfmeter im Vollbild"], ["Zieh die [Abseitslinie]", "Zentimetergenau messen; Arme zählen nicht"], ["Entwickle [deinen Schiri]", "Auge, Fitness, Autorität, Kommunikation: 20 Talente"], ["Die Presse [wartet]", "Jede Antwort prägt dein Ansehen und das Vertrauen der Kommission"], ["Fordere [Freunde heraus]", "Dieselben 5 Szenen, 4 Sekunden: wer pfeift besser?"], ["Saisonpass & [Erfolge]", "Alle 30 Tage neue Belohnungen und exklusive Trikots"], ["Vom Amateur [zum WM-Finale]", "Derby-Wochen, 3 Sekunden, VAR-Raum und Schiri-Spind"]],
  es: [["El árbitro [eres tú]", "Fútbol 3D en vivo, nuevos marcadores y tensión del partido"], ["¿Penalti [o no?]", "Mira la repetición, lee los hechos y decide"], ["El VAR [te llama]", "Ve al monitor: confirma o cambia tu decisión"], ["Tus tarjetas, [en primer plano]", "Amarillas, rojas y penaltis a pantalla completa"], ["Traza la línea [del fuera de juego]", "Mide al centímetro; los brazos no cuentan"], ["Mejora [a tu árbitro]", "Vista, físico, autoridad, comunicación: 20 habilidades"], ["La prensa [te espera]", "Cada respuesta afecta a tu reputación y a la confianza del comité"], ["Reta [a un amigo]", "Las mismas 5 jugadas, 4 segundos: ¿quién arbitra mejor?"], ["Pase y [logros]", "Premios nuevos cada 30 días y equipaciones exclusivas"], ["De amateur [a la final mundial]", "Semanas de derbi, 3 Segundos, sala VAR y vestuario"]],
};
const H3D = {
  tr: [["Her teması [3D gör]", "Yeni Temas kamerası: en ince dokunuş yerden, ağır çekimde"], ["Faul mü, [rol mü?]", "Gerçekçi düşüşler: kim gerçekten düştü, kim kendini attı?"], ["Havada [dirsek!]", "Hava topu, çekme, itme: kartın rengini sen seç"]],
  en: [["See every contact [in 3D]", "New contact camera: the slightest touch, low and in slow motion"], ["Foul [or dive?]", "Realistic falls: who was fouled and who threw himself down?"], ["Elbow [in the air!]", "Aerial duels, holding, pushing: you pick the card"]],
  de: [["Jeder Kontakt [in 3D]", "Neue Kontakt-Kamera: jede Berührung bodennah in Zeitlupe"], ["Foul [oder Schwalbe?]", "Echte Stürze: wer wurde gefoult, wer hat sich fallen lassen?"], ["Ellbogen [in der Luft!]", "Kopfballduelle, Halten, Stoßen: du wählst die Karte"]],
  es: [["Cada contacto [en 3D]", "Nueva cámara de contacto: el mínimo roce, a ras de suelo y a cámara lenta"], ["¿Falta [o piscinazo?]", "Caídas realistas: ¿quién recibió la falta y quién se tiró?"], ["¡Codazo [en el aire!]", "Duelos aéreos, agarrones y empujones: tú eliges la tarjeta"]],
};
const CAPS = Object.fromEntries(Object.entries(CAPS0).map(([l, c]) => [l, [H3D[l][0], H3D[l][1], c[1], H3D[l][2], c[2], c[3], c[4], c[0], c[7], c[5]]]));
const DEV = { iphone: { w: 1290, h: 2796, scale: .9, top: 560, title: 128, sub: 46 }, ipad: { w: 2048, h: 2732, scale: .86, top: 520, title: 136, sub: 48 } };
// her görselin kendi renk teması: [üst, alt, vurgu]
const THEME = [['#0e5a2c','#02100a','#f6c62b'],['#7a1020','#14030a','#ffd84a'],['#123a7a','#050b1c','#f6c62b'],['#5a2aa8','#12052e','#ff8ae0'],['#0d4a72','#03101c','#6fd8ff'],['#6b4a08','#140d02','#ffd84a'],['#0d5c47','#03130e','#4ff0b0'],['#1d2b3a','#05080c','#f6c62b'],['#1f5222','#040f05','#b6f24a'],['#2a3550','#070a12','#f6c62b']];
const NEW = { 0: 1, 1: 1, 3: 1 };
const NEWW = { tr: 'YENİ', en: 'NEW', de: 'NEU', es: 'NUEVO' };
const FONT = 'file://' + path.join(ROOT, 'www', 'fonts');
const hl = (t, c) => t.replace(/\[(.+?)\]/g, `<em style="color:${c}">$1</em>`);
const card = (x, y, w, rot, col, blur) => `<i class="cd" style="left:${x}px;top:${y}px;width:${w}px;height:${w * 1.42}px;background:${col};transform:rotate(${rot}deg);filter:blur(${blur || 0}px)"></i>`;
(async () => {
  const b = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME, args: ['--no-sandbox'] } : {});
  for (const lang of (process.env.LANGS ? process.env.LANGS.split(',') : Object.keys(CAPS))) for (const [dev, D] of Object.entries(DEV)) {
    const RAW = path.join(ROOT, 'store', 'raw', lang); const OUT = path.join(ROOT, 'store', 'screenshots', lang); fs.mkdirSync(OUT, { recursive: true });
    if (!fs.existsSync(RAW)) continue;
    const p = await b.newPage({ viewport: { width: D.w, height: D.h }, deviceScaleFactor: 1 });
    for (const [i, key] of KEYS.entries()) { const [title, sub] = CAPS[lang][i];
      const img = path.join(RAW, `${dev}_${key}.png`); if (!fs.existsSync(img)) { console.log('missing', img); continue; }
      const iw = Math.round(D.w * D.scale);
      const [c1, c2, ac] = THEME[i]; const W = D.w, H = D.h;
      const deco = card(W * .905, -W * .02, W * .075, 18, 'linear-gradient(160deg,#ffe36b,#f2b705)') + card(-W * .02, D.top * .62, W * .06, -20, 'linear-gradient(160deg,#ff5a5a,#c8102e)') + card(W * .93, D.top * 1.9, W * .05, 24, 'linear-gradient(160deg,#ffe36b,#f2b705)', 3);
      const html = path.join(OUT, '_frame.html'); fs.writeFileSync(html, `<!doctype html><html lang="${lang}"><head><meta charset="utf-8"><style>
        @font-face{font-family:Archivo;src:url(${FONT}/archivo-latin-ext-wdth-normal.woff2) format("woff2");font-weight:100 900;font-stretch:62% 125%;unicode-range:U+0100-02BA,U+1E00-1E9F}
        @font-face{font-family:Archivo;src:url(${FONT}/archivo-latin-wdth-normal.woff2) format("woff2");font-weight:100 900;font-stretch:62% 125%;unicode-range:U+0000-00FF,U+0131,U+2000-206F}
        *{margin:0;box-sizing:border-box}
        body{width:${W}px;height:${H}px;overflow:hidden;position:relative;color:#fff;font-family:Archivo,sans-serif;
          background:radial-gradient(${W * .9}px ${H * .35}px at 18% 4%,${c1} 0%,transparent 70%),radial-gradient(${W * .8}px ${H * .4}px at 95% 60%,${c1}99 0%,transparent 70%),linear-gradient(170deg,${c1} 0%,${c2} 55%,${c2} 100%)}
        body::before{content:'';position:absolute;inset:0;background:repeating-linear-gradient(115deg,rgba(255,255,255,.035) 0 ${W * .06}px,transparent ${W * .06}px ${W * .12}px)}
        body::after{content:'';position:absolute;left:50%;top:${D.top * .35}px;width:${W * 1.1}px;height:${W * 1.1}px;transform:translateX(-50%);background:radial-gradient(circle,${ac}33 0%,transparent 60%)}
        .cd{position:absolute;z-index:1;border-radius:${W * .012}px;box-shadow:0 ${W * .02}px ${W * .04}px rgba(0,0,0,.45),inset 0 0 0 3px rgba(255,255,255,.25)}
        .cap{position:absolute;z-index:2;left:0;right:0;top:0;height:${D.top}px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 ${W * .09}px;gap:${D.sub * .45}px}
        .k{font-stretch:66%;font-weight:850;font-size:${D.sub * 1.05}px;letter-spacing:.02em;color:#fff;opacity:.92;position:relative;padding-right:.5em;display:flex;align-items:center;gap:.6em}
        .k i{position:absolute;right:0;top:.08em;width:.3em;height:.42em;border-radius:.04em;background:${ac};transform:rotate(12deg)}
        .nw{font-style:normal;font-stretch:80%;font-weight:900;font-size:${D.sub * .78}px;letter-spacing:.08em;background:${ac};color:#111;padding:.18em .6em;border-radius:.5em;margin-right:.3em}
        h1{font-stretch:68%;font-weight:900;font-size:${D.title * 1.12}px;line-height:.92;letter-spacing:-.015em;text-transform:uppercase;text-shadow:0 6px 30px rgba(0,0,0,.45)}
        h1 em{font-style:normal}
        p{font-size:${D.sub}px;font-weight:600;color:rgba(255,255,255,.82);line-height:1.25;max-width:${W * .84}px}
        .ph{position:absolute;z-index:3;left:50%;top:${D.top + 10}px;width:${iw}px;transform:translateX(-50%);border-radius:${dev === 'iphone' ? 72 : 44}px;overflow:hidden;
          box-shadow:0 0 0 ${dev === 'iphone' ? 16 : 13}px #0b0d10,0 0 0 ${dev === 'iphone' ? 19 : 16}px rgba(255,255,255,.22),0 ${W * .05}px ${W * .1}px rgba(0,0,0,.6),0 0 ${W * .12}px ${ac}44}
        .ph img{display:block;width:100%}
      </style></head><body>${deco}<div class="cap"><span class="k">${NEW[i] ? `<em class="nw">${NEWW[lang]}</em>` : ''}Refmania<i></i></span><h1>${hl(title, ac)}</h1><p>${sub}</p></div><div class="ph"><img src="file://${img}"></div></body></html>`); await p.goto('file://' + html, { waitUntil: 'load' });
      await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150); const ov = await p.evaluate(() => { const c = document.querySelector('.cap'); const r = [...c.children].reduce((a, e) => a + e.getBoundingClientRect().height, 0); return r > c.getBoundingClientRect().height - 20; }); if (ov) console.log('TAŞMA', lang, dev, i + 1);
      const out = path.join(OUT, `${dev}_${i + 1}.png`); await p.screenshot({ path: out }); console.log(out);
    }
    await p.close();
  }
  for (const l of Object.keys(CAPS)) fs.rmSync(path.join(ROOT, 'store', 'screenshots', l, '_frame.html'), { force: true });
  await b.close();
})();
