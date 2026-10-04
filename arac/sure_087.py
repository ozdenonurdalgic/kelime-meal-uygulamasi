from kelimeler import RABBIKE_I, ELLEZI_O, HALAKA, ILLA, INNEHU, MEN, SUMME, LA, KAD, BEL, INNE, FIHA

AD = "A'lâ"

KOK_EK = {
    "ر ع ي": ["otlatmak", "gütmek", "gözetmek, korumak", "çoban"],
    "غ ث و": ["selin getirdiği çer çöp", "köpük"],
    "ح و ي": ["toplamak", "kapsamak", "esmer olmak, kararmak", "bağırsak"],
    "ن س ي": ["unutmak", "terk etmek", "ihmal etmek"],
    "ش ي ء": ["dilemek", "istemek", "şey"],
    "ج ه ر": ["açığa vurmak", "sesini yükseltmek", "açıkça görmek"],
    "خ ف ي": ["gizli olmak", "saklanmak", "gizlemek"],
    "ن ف ع": ["fayda vermek", "yararlanmak"],
    "م و ت": ["ölmek", "cansız olmak", "sönmek"],
    "ء ث ر": ["iz", "eser", "tercih etmek", "rivayet etmek"],
    "د ن و": ["yaklaşmak", "yakın olmak", "alçak olmak"],
    "ب ق ي": ["kalmak", "sürmek", "geri kalmak"],
}

ISME = "adını | ismini | zatını | س م و"
SUHUF = "sayfalar | yapraklar ; kitaplar ; yazılı sahifeler | | ص ح ف"

K = {
    (87, 1): [
        "tesbih et ; yücelt | noksanlıktan uzak tut ; şanını yücelt ; eksiklikten arındır | namaz kıl | س ب ح | Emir.",
        ISME, RABBIKE_I,
        "en yüce | en yüksek ; en üstün | | ع ل و",
    ],
    (87, 2): [
        ELLEZI_O, HALAKA,
        "ve düzenledi | ve dengeli kıldı ; ve düzgün yaptı | | س و ي | Fe: ve ardından.",
    ],
    (87, 3): [
        "ve ki O | ve o ki | | | Ve ve ellezî.",
        "takdir etti ; ölçüp biçti | ölçüsünü belirledi ; kaderini tayin etti | | ق د ر",
        "ve yol gösterdi | ve yönlendirdi ; ve iletti | | ه د ي",
    ],
    (87, 4): [
        "ve ki O | ve o ki | | | Ve ve ellezî.",
        "çıkardı | bitirdi ; ortaya çıkardı | | خ ر ج",
        "otlağı ; merayı | yeşil otu ; hayvan yemini | | ر ع ي",
    ],
    (87, 5): [
        "sonra onu yaptı | sonra onu kıldı ; sonra onu çevirdi | | ج ع ل | Fe: ardından; -hu: onu.",
        "çer çöp | sel artığı ; kuru ot ; süprüntü | köpük | غ ث و",
        "kararmış | esmerleşmiş ; kurumuş | koyu yeşil | ح و ي",
    ],
    (87, 6): [
        "sana okutacağız | sana okuyacağız ; sana öğreteceğiz | | ق ر ء | Se: yakın gelecek.",
        "artık -mazsın | değil | yapma | | Fe ve lâ; lâ burada olumsuzluk, bazılarına göre yasaklamadır.",
        "unutursun | hatırından çıkar | terk edersin | ن س ي",
    ],
    (87, 7): [
        ILLA,
        "-dığı | şey | | | Mâ burada ilgi zamiridir.",
        "diledi | istedi | | ش ي ء",
        "Allah | | | ء ل ه",
        INNEHU,
        "bilir | anlar | | ع ل م",
        "açığı | açık olanı ; yüksek sesle söyleneni ; aşikârı | | ج ه ر",
        "2× ve gizli olanı | ve saklı kalanı ; ve gizlenen şeyi | | خ ف ي | Mâ burada ilgi zamiridir.",
    ],
    (87, 8): [
        "ve seni kolaylaştıracağız | ve seni hazırlayacağız ; ve seni yönelteceğiz | | ي س ر",
        "en kolaya | kolaylığa ; rahatlığa | | ي س ر | Li: -e.",
    ],
    (87, 9): [
        "öyleyse öğüt ver | hatırlat ; uyar | | ذ ك ر",
        "eğer | şayet | gerçekten | | İn: şart edatı; bazı âlimlere göre burada kad, gerçekten anlamındadır.",
        "fayda verdi | yarar sağladı | | ن ف ع",
        "öğüt | hatırlatma | | ذ ك ر",
    ],
    (87, 10): [
        "öğüt alacak | düşünecek ; hatırlayacak | | ذ ك ر | Se: yakın gelecek.",
        MEN,
        "korkar | saygıyla korkar ; ürperir | | خ ش ي",
    ],
    (87, 11): [
        "ve ondan kaçınacak | ve ondan uzak duracak | | ج ن ب | -hâ: ondan, dişil.",
        "en bedbaht | en mutsuz ; en şaki | | ش ق و",
    ],
    (87, 12): [
        "ki o | o ki | | | İlgi zamiri, tekil.",
        "girecek | atılacak ; yanacak | | ص ل ي",
        "ateşe | ateş | | ن و ر",
        "en büyük | en ağır ; en şiddetli | | ك ب ر",
    ],
    (87, 13): [
        SUMME, LA,
        "ölür | can verir | | م و ت",
        FIHA,
        "ve -maz | ne de | | | Ve ve lâ.",
        "yaşar | diri kalır | | ح ي ي",
    ],
    (87, 14): [
        KAD,
        "kurtuluşa erdi | başarıya ulaştı ; felaha erdi | | ف ل ح",
        MEN,
        "arındı | temizlendi | zekât verdi | ز ك و",
    ],
    (87, 15): [
        "ve andı | ve hatırladı ; ve zikretti | | ذ ك ر",
        ISME,
        "Rabbinin | sahibinin ; efendisinin | | ر ب ب | -hi: onun.",
        "ve namaz kıldı | ve salât etti | ve dua etti | ص ل و",
    ],
    (87, 16): [
        BEL,
        "tercih ediyorsunuz | üstün tutuyorsunuz ; seçiyorsunuz | | ء ث ر",
        "hayatını | yaşamını | | ح ي ي",
        "dünya | yakın olan ; alçak olan | en yakın | د ن و",
    ],
    (87, 17): [
        "oysa ahiret | ve sonraki hayat | | ء خ ر",
        "daha hayırlı | daha iyi | | خ ي ر",
        "ve daha kalıcı | ve daha sürekli ; ve daha devamlı | | ب ق ي",
    ],
    (87, 18): [
        INNE,
        "bu | şu | | | İşaret zamiri.",
        "elbette ... vardır | kesinlikle içindedir | | | Le pekiştirme, fî: içinde.",
        SUHUF,
        "önceki | ilk ; eski | | ء و ل",
    ],
    (87, 19): [
        SUHUF,
        "İbrahim'in | | | | Peygamber adı.",
        "ve Musa'nın | | | | Peygamber adı.",
    ],
}
