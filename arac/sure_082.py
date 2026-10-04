from kelimeler import (IZA, VE_IZA, EYYUHA, INSAN, KELLA, BEL, INNE, HUM, VE_MA_SORU, EDRAKE, MA_NEDIR, SUMME,
                       YEVMEIZIN, LA)

AD = "İnfitâr"

KOK_EK = {
    "ف ط ر": ["yarmak", "yaratmak", "oruç açmak", "yaratılış, fıtrat"],
    "ك و ك ب": ["yıldız", "parlamak"],
    "ن ث ر": ["saçmak", "dağıtmak", "düzyazı"],
    "ب ح ر": ["deniz", "genişlemek", "derinlemesine yarmak"],
    "غ ر ر": ["aldatmak", "kandırmak", "gurur", "tehlike"],
    "ع د ل": ["adil olmak", "eşit tutmak", "denk", "yönelmek, sapmak"],
    "ص و ر": ["şekil vermek", "tasvir etmek", "suret", "boru, sûr"],
    "غ ي ب": ["gözden kaybolmak", "gizli olmak", "gayb", "yokluk"],
}

EBRAR = "iyiler | hayırlılar ; iyilik edenler ; itaatkârlar | | ب ر ر"
LEFI = "elbette ... -dedir | kesinlikle içindedir | | | Le pekiştirme, fî: içinde."
DIN = "din ; hesap ve karşılık | hesap ; karşılık ; ceza | inanç ; itaat | د ي ن"
YEVMU = "günü | vakti | | ي و م"

K = {
    (82, 1): [
        IZA,
        "gök | sema | | س م و",
        "yarıldı | çatladı ; parçalandı | | ف ط ر",
    ],
    (82, 2): [
        VE_IZA,
        "yıldızlar | gezegenler ; parlak yıldızlar | | ك و ك ب",
        "saçıldı | dağıldı ; döküldü | | ن ث ر",
    ],
    (82, 3): [
        VE_IZA,
        "denizler | büyük sular | | ب ح ر",
        "akıtıldı | patlatıldı ; birbirine karıştırıldı ; fışkırtıldı | | ف ج ر",
    ],
    (82, 4): [
        VE_IZA,
        "kabirler | mezarlar | | ق ب ر",
        "altüst edildi | eşelenip çıkarıldı ; dağıtıldı | | ب ع ث ر",
    ],
    (82, 5): [
        "bilir | bildi ; öğrendi | | ع ل م",
        "her nefis ; bir nefis | kişi ; can | | ن ف س",
        "şeyi | -dığı şey | | | Mâ burada ilgi zamiridir.",
        "önden gönderdi | öne sürdü ; yaptı | | ق د م",
        "ve geri bıraktı | ve erteledi ; ve yapmadı ; ve arkasından bıraktı | | ء خ ر",
    ],
    (82, 6): [
        EYYUHA, INSAN,
        "ne | ne şey | | | Mâ soru edatı.",
        "seni aldattı | seni kandırdı ; seni cüretkâr yaptı ; seni gurura düşürdü | | غ ر ر",
        "Rabbine karşı | Rabbin hakkında | | ر ب ب | Bi edatı.",
        "cömert | kerem sahibi ; değerli ; şerefli | | ك ر م",
    ],
    (82, 7): [
        "ki O | o ki | | | İlgi zamiri, tekil.",
        "seni yarattı | seni var etti | | خ ل ق",
        "sana düzen verdi | seni düzgün yaptı | | س و ي | Fe: ardından.",
        "seni dengeli kıldı | seni orantılı yaptı ; seni doğrulttu | seni yöneltti | ع د ل | Bir kıraatte feadeleke okunur: seni dilediği surete yöneltti.",
    ],
    (82, 8): [
        "-de | içinde | | | Fî edatı.",
        "hangi | her ne ; hangi bir | | | Eyy: soru ya da belirsizlik.",
        "suret | şekil ; biçim ; görünüş | | ص و ر",
        "ki | | | | Mâ fazladan gelip pekiştirir.",
        "diledi | istedi | | ش ي ء",
        "seni birleştirdi | seni oluşturdu ; seni terkip etti | | ر ك ب",
    ],
    (82, 9): [
        KELLA, BEL,
        "yalanlıyorsunuz | yalan sayıyorsunuz ; inkâr ediyorsunuz | | ك ذ ب",
        "hesap ve karşılığı ; dini | ceza gününü | inancı ; yolu ; itaati | د ي ن | Bi edatı nesneyi gösterir.",
    ],
    (82, 10): [
        "oysa şüphesiz | ve muhakkak | | | Ve ve inne.",
        "üzerinizde | size | | | Alâ ve kum.",
        "elbette gözetleyiciler | koruyucular ; bekçiler ; kayıt tutanlar | | ح ف ظ | Le: pekiştirme.",
    ],
    (82, 11): [
        "değerli | şerefli ; cömert | | ك ر م",
        "yazıcılar | kayıt tutanlar ; kâtipler | | ك ت ب",
    ],
    (82, 12): [
        "bilirler | anlarlar | | ع ل م",
        "şeyi | -dığı şey | | | Mâ burada ilgi zamiridir.",
        "yapıyorsunuz | ediyorsunuz ; işliyorsunuz | | ف ع ل",
    ],
    (82, 13): [INNE, EBRAR, LEFI, "nimet | bolluk ; refah ; rahat hayat | | ن ع م"],
    (82, 14): [
        "ve şüphesiz | ve muhakkak | | | Ve ve inne.",
        "günaha dalanlar ; facirler | yoldan çıkmışlar ; ahlaksızlar | | ف ج ر",
        LEFI,
        "cehennem | alevli ateş ; kızgın ateş | | ج ح م",
    ],
    (82, 15): [
        "oraya girerler | onda yanarlar | | ص ل ي | -hâ: ona, dişil.",
        YEVMU, DIN,
    ],
    (82, 16): [
        "ve değildirler | ve değil | | | Ve ve mâ olumsuzluk.",
        HUM,
        "ondan | oradan | | | An ve hâ.",
        "uzak kalanlar | kaybolanlar ; gizlenenler ; ayrılanlar | | غ ي ب | Bi: pekiştirme.",
    ],
    (82, 17): [VE_MA_SORU, EDRAKE, MA_NEDIR, YEVMU, DIN],
    (82, 18): [SUMME, "ne | hangi şey | | | Mâ soru edatı.", EDRAKE, MA_NEDIR, YEVMU, DIN],
    (82, 19): [
        "gün | o gün | | ي و م",
        LA,
        "sahip olur | gücü yeter ; elinde tutar | | م ل ك",
        "bir nefis ; kimse | bir kişi ; bir can | | ن ف س",
        "bir nefis için | kimse için | | ن ف س | Li: için.",
        "bir şeye | hiçbir şeye | | ش ي ء",
        "ve emir | ve iş ; ve buyruk ; ve hüküm | | ء م ر",
        YEVMEIZIN,
        "Allah'ındır | Allah'a aittir | | ء ل ه | Li: aitlik.",
    ],
}
