from kelimeler import (ELLEZINE, ELLEZI, IZA, VE_IZA, NAS_U, EV, ULAIKE, KELLA, INNE, VE_MA_SORU, EDRAKE, MA_NEDIR,
                       YEVMEIZIN, ILLA, SUMME, INNEHUM, AN, BEL, ALA, MIN, HEL, KANU, YEFALUN, YUKEZZIBUN, KITAB_,
                       AMENU)

AD = "Mutaffifîn"

KOK_EK = {
    "ط ف ف": ["az olmak", "eksik vermek", "kıyı, kenar", "dolmaya yakın olmak"],
    "ك ي ل": ["ölçmek", "ölçek", "tartmak"],
    "و ف ي": ["sözünü tutmak", "tam vermek", "vefat etmek, ruhunu almak"],
    "ع ظ م": ["büyük olmak", "kemik", "yüceltmek"],
    "س ج ن": ["hapsetmek", "zindan"],
    "ر ق م": ["yazmak", "işaretlemek", "sayı", "nakış"],
    "ء ث م": ["günah işlemek", "suç", "günaha sokmak"],
    "ر ي ن": ["pas tutmak", "kaplamak", "galip gelmek"],
    "ح ج ب": ["örtmek", "perdelemek", "engellemek", "kaş", "kapıcı"],
    "ب ر ر": ["iyilik etmek", "doğru olmak", "itaat etmek", "kara, kara parçası", "buğday"],
    "ء ر ك": ["bir yerde kalmak", "erak ağacında otlamak", "süslü taht"],
    "ع ر ف": ["bilmek", "tanımak", "iyilik, marûf", "güzel koku", "yele"],
    "ن ض ر": ["parlamak", "tazelik", "yeşillik"],
    "ر ح ق": ["saf şarap"],
    "خ ت م": ["mühürlemek", "sona erdirmek", "son, mühür"],
    "م س ك": ["tutmak", "yapışmak", "cimrilik", "misk"],
    "م ز ج": ["karıştırmak", "mizaç, huy"],
    "س ن م": ["yüksek olmak", "hörgüç"],
    "ش ر ب": ["içmek", "içecek", "kana kana içmek"],
    "ج ر م": ["suç işlemek", "kesmek", "kazanmak", "ceset"],
    "ض ح ك": ["gülmek", "alay etmek", "açılmak"],
    "م ر ر": ["geçmek", "acı olmak", "defa"],
    "غ م ز": ["kaş göz etmek", "göz kırpmak", "ayıplamak"],
    "ف ك ه": ["meyve", "şakalaşmak", "keyiflenmek", "hayret etmek"],
    "ث و ب": ["dönmek", "karşılık, sevap", "elbise"],
}

FUCCAR = "günahkârların ; facirlerin | yoldan çıkmışların ; ahlaksızların | | ف ج ر"
LEFI = "elbette ... -dedir | kesinlikle içindedir | | | Le pekiştirme, fî: içinde."
SICCIN = "Siccîn | zindan ; en alt tabaka ; kayıt defteri | cehennem vadisi | س ج ن | Siccîn, kötülerin amellerinin yazıldığı kitap ya da en alttaki yer diye açıklanır."
ILLIYYUN = "İlliyyûn | en yüce yer ; yüksek makamlar ; yüceler yücesi | | ع ل و | İlliyyûn, iyilerin amellerinin yazıldığı kitap ya da en yüce yer diye açıklanır."
KITABUN = "bir kitap | yazı ; defter | | ك ت ب"
MERKUM = "yazılmış | işaretlenmiş ; çizilmiş ; açıkça yazılmış | | ر ق م"
EBRAR = "iyilerin | hayırlıların ; iyilik edenlerin ; itaatkârların | | ب ر ر"
ERAIK = "tahtlar | süslü koltuklar ; gölgelikli sedirler | | ء ر ك"
YENZURUN = "bakarlar | seyrederler | beklerler | ن ظ ر"
MUKARREBUN = "yakınlaştırılmışlar | Allah'a yakın olanlar ; mukarrebler | | ق ر ب"
YADHAKUN = "gülüyorlar | alay ediyorlar | | ض ح ك"
KUFFAR = "kâfirler | inkâr edenler ; inkârcılar | | ك ف ر"
INKALEBU = "döndüler | geri döndüler | | ق ل ب"
VEYL = "vay hâline | yazıklar olsun ; eyvah ; helak olsun | cehennemde bir vadi | و ي ل"

