from kelimeler import (INSAN, FI_DE, VE_MA_SORU, EDRAKE, MA_NEDIR, SUMME, MIN, ELLEZINE, AMENU,
                       TEVASAV, ULAIKE, KEFERU, HUM, LEKAD, HALAKNA, EV)

AD = "Beled"

KOK_EK = {
    "ق س م": ["bölmek", "paylaştırmak", "yemin etmek", "pay"],
    "ح ل ل": ["çözmek", "konmak, yerleşmek", "helal olmak", "inmek"],
    "ك ب د": ["ciğer", "ortasına isabet etmek", "sıkıntı çekmek", "katlanmak"],
    "ه ل ك": ["helak olmak", "yok olmak", "ölmek", "tüketmek"],
    "ل ب د": ["yapışmak", "üst üste binmek", "keçe", "yerleşmek"],
    "ل س ن": ["dil", "lisan", "söz"],
    "ش ف ه": ["dudak", "ağızdan söylemek"],
    "ن ج د": ["yüksek yer", "yardım etmek", "cesur olmak", "açık yol"],
    "ق ح م": ["atılmak", "dalmak", "zorla girmek"],
    "ر ق ب": ["gözetlemek", "beklemek", "boyun", "köle"],
    "س غ ب": ["acıkmak", "açlık", "kıtlık"],
    "ت ر ب": ["toprak", "toprağa bulanmak", "yoksullaşmak", "akran"],
    "ي م ن": ["sağ", "uğur", "bereket", "yemin", "Yemen"],
    "ء ي ي": ["işaret", "alamet", "âyet", "mucize", "ibret"],
    "ش ء م": ["sol", "uğursuzluk", "Şam"],
}

BIHAZA = "bu | şu | | | Bi ve hâzâ: işaret zamiri, yakını gösterir."
BELED = "şehre | beldeye ; ülkeye ; Mekke'ye | | ب ل د"
EYAHSEBU = "sanıyor mu | zannediyor mu ; hesap ediyor mu | | ح س ب | E soru edatı."
EN = "-dığını | ki | | | En: fiili isim yapar."
AKABE = "sarp yokuş | sarp geçit ; zor engel | | ع ق ب"
ZA = "-li ; sahibi | olan | | ذ و ي"
ASHAB = "ehlidir | sahipleri ; arkadaşları ; halkı | | ص ح ب"

