from kelimeler import (EV, VE_IZA, VE_MA_SORU, EDRAKE, MA_NEDIR, YEVMEIZIN, SUMME, ILA, MIN, FIHA, VE_LA_, INNE)

AD = "Mürselât"

KOK_EK = {
    "ع ذ ر": ["özür dilemek", "mazeret", "bahane", "kınamayı gidermek"],
    "و ق ع": ["düşmek", "gerçekleşmek, vuku bulmak", "olmak", "saldırmak"],
    "ط م س": ["silmek", "izini yok etmek", "ışığını söndürmek", "gözü kör etmek"],
    "ف ر ج": ["yarmak", "açmak, aralamak", "ferahlatmak", "yarık, gedik"],
    "ن س ف": ["savurmak", "toz edip dağıtmak", "kökünden sökmek"],
    "م ه ن": ["değersiz olmak", "zayıf olmak", "hizmet etmek, meslek"],
    "ك ف ت": ["toplamak", "bir araya getirip saklamak", "barındırmak", "hızla uçmak"],
    "ش م خ": ["yüksek olmak", "yükselmek", "kibirlenmek"],
    "ف ر ت": ["tatlı su", "tatlı ve berrak olmak", "Fırat nehri"],
    "ش ع ب": ["dal, kol", "ayrılmak, dallanmak", "halk, kabile", "dağ yolu"],
    "ق ص ر": ["kısaltmak", "kısa olmak", "saray, köşk", "kalın kütük", "hapsetmek", "gözünü dikmemek"],
    "ج م ل": ["deve", "güzel olmak", "toplamak", "kalın halat"],
    "ن ط ق": ["konuşmak", "söz söylemek", "dile gelmek"],
    "ش ه و": ["arzulamak", "canı çekmek", "iştah duymak"],
    "ه ن ء": ["afiyetle yemek", "hoş olmak", "sıkıntısız olmak"],
}

VEYL = ["vay hâline | yazıklar olsun ; eyvah ; helak olsun | cehennemde bir vadi | و ي ل",
        YEVMEIZIN,
        "yalanlayanlara | inkâr edenlere | | ك ذ ب | Li: -e."]
ELEM = "-medik mi | değil mi | | | E soru ve lem: olumsuz geçmiş."
FASL = "ayırma | hüküm ; ayrım | bölüm | ف ص ل"
INTALIKU = "gidin | yürüyün ; haydi gidin | serbest kalın | ط ل ق | Emir."
HAZA = "bu | işte bu | | | İşaret zamiri."
KULU = "yiyin | | | ء ك ل | Emir."
KEZALIKE = "işte böyle | böylece | | | Ke ve zâlike."

