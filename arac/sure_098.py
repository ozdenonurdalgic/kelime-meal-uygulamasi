from kelimeler import ELLEZINE, MIN, HATTA, ILLA, INNE, HUM, FI_DE, AN

AD = "Beyyine"

KOK_EK = {
    "ء ه ل": ["aile", "ev halkı", "sahip", "layık olmak", "ehil", "evlenmek"],
    "ك ت ب": ["yazmak", "farz kılmak", "hükmetmek", "toplamak", "kitap", "mektup"],
    "ش ر ك": ["ortak olmak", "ortak koşmak", "ortaklık", "tuzak ağı"],
    "ف ك ك": ["ayırmak", "çözmek", "açmak", "kurtarmak, köle azat etmek", "çene"],
    "ء ت ي": ["gelmek", "getirmek", "vermek", "yapmak"],
    "ب ي ن": ["açık olmak", "açıklamak", "ayırmak", "ara, arasında"],
    "ت ل و": ["izlemek", "ardından gelmek", "okumak"],
    "ص ح ف": ["sayfa", "yazılı yaprak", "çanak", "yanlış okumak"],
    "ط ه ر": ["temiz olmak", "arınmak", "temizlemek", "abdest almak"],
    "ف ر ق": ["ayırmak", "ayrılmak", "bölmek", "fark etmek", "korkmak", "topluluk, fırka"],
    "ب ع د": ["uzak olmak", "sonra", "uzaklaşmak", "helak olmak"],
    "ء م ر": ["emretmek", "buyurmak", "iş, emir", "danışmak", "çoğalmak"],
    "خ ل ص": ["saf olmak", "arınmak", "kurtulmak", "katıksız olmak", "seçmek"],
    "ح ن ف": ["eğilmek", "yönelmek", "ayağı içe dönük olmak", "batıldan hakka meyletmek"],
    "ز ك و": ["artmak", "çoğalmak", "temizlenmek", "arınmak", "zekât"],
    "ج ه ن م": ["derin kuyu", "cehennem"],
    "ب ر ء": ["yaratmak", "kusursuz yaratmak", "iyileşmek", "uzak olmak, beri olmak"],
    "ج ز ي": ["karşılık vermek", "ödemek", "yetmek", "cezalandırmak", "vergi, cizye"],
    "ع د ن": ["bir yerde kalmak", "yerleşmek", "maden"],
    "ج ر ي": ["akmak", "koşmak", "gemi", "cariye", "gerçekleşmek"],
    "ت ح ت": ["alt", "altında"],
    "ن ه ر": ["akmak", "genişletmek", "azarlamak", "gündüz", "ırmak"],
    "ء ب د": ["ebedî olmak", "sürekli kalmak", "yabani olmak"],
    "خ ش ي": ["korkmak", "saygıyla korkmak", "çekinmek"],
}

KEFERU = "inkâr ettiler | kâfir oldular ; hakkı örttüler ; nankörlük ettiler | | ك ف ر"
EHLI = "ehli | sahipleri ; halkı ; mensupları | ailesi ; ev halkı ; layık olan | ء ه ل"
KITAB = "Kitap | yazılı kitap ; Tevrat ve İncil | yazı ; mektup ; hüküm, farz | ك ت ب"
MUSRIKIN = "ve müşrikler ; ve Allah'a ortak koşanlar | ve ortak tanıyanlar ; ve putperestler | | ش ر ك"
BEYYINE = "apaçık delil | açık belge ; kanıt ; açık işaret | şahit | ب ي ن"
ULAIKE = "işte onlar | onlar ; şunlar | | | İşaret zamiri, çoğul, uzağı gösterir."
BERIYYE = "yaratılmışların | yaratıkların ; halkın ; insanların | toprak | ب ر ء"
HALIDIN = "ebedî kalacaklar | sürekli kalanlar ; ölümsüz olarak | | خ ل د"
FIHA = "orada | onun içinde ; onda | | | Fî ve hâ: onda, dişil."
AMENU = "iman ettiler | inandılar ; güvendiler ; tasdik ettiler ; emin oldular | güvence verdiler | ء م ن"

