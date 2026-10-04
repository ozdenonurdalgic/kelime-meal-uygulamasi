from kelimeler import (IZA, HEL, FI_DE, ELEM_TERE, KEYFE, FEALE, RABBIKE, ELLEZINE, ALEYHIM_U, INNE, FE_EMMA,
                       VE_EMMA, INSAN, KELLA, LA, ALA, YEVMEIZIN, YAKULU, AHAD, ILA, FIHA, VEL_LEYL)

AD = "Fecr"

KOK_EK = {
    "ع ش ر": ["on", "onda bir almak", "arkadaşlık etmek", "topluluk, aşiret"],
    "ش ف ع": ["çift yapmak", "eşlemek", "şefaat etmek, aracı olmak"],
    "و ت ر": ["tek olmak", "vitir", "öç, kan davası", "yay kirişi"],
    "س ر ي": ["gece yürümek", "gece yolculuğu", "sızmak"],
    "م ث ل": ["benzemek", "örnek", "misal", "ibret"],
    "ج و ب": ["kesmek", "oymak", "delip geçmek", "cevap vermek"],
    "ص خ ر": ["kaya", "sert taş"],
    "و د ي": ["vadi", "akmak", "kan bedeli, diyet"],
    "و ت د": ["kazık çakmak", "kazık", "sabitlemek"],
    "ف س د": ["bozulmak", "çürümek", "fesat çıkarmak"],
    "ص ب ب": ["dökmek", "akıtmak", "yağdırmak"],
    "س و ط": ["kamçı", "karıştırmak"],
    "ع ذ ب": ["azap etmek", "tatlı olmak", "engellemek"],
    "ر ص د": ["gözetlemek", "pusu kurmak", "beklemek"],
    "ب ل و": ["sınamak", "denemek", "eskimek", "bela"],
    "ر ز ق": ["rızık vermek", "nasip", "azık"],
    "ه و ن": ["hor görmek", "aşağılamak", "kolay olmak", "alçakgönüllülük"],
    "و ر ث": ["mirasçı olmak", "miras bırakmak", "miras"],
    "ل م م": ["toplamak", "bir araya getirmek", "hafif günah", "uğramak"],
    "ج م م": ["çok olmak", "toplanmak", "bolluk", "dinlenmek"],
    "د ك ك": ["dövüp ezmek", "düzlemek", "yerle bir etmek"],
    "ص ف ف": ["dizmek", "sıraya koymak", "saf", "kanat açmak"],
    "ق د م": ["önce gelmek", "öne geçmek", "sunmak", "ayak", "eski olmak"],
    "ح ي ي": ["yaşamak", "diri olmak", "utanmak", "yılan"],
    "و ث ق": ["sağlam bağlamak", "güvenmek", "söz, antlaşma"],
    "ط م ء ن": ["yatışmak", "huzur bulmak", "alçalmak"],
}

BILAD = "şehirler | ülkeler ; memleketler | | ب ل د"
DEKKA = "dövüle | ezile ; parça parça | | د ك ك"
SAFFA = "saf | sıra ; dizi | | ص ف ف"
MA_ZAID = "-dığı | ne zaman ki | | | Mâ burada fazladan gelip pekiştirir."
IBTELAHU = "onu sınadı | onu denedi ; onu imtihan etti | | ب ل و"
FEYEKULU = "der | söyler | | ق و ل | Fe: bunun üzerine."
RABBI = "Rabbim | sahibim ; efendim | | ر ب ب | Sondaki ya: benim."
ZI = "sahibi | -li ; olan | | ذ و ي"

