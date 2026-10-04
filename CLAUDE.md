# Global Talimatlar (Token Tasarrufu)

Bu proje iki ayrı Anthropic hesabından paylaşılıyor (bkz. ../ezber-uygulamasi/GIT_ISBIRLIGI.md).
Bu dosya hesap bağımsız — hangi hesap/oturum bu klasörde çalışırsa çalışsın otomatik yüklenir.

## Oturuma başlarken
- Önce: `git log --oneline -15 && git status && git diff --stat` — tam `git diff` değil (büyük değişiklikte binlerce satır); gerekirse yalnız ilgili dosyanın diff'ini aç.
- OKUBENI.md güncel olmayabilir (elle güncellenmiyor) — gerçek/güncel durum için git log'a güven.

## Token tasarrufu kuralları
1. **Minimum okuma**: Tam dosya okumadan önce grep/ara ile ilgili kısmı bul, sadece onu oku. Az önce başarıyla düzenlediğin dosyayı doğrulamak için tekrar okuma — Edit/Write zaten hata verirdi.
2. **Toplu değişiklikte script**: 3'ten fazla benzer değişiklik veya büyük/tekrarlı bir düzenleme gerekiyorsa, tam öncesi/sonrası metni sohbete yapıştırmak yerine küçük bir Python/sed betiği yazıp çalıştır.
3. **Kısa yorum/doküman**: Kod içi yorumlar tek satırlık "neden" ile sınırlı kalsın. Detaylı gerekçe commit mesajına veya ilgili proje dokümanına gitsin. OKUBENI.md'yi her değişiklikte güncelleme — sadece kalıcı, kullanıcıya görünür ürün davranışı değiştiğinde dokun.
4. **Tek teşhis sinyali**: Bir şey beklendiği gibi çalışmıyorsa, art arda tahmin/deneme yapmak yerine tek bir ekran veya log teşhis satırı ekle, gerçek sayıları oku, ona göre düzelt (`taniTanisi` örneğindeki gibi).
5. **İlk hatayı paylaş**: Xcode art arda çok hata veriyorsa sadece İLK hatayı ilet — kalanı çoğunlukla ondan kaynaklanıyor.
6. **Kısa cevap**: Sohbet cevabı en fazla ~15 satır. Sonuç + tablo + tek satır gerekçe. Uzun anlatım commit mesajına ya da proje dokümanına gider, sohbete değil. Kullanıcı "detay ver" demedikçe genişletme.
7. **Derleme ortama göre**: Bulut/Cowork'ta Swift derleyicisi yok — orada parantez dengesi ve dikkatli tip kontrolüyle doğrula, commit mesajına "derlenmedi" yaz. Terminalde (kullanıcının Mac'i, Claude Code) derleyebilirsin: kural 8'i kullan, hatayı kendin oku ve düzelt.
8. **Derleme kullanicinin Mac'inde, terminalden**: `bash derle.sh` (depo kokunde) projeyi derler, telefona ("Akşam") yukler ve calistirir; ekrana YALNIZ ilk hatayi basar. Xcode acik tutulmasin — acikken diske yazilan dosyalarin uzerine kendi bellegindeki eski hali geri yaziliyor (bugune kadar 3 kez oldu).

9. **Gürültülü işi alt ajana ver**: Uzun log, test çıktısı, doküman tarama gibi işleri alt ajanda (subagent) yap; ana konuşmaya yalnız özet dönsün.
10. **Medya pahalı**: Görüntü/video yalnız gerçekten gerektiğinde oku. Mümkünse sayısal günlük iste (CSV, tek teşhis satırı) — ekran kaydı en pahalısı.

## Kullanıcıya söyle — yalnız onun yapabildikleri

Slash komutlarını sen çalıştıramazsın. Doğru anda, **cevabın sonunda tek satırla** öner:

| Durum | Söyle |
|---|---|
| Bir iş bitti, konu değişiyor | "Yeni işe geçmeden `/clear` (önce istersen `/rename <ad>`)." |
| Rutin düzenleme / derle-düzelt döngüsü, Opus açık | "Bu iş için `/model` → Sonnet yeter." |
| Zor teşhis ya da mimari karar, Sonnet açık | "Bu teşhis için `/model` → Opus öneririm." |
| Basit iş, yüksek efor seviyesi | "`/effort` ile düşür, düşünme tokeni boşa gidiyor." |
| Birden çok dosyaya dokunacak büyük değişiklik | "Önce plan modu: `Shift+Tab`." |
| Bağlam dolmaya yakın | "`/compact <neyi koru>` ya da yeni oturum." |
| Bir saatten uzun aradan sonra büyük oturuma dönüldü | "Önbellek soğudu; bu iş yeni oturumda daha ucuz." |

Aynı hatırlatmayı aynı oturumda tekrarlama; kullanıcı geçerse ısrar etme.

## Diğer hesaba not
Bu dosyayı gören her oturum (hangi hesaptan olursa olsun) bu kurallara uysun. Kural değişmesi gerekiyorsa bu dosyayı güncelle ve commit mesajında neden değiştiğini belirt.