K = {
    (90, 1): [
        "hayır | öyle değil | -mam | | Yeminden önce gelen lâ; pekiştirme ya da reddetme için olduğu söylenir.",
        "yemin ederim | andolsun ; kasem ederim | | ق س م",
        BIHAZA, BELED,
    ],
    (90, 2): [
        "sen ... iken | ve sen | | | Ve burada hâl bildirir.",
        "yaşarken ; yerleşmiş | konaklamış ; bulunan | helal sayılan ; dokunulması serbest bırakılan ; ihramsız | ح ل ل | Hill, burada oturan ya da ona karşı her şey helal sayılan diye açıklanır.",
        BIHAZA,
        "şehirde | beldede ; Mekke'de | | ب ل د",
    ],
    (90, 3): [
        "ve doğurana | ve babaya | Âdem ; İbrahim | و ل د",
        "2× ve doğurduğuna | ve onun soyuna | ve doğurmayana | و ل د | Mâ ilgi zamiri: doğurduğu; bazı âlimlere göre olumsuz: doğurmayan.",
    ],
    (90, 4): [
        LEKAD, HALAKNA, INSAN, FI_DE,
        "meşakkat ; zahmet | sıkıntı ; yorgunluk ; güçlük | ciğer ; dik durma | ك ب د",
    ],
    (90, 5): [
        EYAHSEBU,
        EN,
        "2× asla güç yetiremeyeceğini | asla gücü yetmeyeceğini | asla daraltamayacağını | ق د ر | Len: geleceği kesin olumsuz yapar.",
        "ona | onun üzerine | | | Alâ ve hi.",
        "hiç kimse | bir kimse | | و ح د",
    ],
    (90, 6): [
        "der | söyler | | ق و ل",
        "harcadım | tükettim ; yok ettim ; saçıp savurdum | | ه ل ك",
        "mal | servet | | م و ل",
        "yığın yığın | üst üste yığılmış ; bol ; çok | | ل ب د",
    ],
    (90, 7): [
        EYAHSEBU,
        EN,
        "2× onu görmediğini | onu görmemiş olduğunu | | ر ء ي | Lem, sonraki fiili geçmiş zamanda olumsuz yapar.",
        "hiç kimse | bir kimse | | و ح د",
    ],
    (90, 8): [
        "2× kılmadık mı ; vermedik mi | yapmadık mı | | ج ع ل | Elem: soru ve olumsuzluk, -medi mi.",
        "ona | onun için | | | Li ve hu.",
        "iki göz | gözler | | ع ي ن",
    ],
    (90, 9): [
        "ve bir dil | ve konuşma | lisan ; lehçe ; övgü | ل س ن",
        "ve iki dudak | ve dudaklar | | ش ف ه",
    ],
    (90, 10): [
        "ve ona gösterdik | ve onu ilettik ; ve ona yol gösterdik | | ه د ي",
        "iki yolu | iki yüksek yolu ; hayır ve şer yolunu | iki meme | ن ج د",
    ],
    (90, 11): [
        "fakat -madı | ama değil | | | Fe ve lâ; lâ burada geçmişi olumsuz yapar.",
        "atıldı | göğüs gerdi ; dalıp aştı ; zorla girdi | | ق ح م",
        "sarp yokuşa | sarp geçide ; zor engele | | ع ق ب",
    ],
    (90, 12): [VE_MA_SORU, EDRAKE, MA_NEDIR, AKABE],
    (90, 13): [
        "çözmek | kurtarmak ; azat etmek | | ف ك ك",
        "bir boyun | köle ; esir ; kişi | | ر ق ب",
    ],
    (90, 14): [
        EV,
        "yedirmek | doyurmak ; yemek vermek | | ط ع م",
        FI_DE,
        "gün | günde | | ي و م",
        ZA,
        "açlık | kıtlık ; açlık çekilen | | س غ ب",
    ],
    (90, 15): [
        "bir yetimi | bir öksüzü | | ي ت م",
        ZA,
        "yakınlık | akrabalık ; yakın olma | | ق ر ب",
    ],
    (90, 16): [
        EV,
        "bir yoksulu | bir düşkünü ; bir muhtacı | | س ك ن",
        ZA,
        "toprağa yapışmışlık | yoksulluk ; sefalet ; perişanlık | | ت ر ب",
    ],
    (90, 17): [
        SUMME,
        "olmak ; oldu | idi | | ك و ن",
        MIN, ELLEZINE, AMENU, TEVASAV,
        "sabrı | dayanmayı ; direnmeyi ; katlanmayı ; sebatı | | ص ب ر | Bi edatı nesneyi gösterir.",
        TEVASAV,
        "merhameti | acımayı ; şefkati | | ر ح م",
    ],
    (90, 18): [
        ULAIKE, ASHAB,
        "sağın | sağ tarafın ; uğurun ; bereketin ; mutluluğun | | ي م ن",
    ],
    (90, 19): [
        "ve kimseler | ve onlar ki | | | Ve ve ellezîne.",
        KEFERU,
        "âyetlerimizi | işaretlerimizi ; delillerimizi ; mucizelerimizi | ibretlerimizi | ء ي ي | Bi edatı nesneyi gösterir; -nâ: Biz.",
        HUM, ASHAB,
        "solun | sol tarafın ; uğursuzluğun ; mutsuzluğun | | ش ء م",
    ],
    (90, 20): [
        "üzerlerindedir | onlara ; üstlerine | aleyhlerine | | Alâ ve him.",
        "bir ateş | ateş | | ن و ر",
        "kapıları kapatılmış | kilitlenmiş ; sıkıca kapanmış ; üstü örtülmüş | | و ص د",
    ],
}
