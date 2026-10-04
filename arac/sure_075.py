from kelimeler import (ALLAH_ONE, INNE, MIN, ILA, KELLA, BEL, SUMME, IZA, YEVMEIZIN, VUCUH)

AD = "Kıyâme"

KOK_EK = {
    "ب س ر": ["yüzünü asmak", "somurtmak", "vaktinden önce yapmak", "ham hurma"],
    "ب ن ن": ["parmak ucu", "parmak", "bir yerde kalmak"],
    "ت ر ق": ["köprücük kemiği", "boğaz çukuru"],
    "ح ر ك": ["hareket ettirmek", "kıpırdatmak", "kıpırdamak"],
    "خ س ف": ["ay tutulmak", "ışığı gitmek", "yere batırmak", "çukura gömmek"],
    "ر ق ي": ["yükselmek, çıkmak", "okuyup üflemek, rukye", "tedavi etmek"],
    "س د ي": ["başıboş olmak", "boş yere", "ipliği gererek dokumak"],
    "س و ق": ["sürmek, sevk etmek", "bacak, incik", "çarşı, pazar", "gövde, sap", "şiddet, zorluk"],
    "ف ق ر": ["belkemiği kırmak", "bel kemiği", "yoksul olmak", "büyük felaket"],
    "ل و م": ["kınamak", "ayıplamak", "kendini kınamak"],
    "م ط و": ["gerinmek", "çalım satmak", "sırt, bel"],
}

LA_KASEM = "hayır | öyle değil | -maz | | Lâ: yeminden önce reddetme ya da pekiştirme."
UKSIMU = "yemin ederim | ant içerim | | ق س م"
KIYAME = "kıyamet | kalkış ; dirilip kalkma | | ق و م"
EYAHSEBU = "sanıyor mu | zannediyor mu ; hesap ediyor mu | | ح س ب | E: soru."
INSAN = "insan | insanoğlu | | ء ن س"
FE_IZA = "-dığında | -dığı zaman | ansızın | | Fe ve izâ."
RABBIKE = "Rabbine | Rabbinin katı | | ر ب ب | -ke: senin."
EN = "-mesi | ki | | | En: fiili isim yapar."
EVLA = "yazıklar olsun | vay hâline ; layıktır | daha layık ; daha yakın | و ل ي | Evlâ leke: sana layık olan budur, beddua ve tehdit sözü."
FE_EVLA = "yazıklar | yine yazıklar | daha layık | و ل ي | Fe: pekiştirme."
LEKE = "sana | senin için | | | Li ve ke."
ALEYNA = "Bize | üzerimize | | | Alâ ve nâ."
KADIR_ALA = "-e | üzerine | | | Alâ edatı."

