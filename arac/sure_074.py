from kelimeler import (ALLAH_ONE, ELLEZINE, ILLA, EYYUHA, AMENU, VE_MA_SORU, EDRAKE, KELLA, BEL, SUMME, IZA, EV,
                       YEVMEIZIN, KITAB)

AD = "Müddessir"

KOK_EK = {
    "ت س ع": ["dokuz", "dokuzuncu olmak"],
    "ح م ر": ["eşek", "kırmızı olmak", "yaban eşeği"],
    "خ و ض": ["suya dalmak", "boş söze dalmak", "bir işe girişmek"],
    "د ث ر": ["bürünmek", "örtünmek", "silinip gitmek", "üstteki elbise"],
    "ر ه ن": ["rehin", "rehin bırakmak", "bağlı kalmak"],
    "س ق ر": ["yakmak", "güneşin kavurması", "cehennemin bir adı"],
    "س ل ك": ["yola girmek", "sokmak", "geçirmek, dizmek", "yol"],
    "ص ع د": ["yükselmek", "tırmanmak", "sarp yokuş", "zorluk"],
    "ع ن د": ["inat etmek", "direnmek", "haktan sapmak"],
    "ق س ر": ["zorlamak", "arslan", "avcılar, okçular"],
    "ن ف ر": ["ürküp kaçmak", "savaşa çıkmak", "topluluk, grup", "nefret etmek"],
    "ن ق ر": ["vurmak", "üflemek", "gagalamak", "oymak", "hurma çekirdeğindeki çukurcuk", "borazan"],
}

KUTILE = "kahrolsun | öldürülsün ; lanetlensin | öldürüldü | ق ت ل | Beddua."
KEYFE = "nasıl | ne biçimde | | | Keyfe: soru ve şaşma."
KADDERE = "ölçtü biçti | takdir etti ; tasarladı | | ق د ر"
HAZA = "bu | | | | İşaret zamiri."
IN_NEFY = "değil | -den başka değil | eğer | | İn: olumsuzluk, illâ ile sınırlama."
BESER = "insanlar için | insanlara ; insan için | beşer ; deri | ب ش ر | Li: için."
SEKAR = "Sekar | cehennemin bir adı ; yakıcı ateş | | س ق ر"
VE_MA_NEFY = "ve -madı | ve değil | | | Ve ve mâ olumsuzluk."
CEALNA = "yaptık | kıldık | | ج ع ل"
UTU = "verildi | kendilerine verilenler | | ء ت ي | Edilgen."
YESA = "diler | dilerse | | ش ي ء"
MEN_ = "kimi | kimseyi ; dilediğini | | | Men: ilgi zamiri."
NEKU = "-medik | olmadık ; idik | | ك و ن | Aslı nekun."
KUNNA = "ve idik | ve -ırdık | | ك و ن"
ASHAB = "halkı | sahipleri ; ehli | arkadaşları | ص ح ب"
TEZKIRE = "bir öğüttür | hatırlatma | | ذ ك ر"
EHL = "ehli | layık olan ; sahibi | ailesi | ء ه ل"

