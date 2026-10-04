from kelimeler import HATTA, KELLA, SUMME, YEVMEIZIN, AN

AD = "Tekâsür"

KOK_EK = {
    "ل ه و": ["oyalanmak", "eğlenmek", "meşgul olmak", "vazgeçmek, unutmak"],
    "ز و ر": ["ziyaret etmek", "uğramak", "yönelmek", "yalan", "göğsün üstü"],
    "ق ب ر": ["gömmek", "defnetmek", "kabir"],
    "ي ق ن": ["kesin bilmek", "emin olmak", "şüphesi kalmamak", "ölüm"],
    "ج ح م": ["ateşi alevlendirmek", "ateşin şiddetle yanması", "gözleri kızarmak"],
    "ع ي ن": ["göz", "görmek", "pınar", "bizzat, kendisi", "belirlemek", "casus", "ileri gelen"],
    "س ء ل": ["sormak", "istemek", "dilemek", "hesap sormak"],
}

SEVFE = "yakında | ileride ; -ecek | | | Sevfe: gelecek zaman, se edatından biraz daha uzak."
TALEMUN = "bileceksiniz | öğreneceksiniz ; anlayacaksınız | bilirsiniz | ع ل م"
YAKIN = "kesinliğin | kesin bilginin ; şüphesiz bilginin | ölüm | ي ق ن"

K = {
    (102, 1): [
        "sizi oyaladı | sizi meşgul etti ; sizi alıkoydu ; sizi gafil bıraktı | sizi eğlendirdi | ل ه و",
        "çoklukla övünme | çoğaltma yarışı ; mal ve evlat çokluğuyla böbürlenme ; daha çoğunu isteme | | ك ث ر",
    ],
    (102, 2): [
        HATTA,
        "ziyaret ettiniz | uğradınız ; vardınız ; gittiniz | girdiniz, yani ölüp gömüldünüz | ز و ر",
        "kabirleri | mezarları ; mezarlıkları | | ق ب ر",
    ],
    (102, 3): [KELLA, SEVFE, TALEMUN],
    (102, 4): [SUMME, KELLA, SEVFE, TALEMUN],
    (102, 5): [
        KELLA,
        "eğer | -seydiniz | keşke | | Lev: gerçekleşmemiş şart; cevabı söylenmemiştir.",
        "bilseydiniz | bilmiş olsaydınız | | ع ل م",
        "bilgisiyle | ilmiyle ; bilişiyle | | ع ل م",
        YAKIN,
    ],
    (102, 6): [
        "mutlaka göreceksiniz | kesinlikle göreceksiniz | | ر ء ي | Baştaki le ve sondaki -nne pekiştirir.",
        "cehennemi | alevli ateşi ; çılgınca yanan ateşi ; kızgın ateşi | | ج ح م",
    ],
    (102, 7): [
        SUMME,
        "onu mutlaka göreceksiniz | onu kesinlikle göreceksiniz | | ر ء ي | -hâ: onu, dişil.",
        "gözüyle | gözü ile ; bizzat ; kendisi | pınar ; kaynak ; öz ; casus ; ileri gelen | ع ي ن",
        YAKIN,
    ],
    (102, 8): [
        SUMME,
        "mutlaka sorguya çekileceksiniz | kesinlikle sorulacaksınız ; mutlaka hesaba çekileceksiniz | | س ء ل",
        YEVMEIZIN,
        AN,
        "nimet | bolluk ; refah ; lütuf ; rahat hayat | cennet nimeti | ن ع م",
    ],
}
