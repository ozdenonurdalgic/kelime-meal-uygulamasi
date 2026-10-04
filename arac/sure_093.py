from kelimeler import IZA, MIN, LEKE, RABBIKE, RABBIKE_I

AD = "Duhâ"

KOK_EK = {
    "ض ح و": ["kuşluk vakti", "güneşe çıkmak", "ortaya çıkmak", "kurban"],
    "س ج و": ["durgun olmak", "sakinleşmek", "örtmek"],
    "و د ع": ["bırakmak", "terk etmek", "veda etmek", "emanet bırakmak"],
    "ق ل ي": ["buğzetmek", "nefret etmek", "tavada kızartmak"],
    "ء خ ر": ["sonra olmak", "geri kalmak", "ertelemek", "ahiret", "son"],
    "ء و ل": ["dönmek", "ilk olmak", "yorum, tevil", "aile"],
    "و ج د": ["bulmak", "var olmak", "hissetmek", "kederlenmek", "zenginlik"],
    "ء و ي": ["sığınmak", "barınmak", "barındırmak", "merhamet etmek"],
    "ع ي ل": ["yoksul olmak", "aile geçindirmek", "ihtiyaç"],
    "ق ه ر": ["ezmek", "zorla boyun eğdirmek", "galip gelmek", "kahretmek"],
}

MA_NEFY = "-madı | değil ; hiç | ne | | Mâ olumsuzluk edatı."
VE_VECEDEKE = "ve seni buldu | ve seni gördü | | و ج د"
FE_EMMA = "öyleyse ... gelince | amma ; ise | | | Fe ve emmâ: -e gelince."
VE_EMMA = "ve ... gelince | ve amma ; ve ise | | | Ve ve emmâ: -e gelince."
FE_LA = "-me | yapma | | | Fe ve lâ: yasaklama."

K = {
    (93, 1): [
        "andolsun kuşluk vaktine | andolsun güneşin yükseldiği vakte ; andolsun gündüze | güneşin sıcaklığı | ض ح و | Baştaki ve yemin edatıdır.",
    ],
    (93, 2): [
        "ve geceye | ve gece | | ل ي ل",
        IZA,
        "sükûna erdi | durgunlaştı ; karanlığı her şeyi örttü ; sessizleşti | | س ج و",
    ],
    (93, 3): [
        MA_NEFY,
        "seni bıraktı | seni terk etti ; sana veda etti | | و د ع",
        RABBIKE,
        "ve -madı | ve değil | | | Ve ve mâ olumsuzluk.",
        "darıldı | buğzetti ; kızdı ; nefret etti | | ق ل ي",
    ],
    (93, 4): [
        "ve elbette sonrası | ve elbette ahiret ; ve son | | ء خ ر | Le: pekiştirme.",
        "hayırlıdır | daha iyidir | | خ ي ر",
        LEKE,
        MIN,
        "öncekinden | ilk ; dünya hayatı | | ء و ل",
    ],
    (93, 5): [
        "ve elbette ileride | ve mutlaka yakında | | | Ve, le ve sevfe.",
        "sana verecek | sana bağışlayacak ; sana ihsan edecek | | ع ط و",
        RABBIKE,
        "sen de razı olacaksın | ve hoşnut olacaksın | | ر ض ي",
    ],
    (93, 6): [
        "2× seni bulmadı mı | seni görmedi mi | | و ج د | Elem: soru ve olumsuzluk, -medi mi.",
        "yetim | öksüz ; babasız | | ي ت م",
        "barındırdı | sığınak verdi ; korudu ; yurt verdi | | ء و ي",
    ],
    (93, 7): [
        VE_VECEDEKE,
        "yolunu bilmez | yolu arayan ; şaşkın | kaybolmuş ; yitik | ض ل ل | Burada doğru yolun ayrıntısını bilmeyen, arayan anlamındadır.",
        "yol gösterdi | doğru yola iletti ; kılavuzluk etti | | ه د ي",
    ],
    (93, 8): [
        VE_VECEDEKE,
        "yoksul | fakir ; muhtaç | geçindirecek kalabalık ailesi olan | ع ي ل",
        "zengin etti | ihtiyaçtan kurtardı ; muhtaç bırakmadı | | غ ن ي",
    ],
    (93, 9): [
        FE_EMMA,
        "yetimi | öksüzü ; babasız çocuğu | | ي ت م",
        FE_LA,
        "ez | zorla boyun eğdir ; hor gör ; hakkını yeme | | ق ه ر",
    ],
    (93, 10): [
        VE_EMMA,
        "isteyeni | dilenciyi ; yardım isteyeni | soru soranı | س ء ل",
        FE_LA,
        "azarla | kovma ; bağırıp çağırma | | ن ه ر",
    ],
    (93, 11): [
        VE_EMMA,
        "nimetini | lütfunu ; iyiliğini | | ن ع م | Bi edatı konuyu gösterir.",
        RABBIKE_I,
        "anlat | söyle ; dile getir ; şükürle an | | ح د ث",
    ],
}
