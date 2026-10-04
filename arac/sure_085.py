from kelimeler import (VES_SEMA, ZAT, HUM, ALA, ILLA, INNE, ELLEZINE, SUMME, LEHUM, AMENU, AMILU, SALIHAT, MIN,
                       INNEHU, HEL, BEL, KEFERU, FI_DE, RABBIKE_I)

AD = "Burûc"

KOK_EK = {
    "ب ر ج": ["yükselmek", "görünmek", "süslenip açılmak", "kule, burç"],
    "و ع د": ["vaat etmek", "söz vermek", "tehdit etmek"],
    "ق ت ل": ["öldürmek", "savaşmak", "lanetlemek"],
    "خ د د": ["yanak", "yarmak, çukur açmak"],
    "ق ع د": ["oturmak", "durmak", "geri kalmak", "pusu kurmak"],
    "ن ق م": ["öç almak", "cezalandırmak", "kusur bulup kızmak"],
    "ع ز ز": ["güçlü olmak", "üstün gelmek", "değerli olmak", "nadir olmak"],
    "ف ت ن": ["altını ateşte eritip denemek", "sınamak", "saptırmak", "yakmak", "fitne"],
    "ح ر ق": ["yakmak", "yanmak", "yangın"],
    "ف و ز": ["kurtulmak", "başarmak", "kazanmak", "çöl"],
    "ب ط ش": ["şiddetle yakalamak", "saldırmak", "zorbalık etmek"],
    "ب د ء": ["başlamak", "ilk kez yapmak", "yoktan var etmek"],
    "ع و د": ["dönmek", "tekrar etmek", "alışmak", "ziyaret etmek"],
    "و د د": ["sevmek", "dilemek", "arzu etmek", "dostluk"],
    "ع ر ش": ["çardak kurmak", "çatı", "taht"],
    "م ج د": ["şerefli olmak", "yüce olmak", "cömertlik"],
    "ج ن د": ["asker toplamak", "ordu", "yardımcı"],
    "ح و ط": ["çevirmek", "kuşatmak", "korumak", "duvar"],
    "ل و ح": ["görünmek", "parlamak", "levha", "yakıp karartmak"],
}

AZAB = "azabı | cezası ; işkencesi | | ع ذ ب"
MUMININ = "mümin erkekleri | inananları ; iman edenleri | | ء م ن"

