// Google Play için 9:16 (1080x1920) ekran görüntüleri: büyük başlık + alttan taşan telefon.
// Kullanım: node scripts/play-frame.js   (store/raw/<dil>/iphone_*.png hazır olmalı)
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
const ROOT = path.resolve(__dirname, '..');
const KEYS = ['h1_temas', 'h2_dusus', 'k2_incident', 'h3_hava', 'k3_var', 'k4_cine', 'k5_line', 'k8_duel'];
const NEW = { 0: 1 };
const NEWW = { tr: 'YENİ', en: 'NEW', de: 'NEU', es: 'NUEVO' };
const CAPS = {
  tr: [["Penaltı mı, [değil mi?]", "Futbolun en zor kararı senin elinde"], ["VAR seni [çağırıyor]", "Monitöre git, kararı onayla ya da değiştir"], ["Kırmızı kart [sende]", "Sarı, kırmızı ve penaltı anları tam ekran"], ["Ofsayt çizgisini [sen çek]", "Milim milim ölç, golü ver ya da iptal et"], ["Amatörden [dünya finaline]", "Hakemlik kariyerini adım adım büyüt"], ["Derbi ve [final geceleri]", "En sert 10 derbi ve 8 büyük final gecesi"], ["Arkadaşına [meydan oku]", "Aynı 5 pozisyon: kim daha iyi hakem?"], ["Hakemini [geliştir]", "20 yetenek: göz, kondisyon, otorite, iletişim"]],
  en: [["Penalty [or not?]", "Football’s toughest call is in your hands"], ["VAR is [calling you]", "Go to the monitor: confirm or change your call"], ["Show the [red card]", "Yellow, red and penalty moments in full screen"], ["Draw the [offside line]", "Measure to the centimetre, allow or cancel the goal"], ["From amateur to [the world final]", "Grow your refereeing career step by step"], ["Derbies & [final nights]", "The 10 fiercest derbies and 8 big final nights"], ["Challenge [a friend]", "Same 5 incidents: who’s the better ref?"], ["Grow [your referee]", "20 skills: eye, fitness, authority, communication"]],
  de: [["Elfmeter [oder nicht?]", "Die schwerste Entscheidung im Fußball liegt bei dir"], ["Der VAR [ruft dich]", "Zum Monitor: Entscheidung bestätigen oder ändern"], ["Zeig die [Rote Karte]", "Gelb, Rot und Elfmeter im Vollbild"], ["Zieh die [Abseitslinie]", "Zentimetergenau messen, Tor geben oder aberkennen"], ["Vom Amateur [zum WM-Finale]", "Bau deine Schiri-Karriere Schritt für Schritt auf"], ["Derbys & [Finalnächte]", "Die 10 heißesten Derbys und 8 große Finalnächte"], ["Fordere [Freunde heraus]", "Dieselben 5 Szenen: wer pfeift besser?"], ["Entwickle [deinen Schiri]", "20 Talente: Auge, Fitness, Autorität, Kommunikation"]],
  es: [["¿Penalti [o no?]", "La decisión más difícil del fútbol es tuya"], ["El VAR [te llama]", "Ve al monitor: confirma o cambia tu decisión"], ["Saca la [tarjeta roja]", "Amarillas, rojas y penaltis a pantalla completa"], ["Traza la línea [del fuera de juego]", "Mide al centímetro, da o anula el gol"], ["De amateur [a la final mundial]", "Haz crecer tu carrera de árbitro paso a paso"], ["Derbis y [noches de final]", "Los 10 derbis más duros y 8 grandes finales"], ["Reta [a un amigo]", "Las mismas 5 jugadas: ¿quién arbitra mejor?"], ["Mejora [a tu árbitro]", "20 habilidades: vista, físico, autoridad, comunicación"]],
};
const H3D = {
  tr: [["Yepyeni [gerçekçi 3D]", "Yeni oyuncular, dolu tribünler: her temas ağır çekimde"], ["Faul mü, [rol mü?]", "Gerçekçi düşüşler: kim gerçekten düştü, kim kendini attı?"], ["Havada [dirsek!]", "Hava topu, çekme, itme: kartın rengini sen seç"]],
  en: [["All-new [realistic 3D]", "New players, packed stands: every contact in slow motion"], ["Foul [or dive?]", "Realistic falls: who was fouled and who threw himself down?"], ["Elbow [in the air!]", "Aerial duels, holding, pushing: you pick the card"]],
  de: [["Neue [realistische 3D-Grafik]", "Neue Spieler, volle Tribünen: jeder Kontakt in Zeitlupe"], ["Foul [oder Schwalbe?]", "Echte Stürze: wer wurde gefoult, wer hat sich fallen lassen?"], ["Ellbogen [in der Luft!]", "Kopfballduelle, Halten, Stoßen: du wählst die Karte"]],
  es: [["Nuevo [3D realista]", "Nuevos jugadores, gradas llenas: cada contacto a cámara lenta"], ["¿Falta [o piscinazo?]", "Caídas realistas: ¿quién recibió la falta y quién se tiró?"], ["¡Codazo [en el aire!]", "Duelos aéreos, agarrones y empujones: tú eliges la tarjeta"]],
};
const CAPS2 = Object.fromEntries(Object.entries(CAPS).map(([l, c]) => [l, [H3D[l][0], H3D[l][1], c[0], H3D[l][2], c[1], c[2], c[3], c[6]]]));
const THEME = [['#7a1020','#14030a','#ffd84a'],['#5a2aa8','#12052e','#ff8ae0'],['#6b4a08','#140d02','#ffd84a'],['#0d5c47','#03130e','#4ff0b0'],['#123a7a','#050b1c','#f6c62b'],['#8a1a12','#160403','#ffb84a'],['#1f5222','#040f05','#b6f24a'],['#0d4a72','#03101c','#6fd8ff']];
const FONT = 'file://' + path.join(ROOT, 'www', 'fonts');
const hl = (t, c) => t.replace(/\[(.+?)\]/g, (_, x) => `<em style="color:${c};white-space:nowrap">${x}</em>`);
const W = 1080, H = 1920, TOP = 540, PW = 860;
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  for (const lang of (process.env.LANGS ? process.env.LANGS.split(',') : Object.keys(CAPS))) {
    const RAW = path.join(ROOT, 'store', 'raw', lang); const OUT = path.join(ROOT, 'store', 'play', lang); fs.mkdirSync(OUT, { recursive: true });
    for (const [i, key] of KEYS.entries()) {
      const img = path.join(RAW, `iphone_${key}.png`); if (!fs.existsSync(img)) { console.log('missing', img); continue; }
      const [title, sub] = CAPS2[lang][i]; const [c1, c2, ac] = THEME[i];
      const html = path.join(OUT, '_f.html');
      fs.writeFileSync(html, `<!doctype html><html lang="${lang}"><head><meta charset="utf-8"><style>
@font-face{font-family:Archivo;src:url(${FONT}/archivo-latin-ext-wdth-normal.woff2) format("woff2");font-weight:100 900;font-stretch:62% 125%;unicode-range:U+0100-02BA,U+1E00-1E9F}
@font-face{font-family:Archivo;src:url(${FONT}/archivo-latin-wdth-normal.woff2) format("woff2");font-weight:100 900;font-stretch:62% 125%;unicode-range:U+0000-00FF,U+0131,U+2000-206F}
*{margin:0;box-sizing:border-box}
body{width:${W}px;height:${H}px;overflow:hidden;position:relative;color:#fff;font-family:Archivo,sans-serif;
 background:radial-gradient(900px 600px at 15% 0%,${c1} 0%,transparent 70%),radial-gradient(800px 900px at 100% 70%,${c1}aa 0%,transparent 70%),linear-gradient(172deg,${c1} 0%,${c2} 60%)}
body::before{content:'';position:absolute;inset:0;background:repeating-linear-gradient(115deg,rgba(255,255,255,.04) 0 64px,transparent 64px 128px)}
.glow{position:absolute;left:50%;top:${TOP - 80}px;width:1300px;height:1300px;transform:translateX(-50%);background:radial-gradient(circle,${ac}40 0%,transparent 58%)}
.cap{position:absolute;z-index:2;left:0;right:0;top:0;height:${TOP}px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:30px 70px 10px;gap:22px}
.k{display:flex;align-items:center;gap:14px;font-stretch:66%;font-weight:850;font-size:40px;letter-spacing:.04em;opacity:.95}
.k i{width:14px;height:20px;border-radius:3px;background:${ac};transform:rotate(12deg)}
.nw{font-stretch:80%;font-weight:900;font-size:30px;letter-spacing:.08em;background:${ac};color:#111;padding:6px 18px;border-radius:30px}
h1{font-stretch:66%;font-weight:900;font-size:124px;line-height:.9;letter-spacing:-.01em;text-transform:uppercase;text-shadow:0 8px 34px rgba(0,0,0,.5)}
h1 em{font-style:normal}
p{font-size:42px;font-weight:600;color:rgba(255,255,255,.86);line-height:1.2;max-width:920px}
.ph{position:absolute;z-index:3;left:50%;top:${TOP + 14}px;width:${PW}px;transform:translateX(-50%);border-radius:70px 70px 0 0;overflow:hidden;
 box-shadow:0 0 0 16px #0b0d10,0 0 0 19px rgba(255,255,255,.22),0 40px 90px rgba(0,0,0,.65),0 0 140px ${ac}55}
.ph img{display:block;width:100%}
</style></head><body><div class="glow"></div><div class="cap"><span class="k">${NEW[i] ? `<em class="nw">${NEWW[lang]}</em>` : ''}REFMANIA<i></i></span><h1>${hl(title, ac)}</h1><p>${sub}</p></div><div class="ph"><img src="file://${img}"></div></body></html>`);
      await p.goto('file://' + html, { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150);
      const ov = await p.evaluate(() => { const h = document.querySelector('h1'); let f = 124; while ((h.getBoundingClientRect().height > 230 || h.scrollWidth > h.clientWidth + 2) && f > 80) { f -= 4; h.style.fontSize = f + 'px'; } const c = document.querySelector('.cap'); return c.scrollHeight > c.clientHeight + 2; }); if (ov) console.log('TAŞMA', lang, i + 1);
      const out = path.join(OUT, `phone_${i + 1}.png`); await p.screenshot({ path: out }); console.log(out);
    }
    fs.rmSync(path.join(OUT, '_f.html'), { force: true });
  }
  await b.close();
})();
