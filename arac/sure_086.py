from kelimeler import VES_SEMA, VE_MA_SORU, EDRAKE, MA_NEDIR, INSAN, HULIKA, MIN, INNEHU, ALA, ZAT, INNEHUM

AD = "Târık"

KOK_EK = {
    "ط ر ق": ["kapıyı çalmak", "geceleyin gelmek", "vurmak", "yol"],
    "ن ج م": ["doğmak", "yıldız", "taksit", "gövdesiz bitki"],
    "ث ق ب": ["delmek", "delip geçmek", "parlamak"],
    "ح ف ظ": ["korumak", "saklamak", "ezberlemek", "gözetmek"],
    "م و ه": ["su", "sulu olmak"],
    "د ف ق": ["dökmek", "fışkırmak", "akmak"],
    "ص ل ب": ["sert olmak", "sağlam olmak", "bel", "asmak"],
    "ق و ي": ["güçlü olmak", "kuvvet", "çöl"],
    "ص د ع": ["yarmak", "çatlatmak", "açıkça söylemek", "baş ağrısı"],
    "ف ص ل": ["ayırmak", "açıklamak", "ayrılmak", "bölüm"],
    "ه ز ل": ["şaka yapmak", "zayıflamak"],
    "م ه ل": ["yavaş olmak", "mühlet vermek", "ağırdan almak"],
    "ر و د": ["istemek", "aramak", "yavaş gitmek", "irade etmek"],
}

TARIK = "gece gelen ; târık | kapıyı çalan ; geceleyin çıkagelen | yol ; yıldız | ط ر ق"
KEYD = "bir tuzak | hile ; plan ; düzen | | ك ي د"

K = {
    (86, 1): [
        VES_SEMA,
        "ve gece gelene ; ve târıka | ve kapıyı çalana ; ve geceleyin çıkagelene | ve yola ; ve yıldıza | ط ر ق",
    ],
    (86, 2): [VE_MA_SORU, EDRAKE, MA_NEDIR, TARIK],
    (86, 3): [
        "yıldız | yıldızlar | bitki ; taksit | ن ج م",
        "delip geçen | parlak ; karanlığı delen ; ışığı keskin | | ث ق ب",
    ],
    (86, 4): [
        "değil ; yoktur | hiç | şüphesiz | | İn burada olumsuzluk edatıdır; lemâ okunuşunda şüphesiz anlamı verir.",
        "her | bütün | | ك ل ل",
        "nefis | can ; kişi | | ن ف س",
        "ancak ; -masın | -den başka | elbette | | Lemmâ burada illâ anlamındadır; lemâ okunuşunda le ve mâ: elbette.",
        "onun üzerinde | ona | | | Alâ ve hâ.",
        "bir gözetleyici | koruyucu ; bekçi ; kayıt tutan | | ح ف ظ",
    ],
    (86, 5): [
        "bir baksın | düşünsün | | ن ظ ر | Fe ve li: emir.",
        INSAN,
        "neden | neyden ; ne şeyden | | | Min ve mâ.",
        HULIKA,
    ],
    (86, 6): [
        HULIKA, MIN,
        "bir su | su ; sıvı ; meni | | م و ه",
        "atılan | fışkıran ; dökülen ; akan | | د ف ق",
    ],
    (86, 7): [
        "çıkar | dışarı çıkar | | خ ر ج",
        MIN,
        "arası | arasından | | ب ي ن",
        "bel | sırt ; omurga | sert ; sağlam | ص ل ب",
        "ve göğüs kemikleri | ve kaburgalar ; ve göğüs üstü | ve kadının göğsü | ت ر ب | Terîbe: göğüs kemiği.",
    ],
    (86, 8): [
        INNEHU, ALA,
        "onu geri döndürmeye | onu diriltmeye ; onu tekrar yaratmaya | meniyi geri döndürmeye | ر ج ع",
        "elbette kadirdir | kesinlikle gücü yeter | | ق د ر | Le: pekiştirme.",
    ],
    (86, 9): [
        "gün | -dığı gün | | ي و م",
        "ortaya dökülür ; sınanır | açığa çıkarılır ; araştırılır | | ب ل و",
        "sırlar | gizlenenler ; içte saklananlar | | س ر ر",
    ],
    (86, 10): [
        "artık yoktur | öyleyse değildir | | | Fe ve mâ olumsuzluk.",
        "onun | onun için | | | Li ve hu.",
        "hiçbir | -den | | | Min burada olumsuzluğu genelleştirir.",
        "güç | kuvvet ; takat | | ق و ي",
        "ve ne de | ve değil | | | Ve ve lâ.",
        "yardımcı | destekçi ; kurtarıcı | | ن ص ر",
    ],
    (86, 11): [
        VES_SEMA, ZAT,
        "dönüş | dönüp duran ; tekrar eden | yağmur | ر ج ع | Rec' yağmur anlamına da gelir; gök yağmuru tekrar tekrar döndürür.",
    ],
    (86, 12): [
        "ve yere | ve yeryüzüne | | ء ر ض",
        ZAT,
        "yarılma | çatlama ; bitkilerle yarılan | | ص د ع",
    ],
    (86, 13): [
        INNEHU,
        "elbette bir sözdür | kesinlikle bir sözdür | | ق و ل | Le: pekiştirme.",
        "ayırıcı | hakla batılı ayıran ; kesin ; kesin hüküm | | ف ص ل",
    ],
    (86, 14): [
        "ve değildir | ve değil | | | Ve ve mâ olumsuzluk.",
        "o | | | | Zamir.",
        "şaka | eğlence ; boş söz ; ciddiyetsizlik | | ه ز ل | Bi: pekiştirme.",
    ],
    (86, 15): [
        INNEHUM,
        "tuzak kuruyorlar | hile yapıyorlar ; plan kuruyorlar | | ك ي د",
        KEYD,
    ],
    (86, 16): [
        "ve Ben de tuzak kuruyorum | ve Ben de plan kuruyorum ; ve karşılığını veriyorum | | ك ي د",
        KEYD,
    ],
    (86, 17): [
        "öyleyse mühlet ver | süre tanı ; acele etme | | م ه ل | Fe ve emir.",
        "kâfirlere | inkâr edenlere | | ك ف ر",
        "onlara mühlet ver | onlara süre tanı | | م ه ل",
        "biraz | az bir süre ; yavaşça | | ر و د",
    ],
}
