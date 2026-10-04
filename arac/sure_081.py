from kelimeler import IZA, VE_IZA, INNEHU, ILLA, VEL_LEYL

AD = "Tekvîr"

KOK_EK = {
    "ك و ر": ["sarık gibi sarmak", "dürmek", "toplamak", "yuvarlamak"],
    "ك د ر": ["bulanık olmak", "kederlenmek", "hızla dökülmek"],
    "س ي ر": ["yürümek", "gitmek", "yolculuk", "yürütmek"],
    "ع ط ل": ["boş kalmak", "işlevsiz olmak", "süssüz olmak"],
    "و ح ش": ["vahşi olmak", "ürkmek", "ıssızlık"],
    "ح ش ر": ["toplamak", "bir araya getirmek", "diriltip toplamak", "sürmek"],
    "س ج ر": ["tandırı yakmak", "ateşlemek", "doldurmak", "taşmak"],
    "ز و ج": ["eşlemek", "evlendirmek", "eş", "çift"],
    "و ء د": ["diri diri gömmek", "ağırlık vermek"],
    "ن ش ر": ["yaymak", "açmak", "diriltmek", "dağıtmak"],
    "ك ش ط": ["deriyi yüzmek", "sıyırmak", "açmak"],
    "ز ل ف": ["yaklaşmak", "yakınlık", "gecenin ilk saatleri"],
    "ح ض ر": ["hazır bulunmak", "gelmek", "şehirde oturmak"],
    "ك ن س": ["süpürmek", "yuvaya girmek", "saklanmak"],
    "ع س ع س": ["gecenin gelmesi ya da gitmesi", "karanlık basmak"],
    "م ك ن": ["yer sağlamak", "güç vermek", "mümkün olmak", "mekân"],
    "ء ف ق": ["ufuk", "kenar", "dolaşmak"],
    "ض ن ن": ["cimrilik etmek", "esirgemek", "kıskanmak"],
    "ش ط ن": ["uzaklaşmak", "iple bağlamak", "inatçı olmak"],
    "ر ج م": ["taşlamak", "kovmak", "tahmin yürütmek"],
    "ذ ه ب": ["gitmek", "götürmek", "altın", "yol, mezhep"],
}

ALIMET = "bilir | bildi ; öğrendi | | ع ل م"
NEFS = "her nefis ; bir nefis | kişi ; can | | ن ف س"
ZI = "sahibi | -li ; olan | | ذ و ي"
VEMA_HUVE = ["ve değildir | ve değil | | | Ve ve mâ olumsuzluk.", "o | | | | Zamir."]
ALEMIN = "âlemler | varlıklar ; dünyalar ; bütün yaratılmışlar | | ع ل م"

