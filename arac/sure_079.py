from kelimeler import (YEVMEIZIN, HEL, ILA, INNEHU, SUMME, INNE, FI_DE, MEN, FE_EMMA, VE_EMMA, INSAN, AN, EV,
                       ILLA, RABBIKE, MIN)

AD = "Nâziât"

KOK_EK = {
    "ن ز ع": ["çekip çıkarmak", "sökmek", "çekişmek", "özlemek"],
    "غ ر ق": ["boğulmak", "batmak", "aşırıya gitmek"],
    "ن ش ط": ["düğüm çözmek", "canlı olmak", "neşeli olmak", "bir yerden bir yere geçmek"],
    "س ب ق": ["öne geçmek", "yarışmak", "önce gelmek"],
    "د ب ر": ["arka", "sırt çevirmek", "tedbir almak, düzenlemek", "son"],
    "ر ج ف": ["sarsılmak", "titremek", "kötü haber yaymak"],
    "ت ب ع": ["izlemek", "uymak", "ardından gitmek"],
    "ر د ف": ["ardından gelmek", "terkisine almak"],
    "و ج ف": ["kalbin çarpması", "hızla koşmak"],
    "ح ف ر": ["kazmak", "çukur", "toynak"],
    "ن خ ر": ["çürümek", "burundan ses çıkarmak", "içi boş olmak"],
    "ك ر ر": ["tekrar etmek", "geri dönmek", "saldırmak"],
    "ز ج ر": ["bağırarak sürmek", "azarlamak", "engellemek"],
    "س ه ر": ["uykusuz kalmak", "gece uyanık durmak", "düz geniş yeryüzü"],
    "ق د س": ["temiz olmak", "kutsal olmak", "arınmak"],
    "ط و ي": ["dürmek", "katlamak", "aç kalmak", "iki kat"],
    "ع ص ي": ["isyan etmek", "karşı gelmek", "değnek"],
    "ء خ ذ": ["almak", "tutmak", "yakalamak", "cezalandırmak"],
    "ن ك ل": ["ibret olacak ceza vermek", "korkup geri çekilmek", "bukağı"],
    "ع ب ر": ["geçmek", "karşıya geçmek", "ibret almak", "yorumlamak", "gözyaşı"],
    "س م ك": ["yükseltmek", "tavan", "balık"],
    "غ ط ش": ["kararmak", "karanlık olmak", "gözü zayıf görmek"],
    "د ح و": ["yaymak", "döşemek", "yuvarlamak", "devekuşu yuvası"],
    "ر س و": ["sağlam durmak", "demir atmak", "sabitlemek", "liman"],
    "ط م م": ["taşmak", "basıp örtmek", "doldurmak", "büyük felaket"],
    "ب ر ز": ["ortaya çıkmak", "meydana çıkmak", "üstün gelmek", "düzlük"],
    "س و ع": ["saat", "vakit", "kıyamet"],
    "ل ب ث": ["kalmak", "oyalanmak", "beklemek"],
    "ع ش و": ["akşam", "akşam yemeği", "gece körlüğü"],
}

YESHA = "korkar | saygıyla korkar ; ürperir | | خ ش ي"
MEVA = "barınak ; dönüş yeri | sığınılacak yer ; yurt | | ء و ي"
FE_INNE = "şüphesiz | öyleyse muhakkak | | | Fe ve inne."
HIYE = "odur | o | | | Hiye: o, dişil; burada pekiştirir."
DUHA = "kuşluğu | aydınlığı ; gündüzü | | ض ح و | -hâ: onun, dişil."

