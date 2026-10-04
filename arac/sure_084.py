from kelimeler import (IZA, VE_IZA, EYYUHA, INSAN, ILA, RABBIKE, FE_EMMA, VE_EMMA, MEN, INNEHU, INNE, VEL_LEYL,
                       FIHA, LEHUM, BEL, ELLEZINE, KEFERU, VALLAHU, ILLA, AMENU, AMILU, SALIHAT, KITAB_)

AD = "İnşikâk"

KOK_EK = {
    "ش ق ق": ["yarmak", "ayrılmak", "zorluk, meşakkat", "karşı gelmek"],
    "ل ق ي": ["karşılaşmak", "kavuşmak", "atmak", "bulmak", "öğretmek, telkin"],
    "خ ل و": ["boş olmak", "yalnız kalmak", "geçip gitmek", "bırakmak"],
    "ك د ح": ["zahmetle çalışmak", "didinmek", "yüzü tırmalamak"],
    "ق ل ب": ["çevirmek", "döndürmek", "kalp", "altüst etmek"],
    "ث ب ر": ["helak olmak", "yok olmak", "engellemek"],
    "س ع ر": ["ateşi tutuşturmak", "alevlenmek", "fiyat biçmek", "delilik"],
    "ظ ن ن": ["sanmak", "zannetmek", "kesin bilmek", "şüphelenmek"],
    "ح و ر": ["dönmek", "konuşmak", "beyazlık", "havari"],
    "ب ص ر": ["görmek", "bilmek", "basiret", "göz"],
    "ش ف ق": ["acımak", "şefkat", "korkmak", "akşam kızıllığı"],
    "و س ق": ["toplamak", "yüklemek", "deve yükü", "düzenli olmak"],
    "ر ك ب": ["binmek", "üstüne çıkmak", "yapmak, irtikâb", "birleştirmek"],
    "ط ب ق": ["üst üste koymak", "uygun olmak", "kat, tabaka", "kapak"],
    "و ع ي": ["kavramak", "ezberleyip korumak", "kaba koymak, toplamak"],
    "ب ش ر": ["müjdelemek", "sevindirmek", "deri", "insan"],
    "ء ل م": ["acı çekmek", "ağrımak", "elem"],
}

EZINET = "ve dinledi | ve kulak verdi ; ve boyun eğdi ; ve itaat etti | ve izin verdi | ء ذ ن"
LIRABBIHA = "Rabbine | Rabbi için | | ر ب ب | Li ve hâ: onun, dişil."
HUKKAT = "ve bu ona yaraştı | ve buna layık kılındı ; ve bu onun hakkıydı | ve gerçekleşti | ح ق ق | Edilgen."
UTIYE = "verildi | kendisine verildi | | ء ت ي | Edilgen."
FESEVFE = "artık yakında | öyleyse ileride | | | Fe ve sevfe."
AHLIHI = "ailesi | ev halkı ; yakınları | | ء ه ل | -hi: onun."
MESRUR = "sevinçli | mutlu ; neşeli | | س ر ر"