K = {
    (81, 1): [IZA, "güneş | | | ش م س", "dürüldü | sarılıp toplandı ; ışığı söndürüldü ; yuvarlanıp atıldı | | ك و ر"],
    (81, 2): [VE_IZA, "yıldızlar | | | ن ج م", "döküldü | bulanıklaştı ; söndü ; kararıp düştü | | ك د ر"],
    (81, 3): [VE_IZA, "dağlar | dağ kütleleri | | ج ب ل", "yürütüldü | yerinden oynatıldı ; yürütülüp götürüldü | | س ي ر"],
    (81, 4): [
        VE_IZA,
        "gebe develer | on aylık gebe develer ; en değerli develer | bulutlar ; evler | ع ش ر",
        "salıverildi | başıboş bırakıldı ; ihmal edildi ; boşa bırakıldı | | ع ط ل",
    ],
    (81, 5): [
        VE_IZA,
        "vahşi hayvanlar | yabani hayvanlar | | و ح ش",
        "toplandı | bir araya getirildi ; diriltildi | öldü | ح ش ر",
    ],
    (81, 6): [
        VE_IZA,
        "denizler | büyük sular | | ب ح ر",
        "tutuşturuldu | kaynatıldı ; ateşlendi ; doldurulup taşırıldı | birbirine akıtıldı ; kurutuldu | س ج ر",
    ],
    (81, 7): [
        VE_IZA,
        "nefisler | canlar ; ruhlar | | ن ف س",
        "eşleştirildi | bedenlerle birleştirildi ; benzerleriyle bir araya getirildi ; çiftlendi | | ز و ج",
    ],
    (81, 8): [
        VE_IZA,
        "diri gömülen kız | diri diri toprağa gömülen kız çocuğu | | و ء د",
        "soruldu | ona soruldu | | س ء ل",
    ],
    (81, 9): [
        "hangi ... yüzünden | hangi ... sebebiyle | | | Bi: sebep; eyy: hangi.",
        "günah | suç | | ذ ن ب",
        "öldürüldü | canına kıyıldı | | ق ت ل",
    ],
    (81, 10): [
        VE_IZA,
        "sayfalar | amel defterleri | | ص ح ف",
        "açıldı | yayıldı ; dağıtıldı | | ن ش ر",
    ],
    (81, 11): [
        VE_IZA,
        "gök | sema | | س م و",
        "sıyrıldı | yerinden sökülüp açıldı ; derisi yüzülür gibi kaldırıldı | | ك ش ط",
    ],
    (81, 12): [
        VE_IZA,
        "cehennem | alevli ateş | | ج ح م",
        "alevlendirildi | tutuşturuldu ; harlandırıldı | | س ع ر",
    ],
    (81, 13): [
        VE_IZA,
        "cennet | bahçe | | ج ن ن",
        "yaklaştırıldı | yakın getirildi | | ز ل ف",
    ],
    (81, 14): [
        ALIMET, NEFS,
        "şeyi | -dığı şey | | | Mâ burada ilgi zamiridir.",
        "hazırladı | getirdi ; hazır etti | | ح ض ر",
    ],
    (81, 15): [
        "hayır | öyle değil | -mam | | Fe ve lâ; yeminden önce gelen lâ.",
        "yemin ederim | andolsun | | ق س م",
        "sinip geri çekilenlere | gizlenen yıldızlara ; gündüz görünmeyen yıldızlara | | خ ن س | Bi: yemin edatı.",
    ],
    (81, 16): [
        "akıp gidenlere | yürüyüp gidenlere ; akan yıldızlara | gemiler ; cariyeler | ج ر ي | Sondaki ya düşmüştür.",
        "gizlenenlere | yuvasına girenlere ; batıp saklananlara | ceylanlar | ك ن س",
    ],
    (81, 17): [
        VEL_LEYL, IZA,
        "kararıp geldi | karanlığı yaklaştı | karanlığı çekilip gitti | ع س ع س | Kelime hem gelmek hem gitmek anlamına gelir.",
    ],
    (81, 18): [
        "ve sabaha | ve sabah | | ص ب ح",
        IZA,
        "nefes aldı | ağardı ; aydınlığı yayıldı ; esintisi başladı | | ن ف س",
    ],
    (81, 19): [
        INNEHU,
        "elbette sözüdür | kesinlikle sözüdür | | ق و ل | Le: pekiştirme.",
        "bir elçinin | bir resulün ; gönderilenin | | ر س ل",
        "değerli | şerefli ; cömert | | ك ر م",
    ],
    (81, 20): [
        ZI,
        "güç | kuvvet | | ق و ي",
        "katında | yanında ; nezdinde | | | İnde: yanında.",
        ZI,
        "Arş'ın | tahtın ; hükümranlık makamının | | ع ر ش",
        "mevki sahibi | yeri sağlam ; itibarlı ; güçlü konumu olan | | م ك ن",
    ],
    (81, 21): [
        "itaat edilen | sözü dinlenen | | ط و ع",
        "orada | o yerde | | | Semme: orada.",
        "güvenilir | emin | | ء م ن",
    ],
    (81, 22): [
        VEMA_HUVE[0],
        "arkadaşınız | dostunuz ; aranızda yaşayan | | ص ح ب | -kum: sizin.",
        "deli ; mecnun | aklını yitirmiş ; cin çarpmış | | ج ن ن | Bi: pekiştirme.",
    ],
    (81, 23): [
        "ve andolsun | ve gerçekten | | | Ve, le ve kad.",
        "onu gördü | onu açıkça gördü | | ر ء ي",
        "ufukta | göğün kenarında | | ء ف ق | Bi: -de.",
        "apaçık | açık seçik ; aydınlık | | ب ي ن",
    ],
    (81, 24): [
        *VEMA_HUVE,
        "hakkında | -e | | | Alâ edatı.",
        "görünmeyen ; gayb | gizli olan ; bilinmeyen ; vahiy | | غ ي ب",
        "cimri | esirgeyen ; kıskanan | zan altında olan | ض ن ن | Bir kıraatte zanîn okunur: töhmet altında olan.",
    ],
    (81, 25): [
        *VEMA_HUVE,
        "sözü | lafı | | ق و ل | Bi: pekiştirme.",
        "şeytanın | azgın cinin ; kötülük yapanın | | ش ط ن | Bazı dilcilere göre kök ش ي ط: yanmak.",
        "kovulmuş | taşlanmış ; lanetlenmiş | | ر ج م",
    ],
    (81, 26): [
        "peki nereye | öyleyse nereye | | | Fe ve eyne.",
        "gidiyorsunuz | yöneliyorsunuz ; sapıyorsunuz | | ذ ه ب",
    ],
    (81, 27): [
        "değil | | şüphesiz | | İn burada olumsuzluk edatıdır; illâ ile birlikte: ancak.",
        "o | | | | Zamir.",
        ILLA,
        "bir öğüt | hatırlatma ; zikir | şeref | ذ ك ر",
        ALEMIN,
    ],
    (81, 28): [
        "kimse için | kim için | | | Li ve men.",
        "diledi | istedi | | ش ي ء",
        "sizden | aranızdan | | | Min ve kum.",
        "-mayı | ki | | | En: fiili isim yapar.",
        "dosdoğru olur | doğru yolda durur ; sapmaz | | ق و م",
    ],
    (81, 29): [
        "ve -mezsiniz | ve değil | | | Ve ve mâ olumsuzluk.",
        "dilersiniz | istersiniz | | ش ي ء",
        ILLA,
        "-mesi | ki | | | En: fiili isim yapar.",
        "diler | ister | | ش ي ء",
        "Allah | | | ء ل ه",
        "Rabbi | sahibi ; efendisi | | ر ب ب",
        "âlemlerin | varlıkların ; dünyaların | | ع ل م",
    ],
}
