from kelimeler import INSAN, MIN, ELLEZI, KELLA, INNE, ILA, ERAEYTE, IZA, RABBIKE, RABBIKE_I

AD = "Alak"

KOK_EK = {
    "ق ر ء": ["okumak", "toplamak, bir araya getirmek", "ezberden okumak", "Kur'an"],
    "ع ل ق": ["asılmak", "tutunmak", "yapışmak", "bağlanmak", "sülük", "pıhtı"],
    "ك ر م": ["cömert olmak", "değerli olmak", "şerefli olmak", "ikram etmek", "asil olmak", "üzüm asması"],
    "ق ل م": ["kesmek, budamak", "tırnak kesmek", "kalem", "kura oku"],
    "ط غ ي": ["haddi aşmak", "azmak", "taşmak", "zorbalık etmek"],
    "ر ج ع": ["dönmek", "geri dönmek", "geri çevirmek", "tekrar etmek", "yağmur"],
    "ن ه ي": ["yasaklamak", "engellemek", "son vermek", "vazgeçmek", "akıl"],
    "و ق ي": ["korumak", "sakınmak", "korunmak", "kalkan edinmek"],
    "و ل ي": ["yakın olmak", "dost olmak", "yönetmek", "üstlenmek", "yüz çevirmek", "ardından gelmek"],
    "س ف ع": ["yakalayıp çekmek", "tokatlamak", "yüzü karartmak", "ateşin yakıp kızartması"],
    "ن ص و": ["perçem", "alın saçı", "birbirine bağlanmak"],
    "خ ط ء": ["hata etmek", "yanılmak", "günah işlemek", "ıskalamak"],
    "د ع و": ["çağırmak", "dua etmek", "davet etmek", "iddia etmek", "ad vermek"],
    "ن د و": ["toplanmak", "meclis", "seslenmek, çağırmak", "cömertlik", "nem, çiy"],
    "ز ب ن": ["itmek", "şiddetle itmek", "itişmek"],
    "ط و ع": ["itaat etmek", "boyun eğmek", "gönüllü olmak", "gücü yetmek"],
    "س ج د": ["secde etmek", "alnını yere koymak", "boyun eğmek", "mescit"],
    "ق ر ب": ["yakın olmak", "yaklaşmak", "kurban", "akraba"],
}

IKRA = "oku | okuyarak ilan et ; tekrarla | topla | ق ر ء | Emir."
HALAKA = "yarattı | var etti ; ölçüp biçti | uydurdu | خ ل ق"
IN = "eğer | şayet ; ya | değil ; şüphesiz | | İn: şart edatı."
NASIYE = "perçem | alın ; alın saçı | ileri gelen, önder | ن ص و"

