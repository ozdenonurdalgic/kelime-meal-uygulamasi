from kelimeler import (ALLAH_ONE, ALLAH, ELLEZINE, ELLEZI, INNE, ILLA, MIN, ILA, IZA, VE_IZA, EV, SUMME, KELLA, HUM,
                       ULAIKE, KEFERU, HATTA)

AD = "Meâric"

KOK_EK = {
    "ج د ث": ["kabir, mezar"],
    "ج ز ع": ["sızlanmak", "sabırsızlanmak", "feryat etmek", "vadiyi geçmek"],
    "خ م س": ["beş", "elli", "beşte bir"],
    "د و م": ["sürmek, devam etmek", "kalıcı olmak", "durgun su"],
    "ش م ل": ["sol", "kuzey", "kapsamak", "huy, tabiat"],
    "ش و ي": ["kavurmak", "kızartmak", "kafa derisi", "el ve ayak uçları"],
    "ع ر ج": ["yükselmek, çıkmak", "merdiven", "topallamak", "eğilmek"],
    "ع ز و": ["bölük, grup", "bir şeyi birine nispet etmek"],
    "ل ع ب": ["oynamak", "eğlenmek", "oyun", "salya"],
    "ه ط ع": ["boynunu uzatıp koşmak", "gözünü dikip bakmak", "seğirtmek"],
    "ه ل ع": ["hırslı olmak", "sabırsızlık", "aşırı korku"],
    "و ف ض": ["koşmak", "seğirtmek", "acele etmek"],
}

VE_ELLEZINE = "ve onlar ki | ve kimseler | | | Ve ve ellezîne."
ALA = "-e | üzerine | | | Alâ edatı."
SALATIHIM = "namazlarını | namazları | | ص ل و | -him: onların."
RABBIHIM = "Rablerinin | | | ر ب ب | -him: onların."
AZAB = "azabından | azabı | | ع ذ ب"
GAYR = "değildir | olmayan ; başka | | غ ي ر"
MESSEHU = "ona dokununca | ona dokundu ; ona isabet etti | | م س س | -hu: ona."
YUADUN = "vaat edildiler | tehdit edildiler | | و ع د | Edilgen."
YEVM = "gün | günü | | ي و م"
CENNAT = "cennetlerde | bahçeler | | ج ن ن"
INNA = "şüphesiz biz | | | | İnne ve nâ."
MINHUM = "onlardan | | | | Min ve hum."