K = {
    (75, 1): [
        LA_KASEM, UKSIMU,
        "gününe | gün | | ي و م | Bi: -e.",
        KIYAME,
    ],
    (75, 2): [
        "ve hayır | ve öyle değil | ve -maz | | Ve ve lâ.",
        UKSIMU,
        "nefse | cana ; kişiye | öz ; ruh | ن ف س | Bi: -e.",
        "kendini kınayan | çok kınayan ; pişmanlık duyan | | ل و م",
    ],
    (75, 3): [
        EYAHSEBU, INSAN,
        "asla -meyeceğimizi | ki asla | | | En ve len.",
        "bir araya getireceğiz | toplayacağız | | ج م ع",
        "kemiklerini | onun kemiklerini | | ع ظ م | -hu: onun.",
    ],
    (75, 4): [
        "evet | hayır öyle değil ; bilakis | | | Belâ: olumsuz soruya olumlu cevap.",
        "gücümüz yeter | kadir olarak ; güç yetirenler olarak | | ق د ر",
        KADIR_ALA, EN,
        "düzeltmeye | yerli yerine koymaya ; aynen yapmaya | eşit kılmak | س و ي",
        "parmak uçlarını | parmaklarını | | ب ن ن | -hu: onun.",
    ],
    (75, 5): [
        BEL,
        "istiyor | diliyor | | ر و د",
        INSAN,
        "günaha dalmak | yoldan çıkmak ; ahlaksızlık etmek | yarmak | ف ج ر | Li: amaç.",
        "önündekini | önünü ; geleceğini | önder | ء م م | -hu: onun.",
    ],
    (75, 6): [
        "soruyor | sorar | ister | س ء ل",
        "ne zaman | ne vakit | | | Eyyâne: zaman soru edatı.",
        "günü | gün | | ي و م",
        KIYAME,
    ],
    (75, 7): [
        FE_IZA,
        "kamaştığında | şaşkınlıkla açılıp kaldı | parladı ; kıraat farkıyla beraka: şimşek gibi çaktı | ب ر ق",
        "göz | bakış | basiret | ب ص ر",
    ],
    (75, 8): [
        "ve tutulduğunda | ve ışığı gitti | ve yere geçti | خ س ف",
        "ay | | | ق م ر",
    ],
    (75, 9): [
        "ve bir araya getirildi | ve toplandı | | ج م ع | Edilgen.",
        "güneş | | | ش م س",
        "ve ay | | | ق م ر",
    ],
    (75, 10): [
        "der | söyler | | ق و ل",
        INSAN, YEVMEIZIN,
        "nerede | nereye | | | Eyne: yer soru edatı.",
        "kaçacak yer | kaçış | kaçmak | ف ر ر",
    ],
    (75, 11): [
        KELLA,
        "yok | hiç yok | | | Lâ: cinsi olumsuzlar.",
        "sığınak | sığınılacak dağ ; barınak | yük ; günah | و ز ر",
    ],
    (75, 12): [
        ILA, RABBIKE, YEVMEIZIN,
        "varıp durulacak yer | karar kılınacak yer ; son durak | | ق ر ر",
    ],
    (75, 13): [
        "haber verilir | bildirilir | | ن ب ء | Edilgen.",
        INSAN, YEVMEIZIN,
        "-dığını | şeyi | | | Bi ve mâ.",
        "önden gönderdi | öne aldı ; takdim etti | | ق د م",
        "ve geride bıraktı | ve erteledi ; ve sonraya bıraktı | | ء خ ر",
    ],
    (75, 14): [
        "hatta | bilakis | | | Bel: öncekini düzeltme ya da geçiş edatı.",
        INSAN,
        "-e karşı | üzerine | | | Alâ edatı.",
        "kendine | nefsine ; kendi | canı | ن ف س | -hi: onun.",
        "bir tanıktır | iyi görendir ; basiret sahibi | delil | ب ص ر | Sondaki te mübalağa içindir.",
    ],
    (75, 15): [
        "bile | -se de | eğer | | Ve ve lev.",
        "ortaya koysa | atsa ; sunsa | perdelerini indirse | ل ق ي",
        "özürlerini | mazeretlerini | perdeleri | ع ذ ر | -hu: onun.",
    ],
    (75, 16): [
        "-ma | | | | Lâ: yasaklama.",
        "kıpırdatma | hareket ettirme | | ح ر ك",
        "onunla | onu okurken | | | Bi ve hi.",
        "dilini | lisanını | dil ; söz | ل س ن | -ke: senin.",
        "çabucak almak için | acele etmek için | | ع ج ل | Li: amaç.",
        "onu | onunla | | | Bi ve hi.",
    ],
    (75, 17): [
        INNE, ALEYNA,
        "onu toplamak | onu bir araya getirmek | | ج م ع | -hu: onu.",
        "ve okutmak | ve okunuşu | ve Kur'an'ı | ق ر ء | -hu: onu.",
    ],
    (75, 18): [
        FE_IZA,
        "onu okuduğumuzda | onu okuttuğumuzda | | ق ر ء | -hu: onu.",
        "uy | izle | | ت ب ع | Fe; emir.",
        "onun okunuşuna | okumasına | | ق ر ء | -hu: onun.",
    ],
    (75, 19): [
        SUMME, INNE, ALEYNA,
        "onu açıklamak | beyanı | | ب ي ن | -hu: onu.",
    ],
    (75, 20): [
        KELLA, BEL,
        "seviyorsunuz | | kıraat farkıyla yuhibbûne: seviyorlar | ح ب ب",
        "çabuk geçeni | peşin olanı ; dünyayı | | ع ج ل",
    ],
    (75, 21): [
        "ve bırakıyorsunuz | ve terk ediyorsunuz | kıraat farkıyla yezerûne: bırakıyorlar | و ذ ر",
        "âhireti | sonraki hayatı | | ء خ ر",
    ],
    (75, 22): [
        VUCUH, YEVMEIZIN,
        "parlaktır | ışıl ışıl ; taze | | ن ض ر",
    ],
    (75, 23): [
        ILA,
        "Rablerine | Rabbine | | ر ب ب | -hâ: onun.",
        "bakar | bakıcıdır | bekler ; gözler | ن ظ ر",
    ],
    (75, 24): [
        "ve yüzler | ve kişiler | | و ج ه",
        YEVMEIZIN,
        "asıktır | somurtkan ; kararmış | | ب س ر",
    ],
    (75, 25): [
        "sanır | kesin anlar | | ظ ن ن",
        EN,
        "yapılacağını | yapılmasını | | ف ع ل | Edilgen.",
        "kendilerine | onlara | | | Bi ve hâ.",
        "bel kıran bir şey | felaket ; büyük bela | | ف ق ر",
    ],
    (75, 26): [
        KELLA, IZA,
        "dayandığında | ulaştı ; vardı | | ب ل غ | Dişil; özne can.",
        "köprücük kemiklerine | boğaz kemiklerine | | ت ر ق",
    ],
    (75, 27): [
        "ve denildi | ve söylendi | | ق و ل | Edilgen.",
        "kim | | | | Men: soru.",
        "okuyup iyileştirecek | tedavi eden ; efsun yapan | yukarı çıkaran | ر ق ي",
    ],
    (75, 28): [
        "ve anladı | ve kesin bildi ; ve sandı | | ظ ن ن",
        "onun | ki o | | | Enne ve hu.",
        "ayrılık | ayrılma vakti | | ف ر ق",
    ],
    (75, 29): [
        "ve dolandı | ve sarıldı ; ve birbirine geçti | | ل ف ف",
        "bacak | incik | zorluk ; iş | س و ق",
        "bacağa | bacakla | | س و ق | Bi: -e.",
    ],
    (75, 30): [
        ILA, RABBIKE, YEVMEIZIN,
        "sevk | götürülüş ; varış | | س و ق",
    ],
    (75, 31): [
        "ne | artık -madı | | | Fe ve lâ: olumsuzluk.",
        "doğruladı | tasdik etti | sadaka verdi | ص د ق",
        "ne de | ve -madı | | | Ve ve lâ.",
        "namaz kıldı | dua etti | | ص ل و",
    ],
    (75, 32): [
        "ama | fakat ; lakin | | | Ve ve lâkin.",
        "yalanladı | yalan saydı | | ك ذ ب",
        "ve yüz çevirdi | ve döndü | | و ل ي",
    ],
    (75, 33): [
        SUMME,
        "gitti | | | ذ ه ب",
        ILA,
        "ailesine | ev halkına | | ء ه ل | -hi: onun.",
        "çalım satarak | gerinerek ; kasılarak | | م ط و",
    ],
    (75, 34): [EVLA, LEKE, FE_EVLA],
    (75, 35): [SUMME, EVLA, LEKE, FE_EVLA],
    (75, 36): [
        EYAHSEBU, INSAN, EN,
        "bırakılacağını | terk edileceğini | | ت ر ك | Edilgen.",
        "başıboş | sorumsuz ; boş yere | | س د ي",
    ],
    (75, 37): [
        "-medi mi | değil miydi | | | E soru ve lem.",
        "idi | olmadı | | ك و ن | Aslı yekun.",
        "bir damla | nutfe ; az su | | ن ط ف",
        MIN,
        "meniden | sperm | | م ن ي",
        "akıtılan | dökülen | kıraat farkıyla tumnâ | م ن ي | Edilgen.",
    ],
    (75, 38): [
        SUMME,
        "oldu | idi | | ك و ن",
        "alaka | asılı duran pıhtı ; embriyo | sülük | ع ل ق",
        "de yarattı | ve var etti | | خ ل ق",
        "ve düzenledi | ve biçimlendirdi ; ve dengeledi | | س و ي",
    ],
    (75, 39): [
        "ve yaptı | ve kıldı | | ج ع ل",
        "ondan | | | | Min ve hu.",
        "iki eşi | iki cinsi | çift | ز و ج | İkil.",
        "erkeği | eril | | ذ ك ر",
        "ve dişiyi | ve kadını | | ء ن ث",
    ],
    (75, 40): [
        "değil mi | -mez mi | | | E soru ve leyse.",
        "O'nun | bu ; o | | | İşaret zamiri.",
        "gücü yeten | kadir | | ق د ر | Bi: pekiştirme.",
        KADIR_ALA, EN,
        "diriltmeye | canlandırmaya | | ح ي ي",
        "ölüleri | ölmüşleri | | م و ت",
    ],
}
