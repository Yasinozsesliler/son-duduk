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

- Satın almalar ve reklamlar şimdilik deneme ekranı: TestFlight'ta herkes Premium'u bedava alabilir.
  Yayından önce RevenueCat ve AdMob bağlanacak (oyundaki `odeme()` ve `reklam()` noktaları hazır).
- Kayıt şimdilik WebView'in kendi deposunda. Yayından önce Preferences eklentisine taşınacak.
- Mağaza metinleri, ekran görüntüleri, gizlilik sayfası.
