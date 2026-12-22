# Khanborn: iOS kurulumu (Mac gerekmez)

Refmania'daki düzenin aynısı. Uygulama GitHub Actions'ta bir Mac sunucusunda derlenip TestFlight'a yüklenir.

## Senin yapacakların (bir kerelik)

1. **App Store Connect → Uygulamalar → + → Yeni Uygulama**
   - Platform: iOS · Ad: `Khanborn` (alınmışsa `Khanborn: Mythic Slayer RPG`)
   - Birincil dil: Türkçe · Paket kimliği: `com.ozsstudio.khanborn`
     (listede yoksa önce developer.apple.com → Identifiers → **+** → App IDs ile oluştur)
   - SKU: `khanborn-ios-1`
2. **GitHub'da boş bir depo aç:** `khanborn` (README ekleme). Adını Claude'a söyle, kodu Claude yükler.
3. **Depo → Settings → Secrets and variables → Actions** altına Refmania'daki dört değeri ekle:
   `APPLE_TEAM_ID`, `ASC_KEY_ID`, `ASC_ISSUER_ID`, `ASC_KEY_P8_BASE64`.
   GitHub kayıtlı secret'ı geri göstermez. .p8 dosyası elinde yoksa App Store Connect → Kullanıcılar ve Erişim →
   Entegrasyonlar → Team Keys'ten **Admin** yetkili yeni bir anahtar oluştur.

## Derleme

Depo → **Actions → iOS release (TestFlight / App Store) → Run workflow**, sürüm `1.0.0`.
10–20 dakika sürer. Yeşil tikten 10–30 dakika sonra build TestFlight'ta görünür ve hesabındaki kullanıcılar iç test grubuna eklenir.

## Oyunu güncellemek

`src/index.html` ve `src/en.html` oyunun kendisi. Değiştirip workflow'u yeni sürüm numarasıyla tekrar çalıştırman yeter.

## App Store'a çıkmadan önce

- Kayıt şimdilik WebView'in kendi deposunda. Yayından önce Preferences eklentisine taşınacak.
- Mağaza metinleri, ekran görüntüleri, gizlilik sayfası.

## Satın almalar (StoreKit 2)

Oyundaki her satın alma App Store'dan gerçek ürün olarak alınır (`@capgo/native-purchases`, Refmania'daki eklenti).
Hepsi bir kere alınan (non-consumable) ürün, 21 tane:

| Ürün | Kimlik | ABD | Türkiye |
|---|---|---|---|
| Premium (7 görünüm paketi dahil) | `com.ozsstudio.khanborn.premium` | 7,99 $ | 249,99 ₺ |
| Kurucu Paketi | `…kurucu` | 2,99 $ | 79,99 ₺ |
| Gök Börü, Altın Otağ, Gölge Kam, Valhalla, Firavun, Olimpos, Şogun paketleri | `…gok`, `…altinp`, `…golgep`, `…kuzey`, `…nil`, `…olimp`, `…dogu` | 2,99 $ | 89,99 ₺ |
| Tulpar Paketi | `…binekp` | 3,99 $ | 119,99 ₺ |
| Alp kostümleri, hepsi | `…alpset` | 9,99 $ | 299,99 ₺ |
| 10 tek alp kostümü | `…s_alp`, `…s_okcu`, `…s_asena`, `…s_kam`, `…s_bamsi`, `…s_tomris`, `…s_bryn`, `…s_akhi`, `…s_kaede`, `…s_medj` | 1,99 $ | 49,99 ₺ |

Diğer ülkelerde App Store ABD fiyatının kur karşılığını kullanır. Fiyatlar oyunda App Store'dan gelir (oyuncunun para birimiyle).

**Ürünleri App Store Connect'te açmak:** uygulama App Store Connect'te oluşturulduktan sonra
Depo → **Actions → Uygulama içi ürünler → Run workflow → hepsi**. Script 21 ürünü Türkçe ve İngilizce ad, açıklama,
fiyat, bütün ülkeler, inceleme notu ve inceleme ekran görüntüsüyle (`store/iap_review.png`) oluşturur. Tekrar çalıştırmak güvenlidir.
Ürünler ilk sürümle birlikte incelemeye gider: sürüm hazır olunca aynı workflow'u **submit** ve sürüm numarasıyla çalıştır.

Ön koşul: App Store Connect → İş (Business) altında **Ücretli Uygulamalar sözleşmesi** imzalı, banka ve vergi bilgileri tamam olmalı (Refmania için yapıldıysa hazırdır).

**Test:** ürünler App Store Connect'te "Gönderime hazır" olunca TestFlight'ta satın almalar sandbox'ta ücretsiz denenebilir.
Oyunda Mağaza ve Ayarlar'da "Satın alımları geri yükle" düğmesi var. Oyun açılışta da sahip olunan ürünleri sessizce kontrol eder,
silip yeniden yükleyen oyuncunun paketleri geri gelir.

## Reklamlar (AdMob)

Şimdilik Google'ın **test reklamları** gösterilir. Gerçek reklam için:

1. AdMob → Uygulamalar → **Uygulama ekle** → iOS → Khanborn (App Store'da yoksa "listelenmemiş" seç).
2. İki reklam birimi aç: **Ödüllü** (adı `khanborn_odullu`) ve **Geçiş** (adı `khanborn_gecis`).
3. Üç kimliği Claude'a gönder: uygulama kimliği (`ca-app-pub-…~…`), ödüllü ve geçiş birimi (`ca-app-pub-…/…`).
   Claude `ios/App/App/Info.plist` (GADApplicationIdentifier) ve `public/native.js` (KB_AD) içine yazar, `testing` kapanır.

Oyundaki kurallar:
- **Ödüllü (oyuncu seçer):** akın sonu 2 kat altın, ikinci şans, ambarı 2 kat toplama, günlük sandık, günlük ödülü 2 katına çıkarma,
  eksik altının yarısı (günde 3 kez), haftalık boss hakkı, alp deneme, demirci şansı ve efsun taşları, binek yemi, kule ve arena hakları, Talan'da ayağa kalkma.
- **Geçiş (zorla):** yalnızca kazanılan akından sonra Oba'ya dönerken ve Talan bitip ana menüye dönerken.
  İlk 5 akında yok, en az 3 akında bir (Talan'da 2 seferde bir), aralarında en az 3 dakika, son 2 dakikada ödüllü izlendiyse yok, kayıptan sonra yok.
- Premium'da ödüller reklamsız gelir. **Herhangi bir şey satın alan oyuncu hiç geçiş reklamı görmez.**
- İlk açılışta Avrupa için GDPR onay formu ve iOS'ta takip izni sorulur.

App Store Connect → **Uygulama Gizliliği**: reklam olduğu için "Veri toplanıyor" seçilmeli
(Kimlik bilgileri: Cihaz kimliği · Kullanım verileri: Reklam verileri · Amaç: Üçüncü taraf reklamcılık). Refmania'daki cevapların aynısı.
