from kelimeler import HEL, YEVMEIZIN, VUCUH, MIN, ILLA, FI_DE, FIHA, ILA, KEYFE, MEN, INNE, SUMME

AD = "Gâşiye"

KOK_EK = {
    "خ ش ع": ["boyun eğmek", "huşu duymak", "sesi kısılmak", "alçalmak"],
    "ء ن ي": ["vakti gelmek", "kaynama noktasına varmak", "beklemek", "kap"],
    "ض ر ع": ["yalvarmak", "boyun eğmek", "meme", "zayıflamak"],
    "س م ن": ["semiz olmak", "şişmanlamak", "yağ"],
    "س م ع": ["işitmek", "dinlemek", "kabul etmek", "kulak"],
    "ل غ و": ["boş söz söylemek", "saçmalamak", "geçersiz saymak", "dil"],
    "س ر ر": ["sevinmek", "gizlemek, sır", "taht", "göbek bağı"],
    "ك و ب": ["kulpsuz bardak"],
    "ن م ر ق": ["yastık", "minder"],
    "ز ر ب": ["halı, döşek", "ağıl"],
    "ن ظ ر": ["bakmak", "düşünmek", "incelemek", "beklemek", "mühlet vermek"],
    "س ط ح": ["yaymak", "düzlemek", "dam, satıh"],
    "س ط ر": ["satır yazmak", "dizmek", "hükmetmek, egemen olmak"],
    "ك ب ر": ["büyük olmak", "büyüklenmek", "yaşlanmak", "tekbir getirmek"],
    "ء و ب": ["dönmek", "tövbe edip dönmek", "akşamleyin dönmek"],
}

VE_ILA = "ve -e | ve -e doğru | | | Ve ve ilâ."

