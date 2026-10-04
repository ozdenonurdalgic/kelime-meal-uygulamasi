from kelimeler import EV, VE_EMMA, MEN, KELLA, FI_DE, INSAN, MIN, SUMME, IZA, ILA, YEVMEIZIN, VUCUH, ULAIKE

AD = "Abese"

KOK_EK = {
    "ع ب س": ["yüzünü ekşitmek", "kaş çatmak"],
    "ع م ي": ["kör olmak", "görmemek", "gönül körlüğü", "bilgisiz kalmak"],
    "ص د ي": ["karşı durmak", "yönelmek", "yankı", "susamak"],
    "س ف ر": ["yolculuk etmek", "açığa çıkmak", "sabahın aydınlanması", "yazmak, kitap", "elçilik"],
    "ن ط ف": ["damlamak", "sızmak", "su damlası"],
    "س ب ل": ["yol", "başak", "vakfetmek"],
    "ق ض ي": ["hükmetmek", "yerine getirmek", "bitirmek", "ölmek", "kaza"],
    "ن ب ت": ["bitmek", "bitki", "yetişmek"],
    "ع ن ب": ["üzüm"],
    "ق ض ب": ["kesmek", "biçmek", "dal"],
    "ن خ ل": ["hurma ağacı", "elemek"],
    "ح د ق": ["göz bebeği", "çevirmek, kuşatmak", "bahçe"],
    "غ ل ب": ["yenmek", "galip gelmek", "kalın boyunlu olmak"],
    "ء ب ب": ["ot, otlak", "hazırlanmak", "özlemek"],
    "م ت ع": ["faydalanmak", "eşya", "geçici zevk"],
    "ص خ خ": ["kulağı sağır edecek şekilde bağırmak", "vurmak"],
    "ف ر ر": ["kaçmak", "firar etmek", "sığınmak"],
    "ء خ و": ["kardeş", "kardeşlik", "dost"],
    "ش ء ن": ["iş", "durum", "önem"],
    "غ ب ر": ["toz", "geçip gitmek", "geride kalmak"],
    "ر ه ق": ["kaplamak", "yetişmek", "zorlamak", "günaha sürüklemek"],
    "ق ت ر": ["daraltmak", "cimrilik", "toz duman", "is"],
}

FE_ENTE = "sen | işte sen | | | Fe ve ente."
YEZZEKKA = "arınır | temizlenir | | ز ك و"
HALAKAHU = "onu yarattı | onu var etti | | خ ل ق"
SEBEBNA = "Biz ... ki | Bizim | | | Enne ve nâ; bir kıraatte innâ: şüphesiz Biz."

