# Khanborn App Store metinleri. asc_meta.py bunu okur.
# Türkiye mağazası tr + en-GB anahtar kelimelerini, ABD mağazası en-US + es-MX anahtar kelimelerini birlikte tarar.
LOCS=['tr','en-US','en-GB','es-MX']
NAME={'tr':'Khanborn: Türk Mitolojisi RPG','en-US':'Khanborn: Mythology Action RPG','en-GB':'Khanborn: Mythology Action RPG','es-MX':'Khanborn: RPG de Mitología'}
SUBTITLE={'tr':'İnternetsiz Aksiyon Oyunu','en-US':'Offline Monster Slayer Game','en-GB':'Offline Monster Slayer Game','es-MX':'Acción y monstruos offline'}
PROMO={'tr':"Yeni: Sefer Pass, gerçek sesler ve müzik, yeni efektler! Altı mitolojinin canavarları kapıda. Kılıcını çek, obanı büyüt ve 120 toprağı fethet.",
 'en-US':"New: Campaign Pass, real sound and music, fresh effects! Monsters from six mythologies are at the gates. Draw your blade and conquer 120 lands.",
 'es-MX':"¡Nuevo: Pase de Campaña, sonido y música reales, nuevos efectos! Monstruos de seis mitologías están a las puertas. Desenvaina y conquista 120 tierras."}
PROMO['en-GB']=PROMO['en-US']
KEYWORDS={'tr':'canavar,savaş,kılıç,boss,kahraman,dede,korkut,tepegöz,bozkurt,göktürk,efsane,okçu,viking,yunan,mısır',
 'en-GB':'ejderha,samuray,ortaçağ,zindan,oba,atlı,kurt,alp,destan,avcı,çevrimdışı,roguelike,survivor,oyun',
 'en-US':'sword,boss,hero,norse,viking,greek,egypt,samurai,survivor,roguelike,dungeon,warrior,hack,slash',
 'es-MX':'odin,thor,zeus,anubis,medusa,dragon,demon,titan,gods,nomad,archer,berserker,loot,brawler,arpg,turkic'}
