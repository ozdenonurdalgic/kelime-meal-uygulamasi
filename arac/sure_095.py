from kelimeler import INSAN, FI, SUMME, ILLA, ELLEZINE, AMENU, AMILU, SALIHAT

AD = "Tîn"

KOK_EK = {
    "ت ي ن": ["incir"],
    "ز ي ت": ["zeytinyağı", "yağlamak", "zeytin"],
    "ط و ر": ["dağ", "kat, merhale", "sınır", "tavır, hâl"],
    "ب ل د": ["şehir", "ülke", "yerleşmek", "aptal olmak"],
    "ح س ن": ["güzel olmak", "iyi olmak", "iyilik etmek", "güzellik", "ihsan"],
    "ر د د": ["geri çevirmek", "reddetmek", "döndürmek", "cevap vermek"],
    "س ف ل": ["aşağı olmak", "alçak olmak"],
    "ء ج ر": ["ücret vermek", "karşılık", "kira", "ödül"],
    "م ن ن": ["lütfetmek", "başa kakmak", "kesmek", "güç, kuvvet", "ölüm"],
    "ح ك م": ["hükmetmek", "hüküm vermek", "engellemek", "sağlam yapmak", "hikmet"],
}

K = {
    (95, 1): [
        "andolsun incire | ve incire | incirin yetiştiği Şam bölgesine | ت ي ن | Baştaki ve yemin edatıdır.",
        "ve zeytine | ve zeytin ağacına | zeytinin yetiştiği Kudüs bölgesine | ز ي ت",
    ],
    (95, 2): [
        "ve dağına ; ve Tûr'a | ve Tûr dağına | sınır ; kat | ط و ر",
        "Sînîn'in ; Sina | Sînâ | bereketli ; güzel ; ağaçlık | | Musa'ya vahyin geldiği dağ.",
    ],
    (95, 3): [
        "ve bu | ve şu | | | Ve ve hâzâ: işaret zamiri, yakını gösterir.",
        "şehre | beldeye ; ülkeye ; Mekke'ye | | ب ل د",
        "güvenli | emin ; güvenilir ; korunmuş | | ء م ن",
    ],
    (95, 4): [
        "andolsun | gerçekten ; muhakkak | | | Le: yemin; kad: pekiştirme.",
        "yarattık | var ettik ; ölçüp biçtik | | خ ل ق",
        INSAN, FI,
        "en güzel | en iyi | | ح س ن",
        "biçim | kıvam ; düzen ; yapı ; ölçü | değer biçme | ق و م",
    ],
    (95, 5): [
        SUMME,
        "onu çevirdik | onu döndürdük ; onu geri çevirdik ; onu indirdik | | ر د د",
        "aşağısına | en alta ; en aşağıya | | س ف ل",
        "aşağıların | alçakların ; en düşüklerin | | س ف ل | Tefsirde düşkün ihtiyarlık ya da cehennem olarak açıklanır.",
    ],
    (95, 6): [
        ILLA, ELLEZINE, AMENU, AMILU, SALIHAT,
        "onlar için vardır | artık onlarındır | | | Fe, li ve hum: onlar.",
        "karşılık ; ecir | ödül ; mükâfat ; ücret | | ء ج ر",
        "olmayan ; -siz | başka | | غ ي ر",
        "kesilen | kesintili ; eksiltilen ; başa kakılan | minnet altında bırakan | م ن ن | Gayru memnûn: kesintisiz ya da başa kakılmayan.",
    ],
    (95, 7): [
        "artık ne | öyleyse ne | | | Fe ve mâ soru edatı.",
        "seni yalanlatır | seni yalanlamaya iter | seni yalancı sayar | ك ذ ب",
        "bundan sonra | artık ; sonra | | ب ع د",
        "karşılığı ; hesabı | ceza gününü | dini ; inancı ; yolu ; itaati | د ي ن",
    ],
    (95, 8): [
        "değil mi | değil midir | | | E soru; leyse: değil.",
        "Allah | | | ء ل ه",
        "en hâkimi | en iyi hüküm vereni ; en adil hâkimi | en hikmetlisi | ح ك م | Bi: pekiştirme.",
        "hâkimlerin | hüküm verenlerin ; yargıçların ; yöneticilerin | | ح ك م",
    ],
}