K = {
    (79, 1): [
        "andolsun söküp çekenlere | andolsun çekip çıkaranlara ; andolsun canları söken meleklere | andolsun batan yıldızlara ; andolsun ok atanlara | ن ز ع | Baştaki ve yemin edatıdır.",
        "derinden ; şiddetle | boğarcasına ; iyice dalarak | boğulma | غ ر ق",
    ],
    (79, 2): [
        "ve usulca çıkaranlara | ve kolayca çözenlere ; ve neşeyle çıkanlara | ve yıldızlara | ن ش ط",
        "usulca | kolayca ; hafifçe | | ن ش ط",
    ],
    (79, 3): [
        "ve yüzüp gidenlere | ve süzülenlere ; ve hızla geçenlere | ve yıldızlara ; ve gemilere | س ب ح",
        "yüzerek | süzülerek | | س ب ح",
    ],
    (79, 4): [
        "yarışıp öne geçenlere | öne geçenlere ; yarışanlara | | س ب ق | Fe: ardından.",
        "yarışarak | öne geçerek | | س ب ق",
    ],
    (79, 5): [
        "yönetenlere | düzenleyenlere ; idare eden meleklere | | د ب ر | Fe: ardından.",
        "işi | emri ; buyruğu | | ء م ر",
    ],
    (79, 6): [
        "gün | -dığı gün | | ي و م",
        "sarsar | sarsılır ; titrer | | ر ج ف",
        "sarsıcı | ilk sûr ; büyük sarsıntı | | ر ج ف",
    ],
    (79, 7): [
        "onu izler | onun ardından gelir | | ت ب ع",
        "ardından gelen | ikinci sûr ; arkasından gelen | | ر د ف",
    ],
    (79, 8): [
        "kalpler | gönüller | | ق ل ب",
        YEVMEIZIN,
        "çarpar | korkuyla çarpan ; titreyen ; ürperen | | و ج ف",
    ],
    (79, 9): [
        "gözleri | bakışları | | ب ص ر | -hâ: onların.",
        "düşmüştür | yere eğik ; zelil ; korkudan eğilmiş | | خ ش ع",
    ],
    (79, 10): [
        "derler | söylerler | | ق و ل",
        "biz mi | biz gerçekten mi | | | E soru, inne ve nâ.",
        "gerçekten döndürülecekler | geri çevrilecekler | | ر د د | Le: pekiştirme.",
        "-e | içine | | | Fî edatı.",
        "eski hal | ilk hal ; geldiğimiz yol | kabir ; toprak | ح ف ر | Hâfira: kişinin geldiği yol, ilk durum.",
    ],
    (79, 11): [
        "-dığımızda mı | -dığımız zaman mı | | | E soru ve izâ.",
        "olduk | idik | | ك و ن",
        "kemikler | kemik | | ع ظ م",
        "çürümüş | ufalanmış ; içi boşalmış ; rüzgârın içinden ıslık çaldığı | | ن خ ر",
    ],
    (79, 12): [
        "dediler | söylediler | | ق و ل",
        "o | bu | | | İşaret zamiri, dişil, uzak.",
        "o hâlde | öyleyse | | | İzen: o zaman, öyleyse.",
        "bir dönüş | geri dönüş ; tekrar | | ك ر ر",
        "zararlı | ziyanlı ; kayıplı | | خ س ر",
    ],
    (79, 13): [
        "o ancak | yalnızca | | | Fe ve innemâ: sınırlama.",
        "o | | | | Hiye: o, dişil.",
        "bir haykırış | çığlık ; azarlayış ; sûra üfleniş | | ز ج ر",
        "tek | bir | | و ح د",
    ],
    (79, 14): [
        "bir de bakarsın | ansızın | | | Fe ve izâ; izâ burada ansızın anlamındadır.",
        "onlar | | | | Zamir, çoğul.",
        "yeryüzündedirler | düz geniş yerde ; mahşer yerinde | uykusuz kalınan yer | س ه ر | Bi: -de.",
    ],
    (79, 15): [
        HEL,
        "sana geldi | sana ulaştı | | ء ت ي",
        "haberi | sözü ; kıssası | | ح د ث",
        "Musa'nın | | | | Peygamber adı.",
    ],
    (79, 16): [
        "hani | o vakit | | | İz: geçmiş zaman edatı.",
        "ona seslendi | onu çağırdı | | ن د و",
        "Rabbi | sahibi ; efendisi | | ر ب ب",
        "vadide | dere yatağında | | و د ي | Bi: -de.",
        "kutsal | mukaddes ; temiz ; mübarek | | ق د س",
        "Tuvâ | Tuvâ vadisi | iki kez | ط و ي | Sina'da bir vadinin adı; iki kez kutsanmış anlamına da gelir.",
    ],
    (79, 17): [
        "git | yönel | | ذ ه ب | Emir.",
        ILA,
        "Firavun | | | | Firavun, Mısır krallarının unvanı.",
        INNEHU,
        "azdı | haddi aştı ; taşkınlık etti | | ط غ ي",
    ],
    (79, 18): [
        "de ki | söyle | | ق و ل | Fe ve emir.",
        "var mı | mı | | | Hel: soru edatı.",
        "senin | sende | | | Li ve ke.",
        ILA,
        "-mak | ki | | | En: fiili isim yapar.",
        "arınırsın | temizlenirsin | | ز ك و",
    ],
    (79, 19): [
        "ve seni ileteyim | ve sana yol göstereyim | | ه د ي",
        ILA,
        "Rabbin | sahibin ; efendin | | ر ب ب",
        "de korkasın | ve saygıyla korkasın | | خ ش ي",
    ],
    (79, 20): [
        "ona gösterdi | ona sergiledi | | ر ء ي | Fe: bunun üzerine.",
        "mucizeyi | işareti ; delili ; âyeti | | ء ي ي",
        "en büyük | en ağır | | ك ب ر",
    ],
    (79, 21): [
        "fakat yalanladı | ama yalan saydı | | ك ذ ب",
        "ve isyan etti | ve karşı geldi ; ve itaat etmedi | | ع ص ي",
    ],
    (79, 22): [
        SUMME,
        "arkasını döndü | sırt çevirdi ; geri döndü | | د ب ر",
        "koşturarak | çabalayarak ; fesat için uğraşarak | | س ع ي",
    ],
    (79, 23): [
        "topladı | bir araya getirdi | | ح ش ر | Fe: ardından.",
        "ve seslendi | ve bağırdı ; ve ilan etti | | ن د و",
    ],
    (79, 24): [
        "dedi | söyledi | | ق و ل | Fe: ardından.",
        "ben | | | | Zamir.",
        "rabbinizim | sahibinizim ; efendinizim | | ر ب ب | -kum: sizin.",
        "en yüce | en yüksek ; en üstün | | ع ل و",
    ],
    (79, 25): [
        "onu yakaladı | onu tuttu ; onu cezalandırdı | | ء خ ذ | Fe: bunun üzerine.",
        "Allah | | | ء ل ه",
        "ibret veren azabıyla | ibret olacak cezasıyla ; örnek cezayla | | ن ك ل",
        "ahiretin | sonraki hayatın | son sözünün | ء خ ر",
        "ve dünyanın | ve ilk hayatın | ve ilk sözünün | ء و ل | Tefsirde ilk ve son sözü diye de açıklanır.",
    ],
    (79, 26): [
        INNE, FI_DE,
        "bunda | bu | | | İşaret zamiri.",
        "elbette bir ibret | ders ; öğüt | | ع ب ر | Le: pekiştirme.",
        "kimse için | kim için | | | Li ve men.",
        YESHA,
    ],
    (79, 27): [
        "siz mi | sizler mi | | | E soru ve entum.",
        "daha zor | daha güç ; daha sağlam | | ش د د",
        "yaratılış bakımından | yaratma | | خ ل ق",
        "yoksa | ya da | | | Em: yoksa.",
        "gök mü | sema mı | | س م و",
        "onu bina etti | onu kurdu | | ب ن ي",
    ],
    (79, 28): [
        "yükseltti | kaldırdı | | ر ف ع",
        "tavanını | yüksekliğini ; kalınlığını | | س م ك",
        "ve onu düzenledi | ve onu dengeli kıldı | | س و ي",
    ],
    (79, 29): [
        "ve kararttı | ve karanlık yaptı | | غ ط ش",
        "gecesini | gecesi | | ل ي ل",
        "ve çıkardı | ve ortaya çıkardı | | خ ر ج",
        DUHA,
    ],
    (79, 30): [
        "ve yeri | ve yeryüzünü | | ء ر ض",
        "sonra | ardından | bununla birlikte | ب ع د | Ba'de burada bununla birlikte anlamında da açıklanır.",
        "bundan | bu | | | İşaret zamiri.",
        "onu yaydı | onu döşedi ; onu yayvan kıldı | onu yuvarladı | د ح و",
    ],
    (79, 31): [
        "çıkardı | ortaya çıkardı | | خ ر ج",
        "ondan | onun içinden | | | Min ve hâ.",
        "suyunu | sularını | | م و ه",
        "ve otlağını | ve merasını | | ر ع ي",
    ],
    (79, 32): [
        "ve dağları | ve dağ kütlelerini | | ج ب ل",
        "sağlamca dikti | sabitledi ; demir attırdı | | ر س و",
    ],
    (79, 33): [
        "yararlanma için | fayda ; geçimlik | | م ت ع",
        "sizin | sizin için | | | Li ve kum.",
        "ve hayvanlarınızın | ve davarlarınızın | | ن ع م",
    ],
    (79, 34): [
        "-dığı zaman | öyleyse -dığında | | | Fe ve izâ.",
        "geldi | çattı | | ج ي ء",
        "felaket | her şeyi kaplayan büyük bela ; taşıp basan ; kıyamet | | ط م م",
        "en büyük | en ağır | | ك ب ر",
    ],
    (79, 35): [
        "gün | -dığı gün | | ي و م",
        "hatırlar | anar ; düşünür | | ذ ك ر",
        INSAN,
        "şeyi | -dığı şey | | | Mâ burada ilgi zamiridir.",
        "çalıştı | çabaladı ; yaptı | | س ع ي",
    ],
    (79, 36): [
        "ve ortaya çıkarıldı | ve açığa çıkarıldı ; ve gösterildi | | ب ر ز",
        "cehennem | alevli ateş | | ج ح م",
        "kimse için | kim için | | | Li ve men.",
        "görür | bakar | | ر ء ي",
    ],
    (79, 37): [
        FE_EMMA, MEN,
        "azdı | haddi aştı ; taşkınlık etti | | ط غ ي",
    ],
    (79, 38): [
        "ve tercih etti | ve üstün tuttu | | ء ث ر",
        "hayatı | yaşamı | | ح ي ي",
        "dünya | yakın olan ; alçak olan | | د ن و",
    ],
    (79, 39): [
        FE_INNE,
        "cehennem | alevli ateş | | ج ح م",
        HIYE, MEVA,
    ],
    (79, 40): [
        VE_EMMA, MEN,
        "korktu | çekindi | | خ و ف",
        "makamından | huzurunda duracağı yerden ; yüceliğinden | durulacak yer | ق و م",
        "Rabbinin | sahibinin ; efendisinin | | ر ب ب | -hi: onun.",
        "ve alıkoydu | ve yasakladı ; ve engelledi | | ن ه ي",
        "nefsi | canı ; kendini | | ن ف س",
        AN,
        "arzu ; hevâ | istek ; keyfî istek ; heves | düşüş | ه و ي",
    ],
    (79, 41): [
        FE_INNE,
        "cennet | bahçe | | ج ن ن",
        HIYE, MEVA,
    ],
    (79, 42): [
        "sana soruyorlar | senden soruyorlar | | س ء ل",
        AN,
        "kıyamet | saat ; o an ; son saat | zaman parçası ; vakit | س و ع",
        "ne zaman | hangi vakit | | | Eyyâne: soru edatı.",
        "demir atması ; gelip durması | kopacağı vakit ; gerçekleşmesi ; varış zamanı | | ر س و",
    ],
    (79, 43): [
        "nerede ; ne ilgin var | ne ilgisi ; ne işin var | | | Fî ve mâ: neyin içinde.",
        "sen | | | | Zamir.",
        MIN,
        "onu anmak | onu söylemek ; onu bildirmek | | ذ ك ر",
    ],
    (79, 44): [
        ILA, RABBIKE,
        "onun sonu | onun bilgisinin sonu ; varacağı yer | | ن ه ي",
    ],
    (79, 45): [
        "ancak | yalnızca ; sadece | | | İnnemâ: sınırlama edatı.",
        "sen | | | | Zamir.",
        "uyaransın | korkutansın ; ikaz edensin | | ن ذ ر",
        MEN,
        "ondan korkar | ondan saygıyla korkar | | خ ش ي",
    ],
    (79, 46): [
        "sanki onlar | onlar sanki | | | Keenne: sanki; hum: onlar.",
        "gün | -dığı gün | | ي و م",
        "onu görürler | onu görecekleri | | ر ء ي",
        "2× kalmamışlar | durmamışlar ; beklememişler | | ل ب ث | Lem, sonraki fiili geçmiş zamanda olumsuz yapar.",
        ILLA,
        "bir akşam | akşam vakti ; öğleden sonrası | | ع ش و",
        EV, DUHA,
    ],
}
