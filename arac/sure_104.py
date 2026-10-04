from kelimeler import ELLEZI, KELLA, FI, FI_DE, VE_MA_SORU, EDRAKE, MA_NEDIR, ALLAH

AD = "Hümeze"

KOK_EK = {
    "ك ل ل": ["yorulmak", "güçsüz kalmak", "bütün, her", "taç"],
    "ه م ز": ["dürtmek", "iğnelemek", "sıkıştırmak", "kışkırtmak", "hemze harfi"],
    "ل م ز": ["ayıplamak", "kusur bulmak", "kaş göz işaretiyle alay etmek"],
    "ج م ع": ["toplamak", "biriktirmek", "bir araya getirmek", "birleştirmek", "topluluk", "cuma"],
    "ع د د": ["saymak", "hesaplamak", "çok olmak", "hazırlamak", "bekleme süresi, iddet"],
    "ح س ب": ["hesap etmek", "saymak", "sanmak", "yeterli olmak", "soy, şeref"],
    "خ ل د": ["ebedî kalmak", "sürekli olmak", "bir yerde kalıcı olmak", "yaşlanmamak", "bağlanıp kalmak"],
    "ن ب ذ": ["atmak", "fırlatmak", "önemsemeyip bırakmak", "ahdi bozmak", "şıra"],
    "ح ط م": ["kırmak", "parçalamak", "ufalamak", "ezmek", "kuru ot kırıntısı"],
    "و ق د": ["tutuşmak", "yanmak", "ateş yakmak", "parlamak"],
    "ط ل ع": ["doğmak", "çıkmak", "görünmek", "bir şeye vakıf olmak", "tepeye çıkmak", "tomurcuk"],
    "ف ء د": ["kalp", "yürek", "ateşte kızartmak", "kalbe vurmak"],
    "و ص د": ["kapıyı kapatmak", "kilitlemek", "eşik, avlu"],
    "ع م د": ["dayanmak", "direk dikmek", "kastetmek", "yönelmek", "direk"],
    "م د د": ["uzatmak", "yaymak", "çoğaltmak", "yardım etmek", "süre vermek"],
}

HUTAME = "kırıp geçiren ; hutame | paramparça eden ; ezip ufalayan | doymak bilmeyen ; cehennemin adlarından biri | ح ط م"

K = {
    (104, 1): [
        "vay hâline | yazıklar olsun ; eyvah ; helak olsun | cehennemde bir vadi | و ي ل",
        "her | her birine ; bütün | hepsi ; tamamı | ك ل ل | Li: -e; küll: her.",
        "arkadan çekiştirenin ; hümezenin | gıybet edenin ; insanları kıranın ; dürtüp iğneleyenin | yüze karşı ayıplayanın | ه م ز | Hümeze ve lümeze abartı biçimleridir; hangisinin arkadan, hangisinin yüze karşı olduğu konusunda farklı görüşler vardır.",
        "kaş göz edenin ; lümezenin | kusur arayanın ; ayıplayanın ; alay edenin | yüze karşı ayıplayanın ; dil uzatanın | ل م ز",
    ],
    (104, 2): [
        ELLEZI,
        "topladı | biriktirdi ; yığdı ; bir araya getirdi | birleştirdi | ج م ع",
        "mal | servet ; para ; varlık | hayvan sürüsü | م و ل",
        "ve onu sayıp durdu | ve onu tekrar tekrar saydı ; ve onu hesapladı ; ve onu çoğalttı | ve onu zor günler için hazırladı | ع د د",
    ],
    (104, 3): [
        "sanır | zanneder ; düşünür | hesap eder ; sayar | ح س ب",
        "-dığını | ki ; olduğunu | | | Enne: cümleyi isim hâline getirir.",
        "malının | servetinin ; varlığının | | م و ل",
        "onu ebedî kıldı | onu ölümsüz yaptı ; onu sonsuza dek yaşatır | onu dünyaya bağladı | خ ل د",
    ],
    (104, 4): [
        KELLA,
        "andolsun atılacak | mutlaka fırlatılacak ; kesinlikle atılacak ; bir kenara fırlatılıp atılacak | | ن ب ذ | Baştaki le ve sondaki -nne pekiştirir: mutlaka.",
        FI,
        "kırıp geçirene ; hutameye | paramparça edene ; ezip ufalayana | doymak bilmeyene ; cehennemin adlarından biri | ح ط م",
    ],
    (104, 5): [VE_MA_SORU, EDRAKE, MA_NEDIR, HUTAME],
    (104, 6): [
        "ateşidir | ateşi | | ن و ر",
        ALLAH,
        "tutuşturulmuş | yakılmış ; alevlendirilmiş ; harlandırılmış ; sürekli yanan | | و ق د",
    ],
    (104, 7): [
        "ki o | o ki | | | İlgi zamiri, tekil dişil.",
        "üstüne çıkar | yükselip sarar ; ulaşır ; bürür | bilir ; tepeden bakar | ط ل ع",
        "üstüne | -e ; üzerine | karşı ; aleyhine | | Alâ edatı.",
        "kalplerin | gönüllerin ; yüreklerin ; iç dünyaların | | ف ء د | Fuâd, kalbin yanan ve duygulanan yönü için kullanılır.",
    ],
    (104, 8): [
        "şüphesiz o | muhakkak o | | | İnne ve hâ: o, dişil.",
        "üzerlerine | onlara ; üstlerine | aleyhlerine | | Alâ edatı ve him: onlar.",
        "kapatılmıştır | kapıları kilitlenmiş ; sıkıca kapanmış ; üstü örtülmüş | | و ص د",
    ],
    (104, 9): [
        FI_DE,
        "direkler | sütunlar ; kazıklar | kasıt | ع م د",
        "uzatılmış | uzun ; boylu boyunca uzanan ; gerilmiş | | م د د",
    ],
}