DESC={'tr':"""Efsanelerin kapıları açıldı. Hepsini kapatmak sana düştü.

YENİ: Her ay Sefer Pass, gerçek ses efektleri ve müzik, kritik vuruş ve patlama efektleri, canlanan karakterler.

Khanborn, kendi kahramanını sürükleyip canavarları biçtiğin dikey ekran bir aksiyon RPG. Bozkırdan başlayıp Kuzey'in buzlarına, Nil'in kumlarına, Olimpos'un tapınaklarına, Doğu Adaları'na ve en sonunda Yeraltı'na uzanan bir fetih seferine çık.

KENDİ KAHRAMANINLA SAVAŞ
• Parmağınla sürükle, kahramanın yakındaki canavarları kendiliğinden biçsin.
• Atıl ve Davul hamleleriyle kuşatmayı yar, savaş güçlerini doğru anda patlat.
• Av, ocak savunması, yuva yıkma, kervan koruma ve kale kuşatması gibi farklı görevler.

120 TOPRAK, 6 DİYAR, 20 BOSS
• Tepegöz, Fenrir, Medusa, Yamata no Orochi ve daha nicesi seni bekliyor.
• Her diyarın kendi canavarları, kostümleri ve renkleri var.
• Topraklarını fethet, saatlik gelir topla, baskınlara karşı obanı savun.

ALPLERİNİ TOPLA, OBANI BÜYÜT
• Asena, Tomris, Bamsı, Kam ve diğer alpler yanında savaşır.
• Otağ, ambar, demirci, pazar, sunak, kule ve sur: obanı köyden taht şehrine büyüt.
• Bineğini besle, kurtlarını eğit, yoldaşlarınla birlikte savaş.

EŞYA, DEMİRCİ VE EFSUN
• Yüzlerce eşya, beş nadirlik, set bonusları.
• Demircide silahını +9'a kadar bas, düşman türüne göre efsun vur.
• Yetenek ağacı, savaş güçleri, seviye, stat puanları, sınıflar ve rütbeler.

DAHA FAZLASI
• Sonsuz Kule: her kat biraz daha zor.
• Arena: rakip kahramanlara karşı dövüş, seri yap.
• Talan modu: 20 dalga hayatta kal, silahlarını birleştir. Ana kahramanını etkilemeyen ayrı bir mod.
• Günlük ödüller, haftalık boss ve Av defteri.

Oyun ücretsizdir ve çevrimdışı oynanır. İsteğe bağlı ödüllü reklamlar ve uygulama içi satın almalar içerir. Herhangi bir satın alma yapan oyuncuya geçiş reklamı gösterilmez.""",
'en-US':"""The gates of myth are open. Closing them is up to you.

NEW: a Campaign Pass every month, real sound effects and music, critical-hit and explosion effects, livelier characters.

Khanborn is a portrait action RPG where you drag your own hero through hordes of monsters. Start on the Steppe and march north to the ice, to the sands of the Nile, the temples of Olympus, the Eastern Isles and finally the Underworld.

FIGHT WITH YOUR OWN HERO
• Drag with one finger; your hero cuts down nearby monsters on their own.
• Break sieges with Dash and Drum, unleash battle powers at the right moment.
• Hunts, hearth defense, nest raids, caravan escorts and fortress sieges.

120 LANDS, 6 REALMS, 20 BOSSES
• Tepegöz, Fenrir, Medusa, Yamata no Orochi and many more await.
• Every realm has its own monsters, outfits and colors.
• Conquer lands, collect hourly income and defend your camp against raids.

GATHER HEROES, GROW YOUR CAMP
• Asena, Tomris, Bamsı, the Shaman and more fight at your side.
• Great yurt, storehouse, smithy, bazaar, altar, tower and palisade: grow your camp from a nomad camp into a capital.
• Feed your mount, train your wolves, fight with companions.

GEAR, SMITHY AND ENCHANTS
• Hundreds of items, five rarities, set bonuses.
• Upgrade your weapon up to +9 at the smithy and add enchants against each monster type.
• Skill tree, battle powers, levels, stat points, classes and ranks.

AND MORE
• Endless Tower: every floor a little harder.
• Arena: fight rival heroes and build a win streak.
• Plunder mode: survive 20 waves and combine your weapons. A separate mode that never affects your main hero.
• Daily rewards, a weekly boss and a Bestiary.

The game is free and plays offline. It includes optional rewarded ads and in-app purchases. Players who make any purchase never see interstitial ads."""}
NOTES="""Khanborn is a single-player action RPG. No account or login is needed and the game works offline (ads and purchases need a connection). On devices not set to Turkish the game opens in English; language can be changed in Home > Settings > Language.

How to play: tap "Open the map", pick a land and tap "Conquer". Drag anywhere on the screen to move; the hero attacks nearby monsters automatically. Dash and Drum are special moves. After a few battles the Camp, Tower, Arena and Plunder mode unlock.

In-app purchases are in the Shop: tap the "Shop" tile on Home or the gold/horn counters at the top. Horn Pouches (boynuz1-3) are consumable: they add horns, the in-game premium currency (the first purchase of each pouch gives double). All other products are non-consumable.
- "Best" tab: Premium and Founder Pack.
- "Outfits" tab: 10 hero costumes and "All hero costumes".
- "Packs" tab: 7 look packs and the Tulpar Pack.
New in 1.1:
- Horn Pouches: Shop > "Best" tab, horn pouch row.
- Campaign Pass Season 1 (pass_s1, non-consumable): Home > "Daily" > Campaign Pass section > "Unlock gold track". It unlocks the gold reward row of the current season's 30-tier track; free rewards stay available to everyone.
- Premium welcome offer (premium_hg): the same Premium unlock at a discounted price, shown on the Premium card only during the player's first 48 hours. Buying either Premium product gives the same content.
Restore Purchases is at the bottom of the Shop and in Home > Settings. Premium includes all seven look packs, the hero Gökbey, ad-free rewards and no interstitials.

Ads (Google AdMob): rewarded ads are always optional (buttons with the play icon). A small number of interstitial ads may appear only after a won raid, never before the 6th raid, at most once every 3 raids and 3 minutes, and never for players who bought anything. The App Tracking Transparency prompt is shown before ads; ads also work if tracking is declined. EEA players see Google's consent form; it can be reopened in Settings > Ad privacy settings."""
DESC['en-GB']=DESC['en-US']
DESC['es-MX']="""Las puertas del mito se han abierto. Cerrarlas depende de ti.

NUEVO: un Pase de Campaña cada mes, efectos de sonido y música reales, efectos de golpes críticos y explosiones, personajes más vivos.

Khanborn es un RPG de acción en vertical: arrastra a tu héroe entre hordas de monstruos y él ataca solo. Empieza en la Estepa y marcha hacia el hielo del Norte, las arenas del Nilo, los templos del Olimpo, las Islas del Este y, por último, el Inframundo.

LUCHA CON TU PROPIO HÉROE
• Controles con un dedo: tu héroe derrota a los monstruos cercanos automáticamente.
• Rompe asedios con Embestida y Tambor y desata poderes de batalla en el momento justo.
• Cacerías, defensa del fuego, asaltos a nidos, escoltas de caravanas y asedios de fortalezas.

120 TIERRAS, 6 REINOS, 20 JEFES
• Tepegöz, Fenrir, Medusa, Yamata no Orochi y muchos más te esperan.
• Conquista tierras, cobra ingresos por hora y defiende tu campamento.

HÉROES, CAMPAMENTO Y EQUIPO
• Asena, Tomris, Bamsı, el Chamán y más luchan a tu lado.
• Haz crecer tu campamento: yurta, almacén, herrería, bazar, altar, torre y muralla.
• Cientos de objetos, cinco rarezas, mejoras hasta +9 y encantamientos.
• Árbol de habilidades, poderes de batalla, clases y rangos.

Y MÁS
• Torre Infinita, Arena contra héroes rivales y el modo Saqueo de 20 oleadas.
• Recompensas diarias, jefe semanal y Bestiario.

El juego es gratis y se juega sin conexión. Incluye anuncios con recompensa opcionales y compras dentro de la app. El juego está en inglés y turco."""
NEWS_ES="""¡Nuevo: Pase de Campaña! Una ruta de 30 niveles de recompensas cada mes.
Bolsas de cuernos, con el doble en tu primera compra.
Efectos de sonido y música reales; temas distintos para menús, incursiones y jefes.
Nuevos efectos: chispas de golpe crítico, explosiones y humo.
Personajes más vivos, nuevos iconos y texturas pintadas en cada reino."""

