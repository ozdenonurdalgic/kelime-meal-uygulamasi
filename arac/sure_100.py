from kelimeler import INNE, INSAN, ALA, IZA, FI_DE, YEVMEIZIN

AD = "Âdiyât"

KOK_EK = {
    "ع د و": ["koşmak", "hızla gitmek", "saldırmak", "sınırı aşmak", "düşmanlık etmek"],
    "ض ب ح": ["atların koşarken soluması", "nefes sesi", "ateşte kavurmak"],
    "و ر ي": ["çakmaktan ateş çıkarmak", "gizlemek", "arka, öte"],
    "ق د ح": ["çakmak taşıyla ateş yakmak", "vurmak", "ayıplamak", "kadeh"],
    "غ و ر": ["baskın yapmak", "akın etmek", "derine gitmek, çekilmek", "çukur", "mağara"],
    "ص ب ح": ["sabah olmak", "sabahlamak", "sabah", "lamba"],
    "ث و ر": ["kalkmak, kabarmak", "ayaklanmak", "toprağı sürmek", "öküz"],
    "ن ق ع": ["tozu kaldırmak", "suyun birikmesi", "ıslatmak", "sesini yükseltmek"],
    "و س ط": ["ortada olmak", "ortasına girmek", "orta", "dengeli, adil"],
    "ك ن د": ["nankörlük etmek", "iyiliği inkâr etmek", "bitki bitirmeyen toprak"],
    "ش ه د": ["şahit olmak", "hazır bulunmak", "görmek", "tanıklık etmek", "şehit olmak"],
    "ح ب ب": ["sevmek", "tohum, dane", "sevgili"],
    "خ ي ر": ["iyi olmak", "seçmek", "hayır, iyilik", "mal", "daha hayırlı"],
    "ش د د": ["sıkmak", "bağlamak", "güçlü olmak", "sert olmak", "şiddet"],
    "ب ع ث ر": ["altüst etmek", "eşeleyip çıkarmak", "dağıtmak"],
    "ح ص ل": ["elde etmek", "hasıl olmak", "ayıklamak", "toplamak", "ortaya çıkmak"],
    "خ ب ر": ["haber vermek", "bilmek", "iç yüzünü bilmek", "denemek", "haber"],
}

BIHI = "orada | onunla ; o vakitte | o sebeple | | Bi ve hi: onunla, orada; zamirin sabah vaktine ya da koşuya döndüğü söylenir."
VE_INNEHU = "ve şüphesiz o | ve muhakkak o | | | Ve, inne ve hu: o."
MA_OLAN = "olanlar | -dığı şey ; şey | ne ; değil | | Mâ burada ilgi zamiridir."

K = {
    (100, 1): [
        "andolsun koşanlara | andolsun hızla koşan atlara ; andolsun koşup giden süvari atlarına | andolsun hacda koşan develere | ع د و | Baştaki ve yemin edatıdır.",
        "soluk soluğa | nefes nefese ; soluyarak ; homurdanarak | | ض ب ح",
    ],
    (100, 2): [
        "çakanlara | ateş çıkaranlara ; kıvılcım saçanlara | hile kuranlara ; savaş ateşini yakanlara | و ر ي | Fe: ardından. Atların nallarıyla taşlardan kıvılcım çıkarması.",
        "kıvılcım ; çakarak | çakmak çakarak ; vurarak | | ق د ح",
    ],
    (100, 3): [
        "baskın yapanlara | akın edenlere ; saldıranlara | | غ و ر | Fe: ardından.",
        "sabahleyin | sabah vakti ; seher vakti | | ص ب ح",
    ],
    (100, 4): [
        "ve kaldırdılar | ve savurdular ; ve kabarttılar ; ve harekete geçirdiler | | ث و ر | Fe: ardından.",
        BIHI,
        "toz | toz bulutu ; toz duman | çığlık ; su birikintisi | ن ق ع",
    ],
    (100, 5): [
        "ve ortasına daldılar | ve ortasına girdiler ; ve göbeğine yöneldiler | | و س ط | Fe: ardından.",
        BIHI,
        "bir topluluğun | düşman topluluğu ; kalabalık ; birlik | Müzdelife | ج م ع",
    ],
    (100, 6): [
        INNE,
        INSAN,
        "Rabbine karşı | Rabbine ; Rabbi için | | ر ب ب | Li: -e karşı; hi: onun.",
        "elbette çok nankördür | kesinlikle nankördür ; iyiliği inkâr edendir ; cimridir | verimsiz toprak ; asi | ك ن د | Le: pekiştirme.",
    ],
    (100, 7): [
        "ve şüphesiz o | ve muhakkak o | ve şüphesiz O, yani Rabbi | | Zamirin insana ya da Allah'a döndüğü söylenir.",
        ALA,
        "buna | bu duruma ; o | | | İşaret zamiri.",
        "elbette şahittir | kesinlikle tanıktır ; görüp bilendir | | ش ه د | Le: pekiştirme.",
    ],
    (100, 8): [
        VE_INNEHU,
        "sevgisinde ; sevgisi yüzünden | sevgisine ; düşkünlüğünde | | ح ب ب | Li: -den dolayı, için.",
        "malın | servetin ; iyiliğin ; hayrın | iyilik ; hayırlı olan | خ ي ر | Hayr burada mal anlamındadır.",
        "elbette çok katıdır | kesinlikle çok düşkündür ; güçlüdür ; sıkıdır | cimridir | ش د د | Le: pekiştirme.",
    ],
    (100, 9): [
        "-maz mı | değil mi | | | E soru, fe bağlaç, lâ olumsuzluk.",
        "bilir | anlar ; farkındadır | | ع ل م",
        IZA,
        "dışarı saçıldı | altüst edildi ; eşelenip çıkarıldı ; dağıtıldı | | ب ع ث ر",
        MA_OLAN,
        FI_DE,
        "kabirler | mezarlar | | ق ب ر",
    ],
    (100, 10): [
        "ve ortaya çıkarıldı | ve toplanıp açığa çıkarıldı ; ve ayıklandı ; ve derlendi | | ح ص ل",
        MA_OLAN,
        FI_DE,
        "göğüsler | kalpler ; içler | | ص د ر",
    ],
    (100, 11): [
        INNE,
        "Rableri | sahipleri ; efendileri | | ر ب ب | -hum: onların.",
        "onlardan | onlar hakkında ; onları | | | Bi ve him: onlar.",
        YEVMEIZIN,
        "elbette haberdardır | kesinlikle her şeyi bilendir ; iç yüzünden haberlidir | | خ ب ر | Le: pekiştirme.",
    ],
}