K = {
    (70, 1): [
        "sordu | istedi | kıraat farkıyla sâle: aktı | س ء ل",
        "bir soran | isteyen | | س ء ل",
        "azabı | bir azabı | | ع ذ ب | Bi: -i.",
        "gelecek | gerçekleşecek ; vuku bulacak | düşen | و ق ع",
    ],
    (70, 2): [
        "kâfirler için | inkârcılara | | ك ف ر | Li: için.",
        "yoktur | değildir | | | Leyse: olumsuzluk fiili.",
        "ona | onun | | | Li ve hu.",
        "geri çevirecek | savacak ; önleyecek | | د ف ع",
    ],
    (70, 3): [
        MIN, ALLAH,
        "sahibi | -li | | ذ و ي",
        "yükseliş yollarının | merdivenlerin ; basamakların | dereceler | ع ر ج",
    ],
    (70, 4): [
        "yükselir | çıkar | kıraat farkıyla ya'ruc | ع ر ج",
        "melekler | | elçiler | م ل ك | Bazı dilcilere göre kök ء ل ك: elçilik, haber götürmek.",
        "ve Rûh | ve Cebrail ; ve ruh | ve can | ر و ح",
        "O'na | | | | İlâ ve hi.",
        "-de | içinde | | | Fî edatı.",
        "bir günde | gün | | ي و م",
        "olan | idi | | ك و ن",
        "miktarı | ölçüsü ; süresi | | ق د ر | -hu: onun.",
        "elli | | | خ م س",
        "bin | | | ء ل ف",
        "yıl | sene | | س ن و",
    ],
    (70, 5): [
        "öyleyse sabret | sabret | | ص ب ر | Fe; emir.",
        "bir sabırla | sabır | | ص ب ر",
        "güzel | şikâyetsiz | | ج م ل",
    ],
    (70, 6): [
        "şüphesiz onlar | | | | İnne ve hum.",
        "onu görüyorlar | onu sanıyorlar | | ر ء ي | -hu: onu.",
        "uzak | imkânsız | | ب ع د",
    ],
    (70, 7): [
        "ve Biz onu görüyoruz | ve onu biliyoruz | | ر ء ي | -hu: onu.",
        "yakın | | | ق ر ب",
    ],
    (70, 8): [
        YEVM,
        "olur | olacak | | ك و ن",
        "gök | sema | | س م و",
        "erimiş maden gibi | zeytinyağı tortusu gibi | | م ه ل | Ke: gibi.",
    ],
    (70, 9): [
        "ve olur | | | ك و ن",
        "dağlar | | | ج ب ل",
        "yün gibi | atılmış renkli yün gibi | | ع ه ن | Ke: gibi.",
    ],
    (70, 10): [
        "ve -maz | | | | Ve ve lâ.",
        "sorar | | | س ء ل",
        "candan dost | yakın dost | kaynar su | ح م م",
        "candan dostu | yakın dostu | | ح م م",
    ],
    (70, 11): [
        "birbirlerine gösterilirler | onlara gösterilirler | | ب ص ر | Edilgen; -hum: onlara.",
        "ister | arzular | | و د د",
        "suçlu | günahkâr | | ج ر م",
        "keşke | -se | | | Lev: dilek.",
        "fidye verse | kurtulmak için verse | | ف د ي",
        MIN,
        "azabından | azap | | ع ذ ب",
        "o günün | o gün | kıraat farkıyla yevmeizin | ي و م | Yevme ve iz.",
        "oğullarını | oğullarıyla | | ب ن ي | Bi; -hi: onun.",
    ],
    (70, 12): [
        "ve eşini | ve hanımını | ve arkadaşını | ص ح ب | -hi: onun.",
        "ve kardeşini | | | ء خ و | -hi: onun.",
    ],
    (70, 13): [
        "ve soyunu | ve aşiretini ; ve yakın akrabasını | | ف ص ل | -hi: onun.",
        "ki | o ki | | | İlgi zamiri, dişil.",
        "onu barındıran | ona sığınak olan | | ء و ي | -hi: onu.",
    ],
    (70, 14): [
        "ve kimseleri | ve kim varsa | | | Ve ve men.",
        "-de | içinde | | | Fî edatı.",
        "yeryüzü | yer | | ء ر ض",
        "hepsini | tamamını | | ج م ع",
        SUMME,
        "onu kurtarsın | onu kurtarır | | ن ج و | -hi: onu.",
    ],
    (70, 15): [
        KELLA,
        "şüphesiz o | | | | İnne ve hâ.",
        "alevli bir ateştir | Lezâ ; cehennemin adı | | ل ظ ي",
    ],
    (70, 16): [
        "kavurup soyan | söküp koparan | kıraat farkıyla nezzâatun | ن ز ع",
        "derileri | kafa derisi ; uzuvlar | | ش و ي | Li: -i.",
    ],
    (70, 17): [
        "çağırır | davet eder | | د ع و",
        "kimseyi | | | | Men: ilgi zamiri.",
        "arkasını döndü | sırt çevirdi | | د ب ر",
        "ve yüz çevirdi | | | و ل ي",
    ],
    (70, 18): [
        "ve topladı | ve biriktirdi | | ج م ع",
        "ve yığdı | ve kaba koyup sakladı | | و ع ي",
    ],
    (70, 19): [
        INNE,
        "insan | insanoğlu | | ء ن س",
        "yaratıldı | | | خ ل ق | Edilgen.",
        "pek hırslı | sabırsız ; çok tez canlı | | ه ل ع",
    ],
    (70, 20): [
        IZA, MESSEHU,
        "kötülük | şer ; sıkıntı | | ش ر ر",
        "sızlanan | feryat eden ; sabırsız | | ج ز ع",
    ],
    (70, 21): [
        VE_IZA, MESSEHU,
        "iyilik | hayır ; mal | | خ ي ر",
        "engel olan | cimri ; esirgeyen | | م ن ع",
    ],
    (70, 22): [
        ILLA,
        "namaz kılanlar | dua edenler | | ص ل و",
    ],
    (70, 23): [
        ELLEZINE, HUM, ALA, SALATIHIM,
        "sürdürenler | devam edenler | | د و م",
    ],
    (70, 24): [
        VE_ELLEZINE,
        "-de | içinde | | | Fî edatı.",
        "mallarında | malları | | م و ل | -him: onların.",
        "bir hak | pay | | ح ق ق",
        "belli | belirli ; bilinen | | ع ل م",
    ],
    (70, 25): [
        "isteyen için | dilenen için | soran | س ء ل | Li: için.",
        "ve mahrum olan | ve yoksun kalan | | ح ر م",
    ],
    (70, 26): [
        VE_ELLEZINE,
        "doğrularlar | tasdik ederler | | ص د ق",
        "gününü | gün | | ي و م | Bi: -i.",
        "din | ceza ; hesap | | د ي ن",
    ],
    (70, 27): [
        VE_ELLEZINE, HUM, MIN, AZAB, RABBIHIM,
        "korkarlar | titreyenler ; endişe edenler | | ش ف ق",
    ],
    (70, 28): [
        INNE,
        "azabı | azabından | | ع ذ ب",
        RABBIHIM, GAYR,
        "emin olunur | güvenilir | | ء م ن",
    ],
    (70, 29): [
        VE_ELLEZINE, HUM,
        "ırzlarını | cinsel organlarını | yarıklar ; gedikler | ف ر ج | Li: -i; -him: onların.",
        "korurlar | koruyanlar | | ح ف ظ",
    ],
    (70, 30): [
        ILLA, ALA,
        "eşlerine | eşleri | | ز و ج | -him: onların.",
        EV,
        "şeye | -dıklarına | | | Mâ ilgi zamiri.",
        "sahip oldu | malik oldu | | م ل ك",
        "sağ elleri | elleri | yeminler | ي م ن | -hum: onların.",
        "çünkü onlar | şüphesiz onlar | | | Fe, inne ve hum.",
        GAYR,
        "kınananlar | ayıplananlar | | ل و م",
    ],
    (70, 31): [
        "artık kim | öyleyse kim | | | Fe ve men: şart.",
        "ararsa | isterse | | ب غ ي",
        "ötesini | ötesinde | ardı | و ر ي",
        "bunun | bu | | | İşaret zamiri.",
        "işte onlar | | | | Fe ve ülâike.",
        "onlardır | ta kendileri | | | Hum: vurgu zamiri.",
        "sınırı aşanlar | haddi aşanlar | | ع د و",
    ],
    (70, 32): [
        VE_ELLEZINE, HUM,
        "emanetlerine | emanetleri | | ء م ن | Li: -e; kıraat farkıyla li-emânetihim.",
        "ve ahitlerine | ve sözlerine | | ع ه د | -him: onların.",
        "riayet ederler | gözetirler ; koruyanlar | çobanlık | ر ع ي",
    ],
    (70, 33): [
        VE_ELLEZINE, HUM,
        "şahitliklerini | tanıklıklarını | kıraat farkıyla bi-şehâdetihim | ش ه د | Bi: -i.",
        "dosdoğru yaparlar | ayakta tutarlar ; yerine getirenler | | ق و م",
    ],
    (70, 34): [
        VE_ELLEZINE, HUM, ALA, SALATIHIM,
        "korurlar | gözetirler | | ح ف ظ",
    ],
    (70, 35): [
        ULAIKE,
        "-de | içinde | | | Fî edatı.",
        CENNAT,
        "ağırlanırlar | ikram görürler ; ağırlananlar | | ك ر م",
    ],
    (70, 36): [
        "ne oluyor | nesi var | | | Fe, mâ ve li.",
        ELLEZINE, KEFERU,
        "senin tarafına | sana doğru ; senin yanında | | ق ب ل",
        "boyunlarını uzatarak koşuşuyorlar | hızla koşanlar | | ه ط ع",
    ],
    (70, 37): [
        "-den | | | | An edatı.",
        "sağ | sağdan | | ي م ن",
        "ve -den | | | | Ve ve an.",
        "sol | soldan | | ش م ل",
        "bölük bölük | gruplar hâlinde | | ع ز و",
    ],
    (70, 38): [
        "umuyor mu | tamah ediyor mu | | ط م ع | E: soru.",
        "her | | | ك ل ل",
        "biri | kişi | | م ر ء",
        MINHUM,
        "-meyi | ki | | | En.",
        "sokulmayı | girdirilmek | kıraat farkıyla yedhule: girmek | د خ ل | Edilgen.",
        "cennetine | bahçesine | | ج ن ن",
        "nimet | bolluk | | ن ع م",
    ],
    (70, 39): [
        KELLA, INNA,
        "onları yarattık | | | خ ل ق | -hum: onları.",
        "-den | şeyden | | | Min ve mâ.",
        "bilirler | bildikleri | | ع ل م",
    ],
    (70, 40): [
        "hayır | | | | Fe ve lâ: yeminden önce reddetme.",
        "yemin ederim | | | ق س م",
        "Rabbine | | | ر ب ب | Bi: -e.",
        "doğuların | doğu noktalarının | | ش ر ق",
        "ve batıların | | | غ ر ب",
        INNA,
        "elbette gücü yetenleriz | kadirleriz | | ق د ر | Le: pekiştirme.",
    ],
    (70, 41): [
        ALA,
        "-meye | ki | | | En.",
        "yerlerine getirmeye | değiştirmeye | | ب د ل",
        "daha iyilerini | hayırlı | | خ ي ر",
        MINHUM,
        "ve değiliz | | | | Ve ve mâ olumsuzluk.",
        "biz | | | | Zamir.",
        "geçilecek | önüne geçilen ; âciz bırakılan | | س ب ق | Bi: pekiştirme.",
    ],
    (70, 42): [
        "bırak onları | | | و ذ ر | Fe; emir; -hum: onları.",
        "dalsınlar | dalarlar | | خ و ض",
        "ve oynasınlar | ve eğlensinler | | ل ع ب",
        HATTA,
        "kavuşuncaya | karşılaşırlar | | ل ق ي",
        "günlerine | günleri | | ي و م | -hum: onların.",
        ELLEZI, YUADUN,
    ],
    (70, 43): [
        YEVM,
        "çıkarlar | çıkacakları | | خ ر ج",
        "-den | | | | Min edatı.",
        "kabirlerden | mezarlardan | | ج د ث",
        "hızla | koşarak | | س ر ع",
        "sanki onlar | | | | Keenne ve hum.",
        ILA,
        "dikili taşlara | putlara ; hedef bayrağına | kıraat farkıyla nasbin | ن ص ب",
        "koşuyorlarmış | seğirtiyorlar | | و ف ض",
    ],
    (70, 44): [
        "düşmüş | eğik ; saygıyla eğilmiş | | خ ش ع",
        "gözleri | bakışları | | ب ص ر | -hum: onların.",
        "onları kaplar | onları sarar | | ر ه ق | -hum: onları.",
        "bir zillet | aşağılanma | | ذ ل ل",
        "işte bu | bu | | | İşaret zamiri.",
        "gün | | | ي و م",
        ELLEZI,
        "idiler | | | ك و ن",
        YUADUN,
    ],
}
