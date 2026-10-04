from kelimeler import (AN, HUM, KELLA, SUMME, INNE, MIN, ILLA, INNEHUM, KANU, MEN, FIHA, RABBIKE, ILA)

AD = "Nebe"

KOK_EK = {
    "ن ب ء": ["haber vermek", "önemli haber", "peygamber", "yükselmek"],
    "خ ل ف": ["arkasından gelmek", "halef olmak", "ayrılmak", "farklı olmak", "sözünden dönmek"],
    "م ه د": ["döşemek", "hazırlamak", "beşik"],
    "ن و م": ["uyumak", "uyku"],
    "س ب ت": ["kesmek", "dinlenmek", "cumartesi", "derin uyku"],
    "ل ب س": ["giymek", "örtmek", "karıştırmak"],
    "ف و ق": ["üst", "üstün olmak", "aşmak"],
    "س ب ع": ["yedi", "yırtıcı hayvan"],
    "س ر ج": ["kandil yakmak", "eyer"],
    "و ه ج": ["ateşin parlaması", "yanmak", "ısı"],
    "ث ج ج": ["bol akıtmak", "dökmek"],
    "ل ف ف": ["sarmak", "dürmek", "bir araya getirmek"],
    "و ق ت": ["vakit belirlemek", "vakit", "buluşma yeri"],
    "ن ف خ": ["üflemek", "şişirmek"],
    "ب و ب": ["kapı", "bölüm", "sınıflamak"],
    "س ر ب": ["akmak", "yol almak", "serap", "tünel"],
    "ح ق ب": ["uzun zaman", "çağ", "heybe, arkaya yük bağlamak"],
    "ذ و ق": ["tatmak", "denemek", "tat"],
    "ب ر د": ["soğuk olmak", "serinlemek", "dolu yağışı", "uyku"],
    "ح م م": ["ısınmak", "kaynar su", "yakın dost", "humma", "hamam"],
    "و ف ق": ["uymak", "uygun olmak", "başarılı kılmak"],
    "ر ج و": ["ummak", "beklemek", "korkmak", "kenar"],
    "ح ص ي": ["saymak", "çakıl taşı", "kuşatmak"],
    "ز ي د": ["artmak", "artırmak", "fazla"],
    "ك ع ب": ["topuk", "küp", "göğsün belirmesi", "Kâbe"],
    "ك ء س": ["kadeh"],
    "د ه ق": ["doldurmak", "sıkıca doldurmak"],
    "خ ط ب": ["hitap etmek", "konuşmak", "hutbe okumak", "kız istemek", "iş, mesele"],
    "ك ل م": ["konuşmak", "söz", "yaralamak"],
    "ص و ب": ["doğru olmak", "isabet etmek", "inmek, yağmak"],
}

SEYALEMUN = "yakında bilecekler | ileride öğrenecekler ; anlayacaklar | | ع ل م | Se: yakın gelecek."
CEALNA = "ve kıldık | ve yaptık | | ج ع ل"
FEKANET = "ve oldu | derken oldu | | ك و ن | Fe: ardından; dişil."
LA_YEDUKUN = "-mazlar | değil | | | Lâ olumsuzluk edatı."
CEZA = "bir karşılık | ödül ; mükâfat | ceza | ج ز ي"
MEAB = "bir dönüş yeri | varılacak yer ; barınak | | ء و ب"
RAHMAN = "Rahmân | merhameti bol olan ; rahmeti her şeyi kuşatan | | ر ح م | Yalnız Allah için kullanılan isim."
KIZZAB = "yalan | yalanlama | | ك ذ ب"
HISAB = "hesap | hesaba çekilme ; sorgu | | ح س ب"