NEWS={'tr':"""Yeni: Sefer Pass! Her ay 30 kademelik ödül yolu; akınlarla ilerle, ödülleri topla.
Boynuz keseleri ve ilk alıma özel iki kat boynuz.
Gerçek ses efektleri ve müzik: kılıç vuruşları, boss kükremesi, at kişnemesi; menü, akın ve boss için ayrı ezgiler.
Yeni efektler: kritik vuruş kıvılcımları, patlamalar, ölüm dumanı.
Karakterler canlandı: vurulunca geriye yaslanma, saldırıda atılma, savrulan düşmanlar.
Yeni ikonlar: eşyalar, silahlar, yetenek ağacı, güçler, ödüller, lig rozetleri ve rütbe armaları.
Diyarlara boyalı zemin dokuları ve pek çok iyileştirme.""",
'en-US':"""New: Campaign Pass! A 30-tier reward track every month; raid to progress and claim rewards.
Horn pouches, with double horns on your first purchase.
Real sound effects and music: sword hits, boss roars, horse neighs; separate themes for menus, raids and bosses.
New effects: critical-hit sparks, explosions, death smoke.
Livelier characters: recoil on hit, attack lunges, enemies flung away.
New icons for gear, weapons, the skill tree, powers, rewards, league badges and rank crests.
Painted ground textures for every realm, plus many improvements."""}
NEWS['en-GB']=NEWS['en-US'];NEWS['es-MX']=NEWS_ES