K = {
    (89, 1): ["andolsun tan yerine ; andolsun fecre | andolsun şafağa ; andolsun sabaha | andolsun sabah namazına ; andolsun bayram sabahına | ف ج ر | Baştaki ve yemin edatıdır."],
    (89, 2): [
        "ve gecelere | ve gecelere andolsun | | ل ي ل",
        "on | on tane | | ع ش ر | Tefsirde Zilhicce'nin ilk on gecesi ya da Ramazan'ın son on gecesi.",
    ],
    (89, 3): [
        "ve çifte | ve çift olana | ve şefaate ; ve bayram gününe | ش ف ع",
        "ve teke | ve tek olana ; ve vitre | ve Allah'a ; ve Arefe gününe | و ت ر",
    ],
    (89, 4): [
        VEL_LEYL, IZA,
        "geçip gider | yürür ; akıp gider | gece yolculuğu yapar | س ر ي | Sondaki ya düşmüştür: yesrî.",
    ],
    (89, 5): [
        HEL, FI_DE,
        "bunda | bu | | | İşaret zamiri.",
        "bir yemin | kasem ; and | | ق س م",
        "sahibi için | olan için | | ذ و ي | Li ve zî.",
        "akıl | us ; anlayış | yasak ; kucak ; Hicr bölgesi | ح ج ر | Hicr: kişiyi kötülükten alıkoyan akıl.",
    ],
    (89, 6): [
        ELEM_TERE, KEYFE, FEALE, RABBIKE,
        "Âd'a | Âd kavmine | | | Bi edatı: -e. Âd, Hûd peygamberin gönderildiği kavim.",
    ],
    (89, 7): [
        "İrem'e | İrem kavmine ; İrem şehrine | | | Âd'ın atası ya da şehri olduğu söylenir.",
        "sahibi | -li ; olan | | ذ و ي",
        "sütunlar | direkler ; yüksek binalar | uzun boylu insanlar ; çadır direkleri | ع م د",
    ],
    (89, 8): [
        "ki o | o ki | | | İlgi zamiri, tekil dişil.",
        "2× yaratılmadı | yaratılmamıştı ; var edilmedi | | خ ل ق | Lem, sonraki fiili geçmiş zamanda olumsuz yapar.",
        "benzeri | eşi ; dengi | | م ث ل | -hâ: onun, dişil.",
        "arasında | -de ; içinde | | | Fî edatı.",
        BILAD,
    ],
    (89, 9): [
        "ve Semûd'a | ve Semûd kavmine | | ث م د",
        ELLEZINE,
        "oydular | kestiler ; yontup ev yaptılar ; delip geçtiler | | ج و ب",
        "kayaları | kaya ; sert taşı | | ص خ ر",
        "vadide | dere yatağında | | و د ي | Bi: -de. Sondaki ya düşmüştür.",
    ],
    (89, 10): [
        "ve Firavun'a | | | | Firavun, Mısır krallarının unvanı.",
        ZI,
        "kazıklar | ordular ; büyük yapılar ; ehramlar | işkence kazıkları | و ت د",
    ],
    (89, 11): [
        ELLEZINE,
        "azdılar | haddi aştılar ; taşkınlık ettiler ; zorbalık ettiler | | ط غ ي",
        FI_DE, BILAD,
    ],
    (89, 12): [
        "ve çoğalttılar | ve arttırdılar | | ك ث ر",
        FIHA,
        "bozgunculuğu | bozukluğu ; fesadı ; kargaşayı | | ف س د",
    ],
    (89, 13): [
        "yağdırdı | döktü ; indirdi | | ص ب ب | Fe: bunun üzerine.",
        ALEYHIM_U, RABBIKE,
        "kamçısı | kırbacı ; parçası ; payı | karışım | س و ط",
        "azap | ceza ; işkence | | ع ذ ب",
    ],
    (89, 14): [
        INNE, RABBIKE,
        "elbette gözetleme yerindedir | pusudadır ; gözetlemektedir | | ر ص د | Le: pekiştirme; bi: -de.",
    ],
    (89, 15): [
        FE_EMMA, INSAN, IZA, MA_ZAID, IBTELAHU,
        "Rabbi | sahibi ; efendisi | | ر ب ب | -hu: onun.",
        "ve ona ikram etti | ve onu değerli kıldı ; ve onu şereflendirdi | | ك ر م",
        "ve ona nimet verdi | ve onu bolluk içinde yaşattı | | ن ع م",
        FEYEKULU, RABBI,
        "bana ikram etti | beni değerli kıldı ; beni şereflendirdi | | ك ر م | Sondaki ya düşmüştür.",
    ],
    (89, 16): [
        VE_EMMA, IZA, MA_ZAID, IBTELAHU,
        "ve daralttı | ve kıstı ; ve ölçüyle verdi | ve takdir etti | ق د ر",
        "ona | onun üzerine | | | Alâ ve hi.",
        "rızkını | geçimini ; nasibini | | ر ز ق",
        FEYEKULU, RABBI,
        "beni aşağıladı | beni hor gördü ; beni küçük düşürdü | | ه و ن | Sondaki ya düşmüştür.",
    ],
    (89, 17): [
        KELLA,
        "bilakis | aksine ; hatta | | | Bel: öncekini düzeltme ya da geçiş edatı.",
        "-mıyorsunuz | değil | | | Lâ olumsuzluk edatı.",
        "ikram ediyorsunuz | değer veriyorsunuz ; iyi davranıyorsunuz | | ك ر م",
        "yetime | öksüze ; babasız çocuğa | | ي ت م",
    ],
    (89, 18): [
        "ve -mıyorsunuz | ve değil | | | Ve ve lâ.",
        "birbirinizi teşvik ediyorsunuz | birbirinizi özendiriyorsunuz | | ح ض ض",
        ALA,
        "doyurmaya | yedirmeye ; yiyeceğine | | ط ع م",
        "yoksulun | düşkünün ; çaresizin ; muhtacın | | س ك ن",
    ],
    (89, 19): [
        "ve yiyorsunuz | ve tüketiyorsunuz | | ء ك ل",
        "mirası | kalıtı ; geride kalan malı | | و ر ث",
        "yiyişle | yemek ; yiyerek | | ء ك ل",
        "silip süpürürcesine | toplayıp ; helal haram demeden ; hepsini birden | | ل م م",
    ],
    (89, 20): [
        "ve seviyorsunuz | ve düşkünsünüz | | ح ب ب",
        "malı | serveti ; varlığı | | م و ل",
        "bir sevgiyle | sevgi | | ح ب ب",
        "pek çok | aşırı ; bol ; yığın yığın | | ج م م",
    ],
    (89, 21): [
        KELLA, IZA,
        "dövüldü | ezildi ; dümdüz edildi ; yerle bir edildi | | د ك ك",
        "yer | yeryüzü ; toprak | | ء ر ض",
        DEKKA, DEKKA,
    ],
    (89, 22): [
        "ve geldi | ve vardı | | ج ي ء",
        RABBIKE,
        "ve melekler | ve melek | | ء ل ك | Tekil kelime cins anlamıyla bütün melekleri kapsar.",
        SAFFA, SAFFA,
    ],
    (89, 23): [
        "ve getirildi | ve yaklaştırıldı | | ج ي ء",
        YEVMEIZIN,
        "cehennem | cehennemin kendisi | | ج ه ن م | Bi edatı getirilenin kendisini gösterir.",
        YEVMEIZIN,
        "hatırlar | anar ; düşünür ; öğüt alır | | ذ ك ر",
        INSAN,
        "ama nereden | ve nasıl ; ne faydası var | | | Ennâ: nereden, nasıl; soru.",
        "ona | onun için | | | Li ve hu.",
        "hatırlama | öğüt alma ; anma | | ذ ك ر",
    ],
    (89, 24): [
        YAKULU,
        "keşke ben | ah keşke | | | Yâ seslenme, leyte: keşke, -nî: ben.",
        "önceden gönderseydim | öne sürseydim ; hazırlasaydım | | ق د م",
        "hayatım için | ahiret hayatım için ; yaşamım için | hayatımda | ح ي ي",
    ],
    (89, 25): [
        "o gün | işte o gün | | ي و م | Fe, yevme ve iz.",
        LA,
        "azap eder | cezalandırır | | ع ذ ب | Bir kıraatte edilgen okunur: kimse onun gibi azaba uğratılmaz.",
        "O'nun azabı gibi | O'nun azabını | onun hak ettiği azabı | ع ذ ب | Zamir Allah'a ya da insana dönebilir.",
        AHAD,
    ],
    (89, 26): [
        "ve -maz | ve değil | | | Ve ve lâ.",
        "bağlar | zincire vurur ; sıkıca bağlar | | و ث ق",
        "O'nun bağlaması gibi | O'nun bağını | | و ث ق",
        AHAD,
    ],
    (89, 27): [
        "ey | ey sen | | | Yâ ve eyyetühâ: dişil seslenme.",
        "nefis | can ; ruh ; kişi | | ن ف س",
        "huzura ermiş ; mutmain | yatışmış ; kesin inanmış ; güven bulmuş | | ط م ء ن",
    ],
    (89, 28): [
        "dön | geri dön | | ر ج ع | Emir, dişil.",
        ILA,
        "Rabbin | sahibin ; efendin | | ر ب ب | -ki: sen, dişil.",
        "razı olmuş olarak | hoşnut olarak | | ر ض ي",
        "razı olunmuş olarak | beğenilmiş ; hoşnut olunan | | ر ض ي",
    ],
    (89, 29): [
        "gir | dahil ol | | د خ ل | Fe ve emir, dişil.",
        "arasına | -e ; içine | | | Fî edatı.",
        "kullarımın | kölelerimin | | ع ب د | Sondaki ya: benim.",
    ],
    (89, 30): [
        "ve gir | ve dahil ol | | د خ ل",
        "cennetime | bahçeme | | ج ن ن | Sondaki ya: benim.",
    ],
}
