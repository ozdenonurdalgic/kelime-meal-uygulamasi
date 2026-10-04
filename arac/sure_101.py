from kelimeler import VE_MA_SORU, EDRAKE, MA_NEDIR, NAS_U, FI_DE

AD = "Kâria"

KOK_EK = {
    "ق ر ع": ["kapıyı çalmak", "vurmak", "çarpmak", "kura çekmek", "felaket"],
    "ف ر ش": ["yaymak", "döşemek", "yatak", "kelebek, pervane"],
    "ب ث ث": ["yaymak", "dağıtmak", "saçmak", "içini dökmek, keder"],
    "ج ب ل": ["dağ", "yaratmak", "yaratılış, huy"],
    "ع ه ن": ["yün", "boyalı yün"],
    "ن ف ش": ["yünü atmak", "didiklemek", "dağıtmak", "hayvanların geceleyin otlamaya dağılması"],
    "ث ق ل": ["ağır olmak", "yük", "zor gelmek", "değerli şey"],
    "و ز ن": ["tartmak", "ölçmek", "denk olmak", "değer", "ölçü"],
    "ع ي ش": ["yaşamak", "geçinmek", "ekmek, yiyecek"],
    "ر ض ي": ["razı olmak", "hoşnut olmak", "beğenmek", "kabul etmek"],
    "خ ف ف": ["hafif olmak", "çabuk olmak", "kolay olmak", "önemsiz olmak"],
    "ء م م": ["yönelmek", "kastetmek", "önde olmak, imamlık", "ana", "asıl", "ümmet"],
    "ه و ي": ["düşmek", "boşlukta aşağı inmek", "hava", "istek, heva", "boşluk"],
    "ح م ي": ["kızmak, kızışmak", "sıcak olmak", "korumak", "himaye etmek", "yasaklamak"],
}

KARIA = "çarpıp sarsan ; Kâria | kapıyı çalarcasına vuran ; şiddetle çarpan ; kalpleri korkuyla döven | felaket ; musibet ; kıyametin adlarından biri | ق ر ع | Kıyametin adlarından biridir."
MEN = "kim | kimse ; her kim | kim? | | Men: ilgi ya da şart edatı."
MEVAZIN = "tartıları | terazileri ; ölçüleri ; tartılan amelleri | değerleri ; kadri | و ز ن | Tekili mîzân: terazi, ya da mevzûn: tartılan."

K = {
    (101, 1): [KARIA],
    (101, 2): [MA_NEDIR, KARIA],
    (101, 3): [VE_MA_SORU, EDRAKE, MA_NEDIR, KARIA],
    (101, 4): [
        "gün | o gün ; -dığı gün ; vakit | | ي و م",
        "olur | olacak ; hâline gelir | | ك و ن",
        NAS_U,
        "pervaneler gibi | kelebekler gibi ; ateşe üşüşen böcekler gibi ; çekirge yavruları gibi | | ف ر ش | Ke: gibi.",
        "yayılmış | dağılmış ; saçılmış ; her yana serpilmiş | | ب ث ث",
    ],
    (101, 5): [
        "ve olur | ve olacak ; ve hâline gelir | | ك و ن",
        "dağlar | dağ kütleleri | | ج ب ل",
        "renkli yün gibi | boyalı yün gibi ; yün gibi | | ع ه ن | Ke: gibi.",
        "atılmış | didiklenmiş ; hallaç pamuğu gibi atılmış ; kabarıp dağılmış | | ن ف ش",
    ],
    (101, 6): [
        "artık ; gelince | amma ; ise | | | Fe ve emmâ: ayırma ve açıklama edatı, -e gelince.",
        MEN,
        "ağır geldi | ağır bastı ; ağırlaştı | zor geldi ; yük oldu | ث ق ل",
        MEVAZIN,
    ],
    (101, 7): [
        "o | işte o | | | Fe ve huve: o.",
        FI_DE,
        "yaşayış | hayat ; geçim ; yaşam | | ع ي ش",
        "hoşnut | memnun ; razı olunan ; hoşnut edici | | ر ض ي | Hoşnut olunan anlamındadır.",
    ],
    (101, 8): [
        "ve ... gelince | ve amma ; ve ise | | | Ve ve emmâ: -e gelince.",
        MEN,
        "hafif geldi | hafif kaldı ; hafifledi ; değersiz kaldı | çabuk davrandı | خ ف ف",
        MEVAZIN,
    ],
    (101, 9): [
        "onun anası | onun annesi ; onun sığınağı ; onun barınağı | onun başı, yani baş aşağı düşeceği yer | ء م م | Ana, çocuğun sığındığı yer olduğu için; ya da başının tepesi üstüne düşer diye açıklanır.",
        "dipsiz çukur ; Hâviye | uçurum ; düşülen derinlik ; cehennem | helak olan ; yok olan | ه و ي",
    ],
    (101, 10): [
        VE_MA_SORU,
        EDRAKE,
        MA_NEDIR,
        "o | odur | | | Hiye: o, dişil; sondaki he durak içindir.",
    ],
    (101, 11): [
        "bir ateş | ateş ; ateştir | | ن و ر",
        "kızgın | kızışmış ; son derece sıcak ; yakıcı | koruyan | ح م ي",
    ],
}