K = {
    (84, 1): [
        IZA,
        "gök | sema | | س م و",
        "yarıldı | çatladı ; parçalandı | | ش ق ق",
    ],
    (84, 2): [EZINET, LIRABBIHA, HUKKAT],
    (84, 3): [
        VE_IZA,
        "yer | yeryüzü | | ء ر ض",
        "uzatıldı | yayıldı ; düzlendi ; genişletildi | | م د د",
    ],
    (84, 4): [
        "ve attı | ve dışarı attı ; ve çıkardı | | ل ق ي",
        "şeyi | -dığı şey | | | Mâ burada ilgi zamiridir.",
        "içindeki | onun içinde | | | Fî ve hâ.",
        "ve boşaldı | ve tamamen boşaldı ; ve elinde bir şey kalmadı | | خ ل و",
    ],
    (84, 5): [EZINET, LIRABBIHA, HUKKAT],
    (84, 6): [
        EYYUHA, INSAN,
        "şüphesiz sen | muhakkak sen | | | İnne ve ke.",
        "didinip duruyorsun | çabalayıp duran ; zahmetle çalışan ; kendini yıpratan | | ك د ح",
        ILA, RABBIKE,
        "didinerek | bir çabayla | | ك د ح",
        "O'na kavuşacaksın | O'nunla karşılaşacaksın | ona, yani çabana kavuşacaksın | ل ق ي | Zamir Rabbe ya da çabaya döner.",
    ],
    (84, 7): [
        FE_EMMA, MEN, UTIYE, KITAB_,
        "sağından | sağ eline ; sağ eliyle | | ي م ن",
    ],
    (84, 8): [
        FESEVFE,
        "hesaba çekilecek | sorguya çekilecek | | ح س ب",
        "bir hesapla | hesap | | ح س ب",
        "kolay | hafif ; az | | ي س ر",
    ],
    (84, 9): [
        "ve dönecek | ve geri dönecek | | ق ل ب",
        ILA, AHLIHI, MESRUR,
    ],
    (84, 10): [
        VE_EMMA, MEN, UTIYE, KITAB_,
        "arkası | arkasından ; ardı | önü | و ر ي",
        "sırtının | belinin | | ظ ه ر",
    ],
    (84, 11): [
        FESEVFE,
        "çağıracak | isteyecek ; feryat edecek | | د ع و",
        "yok olmayı ; helak | ölümü ; vay helakime diye | | ث ب ر",
    ],
    (84, 12): [
        "ve girecek | ve yanacak | ve atılacak | ص ل ي | Bir kıraatte edilgen okunur: atılacak.",
        "alevli ateşe | çılgın ateşe ; tutuşmuş ateşe | | س ع ر",
    ],
    (84, 13): [
        INNEHU,
        "idi | oldu | | ك و ن",
        "içinde | arasında | | | Fî edatı.",
        AHLIHI, MESRUR,
    ],
    (84, 14): [
        INNEHU,
        "sandı | zannetti | kesin bildi | ظ ن ن",
        "-dığını | ki | | | En: fiili isim yapar.",
        "2× asla dönmeyeceğini | geri dönmeyeceğini ; diriltilmeyeceğini | | ح و ر | Len: geleceği kesin olumsuz yapar.",
    ],
    (84, 15): [
        "hayır, dönecek | öyle değil ; elbette | evet | | Belâ, olumsuz söze karşı onu reddedip olumluyu onaylar.",
        INNE,
        "Rabbi | sahibi ; efendisi | | ر ب ب",
        "idi | oldu | | ك و ن",
        "onu | ona | | | Bi ve hi.",
        "gören | görüp gözeten ; bilen | | ب ص ر",
    ],
    (84, 16): [
        "hayır | öyle değil | -mam | | Fe ve lâ; yeminden önce gelen lâ.",
        "yemin ederim | andolsun | | ق س م",
        "şafağın kızıllığına | akşam kızıllığına ; güneş batınca ufuktaki kızıllığa | şefkat ; korku | ش ف ق | Bi: yemin edatı.",
    ],
    (84, 17): [
        VEL_LEYL,
        "2× ve topladıklarına | ve bir araya getirdiklerine ; ve sardıklarına ; ve karanlığına bürüdüklerine | | و س ق | Mâ burada ilgi zamiridir.",
    ],
    (84, 18): [
        "ve aya | ve ay | | ق م ر",
        IZA,
        "dolunay oldu | tamamlandı ; toplanıp doldu ; düzene girdi | | و س ق",
    ],
    (84, 19): [
        "mutlaka bineceksiniz | mutlaka geçeceksiniz ; kesinlikle uğrayacaksınız | | ر ك ب | Baştaki le ve sondaki -nne pekiştirir. Bir kıraatte le-terkebenne: sen bineceksin.",
        "hâlden | tabaka ; aşama ; kat | | ط ب ق",
        "-e ; sonra | ardından | | | An edatı.",
        "hâle | tabakaya ; aşamaya | | ط ب ق",
    ],
    (84, 20): [
        "ne oluyor | öyleyse ne var | | | Fe ve mâ soru.",
        "onlara | onlar için | | | Li ve hum.",
        "-mıyorlar | değil | | | Lâ olumsuzluk edatı.",
        "iman ediyorlar | inanıyorlar | | ء م ن",
    ],
    (84, 21): [
        VE_IZA,
        "okundu | tilavet edildi | | ق ر ء",
        "onlara | karşılarında | | | Alâ ve him.",
        "Kur'an | okunan kitap | | ق ر ء",
        "-mıyorlar | değil | | | Lâ olumsuzluk edatı.",
        "secde ediyorlar | yere kapanıyorlar ; boyun eğiyorlar | | س ج د | Bu ayette secde vardır.",
    ],
    (84, 22): [
        BEL, ELLEZINE, KEFERU,
        "yalanlıyorlar | yalan sayıyorlar ; inkâr ediyorlar | | ك ذ ب",
    ],
    (84, 23): [
        VALLAHU,
        "daha iyi bilir | en iyi bilen | | ع ل م",
        "şeyi | -dığı şey | | | Bi ve mâ.",
        "içlerinde sakladıkları | topladıkları ; kalplerinde gizledikleri | | و ع ي",
    ],
    (84, 24): [
        "onlara müjdele | onlara haber ver | | ب ش ر | Burada alay yollu müjdeleme vardır.",
        "bir azabı | azap ; ceza | | ع ذ ب | Bi edatı konuyu gösterir.",
        "acı | can yakıcı ; elem verici | | ء ل م",
    ],
    (84, 25): [
        ILLA, ELLEZINE, AMENU, AMILU, SALIHAT, LEHUM,
        "karşılık ; ecir | ödül ; mükâfat ; ücret | | ء ج ر",
        "olmayan ; -siz | başka | | غ ي ر",
        "kesilen | kesintili ; eksiltilen ; başa kakılan | minnet altında bırakan | م ن ن | Gayru memnûn: kesintisiz ya da başa kakılmayan.",
    ],
}
