from kelimeler import (ALLAH_ONE, ALLAHI, MA_SEY, INNE, ILLA, VE_LA_NEHY, VALLAHU, EV)

AD = "Bakara"

KOK_EK = {
    "ن ص ف": ["yarı", "yarıya bölmek", "insaflı olmak", "hizmet etmek"],
}

CUNAH = "günah | sakınca ; vebal | kanat ; yan | ج ن ح"
ALEYKUM = "size | üzerinize | aleyhinize | | Alâ ve kum."
NISA = "kadınları | eşleri | | ن س و"
LEM = "-madı | değil | | | Lem: geçmişi olumsuz yapar."
TEMESSU = "onlara dokunmadınız | onlarla birleşmediniz | onlara değmediniz ; kıraat farkıyla tümâssûhunne | م س س | -hunne: onlara."
LEHUNNE = "onlara | onlar için | | | Li ve hunne."
FERIZA = "bir mehir | belirlenmiş pay ; farz | görev ; hisse | ف ر ض"
FERAZTUM = "belirlediniz | kararlaştırdınız | farz kıldınız | ف ر ض"
KADERUHU = "gücüne göre | kendi ölçüsü ; imkânı kadar | kader ; değer ; kıraat farkıyla kadruhu | ق د ر | -hu: onun."
MARUF = "örfe uygun şekilde | iyilikle | bilinen | ع ر ف | Bi: ile."
HAKKAN = "bir borç olarak | bir hak ; gerçek olarak | kesinlikle | ح ق ق"
ALA = "üzerine | için | | | Alâ edatı."
EN = "-meden | ki ; -mesi | | | En: fiili isim yapar."
FEIN = "eğer | şayet | | | Fe ve in: şart."
FELA_CINS = "artık yoktur | öyleyse yok | | | Fe ve lâ: cinsi olumsuzlar."
AFV = "bağışlar | vazgeçer ; affeder | | ع ف و"