## Bu proje: Kelime Meal
- Veri: `arac/kelimeler.py` (Fâtiha, 103, 108, 112-114 + ortak edat sabitleri + temel kökler) ve her sûre için `arac/sure_NNN.py` (AD, KOK_EK, K) → `python3 arac/veri_uret.py` → iOS `KelimeMeal/Veri/sureler.json` ve Android `../kelime-meal-android/app/src/main/assets/sureler.json`. JSON'u elle düzenleme.
- Yeni sûre yazmadan önce `python3 arac/goster.py NNN` ya da `2:21-38` kelimeleri numaralı gösterir; ✓ işaretli kelime sözlükte var demektir.
- **Kelime sözlüğü (token tasarrufu):** Harekeleriyle birebir aynı kelime daha önce yazıldıysa öğe yerine `"="` yaz; betik sözlükten alır (durak işaretleri yok sayılır). Bağlamdaki anlamı farklıysa `=` kullanma, elle yaz. Uzun sûreler parça dosyalara bölünür: `sure_002_01.py`, `sure_002_02.py`.
- **Parça bitince `python3 arac/dondur.py sure_NNN_PP.py`**: `=`'ler dosyaya sabitlenir; yoksa sonradan eklenen kayıtlar eski kelimelerin anlamını değiştirebilir.
- Donmuş dosyada tek öğe: `python3 arac/duzelt.py sure_NNN.py ayet sıra '"öğe"'`. Tek kelimelik düzeltme: `arac/yamalar.py` içinde `(sûre, ayet, sıra): "öğe"`. Aynı kök iki dosyada farklı anlamlarla tanımlanırsa üretici hata verir.
- Kelime okunuşu `arac/okunus.txt` ayet okunuşundan otomatik bölünür (boşluk ve tire sınır; yâ + eyyühe/leytenî tek kelime).
- Android sürümü: `../kelime-meal-android`, derleme `bash derle.sh` (JDK 21).
- Kelime öğesi: `"bağlam satırları ; | yakın anlamlar ; | başka anlamlar ; | kök | not"`; kök anlamları `KOKLER` sözlüğünde bir kez yazılır. `"2× ..."` iki Arapça kelimeyi birleştirir. Betik kelime sayısını, kökleri ve parantezi denetler.
- **Hiçbir anlam atlanmaz:** her kelimenin sözlükteki bütün anlamları, kıraat farkları ve kök anlamları yazılır; bağlama uymayanlar "başka anlamı" bölümüne gider. Projenin asıl amacı budur.
- Kelime sütunlarında parantez yok; her anlam ayrı satırda.
- Tasarım sade: ayetler arası geçiş kaydırma (TabView page), kelimeye dokununca anlamlar alt alta açılır.
- Kapsam: Fâtiha, 1-2. cüz (Bakara 1-252), 29. cüz (67-77) ve 30. cüz (78-114) tamam. Sıra geriye doğru: 28. cüzde 66-62 tamam; sıradaki 61, sonra 58.e doğru. Meal ezber-uygulamasi/arac/meal/NNN.txt ile aynı, oradan meal_NNN.txt olarak kopyalanır.
- Yeni sûre yazınca `python3 arac/kok_eksik.py sure_NNN` tanımsız kökleri listeler; onları KOK_EK'e ekle.
- **Her parça bitince telefona yükle** (`bash derle.sh`); kullanıcı ilerlemeyi telefonda görmek istiyor.
- Sözlükte ٱلَّذِينَ gibi edat ve zamirlerin ilk kaydı başka bağlamdan geldiği için `=` yerine sabit kullan (`goster.py -v` ile kontrol et).
- Arapça metin KFGQPC Hafs kodlamasında (açık tenvin ٗ ٖ ٞ). Varsayılan font gömülü Hafs; diğer fontlarda `ArapcaFont.metin` bu işaretleri standart tenvine çevirir. Arapça yazı her yerde `ArapcaYazi` ile çizilir (iOS `Model/Ayarlar.swift`, Android `AyarlarEkrani.kt`).
- Ayarlar (tema, Arapça font/boyut) ve kaldığın yer (`konum.<sûre>`, `acikSure`) iOS'ta UserDefaults, Android'de SharedPreferences "ayarlar".
- Okuma ekranı iki bölge: üstte `TamAyet` (kartlar kapalıyken ekranı doldurur), altta kelime kartları; arada `AyetCubugu` (renk kodu kırmızı/yeşil/sarı, favori, kartları aç/kapa). Her sayfa kendi TamAyet'iyle kayar.
- İşaretler ve okuma süresi: iOS `Model/Kayit.swift` (UserDefaults "renkler", "favoriler", "sureler"), Android `Kayit.kt` (SharedPreferences "kayit"). Süre 5 sn'de bir sayılır; son dokunuştan 60 sn sonrası sayılmaz (iOS `DokunusIzleyici`, Android `dispatchTouchEvent`). İstatistik ekranı listedeki grafik düğmesinden açılır.
- Temalar: `Tema.palet` (arka, yazı, vurgu, koyu); yeni tema = enum'a bir satır.
