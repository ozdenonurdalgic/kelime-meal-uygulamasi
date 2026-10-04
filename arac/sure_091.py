from kelimeler import IZA, MEN, ALLAH, VEL_LEYL, VEN_NEHAR

AD = "Şems"

KOK_EK = {
    "ش م س": ["güneş", "güneşli olmak", "huysuz olmak"],
    "ق م ر": ["ay", "ay ışığı", "kumar oynamak"],
    "ب ن ي": ["bina etmek", "kurmak", "yapı", "oğul"],
    "ط ح و": ["yaymak", "döşemek", "genişletmek"],
    "ن ف س": ["can", "nefis, öz", "kişi", "nefes almak", "kan", "değerli olmak"],
    "س و ي": ["eşit olmak", "düzeltmek", "dengelemek", "doğrulmak", "yönelmek"],
    "ل ه م": ["yutmak", "ilham etmek", "kalbe bildirmek"],
    "ف ل ح": ["yarmak", "toprağı sürmek", "kurtulmak", "başarmak", "çiftçi"],
    "خ ي ب": ["umduğunu bulamamak", "kaybetmek", "boşa çıkmak"],
    "د س س": ["gizlemek", "gömmek", "sokuşturmak"],
    "ث م د": ["az su", "su birikintisi"],
    "ب ع ث": ["göndermek", "diriltmek", "kaldırmak", "harekete geçirmek"],
    "ن و ق": ["dişi deve"],
    "س ق ي": ["su vermek", "sulamak", "su içirmek"],
    "ع ق ر": ["yaralamak", "ayağını kesmek", "boğazlamak", "kısır olmak"],
    "د م د م": ["helak etmek", "üzerini kapatıp ezmek", "öfkeyle homurdanmak"],
    "ذ ن ب": ["günah işlemek", "kuyruk", "ardından gelmek"],
    "ع ق ب": ["ardından gelmek", "sonuç", "topuk", "cezalandırmak", "yokuş"],
}

KAD = "muhakkak | gerçekten ; -mış | bazen | | Kad geçmiş zamanla gelince pekiştirir."

K = {
    (91, 1): [
        "andolsun güneşe | ve güneşe | | ش م س | Baştaki ve yemin edatıdır.",
        "ve kuşluk aydınlığına | ve ışığına ; ve sıcaklığına ; ve kuşluk vaktine | | ض ح و | -hâ: onun, dişil.",
    ],
    (91, 2): [
        "ve aya | ve ay | | ق م ر",
        IZA,
        "onu izledi | onun ardından geldi ; ondan ışık aldı | | ت ل و",
    ],
    (91, 3): [
        VEN_NEHAR, IZA,
        "onu açığa çıkardı | onu aydınlattı ; onu gösterdi | | ج ل و | Zamirin güneşe, yeryüzüne ya da karanlığa döndüğü söylenir.",
    ],
    (91, 4): [
        VEL_LEYL, IZA,
        "onu örttü | onu bürüdü ; onu kapladı | | غ ش ي",
    ],
    (91, 5): [
        "ve göğe | ve semaya | yağmur ; tavan | س م و",
        "2× ve onu kurana | ve onu bina edene | ve onun kuruluşuna | ب ن ي | Mâ burada ilgi zamiri, kuran; ya da masdar, kurması.",
    ],
    (91, 6): [
        "ve yere | ve yeryüzüne | | ء ر ض",
        "2× ve onu yayana | ve onu döşeyene ; ve onu genişletene | ve onun yayılışına | ط ح و | Mâ burada ilgi zamiri ya da masdar.",
    ],
    (91, 7): [
        "ve nefse | ve cana ; ve kişiye ; ve öze | kan ; kendi | ن ف س",
        "2× ve onu düzenleyene | ve onu dengeli yapana ; ve onu şekillendirene | ve onun düzenlenişine | س و ي | Mâ burada ilgi zamiri ya da masdar.",
    ],
    (91, 8): [
        "sonra ona ilham etti | ona kavrattı ; kalbine bildirdi ; içine attı | | ل ه م",
        "günaha sapışını ; fücurunu | kötülüğünü ; yoldan çıkışını ; isyanını | | ف ج ر",
        "ve sakınmasını ; ve takvâsını | ve korunmasını | | و ق ي",
    ],
    (91, 9): [
        KAD,
        "kurtuluşa erdi | başarıya ulaştı ; felaha erdi ; umduğuna kavuştu | | ف ل ح",
        MEN,
        "onu arındırdı | onu temizledi ; onu geliştirdi ; onu büyüttü | | ز ك و",
    ],
    (91, 10): [
        "ve muhakkak | ve gerçekten | | | Ve ve kad.",
        "kaybetti | hüsrana uğradı ; umduğunu bulamadı ; eli boş kaldı | | خ ي ب",
        MEN,
        "onu örttü | onu gömdü ; onu gizledi ; onu kirletti ; onu bastırdı | | د س س",
    ],
    (91, 11): [
        "yalanladı | yalan saydı ; inkâr etti | | ك ذ ب",
        "Semûd | Semûd kavmi | | ث م د | Salih peygamberin gönderildiği kavim.",
        "azgınlığı yüzünden | taşkınlığıyla ; haddi aşmasıyla | | ط غ ي | Bi: sebep; -hâ: onun.",
    ],
    (91, 12): [
        "-dığı zaman | hani ; o vakit | | | İz: geçmiş zaman edatı.",
        "kalkıp gitti | fırladı ; harekete geçti ; öne atıldı | | ب ع ث",
        "onların en bedbahtı | en mutsuzları ; en şakisi | | ش ق و",
    ],
    (91, 13): [
        "dedi | söyledi | | ق و ل | Fe: bunun üzerine.",
        "onlara | onlar için | | | Li ve hum.",
        "elçisi | peygamberi ; gönderdiği | | ر س ل",
        ALLAH,
        "dişi devesi | dişi deve | | ن و ق | Burada sakının anlamı vardır: devesine dokunmayın.",
        ALLAH,
        "ve onun su içme hakkı | ve su içme sırası ; ve suyu | | س ق ي",
    ],
    (91, 14): [
        "onu yalanladılar | onu yalancı saydılar | | ك ذ ب",
        "ve onu kestiler | ve onu boğazladılar ; ve ayağını kesip öldürdüler | | ع ق ر",
        "yerle bir etti | helak etti ; üzerlerine azap indirdi ; kırıp geçirdi | öfkeyle homurdandı | د م د م",
        "üzerlerine | onlara | aleyhlerine | | Alâ ve him.",
        "Rableri | sahipleri ; efendileri | | ر ب ب",
        "günahları yüzünden | suçları sebebiyle | | ذ ن ب | Bi: sebep.",
        "onu dümdüz etti | onları yerle bir etti ; hepsini eşitledi | | س و ي",
    ],
    (91, 15): [
        "ve -maz | ve değil | | | Ve ve lâ.",
        "korkar | çekinir ; endişe eder | | خ و ف",
        "bunun sonundan | akıbetinden ; sonucundan | | ع ق ب",
    ],
}