K = {
    (78, 1): [
        "neyi ; ne hakkında | ne şeyden | | | An ve mâ: ne hakkında.",
        "birbirlerine soruyorlar | soruşturuyorlar ; birbirlerine danışıyorlar | | س ء ل",
    ],
    (78, 2): [
        "hakkında ; -den | -dan | | | An edatı.",
        "haber | önemli haber | peygamberlik haberi ; Kur'an ; öldükten sonra dirilme | ن ب ء",
        "büyük | çok büyük ; önemli | | ع ظ م",
    ],
    (78, 3): [
        "ki o | o ki | | | İlgi zamiri, tekil.",
        HUM,
        "onda | onun hakkında | | | Fî ve hi.",
        "ayrılığa düşmüşler | görüş ayrılığındalar ; çelişki içindeler | | خ ل ف",
    ],
    (78, 4): [KELLA, SEYALEMUN],
    (78, 5): [SUMME, KELLA, SEYALEMUN],
    (78, 6): [
        "2× kılmadık mı | yapmadık mı | | ج ع ل | Elem: soru ve olumsuzluk, -medi mi.",
        "yeri | yeryüzünü | | ء ر ض",
        "bir döşek | beşik ; yatak ; serilmiş yer | | م ه د",
    ],
    (78, 7): [
        "ve dağları | ve dağ kütlelerini | | ج ب ل",
        "kazıklar | direkler | | و ت د",
    ],
    (78, 8): [
        "ve sizi yarattık | ve sizi var ettik | | خ ل ق",
        "çiftler | eşler ; erkek ve dişi ; türler | | ز و ج",
    ],
    (78, 9): [
        CEALNA,
        "uykunuzu | uykunuz | | ن و م",
        "bir dinlenme | kesinti ; rahatlama ; ölüm benzeri uyku | | س ب ت",
    ],
    (78, 10): [
        CEALNA,
        "geceyi | gece | | ل ي ل",
        "bir örtü | elbise ; giysi | | ل ب س",
    ],
    (78, 11): [
        CEALNA,
        "gündüzü | gündüz | | ن ه ر",
        "geçim vakti | geçim ; yaşama vakti | | ع ي ش",
    ],
    (78, 12): [
        "ve bina ettik | ve kurduk | | ب ن ي",
        "üstünüze | üstünüzde | | ف و ق",
        "yedi | yedi tane | | س ب ع",
        "sağlam | güçlü ; sıkı | | ش د د",
    ],
    (78, 13): [
        CEALNA,
        "bir kandil | lamba ; ışık kaynağı ; güneş | | س ر ج",
        "parıl parıl yanan | ışık saçan ; ısı ve ışık veren ; alevli | | و ه ج",
    ],
    (78, 14): [
        "ve indirdik | ve yağdırdık | | ن ز ل",
        MIN,
        "yağmur yüklü bulutlar | sıkılıp yağan bulutlar | rüzgârlar | ع ص ر",
        "su | yağmur | | م و ه",
        "şarıl şarıl | bol bol dökülen ; sağanak | | ث ج ج",
    ],
    (78, 15): [
        "çıkaralım diye | bitirelim diye | | خ ر ج | Li: için.",
        "onunla | onun sayesinde | | | Bi ve hi.",
        "tane | tahıl ; hububat ; dane | | ح ب ب",
        "ve bitki | ve ot | | ن ب ت",
    ],
    (78, 16): [
        "ve bahçeler | ve cennetler | | ج ن ن",
        "iç içe | sarmaş dolaş ; sık ağaçlı ; ağaçları birbirine girmiş | | ل ف ف",
    ],
    (78, 17): [
        INNE,
        "günü | gün | | ي و م",
        "ayırma | hüküm ; hakla batılın ayrılması | | ف ص ل",
        "idi | olagelmiştir | | ك و ن",
        "belirlenmiş vakit | vakit ; buluşma zamanı | | و ق ت",
    ],
    (78, 18): [
        "gün | -dığı gün | | ي و م",
        "üfürülür | üflenir | | ن ف خ",
        "-e | içine | | | Fî edatı.",
        "Sûr | boru ; boynuz | suretler | ص و ر",
        "gelirsiniz | varırsınız | | ء ت ي | Fe: ardından.",
        "bölük bölük | akın akın ; grup grup | | ف و ج",
    ],
    (78, 19): [
        "ve açıldı | ve açılır | | ف ت ح",
        "gök | sema | | س م و",
        FEKANET,
        "kapılar | kapı kapı ; yollar | | ب و ب",
    ],
    (78, 20): [
        "ve yürütüldü | ve yerinden oynatıldı | | س ي ر",
        "dağlar | dağ kütleleri | | ج ب ل",
        FEKANET,
        "serap | yok gibi ; hayal | | س ر ب",
    ],
    (78, 21): [
        INNE,
        "cehennem | | derin kuyu | ج ه ن م",
        "idi | olagelmiştir | | ك و ن",
        "pusu yeri | gözetleme yeri ; bekleme yeri | | ر ص د",
    ],
    (78, 22): [
        "azgınlar için | haddi aşanlar için ; zorbalar için | | ط غ ي | Li: için.",
        MEAB,
    ],
    (78, 23): [
        "kalacaklar | kalıcılar | | ل ب ث",
        FIHA,
        "çağlar boyu | uzun zamanlar ; devirler | seksen yıllık dönemler | ح ق ب",
    ],
    (78, 24): [
        LA_YEDUKUN,
        "tadarlar | tadına bakarlar | | ذ و ق",
        FIHA,
        "serinlik | soğukluk | uyku | ب ر د",
        "ve ne de | ve değil | | | Ve ve lâ.",
        "içecek | içilecek bir şey | | ش ر ب",
    ],
    (78, 25): [
        ILLA,
        "kaynar su | çok sıcak su | yakın dost | ح م م",
        "ve irin | ve cerahat ; ve dondurucu soğuk ; ve pis akıntı | | غ س ق",
    ],
    (78, 26): [
        CEZA,
        "uygun | denk ; tam yerinde | | و ف ق",
    ],
    (78, 27): [
        INNEHUM, KANU,
        "-mıyorlar | değil | | | Lâ olumsuzluk edatı.",
        "umuyorlar | bekliyorlar | korkuyorlar | ر ج و",
        HISAB,
    ],
    (78, 28): [
        "ve yalanladılar | ve yalan saydılar | | ك ذ ب",
        "âyetlerimizi | işaretlerimizi ; delillerimizi | | ء ي ي | Bi edatı nesneyi gösterir.",
        "yalanladıkça | şiddetle yalanlama | | ك ذ ب",
    ],
    (78, 29): [
        "ve her | ve bütün | | ك ل ل",
        "şey | nesne | | ش ي ء",
        "onu sayıp tespit ettik | onu kaydettik ; onu saydık | | ح ص ي",
        "bir kitapta | yazı ile ; yazarak | | ك ت ب",
    ],
    (78, 30): [
        "tadın | tadına bakın | | ذ و ق | Fe ve emir.",
        "2× size asla artırmayacağız | size hiç artırmayacağız | | ز ي د | Fe ve len: geleceği kesin olumsuz yapar.",
        ILLA,
        "azap | ceza | | ع ذ ب",
    ],
    (78, 31): [
        INNE,
        "sakınanlar için | takva sahipleri için ; korunanlar için | | و ق ي | Li: için.",
        "bir kurtuluş | başarı ; kurtuluş yeri | | ف و ز",
    ],
    (78, 32): [
        "bahçeler | duvarla çevrili bahçeler | | ح د ق",
        "ve üzüm bağları | ve üzümler | | ع ن ب",
    ],
    (78, 33): [
        "ve göğüsleri belirmiş genç kızlar | ve genç kızlar | | ك ع ب",
        "yaşıtlar | akranlar ; eş yaşta | | ت ر ب",
    ],
    (78, 34): [
        "ve bir kadeh | ve içki dolu kadeh ; ve bardak | | ك ء س",
        "dolu | ağzına kadar dolu ; peş peşe sunulan | | د ه ق",
    ],
    (78, 35): [
        LA_YEDUKUN,
        "işitirler | duyarlar | | س م ع",
        FIHA,
        "boş söz | saçma söz ; anlamsız laf | | ل غ و",
        "ve ne de | ve değil | | | Ve ve lâ.",
        KIZZAB,
    ],
    (78, 36): [
        CEZA, MIN, RABBIKE,
        "bir bağış | ihsan ; ikram | | ع ط و",
        "hesaplı | yeterli ; bol ; amellere göre | | ح س ب | Hisâb burada yeterli ve bol anlamında da açıklanır.",
    ],
    (78, 37): [
        "Rabbi | sahibi ; efendisi | | ر ب ب",
        "göklerin | semaların | | س م و",
        "ve yerin | ve yeryüzünün | | ء ر ض",
        "ve ... olanın | ve -dığı şey | | | Ve ve mâ: ilgi zamiri.",
        "ikisi arasında | ikisinin arası | | ب ي ن | -humâ: ikisi.",
        RAHMAN,
        "-mazlar | değil | | | Lâ olumsuzluk edatı.",
        "güç yetirirler | sahip olurlar | | م ل ك",
        "O'na karşı ; O'ndan | O'nun huzurunda | | | Min ve hu.",
        "hitap etmeye | söz söylemeye ; konuşmaya | | خ ط ب",
    ],
    (78, 38): [
        "gün | -dığı gün | | ي و م",
        "durur | kalkar ; ayakta durur | | ق و م",
        "Ruh | Cebrail | can ; ruhlar ; büyük bir melek | ر و ح",
        "ve melekler | ve elçiler | | ء ل ك",
        "saf saf | sıra sıra ; dizi hâlinde | | ص ف ف",
        "-mazlar | değil | | | Lâ olumsuzluk edatı.",
        "konuşurlar | söz söylerler | | ك ل م",
        ILLA, MEN,
        "izin verdi | izin vermiş | | ء ذ ن",
        "ona | onun için | | | Li ve hu.",
        RAHMAN,
        "ve dedi | ve söyledi | | ق و ل",
        "doğruyu | isabetli sözü ; hak sözü | | ص و ب",
    ],
    (78, 39): [
        "işte o | o | | | İşaret zamiri.",
        "gün | o gün | | ي و م",
        "hak | gerçek ; kesin olan | | ح ق ق",
        "artık kim | öyleyse kim | | | Fe ve men.",
        "diledi | istedi | | ش ي ء",
        "tutar ; edinir | yapar ; seçer | | ء خ ذ",
        ILA,
        "Rabbi | sahibi ; efendisi | | ر ب ب | -hi: onun.",
        "bir dönüş yolu | varılacak yer ; dönüş | | ء و ب",
    ],
    (78, 40): [
        "şüphesiz Biz | muhakkak Biz | | | İnne ve nâ.",
        "sizi uyardık | sizi korkuttuk ; sizi ikaz ettik | | ن ذ ر",
        "bir azapla | azap ; ceza | | ع ذ ب",
        "yakın | yakında gelecek | | ق ر ب",
        "gün | -dığı gün | | ي و م",
        "bakar | görür | | ن ظ ر",
        "kişi | insan | | م ر ء",
        "şeyi | -dığı şey | | | Mâ burada ilgi zamiridir.",
        "önden gönderdi | öne sürdü ; yaptı | | ق د م",
        "iki eli | elleri | | ي د ي",
        "ve der | ve söyler | | ق و ل",
        "kâfir | inkâr eden | | ك ف ر",
        "keşke ben | ah keşke | | | Yâ seslenme, leyte: keşke, -nî: ben.",
        "olsaydım | olurdum | | ك و ن",
        "toprak | toz | | ت ر ب",
    ],
}
