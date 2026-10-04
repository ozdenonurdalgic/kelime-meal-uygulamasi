from kelimeler import IZA, INNE, FE_EMMA, VE_EMMA, MEN, ILLA, AN, VEL_LEYL, VEN_NEHAR

AD = "Leyl"

KOK_EK = {
    "غ ش ي": ["örtmek", "bürümek", "kaplamak", "bayılmak", "gelmek"],
    "ج ل و": ["açığa çıkmak", "parlatmak", "aydınlanmak", "sürgün etmek"],
    "ء ن ث": ["dişi olmak", "yumuşak olmak", "kadın"],
    "س ع ي": ["koşmak", "çalışmak", "çaba göstermek", "gayret etmek"],
    "ص د ق": ["doğru söylemek", "doğrulamak", "sadaka vermek", "dost olmak"],
    "ب خ ل": ["cimrilik etmek", "esirgemek"],
    "ر د ي": ["düşmek", "yuvarlanmak", "helak olmak", "örtü, ridâ"],
    "ن ذ ر": ["uyarmak", "adak adamak", "korkutmak"],
    "ل ظ ي": ["alevlenmek", "ateşin alevi", "cehennemin adlarından Lezâ"],
    "ش ق و": ["bedbaht olmak", "mutsuz olmak", "sıkıntı çekmek"],
    "ج ن ب": ["yan", "kenar", "uzak durmak", "cünüp olmak"],
    "ب غ ي": ["istemek", "aramak", "haddi aşmak, zulmetmek"],
    "و ج ه": ["yüz", "yönelmek", "taraf, yön", "ileri gelen"],
    "ع ل و": ["yüksek olmak", "yücelmek", "üstün gelmek"],
}

HUSNA = "en güzeli | en güzel sözü ; en güzel karşılığı | cenneti ; tevhid kelimesini | ح س ن | Bi edatı nesneyi gösterir."
NUYESSIRUHU = "onu kolaylaştıracağız | onu hazırlayacağız ; onu yönelteceğiz | | ي س ر | Fe, se: yakın gelecek; -hu: onu."