K = {
    (77, 1): [
        "andolsun gönderilenlere | ardı ardınca gönderilenlere ; yollanan rüzgârlara ; gönderilen meleklere | gönderilen peygamberler | ر س ل | Baştaki ve yemin edatıdır.",
        "ardı ardınca | art arda ; birbiri peşinden | iyilik için ; örf ; atın yelesi | ع ر ف",
    ],
    (77, 2): [
        "fırtına gibi esenlere | savuranlara ; şiddetle esenlere | hızla giden melekler | ع ص ف | Fe: sıra.",
        "esip savurarak | şiddetle esme | saman ; kuru yaprak | ع ص ف",
    ],
    (77, 3): [
        "ve yayanlara | ve dağıtanlara ; ve bulutları yayan rüzgârlara | ve ölüleri dirilten ; ve sayfaları açan melekler | ن ش ر | Ve: yemin ya da bağlaç.",
        "yayıp dağıtarak | yayma | diriltme ; güzel koku | ن ش ر",
    ],
    (77, 4): [
        "ayırıp ayıranlara | hakla batılı ayıranlara | ayıran melekler ; ayıran âyetler | ف ر ق | Fe: sıra.",
        "ayırarak | ayırma | fark ; bölük | ف ر ق",
    ],
    (77, 5): [
        "bırakanlara | ulaştıranlara ; indirenlere | atanlar ; karşılaşanlar | ل ق ي | Fe: sıra.",
        "zikir | öğüt ; vahiy ; hatırlatma | şan ; anma | ذ ك ر",
    ],
    (77, 6): [
        "özür için | mazeret gidermek için | bahane | ع ذ ر",
        EV,
        "uyarı için | korkutmak için | kıraat farkıyla nuzuran | ن ذ ر",
    ],
    (77, 7): [
        "şüphesiz -dığınız şey | muhakkak | ancak | | İnne ve mâ: mâ ilgi zamiridir.",
        "size vaat edilen | size söz verilen ; tehdit edildiğiniz | | و ع د | Edilgen.",
        "mutlaka gerçekleşecektir | elbette olacaktır ; kesin vuku bulacak | düşen | و ق ع | Le: pekiştirme.",
    ],
    (77, 8): [
        "-dığında | -dığı zaman | ansızın | | Fe ve izâ.",
        "yıldızlar | | bitkiler ; taksitler | ن ج م",
        "silindiğinde | ışığı söndürüldü ; izi yok edildi | | ط م س | Edilgen.",
    ],
    (77, 9): [
        VE_IZA,
        "gök | sema | yağmur ; tavan | س م و",
        "yarıldı | açıldı ; aralandı | ferahlatıldı | ف ر ج | Edilgen.",
    ],
    (77, 10): [
        VE_IZA,
        "dağlar | | | ج ب ل",
        "savrulup dağıtıldı | toz edilip savruldu ; kökünden sökülüp atıldı | | ن س ف | Edilgen.",
    ],
    (77, 11): [
        VE_IZA,
        "elçiler | peygamberler | | ر س ل",
        "vakit belirlendi | vakti geldi ; toplanma vakti tayin edildi | kıraat farkıyla vukkıtet | و ق ت | Edilgen; aslı vukkıtet.",
    ],
    (77, 12): [
        "hangi ... için | hangi | | | Li ve eyy: soru.",
        "gün | gün için | zaman | ي و م",
        "ertelendi | vakit tayin edildi | | ء ج ل | Edilgen.",
    ],
    (77, 13): [
        "günü için | güne | | ي و م | Li: için.",
        FASL,
    ],
    (77, 14): [
        VE_MA_SORU, EDRAKE, MA_NEDIR,
        "günü | gün | | ي و م",
        FASL,
    ],
    (77, 15): list(VEYL),
    (77, 16): [
        ELEM,
        "helak etmedik | yok etmedik | | ه ل ك",
        "öncekileri | ilk gelenleri ; eski kavimleri | | ء و ل",
    ],
    (77, 17): [
        SUMME,
        "onların ardından göndeririz | onları izletiriz ; onlara kattırırız | | ت ب ع | -hum: onlara.",
        "sonrakileri | sonra gelenleri | | ء خ ر",
    ],
    (77, 18): [
        KEZALIKE,
        "yaparız | ederiz | | ف ع ل",
        "suçlulara | günahkârlara | | ج ر م | Bi: -e.",
    ],
    (77, 19): list(VEYL),
    (77, 20): [
        ELEM,
        "sizi yaratmadık | sizi var etmedik | | خ ل ق | -kum: sizi.",
        MIN,
        "bir sudan | su | meni | م و ه",
        "değersiz | zayıf ; hakir | | م ه ن",
    ],
    (77, 21): [
        "sonra onu yerleştirdik | onu koyduk ; onu kıldık | | ج ع ل | -hu: onu.",
        "-e | içine | | | Fî edatı.",
        "bir karargâha | durulacak yer ; yerleşme yeri | karar ; istikrar | ق ر ر",
        "sağlam | korunaklı ; güvenli | itibarlı | م ك ن",
    ],
    (77, 22): [
        ILA,
        "bir ölçüye | bir süreye ; bir miktara | kader ; değer | ق د ر",
        "bilinen | belli ; malum | | ع ل م",
    ],
    (77, 23): [
        "böylece ölçtük | takdir ettik ; güç yetirdik | kıraat farkıyla fekaddernâ: ölçüp düzenledik | ق د ر",
        "ne güzel | | | ن ع م | Fe; ni'me: övme fiili.",
        "ölçenleriz | takdir edenler ; güç yetirenler | | ق د ر",
    ],
    (77, 24): list(VEYL),
    (77, 25): [
        ELEM,
        "yapmadık | kılmadık | | ج ع ل",
        "yeri | yeryüzünü | ülke | ء ر ض",
        "bir toplayıcı | toplayıp saklayan ; barındıran | kap ; hızlı uçuş | ك ف ت",
    ],
    (77, 26): [
        "dirileri | canlıları | | ح ي ي",
        "ve ölüleri | | | م و ت",
    ],
    (77, 27): [
        "ve yaptık | ve kıldık | | ج ع ل",
        FIHA,
        "sabit dağlar | sağlam dağlar ; yerinde duran dağlar | demirleyen | ر س و",
        "yüksek | yüce ; göğe uzanan | kibirli | ش م خ",
        "ve size içirdik | ve sizi suladık | | س ق ي | -kum: size.",
        "bir su | su | | م و ه",
        "tatlı | tatlı ve berrak | Fırat nehri | ف ر ت",
    ],
    (77, 28): list(VEYL),
    (77, 29): [
        INTALIKU, ILA,
        "şeye | -dığınız şeye | | | Mâ ilgi zamiri.",
        "idiniz | -ıp durdunuz | | ك و ن",
        "onu | | | | Bi ve hi.",
        "yalanlıyorsunuz | yalan sayıyorsunuz | | ك ذ ب",
    ],
    (77, 30): [
        INTALIKU, ILA,
        "bir gölgeye | gölge | koruma | ظ ل ل",
        "sahibi | -li | | ذ و ي",
        "üç | | | ث ل ث",
        "kollu | dallar ; kollar | kabileler | ش ع ب",
    ],
    (77, 31): [
        "ne | değil | | | Lâ olumsuzluk edatı.",
        "gölgelendirir | gölgeli ; serin | | ظ ل ل",
        VE_LA_,
        "korur | kurtarır ; yarar | zengin eder | غ ن ي",
        MIN,
        "alevden | alev | | ل ه ب",
    ],
    (77, 32): [
        "şüphesiz o | muhakkak o | | | İnne ve hâ.",
        "atar | fırlatır | | ر م ي",
        "kıvılcımlar | kıvılcım | | ش ر ر | Bi: -i.",
        "saray gibi | köşk gibi ; büyük bina gibi | kalın kütük gibi | ق ص ر | Ke: gibi.",
    ],
    (77, 33): [
        "sanki o | o sanki | | | Keenne ve hu.",
        "develer | erkek deve sürüsü | gemi halatları ; kıraat farkıyla cimâlâtun | ج م ل",
        "sarı | sarı renkli | kara | ص ف ر",
    ],
    (77, 34): list(VEYL),
    (77, 35): [
        HAZA,
        "gündür | gün | | ي و م",
        "-mazlar | değil | | | Lâ olumsuzluk edatı.",
        "konuşamazlar | söz söyleyemezler | | ن ط ق",
    ],
    (77, 36): [
        VE_LA_,
        "izin verilir | izin verilmez | | ء ذ ن | Edilgen.",
        "onlara | | | | Li ve hum.",
        "ki özür dilesinler | özür dilerler | | ع ذ ر | Fe.",
    ],
    (77, 37): list(VEYL),
    (77, 38): [
        HAZA,
        "günüdür | gün | | ي و م",
        FASL,
        "sizi topladık | sizi bir araya getirdik | | ج م ع | -kum: sizi.",
        "ve öncekileri | ve ilk gelenleri | | ء و ل",
    ],
    (77, 39): [
        "eğer | şayet | | | Fe ve in: şart.",
        "varsa | idi ; oldu | | ك و ن",
        "sizin | size | | | Li ve kum.",
        "bir hile | tuzak ; düzen | savaş | ك ي د",
        "Bana hile yapın | Bana tuzak kurun | | ك ي د | Emir; sondaki kesre: beni.",
    ],
    (77, 40): list(VEYL),
    (77, 41): [
        INNE,
        "sakınanlar | takvâ sahipleri ; korunanlar | çekinenler | و ق ي",
        "içindedir | -de | | | Fî edatı.",
        "gölgeler | gölgelikler | | ظ ل ل",
        "ve pınarlar | ve kaynaklar | ve gözler | ع ي ن",
    ],
    (77, 42): [
        "ve meyveler | ve yemişler | | ف ك ه",
        "-den | şeylerden | | | Min ve mâ.",
        "canlarının çektiği | arzuladıkları ; iştah duydukları | | ش ه و",
    ],
    (77, 43): [
        KULU,
        "ve için | | | ش ر ب | Emir.",
        "afiyetle | afiyet olsun ; hoş ve sıkıntısız | | ه ن ء",
        "karşılık | -dıklarınıza karşılık ; sebebiyle | | | Bi ve mâ.",
        "idiniz | | | ك و ن",
        "yapıyorsunuz | işliyorsunuz | | ع م ل",
    ],
    (77, 44): [
        "şüphesiz biz | | | | İnne ve nâ.",
        KEZALIKE,
        "ödüllendiririz | karşılık veririz | ceza veririz | ج ز ي",
        "iyilik edenleri | güzel davrananları ; ihsan sahiplerini | | ح س ن",
    ],
    (77, 45): list(VEYL),
    (77, 46): [
        KULU,
        "ve faydalanın | ve yararlanın ; ve zevk sürün | | م ت ع | Emir.",
        "biraz | az bir süre | | ق ل ل",
        "şüphesiz siz | | | | İnne ve kum.",
        "suçlularsınız | günahkârlarsınız | | ج ر م",
    ],
    (77, 47): list(VEYL),
    (77, 48): [
        VE_IZA,
        "denildi | söylendi | | ق و ل | Edilgen.",
        "onlara | | | | Li ve hum.",
        "rükû edin | eğilin ; boyun eğin | namaz kılın | ر ك ع | Emir.",
        "-mazlar | | | | Lâ olumsuzluk edatı.",
        "rükû ederler | eğilirler | | ر ك ع",
    ],
    (77, 49): list(VEYL),
    (77, 50): [
        "artık hangi | hangi | | | Fe, bi ve eyy.",
        "söze | habere ; söz | yeni | ح د ث",
        "bundan sonra | ondan sonra | | ب ع د | -hu: onun.",
        "inanacaklar | iman ederler | güvenirler | ء م ن",
    ],
}