K = {
    (83, 1): [
        VEYL,
        "eksik ölçüp tartanların | ölçüde hile yapanların ; hakkı kısanların | | ط ف ف | Li: -e.",
    ],
    (83, 2): [
        ELLEZINE, IZA,
        "ölçerek aldılar | ölçüyle satın aldılar | | ك ي ل",
        "-den | aleyhine | | | Alâ burada insanlar aleyhine, onlardan anlamındadır.",
        NAS_U,
        "tam alırlar | eksiksiz isterler ; hakkını tamamen alırlar | | و ف ي",
    ],
    (83, 3): [
        VE_IZA,
        "onlara ölçtüler | onlar için ölçtüler | | ك ي ل | -hum: onlara.",
        EV,
        "onlara tarttılar | onlar için tarttılar | | و ز ن",
        "eksik verirler | zarara sokarlar ; kısarlar | | خ س ر",
    ],
    (83, 4): [
        "-maz mı | değil mi | dikkat edin ; iyi bilin | | E soru, lâ olumsuzluk; ya da elâ: dikkat çekme.",
        "sanır | düşünür | bilir | ظ ن ن",
        ULAIKE,
        "kendilerinin | onların | | | Enne ve hum.",
        "diriltilecekler | kabirden kaldırılacaklar | | ب ع ث",
    ],
    (83, 5): [
        "bir günde | bir gün için | | ي و م | Li: için.",
        "büyük | çok büyük ; korkunç ; önemli | | ع ظ م",
    ],
    (83, 6): [
        "gün | -dığı gün | | ي و م",
        "duracak | kalkacak ; ayağa kalkacak | | ق و م",
        NAS_U,
        "Rabbinin huzurunda ; Rabbi için | Rabbine | | ر ب ب | Li: için.",
        "âlemlerin | varlıkların ; dünyaların ; bütün yaratılmışların | | ع ل م",
    ],
    (83, 7): [KELLA, INNE, KITAB_, FUCCAR, LEFI, SICCIN],
    (83, 8): [VE_MA_SORU, EDRAKE, MA_NEDIR, SICCIN],
    (83, 9): [KITABUN, MERKUM],
    (83, 10): [
        VEYL, YEVMEIZIN,
        "yalanlayanların | yalan sayanların ; inkâr edenlerin | | ك ذ ب | Li: -e.",
    ],
    (83, 11): [
        ELLEZINE, YUKEZZIBUN,
        "gününü | günü | | ي و م | Bi edatı nesneyi gösterir.",
        "karşılığın ; hesabın | cezanın ; yargının | dinin ; inancın ; itaatin | د ي ن",
    ],
    (83, 12): [
        "ve -maz | ve değil | | | Ve ve mâ olumsuzluk.",
        "yalanlar | yalan sayar ; inkâr eder | | ك ذ ب",
        "onu | ona | | | Bi ve hi.",
        ILLA,
        "her | bütün | | ك ل ل",
        "aşırı giden | haddi aşan ; saldırgan | | ع د و",
        "günahkâr | günahı çok olan | | ء ث م",
    ],
    (83, 13): [
        IZA,
        "okundu | tilavet edildi | | ت ل و",
        "ona | karşısında | | | Alâ ve hi.",
        "âyetlerimiz | işaretlerimiz ; delillerimiz | | ء ي ي",
        "dedi | söyledi | | ق و ل",
        "masalları | yazıp düzülmüş hikâyeleri ; efsaneleri ; uydurmaları | | س ط ر",
        "öncekilerin | eskilerin ; geçmiş kuşakların | | ء و ل",
    ],
    (83, 14): [
        KELLA,
        "bilakis | aksine | | | Bel. Burada sekte vardır, kısa durulur.",
        "pas bağladı | kapladı ; örttü ; kararttı ; bürüdü | | ر ي ن",
        ALA,
        "kalplerinin | gönüllerinin | | ق ل ب",
        "şey | -dığı şey | | | Mâ burada ilgi zamiridir.",
        KANU,
        "kazanıyorlar | işliyorlar ; ediniyorlar | | ك س ب",
    ],
    (83, 15): [
        KELLA, INNEHUM, AN,
        "Rablerinin | sahiplerinin ; efendilerinin | | ر ب ب",
        YEVMEIZIN,
        "elbette perdelenmişlerdir | engellenmişlerdir ; mahrum bırakılmışlardır | | ح ج ب | Le: pekiştirme.",
    ],
    (83, 16): [
        SUMME, INNEHUM,
        "elbette girecekler | kesinlikle yanacaklar | | ص ل ي | Le: pekiştirme.",
        "cehenneme | alevli ateşe ; kızgın ateşe | | ج ح م",
    ],
    (83, 17): [
        SUMME,
        "denir | söylenir | | ق و ل | Edilgen.",
        "bu | işte bu | | | İşaret zamiri.",
        "şeydir ki | o ki | | | İlgi zamiri.",
        "idiniz | -ıyordunuz | | ك و ن",
        "onu | ona | | | Bi ve hi.",
        "yalanlıyorsunuz | yalan sayıyorsunuz ; inkâr ediyorsunuz | | ك ذ ب",
    ],
    (83, 18): [KELLA, INNE, KITAB_, EBRAR, LEFI, ILLIYYUN],
    (83, 19): [VE_MA_SORU, EDRAKE, MA_NEDIR, ILLIYYUN],
    (83, 20): [KITABUN, MERKUM],
    (83, 21): [
        "ona şahit olur | onu görür ; onun yanında hazır bulunur | | ش ه د",
        MUKARREBUN,
    ],
    (83, 22): [
        INNE, EBRAR, LEFI,
        "nimet | bolluk ; refah ; rahat hayat | | ن ع م",
    ],
    (83, 23): [ALA, ERAIK, YENZURUN],
    (83, 24): [
        "tanırsın | bilirsin ; fark edersin | | ع ر ف",
        "-de | içinde | | | Fî edatı.",
        "yüzlerinde | yüzleri | | و ج ه",
        "parıltısını | tazeliğini ; aydınlığını ; güzelliğini | | ن ض ر",
        "nimetin | bolluğun ; refahın | | ن ع م",
    ],
    (83, 25): [
        "içirilirler | kendilerine içirilir | | س ق ي",
        MIN,
        "halis bir içki | katıksız şarap ; saf içecek | | ر ح ق",
        "mühürlü | ağzı kapalı ; tadı misk ile biten | | خ ت م",
    ],
    (83, 26): [
        "mührü | sonu ; son yudumu | | خ ت م",
        "misktir ; güzel kokudur | misk kokusu | | م س ك",
        "ve bunun için | ve bunda | | | Ve ve fî.",
        "bu | işte bu | | | İşaret zamiri.",
        "yarışsınlar | istekle yarışsınlar ; birbirine özensinler | | ن ف س | Fe ve li: emir.",
        "yarışanlar | yarışmak isteyenler | | ن ف س",
    ],
    (83, 27): [
        "ve karışımı | ve katkısı | | م ز ج",
        MIN,
        "Tesnîm | yukarıdan akan pınar ; yüce kaynak | | س ن م | Cennette yüksekten akan bir pınarın adı.",
    ],
    (83, 28): [
        "bir pınar | kaynak ; göze | | ع ي ن",
        "içer | kana kana içer | | ش ر ب",
        "ondan | onunla | | | Bi ve hâ.",
        MUKARREBUN,
    ],
    (83, 29): [
        INNE, ELLEZINE,
        "suç işlediler | günah işlediler | | ج ر م",
        KANU,
        "-e | -den | | | Min edatı.",
        ELLEZINE, AMENU, YADHAKUN,
    ],
    (83, 30): [
        VE_IZA,
        "geçtiler | uğradılar | | م ر ر",
        "yanlarından | onlara | | | Bi ve him.",
        "birbirlerine kaş göz ederler | göz kırparlar ; işaretle alay ederler | | غ م ز",
    ],
    (83, 31): [
        VE_IZA, INKALEBU,
        "-e | -e doğru | | | İlâ edatı.",
        "ailelerine | ev halkına ; yakınlarına | | ء ه ل",
        INKALEBU,
        "keyifli | neşeli ; eğlenerek ; böbürlenerek | | ف ك ه",
    ],
    (83, 32): [
        VE_IZA,
        "onları gördüler | onlara rastladılar | | ر ء ي",
        "dediler | söylediler | | ق و ل",
        INNE,
        "bunlar | şunlar | | | İşaret zamiri, çoğul.",
        "elbette sapmışlardır | kesinlikle yolunu şaşırmışlardır | | ض ل ل | Le: pekiştirme.",
    ],
    (83, 33): [
        "oysa -madılar | ve değil | | | Ve ve mâ olumsuzluk.",
        "gönderildiler | yollandılar | | ر س ل | Edilgen.",
        "üzerlerine | onlara | | | Alâ ve him.",
        "bekçiler olarak | gözetleyiciler ; koruyucular | | ح ف ظ",
    ],
    (83, 34): [
        "bugün de | işte bugün | | ي و م | Fe ve el-yevm.",
        ELLEZINE, AMENU,
        "-e | -den | | | Min edatı.",
        KUFFAR, YADHAKUN,
    ],
    (83, 35): [ALA, ERAIK, YENZURUN],
    (83, 36): [
        HEL,
        "karşılığını buldu | karşılık verildi ; cezalandırıldı | sevap verildi | ث و ب",
        KUFFAR,
        "şeyin | -dığı şey | | | Mâ burada ilgi zamiridir.",
        KANU, YEFALUN,
    ],
}
