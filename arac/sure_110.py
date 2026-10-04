from kelimeler import IZA, FI, ALLAH, NAS_I, INNEHU

AD = "Nasr"

KOK_EK = {
    "ج ي ء": ["gelmek", "varmak", "getirmek"],
    "ن ص ر": ["yardım etmek", "desteklemek", "zafer vermek", "kurtarmak", "korumak"],
    "ف ت ح": ["açmak", "fethetmek", "zafer kazanmak", "hükmetmek", "başlamak"],
    "ر ء ي": ["görmek", "bakmak", "düşünmek", "bilmek", "rüya görmek", "görüş, kanaat", "gösteriş yapmak"],
    "د خ ل": ["girmek", "içeri girmek", "dahil olmak", "karışmak, bozulmak"],
    "ف و ج": ["topluluk", "bölük", "akın etmek"],
    "س ب ح": ["yüzmek", "hızla gitmek", "uzaklaşmak", "tesbih etmek, Allah'ı noksanlıktan uzak tutmak", "nafile namaz kılmak"],
    "غ ف ر": ["örtmek", "gizlemek", "bağışlamak", "affetmek", "miğfer giymek"],
    "ت و ب": ["dönmek", "tövbe etmek", "pişman olup dönmek", "tövbeyi kabul etmek"],
}

K = {
    (110, 1): [
        IZA,
        "geldi | vardı ; ulaştı ; gerçekleşti | getirdi | ج ي ء",
        "yardımı | zaferi ; desteği ; galibiyeti | | ن ص ر",
        ALLAH,
        "ve fetih | ve açılış ; ve zafer ; ve Mekke'nin fethi | ve hüküm ; ve karar | ف ت ح",
    ],
    (110, 2): [
        "ve gördün | ve şahit oldun | ve bildin ; ve düşündün ; ve kanaat getirdin | ر ء ي",
        NAS_I,
        "girerlerken | girdiklerini ; dahil olduklarını | | د خ ل",
        FI,
        "dinine | yoluna ; itaatine ; boyun eğişine | hesabına ; karşılığına ; hükmüne | د ي ن",
        ALLAH,
        "bölük bölük | akın akın ; grup grup ; kalabalık topluluklar hâlinde | | ف و ج",
    ],
    (110, 3): [
        "öyleyse tesbih et ; yücelt | o hâlde noksanlıktan uzak tut ; eksiklikten arındır ; şanını yücelt | namaz kıl | س ب ح",
        "hamd ile ; övgüyle | hamd ederek ; övgü ile birlikte ; şükrederek | | ح م د | Bi edatı: ile.",
        "Rabbinin | Rabbini ; sahibinin ; efendinin ; seni yetiştirenin | | ر ب ب",
        "ve O'ndan bağışlanma dile | ve O'ndan af dile ; ve O'ndan mağfiret iste ; ve günahlarını örtmesini dile | | غ ف ر",
        INNEHU,
        "olagelmiştir ; -dır | oldu ; idi ; hep böyledir | var oldu | ك و ن | Kâne burada sürekliliği bildirir.",
        "tövbeleri çok kabul eden | affa çok yönelen ; tekrar tekrar merhametle dönen | çok tövbe eden | ت و ب | Tevvâb abartı biçimidir: çok, tekrar tekrar. Kul için çok tövbe eden demektir.",
    ],
}