K = {
    (92, 1): [
        "andolsun geceye | ve geceye | | ل ي ل | Baştaki ve yemin edatıdır.",
        IZA,
        "örttü | bürüdü ; kapladı ; kararttı | | غ ش ي",
    ],
    (92, 2): [
        VEN_NEHAR, IZA,
        "açıldı | aydınlandı ; ortaya çıktı ; parladı | | ج ل و",
    ],
    (92, 3): [
        "2× ve yaratana | ve yaratan O'na | ve yaratmasına | خ ل ق | Mâ burada ilgi zamiri, yaratan; ya da masdar, yaratması.",
        "erkeği | eril olanı | | ذ ك ر",
        "ve dişiyi | ve kadını ; ve dişil olanı | | ء ن ث",
    ],
    (92, 4): [
        INNE,
        "çabanız | gayretiniz ; koşuşturmanız ; işleriniz | | س ع ي | -kum: sizin.",
        "elbette çeşit çeşittir | farklı farklıdır ; dağınıktır | | ش ت ت | Le: pekiştirme.",
    ],
    (92, 5): [
        FE_EMMA, MEN,
        "verdi | bağışladı | | ع ط و",
        "ve sakındı | ve korundu ; ve Allah'tan korktu | | و ق ي",
    ],
    (92, 6): [
        "ve doğruladı | ve tasdik etti ; ve inandı | | ص د ق",
        HUSNA,
    ],
    (92, 7): [
        NUYESSIRUHU,
        "en kolaya | kolaylığa ; rahatlığa ; iyiliğe | cennete giden yola | ي س ر | Li: -e.",
    ],
    (92, 8): [
        VE_EMMA, MEN,
        "cimrilik etti | esirgedi | | ب خ ل",
        "ve kendini ihtiyaçsız gördü | ve kendini yeterli saydı ; ve zengin olduğunu sandı | | غ ن ي",
    ],
    (92, 9): [
        "ve yalanladı | ve yalan saydı ; ve inkâr etti | | ك ذ ب",
        HUSNA,
    ],
    (92, 10): [
        NUYESSIRUHU,
        "en zora | zorluğa ; sıkıntıya ; kötülüğe | cehenneme giden yola | ع س ر | Li: -e.",
    ],
    (92, 11): [
        "ve -maz | ve değil | ve ne | | Ve ve mâ: olumsuzluk ya da soru.",
        "fayda verir | yarar sağlar ; işe yarar ; kurtarır | | غ ن ي",
        "ondan | ona ; onun adına | | | An ve hu: o.",
        "malı | serveti ; varlığı | | م و ل",
        IZA,
        "yuvarlandı | düştü ; helak oldu ; çukura yuvarlandı | örtündü, kefenlendi | ر د ي",
    ],
    (92, 12): [
        INNE,
        "Bize düşer | Bizim üzerimizedir ; Bizim görevimizdir | | | Alâ ve nâ: Biz.",
        "elbette doğru yolu göstermek | hidayet ; yol göstermek ; kılavuzluk | | ه د ي | Le: pekiştirme.",
    ],
    (92, 13): [
        "ve şüphesiz | ve muhakkak | | | Ve ve inne.",
        "Bizimdir | Bize aittir | | | Li ve nâ: Biz.",
        "elbette sonraki | ahiret ; son hayat | | ء خ ر | Le: pekiştirme.",
        "ve önceki | ve dünya ; ve ilk hayat | | ء و ل",
    ],
    (92, 14): [
        "artık sizi uyardım | sizi korkuttum ; sizi ikaz ettim | | ن ذ ر",
        "bir ateş | ateş | | ن و ر",
        "alev alev yanan | alevlenen ; harlanan | | ل ظ ي",
    ],
    (92, 15): [
        "-maz | değil | | | Lâ olumsuzluk edatı.",
        "ona girer | onda yanar ; ateşine atılır | | ص ل ي | -hâ: ona, dişil.",
        ILLA,
        "en bedbaht | en mutsuz ; en şaki ; en kötü talihli | | ش ق و",
    ],
    (92, 16): [
        "ki o | o ki | | | İlgi zamiri, tekil.",
        "yalanladı | yalan saydı ; inkâr etti | | ك ذ ب",
        "ve yüz çevirdi | ve sırt çevirdi ; ve dönüp gitti | | و ل ي",
    ],
    (92, 17): [
        "ve ondan uzak tutulacak | ve ondan uzaklaştırılacak ; ve ondan kenara çekilecek | | ج ن ب | Se: yakın gelecek; -hâ: ondan.",
        "en çok sakınan | en takvalı ; Allah'tan en çok korkan | | و ق ي",
    ],
    (92, 18): [
        "ki o | o ki | | | İlgi zamiri, tekil.",
        "verir | bağışlar | | ء ت ي",
        "malını | servetini | | م و ل",
        "arınmak için | arınarak ; temizlenmek isteyerek | zekât vererek | ز ك و",
    ],
    (92, 19): [
        "ve yoktur | ve değil | | | Ve ve mâ olumsuzluk.",
        "kimsenin | hiç kimse için ; birinin | | و ح د | Li: için.",
        "onun yanında | onun katında | | | İnde ve hu.",
        "hiçbir | -den | | | Min burada olumsuzluğu genelleştirir.",
        "nimet | iyilik ; lütuf | | ن ع م",
        "karşılığı verilecek | ödenecek | | ج ز ي",
    ],
    (92, 20): [
        ILLA,
        "istemek | arzulamak ; aramak ; talep etmek | | ب غ ي",
        "yüzünü | rızasını ; zatını | yön ; taraf | و ج ه",
        "Rabbinin | sahibinin ; efendisinin | | ر ب ب | -hi: onun.",
        "en yüce | en yüksek ; en üstün | | ع ل و",
    ],
    (92, 21): [
        "ve elbette ileride | ve mutlaka yakında | | | Ve, le ve sevfe.",
        "razı olacak | hoşnut olacak | | ر ض ي",
    ],
}