K = {
    (2, 236): [
        "yoktur | yok | | | Lâ: cinsi olumsuzlar.",
        CUNAH, ALEYKUM,
        "eğer | şayet | | | İn: şart.",
        "boşarsanız | boşadınız | serbest bıraktınız | ط ل ق",
        NISA,
        "sürece | -dıkça ; henüz | ne ; şey | | Mâ: süre bildirir.",
        LEM, TEMESSU, EV,
        "belirlemediniz | kararlaştırmadınız ; takdir etmediniz | farz kılmadınız | ف ر ض",
        LEHUNNE, FERIZA,
        "ve onları yararlandırın | ve onlara bir şeyler verin ; ve onlara müt'a verin | | م ت ع | Emir; -hunne: onları.",
        "-e düşer | üzerine | | | Alâ edatı.",
        "varlıklı olana | geniş imkânlı olana ; zengine | genişleten | و س ع",
        KADERUHU,
        "ve -e düşer | ve üzerine | | | Ve ve alâ.",
        "darlıkta olana | yoksula ; eli dar olana | cimri | ق ت ر",
        KADERUHU,
        "bir yararlandırmayla | geçimlik ; eşya | faydalanma ; mal | م ت ع",
        MARUF, HAKKAN, ALA,
        "iyilik edenler | güzel davrananlar ; ihsan sahipleri | işini iyi yapanlar | ح س ن",
    ],
    (2, 237): [
        "ve eğer | ve şayet | | | Ve ve in: şart.",
        "onları boşarsanız | onları boşadınız | | ط ل ق | -hunne: onları.",
        "-den | | | | Min edatı.",
        "önce | evvel | | ق ب ل",
        EN, TEMESSU,
        "ve ... iken | ve muhakkak | | | Ve ve kad: hâl bildirir.",
        "belirlemişken | belirlediniz ; kararlaştırdınız | farz kıldınız | ف ر ض",
        LEHUNNE, FERIZA,
        "yarısı | yarı | | ن ص ف | Fe: sonuç.",
        "-dığınızın | şeyin | | | Mâ ilgi zamiri.",
        FERAZTUM, ILLA, EN,
        "bağışlarlar | vazgeçerler ; affederler | | ع ف و | Dişil çoğul: kadınlar.",
        EV, AFV,
        "kimse | o kişi ki | | | İlgi zamiri.",
        "elinde | yetkisinde | | ي د ي | Bi; -hi: onun.",
        "bağı | düğümü ; akdi | | ع ق د",
        "nikâh | evlilik | | ن ك ح",
        "ve -meniz | ve ki | | | Ve ve en.",
        "bağışlamanız | affetmeniz ; vazgeçmeniz | | ع ف و",
        "daha yakındır | en yakın | | ق ر ب",
        "takvâya | sakınmaya ; korunmaya | | و ق ي | Li: -e.",
        VE_LA_NEHY,
        "unutmayın | ihmal etmeyin | terk etmeyin | ن س ي",
        "lütufkârlığı | iyiliği ; cömertliği | üstünlük ; artan | ف ض ل",
        "aranızdaki | aranızda | | ب ي ن",
        INNE, ALLAH_ONE,
        "-dıklarınızı | şeyi | | | Bi ve mâ.",
        "yapıyorsunuz | işliyorsunuz | | ع م ل",
        "görendir | her şeyi gören ; Basîr | bilen ; basiret sahibi | ب ص ر",
    ],
    (2, 238): [
        "koruyun | devam edin ; gözetin | ezberleyin | ح ف ظ | Emir.",
        "-i | üzerine | | | Alâ edatı.",
        "namazları | salâtları | dualar | ص ل و",
        "ve namazı | | ve dua | ص ل و",
        "orta | ortadaki ; en faziletli | en seçkin | و س ط",
        "ve durun | ve kalkın ; ve ayakta durun | ve yerine getirin | ق و م | Emir.",
        "Allah için | Allah'ın huzurunda | | ء ل ه | Li ve Allah.",
        "boyun eğerek | itaat ederek ; huşu içinde ; sessizce | dua ederek ; uzun kıyam ederek | ق ن ت",
    ],
    (2, 239): [
        FEIN,
        "korkarsanız | endişe ederseniz | | خ و ف",
        "yaya olarak | yürüyerek | erkekler | ر ج ل | Fe: sonuç.",
        EV,
        "binekli olarak | binitli | süvariler | ر ك ب",
        "artık -dığında | ... zaman | ansızın | | Fe ve izâ.",
        "güvene kavuştunuz | emin oldunuz | inandınız | ء م ن",
        "anın | hatırlayın ; zikredin | namaz kılın | ذ ك ر | Fe; emir.",
        ALLAHI,
        "gibi | nasıl ki ; -dığı için | | | Ke ve mâ.",
        "size öğretti | sizi bilgilendirdi | | ع ل م | -kum: size.",
        MA_SEY, LEM,
        "olmadınız | idiniz | | ك و ن",
        "bilirsiniz | | | ع ل م",
    ],
    (2, 240): [
        "ve kimseler | ve onlar ki | | | Ve ve ellezîne.",
        "ölürler | vefat ederler ; canları alınır | tam alınırlar | و ف ي | Edilgen.",
        "içinizden | sizden | | | Min ve kum.",
        "ve bırakırlar | ve geride bırakırlar | ve terk ederler | و ذ ر",
        "eşler | hanımlar | çiftler ; türler | ز و ج",
        "vasiyet etsinler | bir vasiyet | öğüt ; emir ; kıraat farkıyla vasiyyetün: vasiyet vardır | و ص ي",
        "eşlerine | eşleri için | | ز و ج | Li; -him: onların.",
        "yararlandırılmalarını | geçimlik ; faydalanma | eşya | م ت ع",
        "-e kadar | -e | | | İlâ edatı.",
        "bir yıla | yıl | etraf ; güç ; değişme | ح و ل",
        "-meksizin | olmaksızın ; başka | | غ ي ر",
        "çıkarılma | çıkarma ; sürme | | خ ر ج",
        FEIN,
        "çıkarlarsa | çıktılar | | خ ر ج | Dişil çoğul.",
        FELA_CINS, CUNAH, ALEYKUM,
        "-de | hakkında | | | Fî edatı.",
        "şeyde | -dıkları | | | Mâ ilgi zamiri.",
        "yaptılar | yaptıkları | | ف ع ل | Dişil çoğul.",
        "hakkında | -de | | | Fî edatı.",
        "kendileri | kendi haklarında | canları | ن ف س | -hinne: onların.",
        "-den | olarak | | | Min: açıklama.",
        "örfe uygun | uygun şey ; iyilik | bilinen | ع ر ف",
        VALLAHU,
        "üstündür | güçlü ; yenilmez ; Azîz | değerli | ع ز ز",
        "hikmet sahibidir | her işi yerinde ; Hakîm | bilge | ح ك م",
    ],
    (2, 241): [
        "ve boşanmış kadınlar için | ve boşananlara | | ط ل ق | Ve ve li.",
        "bir yararlandırma vardır | geçimlik ; faydalanma | eşya | م ت ع",
        MARUF, HAKKAN, ALA,
        "sakınanlar | takvâ sahipleri ; korunanlar | çekinenler | و ق ي",
    ],
    (2, 242): [
        "böylece | işte böyle | | | Ke ve zâlike.",
        "açıklar | açıkça belirtir | ayırır | ب ي ن",
        ALLAH_ONE,
        "size | sizin için | | | Li ve kum.",
        "âyetlerini | delillerini ; işaretlerini | mucizelerini | ء ي ي | -hi: onun.",
        "umulur ki siz | belki siz | | | Lealle ve kum.",
        "akıl edersiniz | düşünüp anlarsınız | bağlarsınız | ع ق ل",
    ],
}
