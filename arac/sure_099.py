from kelimeler import IZA, INSAN, YEVMEIZIN, NAS_U

AD = "Zilzâl"

KOK_EK = {
    "ز ل ز ل": ["sarsmak", "sallamak", "deprem", "korkutmak"],
    "ء ر ض": ["yer", "toprak", "ülke", "yeryüzü"],
    "خ ر ج": ["çıkmak", "dışarı çıkmak", "çıkarmak", "vergi, haraç"],
    "ح د ث": ["konuşmak", "anlatmak", "yeni olmak", "meydana gelmek", "olay", "söz, hadis"],
    "و ح ي": ["vahyetmek", "gizlice bildirmek", "işaret etmek", "ilham etmek", "emretmek"],
    "ش ت ت": ["dağılmak", "ayrılmak", "dağınık olmak"],
    "ذ ر ر": ["serpmek", "saçmak", "zerre", "soy, zürriyet"],
}

ARD = "yer | yeryüzü ; toprak ; dünya | ülke | ء ر ض"
LEHA = "ona | onun için | | | Li ve hâ: ona, dişil."
MISKAL = "ağırlığınca | miktarınca ; tartısınca | | ث ق ل"
ZERRE = "zerre | en küçük parça ; küçük karınca ; toz zerresi | atom | ذ ر ر | Zerre: küçük karınca ya da havadaki toz; bugün atom için de kullanılır."
YAMEL = "işlerse | yaparsa | | ع م ل"
YERAHU = "onu görür | karşılığını görür ; onunla karşılaşır | | ر ء ي"

K = {
    (99, 1): [
        IZA,
        "sarsıldı | şiddetle sarsıldı ; depremle sallandı | | ز ل ز ل",
        ARD,
        "kendi sarsıntısıyla | kendine özgü sarsıntısı ile ; o büyük depremiyle | | ز ل ز ل",
    ],
    (99, 2): [
        "ve çıkardı | ve dışarı attı ; ve ortaya çıkardı | | خ ر ج",
        ARD,
        "ağırlıklarını | yüklerini ; içindekileri ; ölüleri ; hazineleri | günahları | ث ق ل",
    ],
    (99, 3): [
        "ve dedi | ve söyledi | | ق و ل",
        INSAN,
        "ne | ne var ; ne oluyor | değil | | Mâ soru edatı.",
        LEHA,
    ],
    (99, 4): [
        YEVMEIZIN,
        "anlatır | konuşur ; bildirir ; haber verir | | ح د ث",
        "haberlerini | olup bitenleri ; bildiklerini | | خ ب ر",
    ],
    (99, 5): [
        "çünkü | -dığı için ; -dığından | | | Bi: sebep; enne: -dığı.",
        "Rabbin | sahibin ; efendin ; seni yetiştiren | | ر ب ب",
        "vahyetti | bildirdi ; emretti ; içine bildirdi ; işaret etti | ilham etti | و ح ي",
        LEHA,
    ],
    (99, 6): [
        YEVMEIZIN,
        "çıkarlar | dönerler ; kabirlerinden çıkarlar ; ayrılıp giderler | | ص د ر",
        NAS_U,
        "bölük bölük | dağınık hâlde ; ayrı ayrı ; grup grup | | ش ت ت",
        "gösterilsin diye | görsünler diye ; kendilerine gösterilmesi için | | ر ء ي | Li: için; edilgen.",
        "amelleri | yaptıkları ; işleri | | ع م ل | -hum: onların.",
    ],
    (99, 7): [
        "kim | artık kim ; her kim | | | Fe ve men: şart.",
        YAMEL, MISKAL, ZERRE,
        "hayır | iyilik ; iyi iş | mal | خ ي ر",
        YERAHU,
    ],
    (99, 8): [
        "ve kim | ve her kim | | | Ve ve men: şart.",
        YAMEL, MISKAL, ZERRE,
        "şer | kötülük ; kötü iş | | ش ر ر",
        YERAHU,
    ],
}