K = {
    (98, 1): [
        "2× olmadı | değildi ; olmamıştı | | ك و ن | Lem, sonraki fiili geçmiş zamanda olumsuz yapar.",
        ELLEZINE, KEFERU, MIN, EHLI, KITAB, MUSRIKIN,
        "ayrılanlar | vazgeçenler ; kopanlar ; bırakanlar | çözülenler | ف ك ك",
        HATTA,
        "onlara gelir | onlara ulaşır | | ء ت ي | -hum: onlara.",
        BEYYINE,
    ],
    (98, 2): [
        "bir elçi | peygamber ; gönderilen ; resul | | ر س ل",
        MIN,
        "Allah | | | ء ل ه",
        "okur | okuyan ; ardı ardınca okur ; tilavet eder | arkasından gider | ت ل و",
        "sayfalar | yapraklar ; kitaplar ; yazılı sahifeler | | ص ح ف",
        "tertemiz | arındırılmış ; temizlenmiş ; batıldan uzak | | ط ه ر",
    ],
    (98, 3): [
        FIHA,
        "yazılar | kitaplar ; hükümler ; yazılı emirler | | ك ت ب",
        "dosdoğru | değerli ; sapmayan ; ayakta tutan ; kalıcı | | ق و م",
    ],
    (98, 4): [
        "ve -madı | ve değil | | | Ve ve mâ olumsuzluk.",
        "ayrılığa düştü | bölündü ; dağıldı ; ayrıldı | | ف ر ق",
        ELLEZINE,
        "verildi | kendilerine verilmiş olanlar | | ء ت ي | Edilgen.",
        KITAB,
        ILLA,
        MIN,
        "sonra | ardından ; -den sonra | uzaklık | ب ع د",
        "-dığı | -dıktan | | | Mâ burada fiili isim yapar.",
        "onlara geldi | onlara ulaştı | | ج ي ء",
        BEYYINE,
    ],
    (98, 5): [
        "ve -madı | ve değil | | | Ve ve mâ olumsuzluk.",
        "emrolundular | emredildi ; buyruldu | | ء م ر | Edilgen.",
        ILLA,
        "kulluk etsinler diye | ibadet etmeleri için ; tapsınlar diye | | ع ب د | Li: için.",
        "Allah'a | | | ء ل ه",
        "halis kılarak | arıtarak ; içtenlikle ; yalnız O'na yönelterek ; katıksız | | خ ل ص",
        "O'na | O'nun için | | | Li ve hu: O.",
        "dini | itaati ; kulluğu ; yolu | hesabı ; karşılığı | د ي ن",
        "hakka yönelenler olarak ; hanifler | batıldan yüz çevirenler ; tevhide eğilenler | İbrahim'in dinine uyanlar | ح ن ف",
        "ve kılsınlar | ve dosdoğru kılsınlar ; ve ayakta tutsunlar ; ve devam ettirsinler | | ق و م",
        "namazı | salâtı | duayı | ص ل و",
        "ve versinler | ve ödesinler | | ء ت ي",
        "zekâtı | arınma payını | arınmayı ; artmayı ; bereketi | ز ك و",
        "ve işte bu | ve bu | | | Ve ve zâlike: o.",
        "dinidir | yoludur ; itaatidir | | د ي ن",
        "dosdoğru olanın | dosdoğru milletin ; değerli olanın ; ayakta duranın | | ق و م | Tamlama: dosdoğru olanın dini, yani dosdoğru din.",
    ],
    (98, 6): [
        INNE, ELLEZINE, KEFERU, MIN, EHLI, KITAB, MUSRIKIN, FI_DE,
        "ateşi | ateş | | ن و ر",
        "cehennemin | cehennem | derin kuyu | ج ه ن م",
        HALIDIN, FIHA, ULAIKE, HUM,
        "en kötüsüdür | en şerlisi ; en fenası | | ش ر ر",
        BERIYYE,
    ],
    (98, 7): [
        INNE, ELLEZINE, AMENU,
        "ve yaptılar | ve işlediler ; ve çalıştılar ; ve amel ettiler | | ع م ل",
        "iyi işleri | salih amelleri ; yararlı işleri ; yerinde işleri ; uygun işleri | | ص ل ح",
        ULAIKE, HUM,
        "en hayırlısıdır | en iyisi | | خ ي ر",
        BERIYYE,
    ],
    (98, 8): [
        "karşılıkları | ödülleri ; mükâfatları | cezaları | ج ز ي | -hum: onların.",
        "katında | yanında ; nezdinde | | | İnde: yanında.",
        "Rablerinin | sahiplerinin ; efendilerinin | | ر ب ب",
        "cennetleri | bahçeleri ; ağaçlıklar | | ج ن ن",
        "ebedî kalış ; Adn | kalıcı yurt ; yerleşme | maden ; cennetin adlarından biri | ع د ن",
        "akar | akan ; çağlar | | ج ر ي",
        MIN,
        "altı | altları | | ت ح ت | -hâ: onun, dişil.",
        "ırmaklar | nehirler ; akarsular | | ن ه ر",
        HALIDIN, FIHA,
        "ebedî | sonsuza dek ; ebediyen ; hep | | ء ب د",
        "razı oldu | hoşnut oldu | | ر ض ي",
        "Allah | | | ء ل ه",
        "onlardan | onlar hakkında | | | An ve hum: onlar.",
        "ve razı oldular | ve hoşnut oldular | | ر ض ي",
        "O'ndan | O'nun hakkında | | | An ve hu: O.",
        "bu | işte bu | | | İşaret zamiri.",
        "kimse içindir | kim için ; kimsenin | | | Li ve men.",
        "korktu | saygıyla korktu ; ürperdi | | خ ش ي",
        "Rabbinden | Rabbini | | ر ب ب | -hu: onun.",
    ],
}
