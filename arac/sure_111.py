from kelimeler import MIN, FI_DE

AD = "Tebbet"

KOK_EK = {
    "ت ب ب": ["kurumak", "zarar etmek", "helak olmak", "kaybetmek", "kesilmek"],
    "ي د ي": ["el", "güç", "kudret", "nimet", "iyilik", "sahip olmak"],
    "ء ب و": ["baba olmak", "babalık", "korumak", "beslemek"],
    "ل ه ب": ["alevlenmek", "tutuşmak", "yanmak", "susuzluktan yanmak"],
    "غ ن ي": ["zengin olmak", "muhtaç olmamak", "yetmek", "fayda vermek", "bir yerde oturmak", "şarkı söylemek"],
    "م و ل": ["mal edinmek", "zengin olmak", "mal", "servet"],
    "ك س ب": ["kazanmak", "elde etmek", "edinmek", "kâr etmek", "işlemek"],
    "ص ل ي": ["ateşe girmek", "ateşte yanmak", "ateşte ısınmak", "kızartmak"],
    "ن و ر": ["ışık saçmak", "aydınlanmak", "ateş", "nur"],
    "ذ و ي": ["sahip olmak", "sahibi", "öz, kendi"],
    "م ر ء": ["kişi olmak", "erkek", "kadın", "afiyetle yenmek"],
    "ح م ل": ["taşımak", "yüklenmek", "gebe kalmak", "saldırmak", "yük"],
    "ح ط ب": ["odun toplamak", "odun kesmek", "yakacak"],
    "ج ي د": ["boyun", "uzun boyunlu olmak"],
    "ح ب ل": ["bağlamak", "ip", "tuzak kurmak", "gebe kalmak"],
    "م س د": ["sıkıca bükmek", "ip bükmek", "lif"],
}

K = {
    (111, 1): [
        "kurusun ; helak olsun | kahrolsun ; zarara uğrasın ; boşa çıksın ; elinden bir şey gelmesin | kurudu ; helak oldu | ت ب ب | Beddua da, olmuş bir şeyin haberi de olabilir.",
        "iki eli | elleri | gücü ; kudreti ; yaptıkları ; nimeti | ي د ي | İkil: iki el.",
        "Ebû | babası | sahibi | ء ب و | Ebû Leheb, Peygamber'in amcası Abdüluzzâ'nın lakabıdır; yüzünün parlaklığından verildiği söylenir.",
        "Leheb'in ; alevin | ateş dilinin | | ل ه ب",
        "ve kurudu ; ve helak oldu | ve kahroldu ; ve zarara uğradı | ve kurusun | ت ب ب",
    ],
    (111, 2): [
        "-madı | değil ; hiç | ne ; ne şey | | Mâ burada olumsuzluk ya da soru edatı olabilir.",
        "fayda verdi | yarar sağladı ; işe yaradı ; kurtardı ; savdı | zengin etti ; ihtiyaçtan kurtardı | غ ن ي",
        "ondan | ona ; onun adına | onun hakkında | | An edatı ve hu: o.",
        "malı | serveti ; varlığı ; mülkü ; parası | hayvan sürüsü | م و ل",
        "2× ve kazandığı | ve elde ettiği ; ve kazandığı şeyler ; ve edindiği | ve çocukları | ك س ب | Mâ burada ilgi zamiridir: -dığı şey. Tefsirde kazandığı ile çocuklarının kastedildiği de söylenir.",
    ],
    (111, 3): [
        "girecek | atılacak ; yanacak ; ateşine yaslanacak ; ateşine maruz kalacak | ısınacak | ص ل ي | Se: yakın gelecek.",
        "bir ateşe | ateşe ; ateş | ışığa | ن و ر",
        "-li ; sahibi | olan | kendisi ; öz | ذ و ي",
        "alev | alevin ; ateş dilinin | Leheb | ل ه ب | Ebû Leheb'in adıyla söz oyunu vardır.",
    ],
    (111, 4): [
        "ve karısı | ve eşi ; ve hanımı ; ve kadını | | م ر ء | Ebû Leheb'in karısı Ümmü Cemîl.",
        "taşıyan ; hamalı | çok taşıyan ; yüklenen ; sırtında götüren | laf taşıyan ; günah yüklenen | ح م ل | Hammâle abartı biçimidir: çok taşıyan. Bir kıraatte hammâletü okunur.",
        "odun | odunun ; çalı çırpının ; yakacağın | dedikodunun ; laf taşımanın ; günahların | ح ط ب",
    ],
    (111, 5): [
        FI_DE,
        "boynu | gerdanı ; uzun boynu | | ج ي د | -hâ: onun, dişil.",
        "bir ip | halat ; urgan ; bağ | ahit ; antlaşma ; sebep ; damar | ح ب ل",
        MIN,
        "hurma lifi | bükülmüş lif ; sağlam bükülmüş ip | demir zincir ; deve derisinden ip | م س د",
    ],
}
