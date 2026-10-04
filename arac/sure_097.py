from kelimeler import FI_DE, VE_MA_SORU, EDRAKE, MA_NEDIR, MIN, HATTA

AD = "Kadr"

KOK_EK = {
    "ن ز ل": ["inmek", "indirmek", "konaklamak", "misafir etmek", "konak, menzil"],
    "ل ي ل": ["gece", "geceyi geçirmek"],
    "ق د ر": ["ölçmek", "takdir etmek", "güç yetirmek", "değer", "kader", "daraltmak"],
    "ش ه ر": ["tanınmak", "meşhur olmak", "ilan etmek", "ay", "kılıcı çekmek"],
    "ء ل ك": ["elçilik etmek", "haber götürmek", "mesaj"],
    "ر و ح": ["ruh, can", "rahatlamak", "esinti, rüzgâr", "akşamleyin gitmek", "koku"],
    "ء ذ ن": ["izin vermek", "kulak vermek, dinlemek", "bildirmek, ezan", "kulak"],
    "س ل م": ["esen olmak", "kurtulmak", "teslim olmak", "barışmak", "selam vermek", "İslam"],
    "ف ج ر": ["yarmak", "fışkırtmak", "şafak sökmek", "günaha dalmak"],
}

LEYLE = "gecesi | gecesinde | | ل ي ل"
KADR = "Kadir | değer ; şeref ; kıymet | takdir ; ölçü ; kader ; güç ; darlık | ق د ر | Kadr hem değer ve şeref hem de takdir ve ölçü demektir."

K = {
    (97, 1): [
        "şüphesiz Biz | muhakkak Biz ; gerçekten Biz | | | İnne ve nâ: Biz. Azamet için çoğul.",
        "onu indirdik | onu indirmeye başladık ; onu bir defada indirdik | | ن ز ل | -hu: onu, yani Kur'an'ı.",
        FI_DE, LEYLE, KADR,
    ],
    (97, 2): [VE_MA_SORU, EDRAKE, MA_NEDIR, LEYLE, KADR],
    (97, 3): [
        LEYLE, KADR,
        "hayırlıdır | daha iyidir ; daha değerlidir | | خ ي ر",
        MIN,
        "bin | | | ء ل ف",
        "ay | aydan | yeni ay, hilal | ش ه ر",
    ],
    (97, 4): [
        "iner dururlar | iner ; akın akın inerler | | ن ز ل | Tetenezzelü: sürekli ve ardı ardınca inme.",
        "melekler | elçiler | | ء ل ك | Bazı dilcilere göre kök م ل ك.",
        "ve Ruh | ve Cebrail | ve can ; ve vahiy ; ve rahmet ; ve büyük bir melek | ر و ح",
        "onda | o gecede | | | Fî ve hâ: onda, dişil.",
        "izniyle | emriyle ; bilgisiyle | | ء ذ ن | Bi: ile.",
        "Rablerinin | sahiplerinin ; efendilerinin | | ر ب ب",
        "için | -den dolayı ; -den | | | Min burada sebep bildirir.",
        "her | bütün | | ك ل ل",
        "iş | emir ; buyruk ; mesele | durum ; hüküm | ء م ر",
    ],
    (97, 5): [
        "selâmdır ; esenliktir | barıştır ; güvenliktir ; kurtuluştur | selam vermek ; Allah'ın adlarından biri, es-Selâm | س ل م",
        "o | | | | Hiye: o, dişil.",
        HATTA,
        "doğuşuna | doğduğu vakte ; çıkış yerine | | ط ل ع",
        "tan yerinin ; fecrin | şafağın ; sabahın | yarılmak ; günaha dalmak | ف ج ر",
    ],
}
