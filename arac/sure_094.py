from kelimeler import INNE, LEKE, RABBIKE

AD = "İnşirâh"

KOK_EK = {
    "ش ر ح": ["açmak", "genişletmek", "açıklamak", "yarmak, dilimlemek"],
    "و ض ع": ["koymak", "bırakmak", "indirmek", "doğurmak", "alçaltmak", "uydurmak"],
    "و ز ر": ["yük taşımak", "günah", "sığınak", "vezir, yardımcı"],
    "ن ق ض": ["bozmak", "çözmek", "yıkmak", "çatırdamak"],
    "ظ ه ر": ["sırt", "açığa çıkmak", "üstün gelmek", "yardım etmek", "öğle vakti", "dış yüz"],
    "ر ف ع": ["yükseltmek", "kaldırmak", "yüceltmek", "arz etmek"],
    "ذ ك ر": ["anmak", "hatırlamak", "zikretmek", "öğüt", "şeref", "erkek"],
    "ع س ر": ["zor olmak", "güçleşmek", "darlık"],
    "ي س ر": ["kolay olmak", "kolaylaştırmak", "zenginlik", "kumar", "sol taraf"],
    "ف ر غ": ["boşalmak", "bitirmek", "boş kalmak", "yönelmek"],
    "ن ص ب": ["yorulmak", "dikmek", "kurmak", "tayin etmek", "dikili taş, put"],
    "ر غ ب": ["istemek", "arzu etmek", "yönelmek", "yüz çevirmek"],
}

MEA = "beraber | ile ; yanında ; birlikte | | | Mea: ile, beraber."
USR = "zorluk | güçlük ; sıkıntı ; darlık | | ع س ر"
YUSR = "kolaylık | rahatlık ; genişlik | zenginlik | ي س ر"

K = {
    (94, 1): [
        "2× açmadık mı | genişletmedik mi ; ferahlatmadık mı | | ش ر ح | Elem: soru ve olumsuzluk, -medi mi.",
        LEKE,
        "göğsünü | kalbini ; gönlünü ; içini | | ص د ر",
    ],
    (94, 2): [
        "ve indirdik | ve kaldırdık ; ve bıraktık ; ve koyduk | ve alçalttık | و ض ع",
        "senden | üzerinden | | | An ve ke: sen.",
        "yükünü | ağırlığını ; sıkıntını | günahını | و ز ر",
    ],
    (94, 3): [
        "ki o | o ki | | | İlgi zamiri, tekil.",
        "çatırdattı | bel büktü ; ezdi ; ağır bastı | bozdu | ن ق ض",
        "sırtını | belini | | ظ ه ر",
    ],
    (94, 4): [
        "ve yükselttik | ve yücelttik ; ve kaldırdık | | ر ف ع",
        LEKE,
        "anılmanı | şanını ; adını ; ününü | öğüdünü ; Kur'an'ı | ذ ك ر",
    ],
    (94, 5): [
        "şüphesiz | öyleyse muhakkak ; gerçekten | | | Fe ve inne: pekiştirme.",
        MEA, USR, YUSR,
    ],
    (94, 6): [INNE, MEA, USR, YUSR],
    (94, 7): [
        "öyleyse -dığında | artık -dığın zaman | | | Fe ve izâ.",
        "boş kaldın | işini bitirdin ; bir işten boşaldın | yöneldin | ف ر غ",
        "yorul | çalış ; kendini ver ; ayağa kalk | dik ; kur | ن ص ب | Fe ve emir.",
    ],
    (94, 8): [
        "ve -e | ve yalnız -e | | | Ve ve ilâ. Öne alındığı için yalnız anlamı verir.",
        RABBIKE,
        "yönel | rağbet et ; iste ; arzu et | | ر غ ب | Fe ve emir.",
    ],
}