K = {
    (74, 1): [
        EYYUHA,
        "bürünüp sarınan | örtünen ; elbisesine sarılan | | د ث ر",
    ],
    (74, 2): [
        "kalk | ayağa kalk | | ق و م | Emir.",
        "ve uyar | uyar ; korkut | | ن ذ ر | Fe; emir.",
    ],
    (74, 3): [
        "ve Rabbini | Rabbini | | ر ب ب | -ke: senin.",
        "büyükle | yücelt ; tekbir getir | | ك ب ر | Fe; emir.",
    ],
    (74, 4): [
        "ve elbiseni | elbiseni | kalbini ; ahlakını ; ameli | ث و ب | -ke: senin.",
        "temizle | arındır | | ط ه ر | Fe; emir.",
    ],
    (74, 5): [
        "ve pislikten | pislik ; putlar ; günah | azap ; kıraat farkıyla ve'r-ricze | ر ج ز",
        "uzak dur | terk et ; ayrıl | | ه ج ر | Fe; emir.",
    ],
    (74, 6): [
        "ve -ma | | | | Ve ve lâ: yasaklama.",
        "iyilik edip başa kakma | minnet etme ; bağışta bulunma | kesme ; zayıflatma | م ن ن",
        "çoğunu umarak | çok görerek ; fazlasını bekleyerek | | ك ث ر",
    ],
    (74, 7): [
        "ve Rabbin için | Rabbin için | | ر ب ب | Li: için; -ke: senin.",
        "sabret | dayan | | ص ب ر | Fe; emir.",
    ],
    (74, 8): [
        "-dığında | -dığı zaman | ansızın | | Fe ve izâ.",
        "üflendi | vuruldu ; çalındı | gagalandı ; oyuldu | ن ق ر | Edilgen.",
        "-e | içine | | | Fî edatı.",
        "borazana | sura | | ن ق ر",
    ],
    (74, 9): [
        "işte o | o | | | Fe ve zâlike.",
        YEVMEIZIN,
        "bir gündür | gün | | ي و م",
        "zorlu | güç ; çetin | | ع س ر",
    ],
    (74, 10): [
        "-e | için ; üzerine | | | Alâ edatı.",
        "kâfirler | inkârcılar | nankörler | ك ف ر",
        "değildir | olmayan ; başka | | غ ي ر",
        "kolay | | | ي س ر",
    ],
    (74, 11): [
        "Beni bırak | Beni baş başa bırak | | و ذ ر | Emir; -nî: beni.",
        "ve kimseyle | ve kimseyi | | | Ve ve men.",
        "yarattım | var ettim | | خ ل ق",
        "tek başına | yalnız ; eşsiz | tek oğul | و ح د",
    ],
    (74, 12): [
        "ve verdim | ve kıldım | | ج ع ل",
        "ona | onun için | | | Li ve hu.",
        "bir mal | servet | | م و ل",
        "uzayıp giden | bol ; yayılmış | uzatılmış | م د د",
    ],
    (74, 13): [
        "ve oğullar | ve çocuklar | | ب ن ي",
        "yanında hazır duran | şahitler ; hazır bulunanlar | | ش ه د",
    ],
    (74, 14): [
        "ve düzledim | ve hazırladım ; ve döşedim | | م ه د",
        "ona | onun için | | | Li ve hu.",
        "iyice | tam bir düzleme | | م ه د",
    ],
    (74, 15): [
        SUMME,
        "umuyor | tamah ediyor ; istiyor | | ط م ع",
        "-mamı | ki | | | En.",
        "artırmamı | daha fazlasını vermemi | | ز ي د",
    ],
    (74, 16): [
        KELLA,
        "şüphesiz o | muhakkak o | | | İnne ve hu.",
        "idi | | | ك و ن",
        "âyetlerimize | delillerimize | | ء ي ي | Li: -e; -nâ: bizim.",
        "inatçı | direnen ; karşı koyan | | ع ن د",
    ],
    (74, 17): [
        "onu saracağım | onu zorlayacağım ; onu yükleyeceğim | onu sıkıştıracağım | ر ه ق | Se: gelecek; -hu: onu.",
        "sarp bir yokuşa | zorlu bir tırmanışa | cehennemde bir dağ | ص ع د",
    ],
    (74, 18): [
        "şüphesiz o | muhakkak o | | | İnne ve hu.",
        "düşündü | tasarladı | | ف ك ر",
        "ve ölçtü biçti | ve takdir etti | | ق د ر",
    ],
    (74, 19): [
        "kahrolsun | öldürülsün ; lanetlensin | öldürüldü | ق ت ل | Fe; beddua.",
        KEYFE, KADDERE,
    ],
    (74, 20): [SUMME, KUTILE, KEYFE, KADDERE],
    (74, 21): [
        SUMME,
        "baktı | düşündü | | ن ظ ر",
    ],
    (74, 22): [
        SUMME,
        "kaşlarını çattı | yüzünü astı | | ع ب س",
        "ve yüzünü ekşitti | ve somurttu | | ب س ر",
    ],
    (74, 23): [
        SUMME,
        "arkasını döndü | sırt çevirdi | | د ب ر",
        "ve büyüklendi | ve kibirlendi | | ك ب ر",
    ],
    (74, 24): [
        "ve dedi | | | ق و ل",
        IN_NEFY, HAZA, ILLA,
        "bir büyü | sihir | | س ح ر",
        "aktarılıp gelen | nakledilen ; rivayet edilen | tercih edilen | ء ث ر | Edilgen.",
    ],
    (74, 25): [
        IN_NEFY, HAZA, ILLA,
        "sözü | söz | | ق و ل",
        "insan | insanların ; beşer | deri | ب ش ر",
    ],
    (74, 26): [
        "onu sokacağım | onu yaslayacağım ; onu yakacağım | | ص ل ي | Se: gelecek; -hi: onu.",
        SEKAR,
    ],
    (74, 27): [VE_MA_SORU, EDRAKE,
               "nedir | ne ; nasıl bir şey | | | Mâ soru edatı; burada korkunçluğu vurgular.",
               SEKAR],
    (74, 28): [
        "-maz | ne | | | Lâ olumsuzluk edatı.",
        "bırakır | geride bırakır ; sağ bırakır | | ب ق ي",
        "ve -maz | ne de | | | Ve ve lâ.",
        "koyar | terk eder ; bırakır | | و ذ ر",
    ],
    (74, 29): [
        "kavurur | yakıp karartır ; görünür | susatan | ل و ح",
        "deriyi | insanları ; beşeri | deri | ب ش ر | Li: -i.",
    ],
    (74, 30): [
        "onun üzerinde | ona | | | Alâ ve hâ.",
        "dokuz | | | ت س ع",
        "on | | | ع ش ر",
    ],
    (74, 31): [
        VE_MA_NEFY, CEALNA,
        "görevlilerini | sahiplerini ; bekçilerini | | ص ح ب",
        "ateşin | ateş ; cehennem | | ن و ر",
        ILLA,
        "melekler | | elçiler | م ل ك | Bazı dilcilere göre kök ء ل ك: elçilik, haber götürmek.",
        VE_MA_NEFY, CEALNA,
        "sayılarını | sayılarını onların | | ع د د | -hum: onların.",
        ILLA,
        "bir sınama | fitne ; imtihan | | ف ت ن",
        "kimseler için | kimselere | | | Li ve ellezîne.",
        "inkâr ettiler | kâfir oldular | | ك ف ر",
        "kesin inansın diye | yakînen bilsin diye | | ي ق ن | Li: amaç.",
        ELLEZINE, UTU, KITAB,
        "ve artsın | ve çoğalsın | | ز ي د",
        ELLEZINE, AMENU,
        "iman | imanca ; inanç | | ء م ن",
        "ve -mesin | ve ne de | | | Ve ve lâ.",
        "kuşkuya düşmesin | şüphe etmesin | | ر ي ب",
        ELLEZINE, UTU, KITAB,
        "ve müminler | ve inananlar | | ء م ن",
        "ve desinler diye | ve söylesinler | | ق و ل | Li: amaç.",
        ELLEZINE,
        "-de | içinde | | | Fî edatı.",
        "kalplerinde | yüreklerinde | | ق ل ب | -him: onların.",
        "bir hastalık | hastalık ; şüphe | | م ر ض",
        "ve kâfirler | ve inkârcılar | | ك ف ر",
        "ne | neyi | | | Mâ ve zâ: soru.",
        "istedi | kastetti | | ر و د",
        ALLAH_ONE,
        "bununla | | | | Bi ve hâzâ.",
        "örnek olarak | misal ; benzetme | | م ث ل",
        "böylece | işte böyle | | | Ke ve zâlike.",
        "saptırır | sapıklıkta bırakır | | ض ل ل",
        ALLAH_ONE, MEN_, YESA,
        "ve iletir | ve doğru yola eriştirir | | ه د ي",
        MEN_, YESA,
        VE_MA_NEFY,
        "bilir | | | ع ل م",
        "ordularını | askerlerini | | ج ن د",
        "Rabbinin | | | ر ب ب | -ke: senin.",
        ILLA,
        "O | | | | Zamir.",
        VE_MA_NEFY,
        "bu | o | | | Zamir, dişil.",
        ILLA,
        "bir öğüt | hatırlatma | | ذ ك ر",
        BESER,
    ],
    (74, 32): [
        KELLA,
        "andolsun aya | ve ay | | ق م ر | Baştaki ve yemin edatıdır.",
    ],
    (74, 33): [
        "ve geceye | gece | | ل ي ل",
        "-dığında | zaman | | | İz: zaman edatı.",
        "dönüp gitti | arkasını döndü | kıraat farkıyla izâ debera | د ب ر",
    ],
    (74, 34): [
        "ve sabaha | sabah | | ص ب ح",
        IZA,
        "ağardı | aydınlandı | yüzünü açtı | س ف ر",
    ],
    (74, 35): [
        "şüphesiz o | muhakkak o | | | İnne ve hâ.",
        "elbette biridir | birisi | | و ح د | Le: pekiştirme.",
        "büyük olanlardan | büyük belalardan | | ك ب ر",
    ],
    (74, 36): [
        "bir uyarıcı | uyaran ; korkutucu | | ن ذ ر",
        BESER,
    ],
    (74, 37): [
        "kimse için | dileyen için | | | Li ve men.",
        "diledi | | | ش ي ء",
        "içinizden | sizden | | | Min ve kum.",
        "-mek | ki | | | En.",
        "öne geçmek | ilerlemek | | ق د م",
        EV,
        "geride kalmak | gerilemek | | ء خ ر",
    ],
    (74, 38): [
        "her | bütün | | ك ل ل",
        "can | kişi ; nefis | | ن ف س",
        "-dığına karşılık | şeyle | | | Bi ve mâ.",
        "kazandı | işledi | | ك س ب",
        "bir rehindir | bağlıdır ; tutsaktır | | ر ه ن",
    ],
    (74, 39): [
        ILLA,
        "halkı | sahipleri ; ehli | | ص ح ب",
        "sağın | sağ taraf | uğur ; yemin | ي م ن",
    ],
    (74, 40): [
        "-de | içinde | | | Fî edatı.",
        "bahçeler | cennetler | | ج ن ن",
        "birbirlerine sorarlar | soruşurlar | | س ء ل",
    ],
    (74, 41): [
        "-e | hakkında ; -den | | | An edatı.",
        "suçlular | günahkârlar | | ج ر م",
    ],
    (74, 42): [
        "ne | hangi şey | | | Mâ soru edatı.",
        "sizi soktu | sizi sürükledi | sizi götürdü | س ل ك | -kum: sizi.",
        "-e | içine | | | Fî edatı.",
        SEKAR,
    ],
    (74, 43): [
        "dediler | | | ق و ل",
        "-medik | değil | | | Lem: geçmişi olumsuz yapar.",
        NEKU,
        "-den | | | | Min edatı.",
        "namaz kılanlar | dua edenler | | ص ل و",
    ],
    (74, 44): [
        "ve -medik | ve değil | | | Ve ve lem.",
        NEKU,
        "doyurmazdık | yedirmezdik | | ط ع م",
        "yoksulu | miskini ; düşkünü | | س ك ن",
    ],
    (74, 45): [
        KUNNA,
        "dalardık | boş işlere dalardık | suya girerdik | خ و ض",
        "ile birlikte | beraber | | | Mea: birliktelik.",
        "dalanlar | boş işlere dalanlar | | خ و ض",
    ],
    (74, 46): [
        KUNNA,
        "yalanlardık | yalan sayardık | | ك ذ ب",
        "gününü | gün | | ي و م | Bi: -i.",
        "din | ceza ; hesap | itaat | د ي ن",
    ],
    (74, 47): [
        "sonunda | -inceye kadar | | | Hattâ edatı.",
        "bize geldi | bize ulaştı | | ء ت ي | -nâ: bize.",
        "kesin gerçek | ölüm ; yakîn | kesin bilgi | ي ق ن",
    ],
    (74, 48): [
        "artık -mez | öyleyse -mez | | | Fe ve mâ olumsuzluk.",
        "onlara fayda verir | onlara yarar | | ن ف ع | -hum: onlara.",
        "şefaati | aracılığı | çift yapma | ش ف ع",
        "şefaat edenlerin | aracılık edenlerin | | ش ف ع",
    ],
    (74, 49): [
        "ne oluyor | nesi var | | | Fe ve mâ: soru.",
        "onlara | onların | | | Li ve hum.",
        "-den | | | | An edatı.",
        "öğüt | hatırlatma | | ذ ك ر",
        "yüz çeviriyorlar | yüz çevirenler olarak | | ع ر ض",
    ],
    (74, 50): [
        "sanki onlar | | | | Keenne ve hum.",
        "yaban eşekleri | eşekler | | ح م ر",
        "ürkmüş | ürküp kaçan | kıraat farkıyla müstenfera: ürkütülmüş | ن ف ر",
    ],
    (74, 51): [
        "kaçmış | kaçtı | | ف ر ر | Dişil.",
        "-den | | | | Min edatı.",
        "arslandan | avcılardan ; okçulardan | kalabalık ses | ق س ر",
    ],
    (74, 52): [
        BEL,
        "istiyor | diliyor | | ر و د",
        "her | bütün | | ك ل ل",
        "biri | kişi ; adam | | م ر ء",
        "onlardan | içlerinden | | | Min ve hum.",
        "-mesini | ki | | | En.",
        "verilmesini | kendisine verilmesi | | ء ت ي | Edilgen.",
        "sayfalar | kitaplar | | ص ح ف",
        "açılıp yayılmış | açık | | ن ش ر",
    ],
    (74, 53): [
        KELLA, BEL,
        "-mazlar | değil | | | Lâ olumsuzluk edatı.",
        "korkarlar | | | خ و ف",
        "âhiretten | âhireti | | ء خ ر",
    ],
    (74, 54): [
        KELLA,
        "şüphesiz o | muhakkak o | | | İnne ve hu.",
        TEZKIRE,
    ],
    (74, 55): [
        "artık kim | dileyen | | | Fe ve men: şart.",
        "dilerse | | | ش ي ء",
        "onu hatırlar | onu anar | | ذ ك ر | -hu: onu.",
    ],
    (74, 56): [
        VE_MA_NEFY,
        "hatırlarlar | öğüt alırlar | kıraat farkıyla tezkürûne: hatırlarsınız | ذ ك ر",
        ILLA,
        "-mesi | ki | | | En.",
        "dilemesi | diler | | ش ي ء",
        ALLAH_ONE,
        "O | | | | Zamir.",
        EHL,
        "takvânın | sakınılmaya | korunma | و ق ي",
        "ve ehli | ve layık olan | | ء ه ل",
        "bağışlamanın | mağfiretin | örtme | غ ف ر",
    ],
}