K = {
    (96, 1): [
        IKRA,
        "adıyla | ismiyle ; adını anarak | adına ; adının yardımıyla | س م و | Bi edatı: ile; ism: ad.",
        RABBIKE_I,
        "ki O | o ki | | | İlgi zamiri, tekil.",
        HALAKA,
    ],
    (96, 2): [
        HALAKA, INSAN, MIN,
        "yapışan bir şey ; alak | embriyo ; asılı duran ; kan pıhtısı ; rahim duvarına tutunan | sülük ; sevgi, bağlılık | ع ل ق",
    ],
    (96, 3): [
        IKRA,
        "ve Rabbin | ve sahibin ; ve efendin | | ر ب ب",
        "en cömert olandır | en kerem sahibi ; en şerefli ; en değerli ; en bol ikram eden | | ك ر م",
    ],
    (96, 4): [
        "ki O | o ki | | | İlgi zamiri, tekil.",
        "öğretti | bildirdi ; eğitti | | ع ل م",
        "kalemle | kalem ile ; yazıyla | kura oku | ق ل م | Bi: ile.",
    ],
    (96, 5): [
        "öğretti | bildirdi ; eğitti | | ع ل م",
        INSAN,
        "şeyi | -dığı şey | ne ; değil | | Mâ burada ilgi zamiridir.",
        "2× bilmediği | bilmemiş olduğu | | ع ل م | Lem, sonraki fiili geçmiş zamanda olumsuz yapar.",
    ],
    (96, 6): [
        KELLA, INNE, INSAN,
        "elbette azar | kesinlikle haddini aşar ; taşkınlık eder ; azgınlaşır | | ط غ ي | Le: pekiştirme.",
    ],
    (96, 7): [
        "-dığında ; -dığı için | -den dolayı | | | En: fiili isim yapar; burada sebep ya da zaman bildirir.",
        "kendini gördü | kendini sandı ; kendini saydı | | ر ء ي",
        "ihtiyaçsız | kendi kendine yeterli ; muhtaç olmayan ; zengin olmuş | | غ ن ي",
    ],
    (96, 8): [
        INNE, ILA, RABBIKE,
        "dönüş | geri dönüş ; varış | | ر ج ع",
    ],
    (96, 9): [
        ERAEYTE,
        "o kimseyi | o kişiyi ki | | | İlgi zamiri, tekil.",
        "engelleyen | yasaklayan ; men eden ; alıkoyan | | ن ه ي",
    ],
    (96, 10): [
        "bir kulu | bir köleyi ; bir kişiyi | | ع ب د",
        IZA,
        "namaz kıldı | salât etti | dua etti | ص ل و",
    ],
    (96, 11): [
        ERAEYTE, IN,
        "idi | oldu ; ise | | ك و ن",
        "üzerinde | üstünde ; -de | | | Alâ edatı.",
        "doğru yol | doğru yolun ; hidayet ; kılavuzluk | | ه د ي",
    ],
    (96, 12): [
        "ya da | veya ; yahut | hatta ; -inceye kadar | | Ev edatı.",
        "emretti | buyurdu | | ء م ر",
        "sakınmayı ; takvâyı | Allah'tan korkup kötülükten korunmayı ; kendini korumayı | | و ق ي | Bi edatı emrin konusunu gösterir.",
    ],
    (96, 13): [
        ERAEYTE, IN,
        "yalanladı | yalan saydı ; inkâr etti | | ك ذ ب",
        "ve yüz çevirdi | ve sırt çevirdi ; ve dönüp gitti | ve dost edindi ; ve üstlendi | و ل ي",
    ],
    (96, 14): [
        "2× bilmedi mi | bilmiyor mu ; anlamadı mı | | ع ل م | Elem: soru ve olumsuzluk, -medi mi.",
        "-dığını | ki | | | Bi ve enne.",
        "Allah'ın | | | ء ل ه",
        "görüyor | görür ; bilir | | ر ء ي",
    ],
    (96, 15): [
        KELLA,
        "andolsun eğer | yemin olsun ki eğer | | | Le: yemin; in: şart.",
        "2× vazgeçmezse | son vermezse ; durmazsa ; bırakmazsa | | ن ه ي | Lem, sonraki fiili olumsuz yapar.",
        "mutlaka yakalayıp sürükleriz | kesinlikle yakalarız ; tutup çekeriz | yüzünü karartırız ; damgalarız | س ف ع | Sondaki elif pekiştirme nûnudur.",
        "perçeminden | alnından ; alın saçından | ileri gelenlerden | ن ص و | Bi: -den, ile.",
    ],
    (96, 16): [
        NASIYE,
        "yalancı | yalan söyleyen | | ك ذ ب",
        "günahkâr | bile bile hata eden ; suçlu | yanılan | خ ط ء | Hâti', bile bile günah işleyen demektir.",
    ],
    (96, 17): [
        "o zaman çağırsın | öyleyse çağırsın ; yardıma çağırsın | | د ع و | Fe ve li: emir.",
        "meclisini | meclis arkadaşlarını ; topluluğunu ; adamlarını | | ن د و",
    ],
    (96, 18): [
        "çağıracağız | davet edeceğiz | | د ع و | Se: yakın gelecek.",
        "cehennem bekçilerini ; zebanileri | iten güçlü melekleri ; sert muhafızları | | ز ب ن",
    ],
    (96, 19): [
        KELLA,
        "-ma | yapma | | | Lâ burada yasaklama edatıdır.",
        "ona uy | ona itaat et ; onu dinle | | ط و ع",
        "ve secde et | ve yere kapan ; ve boyun eğ | | س ج د",
        "ve yaklaş | ve yakınlaş ; ve Allah'a yakın ol | | ق ر ب | Bu ayette secde vardır.",
    ],
}