K = {
    (88, 1): [
        HEL,
        "sana geldi | sana ulaştı | | ء ت ي",
        "haberi | sözü ; hikâyesi ; kıssası | | ح د ث",
        "her şeyi kuşatanın ; Gâşiye'nin | bürüyenin ; örtenin ; kıyametin | cehennem ateşinin ; örtünün | غ ش ي",
    ],
    (88, 2): [
        VUCUH, YEVMEIZIN,
        "aşağılanmış ; zelil | boynu bükük ; korkudan eğilmiş | huşu içinde, saygıyla eğilmiş | خ ش ع",
    ],
    (88, 3): [
        "çalışmış | çabalamış ; amel eden ; zahmet çeken | | ع م ل",
        "yorgun düşmüş | bitkin ; yorulmuş | | ن ص ب",
    ],
    (88, 4): [
        "girer | atılır ; yanar | | ص ل ي",
        "bir ateşe | ateşe | | ن و ر",
        "kızgın | kızışmış ; son derece sıcak ; yakıcı | koruyan | ح م ي",
    ],
    (88, 5): [
        "içirilir | kendisine su verilir | | س ق ي",
        MIN,
        "bir pınar | kaynak ; göze | göz | ع ي ن",
        "kaynar | son derece sıcak ; kaynamanın son noktasına varmış | vakti gelmiş | ء ن ي",
    ],
    (88, 6): [
        "yoktur | değildir | | | Leyse: değil.",
        "onlar için | onlara | | | Li ve hum.",
        "yiyecek | yemek ; azık | | ط ع م",
        ILLA, MIN,
        "dikenli bir ot ; darî | kuruyunca zehirli olan diken ; acı ot | cehennemde bir ağaç ; kokuşmuş yiyecek | ض ر ع",
    ],
    (88, 7): [
        "-maz | değil | | | Lâ olumsuzluk edatı.",
        "semirtir | besler ; şişmanlatır | | س م ن",
        "ve -maz | ne de | | | Ve ve lâ.",
        "kurtarır | fayda verir ; giderir | | غ ن ي",
        MIN,
        "açlık | açlığa ; kıtlık | | ج و ع",
    ],
    (88, 8): [
        VUCUH, YEVMEIZIN,
        "nimet içinde | yumuşak ; parlak ; mutlu ; bolluk içinde | | ن ع م",
    ],
    (88, 9): [
        "çabasından | çalışmasından ; yaptığından | | س ع ي | Li: -den dolayı; -hâ: onun.",
        "razı | hoşnut ; memnun | | ر ض ي",
    ],
    (88, 10): [
        FI_DE,
        "bir cennet | bahçe | | ج ن ن",
        "yüce | yüksek ; üstün ; değerli | | ع ل و",
    ],
    (88, 11): [
        "-maz | değil | | | Lâ olumsuzluk edatı.",
        "işitir | duyar | sen işitirsin | س م ع | Te ile: o işitir ya da sen işitirsin; bir kıraatte edilgen: işitilir.",
        FIHA,
        "boş söz | saçma söz ; anlamsız laf ; kötü söz | boş konuşan kişi | ل غ و",
    ],
    (88, 12): [
        FIHA,
        "bir pınar | kaynak ; göze | | ع ي ن",
        "akan | çağlayan | | ج ر ي",
    ],
    (88, 13): [
        FIHA,
        "tahtlar | sedirler ; divanlar | | س ر ر",
        "yükseltilmiş | yüksek ; değerli | | ر ف ع",
    ],
    (88, 14): [
        "ve kadehler | ve kulpsuz bardaklar ; ve testiler | | ك و ب",
        "konulmuş | hazır bırakılmış ; önlerine konmuş | | و ض ع",
    ],
    (88, 15): [
        "ve yastıklar | ve minderler | | ن م ر ق",
        "dizilmiş | sıralanmış | | ص ف ف",
    ],
    (88, 16): [
        "ve halılar | ve kilimler ; ve döşemeler | | ز ر ب",
        "serilmiş | yayılmış ; her yere döşenmiş | | ب ث ث",
    ],
    (88, 17): [
        "-maz mı | değil mi | | | E soru, fe bağlaç, lâ olumsuzluk.",
        "bakarlar | düşünürler ; incelerler | beklerler | ن ظ ر",
        ILA,
        "deve | develer | yağmur bulutları | ء ب ل",
        KEYFE,
        "yaratıldı | var edildi | | خ ل ق",
    ],
    (88, 18): [
        VE_ILA,
        "göğe | gök ; semaya | | س م و",
        KEYFE,
        "yükseltildi | kaldırıldı ; yüceltildi | | ر ف ع",
    ],
    (88, 19): [
        VE_ILA,
        "dağlar | dağlara | | ج ب ل",
        KEYFE,
        "dikildi | kuruldu ; sabitlendi | | ن ص ب",
    ],
    (88, 20): [
        VE_ILA,
        "yer | yeryüzü ; toprak | | ء ر ض",
        KEYFE,
        "yayıldı | düzlendi ; döşendi | | س ط ح",
    ],
    (88, 21): [
        "öyleyse öğüt ver | hatırlat ; uyar | | ذ ك ر",
        "ancak | yalnızca ; sadece | | | İnnemâ: sınırlama edatı.",
        "sen | | | | Zamir.",
        "bir öğüt verici | hatırlatıcı ; uyarıcı | | ذ ك ر",
    ],
    (88, 22): [
        "değilsin | sen değilsin | | | Leyse ve te: sen.",
        "onların üzerinde | onlara | | | Alâ ve him.",
        "bir zorba | baskıcı ; zorlayıcı ; bekçi ; hükmeden | | س ط ر | Sâd ile yazılır, aslı س ط ر.",
    ],
    (88, 23): [
        ILLA, MEN,
        "yüz çevirdi | sırt çevirdi ; dönüp gitti | | و ل ي",
        "ve inkâr etti | ve kâfir oldu ; ve nankörlük etti | | ك ف ر",
    ],
    (88, 24): [
        "ona azap eder | onu cezalandırır | | ع ذ ب | Fe: bunun üzerine.",
        "Allah | | | ء ل ه",
        "azapla | azap ; ceza | | ع ذ ب",
        "en büyük | en ağır ; en şiddetli | | ك ب ر",
    ],
    (88, 25): [
        INNE,
        "Bizedir | Bize | | | İlâ ve nâ: Biz.",
        "dönüşleri | geri dönüşleri | | ء و ب",
    ],
    (88, 26): [
        SUMME, INNE,
        "Bize düşer | Bizim üzerimizedir | | | Alâ ve nâ: Biz.",
        "hesapları | sorguları ; hesaba çekilmeleri | | ح س ب",
    ],
}