K = {
    (85, 1): [
        VES_SEMA, ZAT,
        "burçlar | yıldız kümeleri ; yüksek konaklar ; kaleler | köşkler | ب ر ج",
    ],
    (85, 2): [
        "ve güne | ve o güne | | ي و م",
        "vaat edilen | vadedilmiş ; söz verilen | | و ع د",
    ],
    (85, 3): [
        "ve şahide | ve tanığa ; ve hazır bulunana | ve cuma gününe | ش ه د",
        "ve şahit olunana | ve görülene ; ve hazır bulunulana | ve arefe gününe ; ve kıyamet gününe | ش ه د",
    ],
    (85, 4): [
        "kahrolsun | lanetlensin ; öldürülsün | öldürüldü | ق ت ل",
        "sahipleri | ashabı ; halkı | | ص ح ب",
        "hendek | çukur ; derin yarık | | خ د د",
    ],
    (85, 5): [
        "ateşin | ateş | | ن و ر",
        ZAT,
        "yakıt | tutuşturucu ; odun | | و ق د",
    ],
    (85, 6): [
        "hani | o vakit | | | İz: geçmiş zaman edatı.",
        HUM,
        "onun başında | onun üzerinde ; kenarında | | | Alâ ve hâ.",
        "oturanlar | oturuyorlardı | | ق ع د",
    ],
    (85, 7): [
        "ve onlar | | | | Ve ve hum.",
        ALA,
        "şeye | -dığı şey | | | Mâ burada ilgi zamiridir.",
        "yaptıkları | ettikleri | | ف ع ل",
        "müminlere | inananlara | | ء م ن | Bi: -e.",
        "şahit | tanıklar ; seyirciler | | ش ه د",
    ],
    (85, 8): [
        "ve -madılar | ve değil | | | Ve ve mâ olumsuzluk.",
        "intikam aldılar | kusur buldular ; beğenmediler ; öç aldılar ; kızdılar | | ن ق م",
        "onlardan | onlara | | | Min ve hum.",
        ILLA,
        "-dıkları için | -dıklarını | | | En: fiili isim yapar.",
        "iman ettiler | inandılar | | ء م ن",
        "Allah'a | | | ء ل ه | Bi: -e.",
        "üstün ; aziz | güçlü ; yenilmez ; değerli ; izzet sahibi | nadir | ع ز ز",
        "övgüye layık ; hamîd | övülen ; her türlü övgüye değer | | ح م د",
    ],
    (85, 9): [
        "ki O | o ki | | | İlgi zamiri, tekil.",
        "O'nundur | O'na aittir | | | Li ve hu.",
        "mülkü | egemenliği ; hükümranlığı ; sahipliği | | م ل ك",
        "göklerin | semaların | | س م و",
        "ve yerin | ve yeryüzünün | | ء ر ض",
        "ve Allah | | | ء ل ه",
        ALA,
        "her | bütün | | ك ل ل",
        "şey | nesne | | ش ي ء",
        "şahittir | görüp gözetendir ; tanıktır | | ش ه د",
    ],
    (85, 10): [
        INNE, ELLEZINE,
        "eziyet ettiler ; fitneye uğrattılar | işkence ettiler ; dinlerinden döndürmeye çalıştılar ; ateşte yaktılar | sınadılar ; saptırdılar | ف ت ن",
        MUMININ,
        "ve mümin kadınları | ve inanan kadınları | | ء م ن",
        SUMME,
        "2× tövbe etmediler | pişman olup dönmediler | | ت و ب | Lem, sonraki fiili geçmiş zamanda olumsuz yapar.",
        "onlar için vardır | artık onlarındır | | | Fe, li ve hum.",
        AZAB,
        "cehennemin | cehennem | | ج ه ن م",
        "ve onlar için vardır | ve onlarındır | | | Ve, li ve hum.",
        AZAB,
        "yangın | yakıcı ateş ; yanma | | ح ر ق",
    ],
    (85, 11): [
        INNE, ELLEZINE, AMENU, AMILU, SALIHAT, LEHUM,
        "cennetler | bahçeler | | ج ن ن",
        "akar | akan ; çağlar | | ج ر ي",
        MIN,
        "altı | altları | | ت ح ت",
        "ırmaklar | nehirler ; akarsular | | ن ه ر",
        "işte bu | bu | | | İşaret zamiri.",
        "kurtuluş | başarı ; zafer ; kazanç ; mutluluğa erme | | ف و ز",
        "büyük | büyük olan | | ك ب ر",
    ],
    (85, 12): [
        INNE,
        "yakalaması | yakalayıp cezalandırması ; şiddetle tutması | gücü | ب ط ش",
        RABBIKE_I,
        "elbette çok çetindir | kesinlikle şiddetlidir | | ش د د | Le: pekiştirme.",
    ],
    (85, 13): [
        INNEHU,
        "O | ta kendisi | | | Zamir, pekiştirir.",
        "başlatır | ilk defa yaratır ; var eder | | ب د ء",
        "ve geri getirir | ve tekrar yaratır ; ve yeniden diriltir | | ع و د",
    ],
    (85, 14): [
        "ve O | | | | Ve ve huve.",
        "çok bağışlayan | günahları örten ; affeden | | غ ف ر",
        "çok seven | sevgisi bol ; sevilen | | و د د",
    ],
    (85, 15): [
        "sahibi | -li ; olan | | ذ و ي",
        "Arş'ın | tahtın ; hükümranlık makamının | çardak ; çatı ; saltanat | ع ر ش",
        "yüce | şanı büyük ; şerefli ; cömert | | م ج د | Bir kıraatte el-mecîdi okunur ve Arş'ın sıfatı olur.",
    ],
    (85, 16): [
        "yapan | dilediğini mutlaka yapan ; çok yapan | | ف ع ل | Abartı biçimi.",
        "şeyi | -dığı şey | | | Li ve mâ.",
        "diler | ister | | ر و د",
    ],
    (85, 17): [
        HEL,
        "sana geldi | sana ulaştı | | ء ت ي",
        "haberi | sözü ; hikâyesi ; kıssası | | ح د ث",
        "orduların | askerlerin ; toplulukların | | ج ن د",
    ],
    (85, 18): [
        "Firavun'un | | | | Firavun, Mısır krallarının unvanı.",
        "ve Semûd'un | ve Semûd kavminin | | ث م د",
    ],
    (85, 19): [
        BEL, ELLEZINE, KEFERU, FI_DE,
        "yalanlama | yalan sayma ; inkâr | | ك ذ ب",
    ],
    (85, 20): [
        "ve Allah | | | ء ل ه",
        MIN,
        "arkalarından | her yanlarından | önlerinden | و ر ي | Verâ hem arka hem ön anlamına gelir.",
        "kuşatıcıdır | çepeçevre sarmıştır ; her şeyi bilir | | ح و ط",
    ],
    (85, 21): [
        BEL,
        "o | | | | Zamir.",
        "bir Kur'an | okunan kitap ; okuma | | ق ر ء",
        "şanı yüce | şerefli ; değerli | | م ج د",
    ],
    (85, 22): [
        FI_DE,
        "bir levha | tablet ; yazı tahtası | | ل و ح",
        "korunmuş | saklanmış ; değişmekten korunan | | ح ف ظ | Bir kıraatte mahfûzun okunur ve Kur'an'ın sıfatı olur.",
    ],
}