K = {
    (80, 1): [
        "yüzünü ekşitti | kaşlarını çattı ; surat astı | | ع ب س",
        "ve döndü | ve yüz çevirdi | | و ل ي",
    ],
    (80, 2): [
        "diye ; -dığı için | -den dolayı | | | En: fiili isim yapar.",
        "ona geldi | yanına geldi | | ج ي ء",
        "kör | görmeyen ; âmâ | | ع م ي",
    ],
    (80, 3): [
        "ve ne | ve hangi şey | | | Ve ve mâ soru.",
        "sana bildirir ; ne bilirsin | seni haberdar eder | | د ر ي",
        "belki o | umulur ki o | | | Lealle: umut edatı.",
        "arınacak | temizlenecek | | ز ك و",
    ],
    (80, 4): [
        EV,
        "öğüt alır | düşünür ; hatırlar | | ذ ك ر",
        "ve ona fayda verir | ve ona yarar | | ن ف ع",
        "öğüt | hatırlatma | | ذ ك ر",
    ],
    (80, 5): [
        "... gelince | amma ; ise | | | Emmâ: -e gelince.",
        MEN,
        "kendini ihtiyaçsız gördü | kendini yeterli saydı | zengin oldu | غ ن ي",
    ],
    (80, 6): [
        FE_ENTE,
        "ona | onun için | | | Li ve hu.",
        "yöneliyorsun | ilgi gösteriyorsun ; karşısına geçiyorsun ; peşine düşüyorsun | | ص د ي",
    ],
    (80, 7): [
        "oysa ne | ve ne | | | Ve ve mâ soru ya da olumsuzluk.",
        "sana | senin üzerine | | | Alâ ve ke.",
        "-mamasından | -mazsa | | | En ve lâ.",
        YEZZEKKA,
    ],
    (80, 8): [
        VE_EMMA, MEN,
        "sana geldi | yanına geldi | | ج ي ء",
        "koşarak | koşar ; çabalayarak | | س ع ي",
    ],
    (80, 9): [
        "ve o | o iken | | | Ve ve huve.",
        "korkar | saygıyla korkar ; ürperir | | خ ش ي",
    ],
    (80, 10): [
        FE_ENTE,
        "ondan | onunla | | | An ve hu.",
        "oyalanıyorsun | ilgilenmiyorsun ; başka şeyle meşgul oluyorsun | | ل ه و",
    ],
    (80, 11): [
        KELLA,
        "şüphesiz bu | muhakkak o | | | İnne ve hâ.",
        "bir öğüt | hatırlatma | | ذ ك ر",
    ],
    (80, 12): [
        "artık kim | öyleyse kim | | | Fe ve men.",
        "diledi | istedi | | ش ي ء",
        "onu anar | onu hatırlar ; ondan öğüt alır | | ذ ك ر",
    ],
    (80, 13): [
        FI_DE,
        "sayfalar | yapraklar ; kitaplar | | ص ح ف",
        "değerli | saygın ; ikram edilmiş | | ك ر م",
    ],
    (80, 14): [
        "yüceltilmiş | yüksek ; değerli | | ر ف ع",
        "tertemiz | arındırılmış | | ط ه ر",
    ],
    (80, 15): [
        "elleriyle | elleri ile | | ي د ي | Bi: ile.",
        "elçilerin | yazıcıların ; melek elçilerin ; kâtiplerin | yolcular | س ف ر",
    ],
    (80, 16): [
        "değerli | şerefli ; cömert | | ك ر م",
        "iyilik sahibi | itaatkâr ; iyi ; doğru | | ب ر ر",
    ],
    (80, 17): [
        "kahrolası | kahrolsun ; lanetlensin | öldürülsün | ق ت ل",
        INSAN,
        "ne | ne kadar | ne şey | | Mâ burada hayret bildirir: ne kadar!",
        "nankör | inkârcı | onu inkâra ne sürükledi | ك ف ر",
    ],
    (80, 18): [
        MIN,
        "hangi | ne | | | Eyy: soru.",
        "şey | nesne | | ش ي ء",
        HALAKAHU,
    ],
    (80, 19): [
        MIN,
        "bir su damlası ; nutfe | meni ; az su | | ن ط ف",
        HALAKAHU,
        "ve ona ölçü verdi | ve onu takdir etti ; ve onu evreden evreye geçirdi | | ق د ر",
    ],
    (80, 20): [
        SUMME,
        "yolu | çıkış yolunu ; hayır ve şer yolunu | | س ب ل",
        "ona kolaylaştırdı | ona açtı | | ي س ر",
    ],
    (80, 21): [
        SUMME,
        "onu öldürdü | onun canını aldı | | م و ت",
        "ve onu kabre koydurdu | ve ona kabir verdi ; ve gömülmesini sağladı | | ق ب ر",
    ],
    (80, 22): [
        SUMME, IZA,
        "diledi | istedi | | ش ي ء",
        "onu diriltir | onu kabrinden kaldırır | | ن ش ر",
    ],
    (80, 23): [
        KELLA,
        "2× henüz yerine getirmedi | yapmadı ; tamamlamadı | | ق ض ي | Lemmâ: henüz ... -medi.",
        "şeyi | -dığı şey | | | Mâ burada ilgi zamiridir.",
        "ona emretti | ona buyurdu | | ء م ر",
    ],
    (80, 24): [
        "bir baksın | düşünsün | | ن ظ ر | Fe ve li: emir.",
        INSAN, ILA,
        "yiyeceğine | yemeğine ; azığına | | ط ع م",
    ],
    (80, 25): [
        SEBEBNA,
        "döktük | yağdırdık | | ص ب ب",
        "suyu | yağmuru | | م و ه",
        "döktükçe | dökerek | | ص ب ب",
    ],
    (80, 26): [
        SUMME,
        "yardık | çatlattık | | ش ق ق",
        "yeri | toprağı | | ء ر ض",
        "yardıkça | yararak | | ش ق ق",
    ],
    (80, 27): [
        "bitirdik | yetiştirdik | | ن ب ت | Fe: ardından.",
        "orada | onda | | | Fî ve hâ.",
        "tane | tahıl ; hububat ; dane | | ح ب ب",
    ],
    (80, 28): [
        "ve üzüm | ve üzüm bağı | | ع ن ب",
        "ve yonca | ve yeşil yem ; ve biçilen ot ; ve sebze | | ق ض ب",
    ],
    (80, 29): [
        "ve zeytin | ve zeytin ağacı | | ز ي ت",
        "ve hurma | ve hurma ağaçları | | ن خ ل",
    ],
    (80, 30): [
        "ve bahçeler | ve duvarla çevrili bahçeler | | ح د ق",
        "sık ağaçlı | gür ; iri gövdeli ağaçlarla dolu | | غ ل ب",
    ],
    (80, 31): [
        "ve meyve | ve yemiş | | ف ك ه",
        "ve otlak | ve hayvan yemi ; ve ot | | ء ب ب",
    ],
    (80, 32): [
        "yararlanma için | fayda ; geçimlik | | م ت ع",
        "sizin | sizin için | | | Li ve kum.",
        "ve hayvanlarınızın | ve davarlarınızın | | ن ع م",
    ],
    (80, 33): [
        "-dığı zaman | öyleyse -dığında | | | Fe ve izâ.",
        "geldi | çattı | | ج ي ء",
        "kulakları sağır eden çığlık | kulak patlatan ses ; sûra üfleniş ; kıyamet | | ص خ خ",
    ],
    (80, 34): [
        "gün | -dığı gün | | ي و م",
        "kaçar | uzaklaşır | | ف ر ر",
        "kişi | insan | | م ر ء",
        MIN,
        "kardeşi | kardeşinden | | ء خ و",
    ],
    (80, 35): [
        "ve annesi | ve annesinden | | ء م م",
        "ve babası | ve babasından | | ء ب و",
    ],
    (80, 36): [
        "ve eşi | ve eşinden ; ve hanımından | | ص ح ب",
        "ve oğulları | ve oğullarından ; ve çocuklarından | | ب ن ي",
    ],
    (80, 37): [
        "her | her birinin | | ك ل ل | Li: için.",
        "kişinin | insanın | | م ر ء",
        "onlardan | aralarından | | | Min ve hum.",
        YEVMEIZIN,
        "bir iş | durum ; hâl ; mesele | | ش ء ن",
        "ona yeter | onu meşgul eder ; başkasını düşünmekten alıkoyar | | غ ن ي",
    ],
    (80, 38): [
        VUCUH, YEVMEIZIN,
        "ışıl ışıl | aydınlık ; parlak | | س ف ر",
    ],
    (80, 39): [
        "gülen | güler yüzlü | | ض ح ك",
        "sevinen | müjdelenmiş ; sevinçli | | ب ش ر",
    ],
    (80, 40): [
        "ve yüzler | ve kişiler | | و ج ه",
        YEVMEIZIN,
        "üzerlerinde | onların üstünde | | | Alâ ve hâ.",
        "toz | toz toprak | | غ ب ر",
    ],
    (80, 41): [
        "onları kaplar | onları bürür ; üzerlerine çöker | | ر ه ق",
        "bir karanlık | kara duman ; islilik ; kararma | | ق ت ر",
    ],
    (80, 42): [
        ULAIKE,
        "onlar | ta kendileri | | | Zamir, pekiştirir.",
        "kâfirlerdir | inkâr edenlerdir | | ك ف ر",
        "günaha dalanlardır ; facirlerdir | yoldan çıkmışlardır ; ahlaksızlardır | | ف ج ر",
    ],
}
