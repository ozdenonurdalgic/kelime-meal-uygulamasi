from kelimeler import (ALLAH_ONE, ALLAHI, MA_SEY, INNE, RAHIM, MIN, FI_DE, FIHA, SUMME, NAS, NAS_U, ULAIKE, LEHUM,
                       VALLAHU, VE_IZA)

AD = "Bakara"

KOK_EK = {
    "ج د ل": ["tartışmak", "çekişmek", "ip bükmek", "sıkıca örmek"],
    "ز و د": ["azık", "azık edinmek", "hazırlık yapmak"],
    "ف ي ض": ["taşmak", "akmak", "bol olmak", "toplu hâlde ayrılmak", "dalmak"],
    "ع ج ب": ["hayran olmak", "şaşmak", "hoşa gitmek", "tuhaf, şaşılacak şey"],
    "ل د د": ["çok tartışmak", "inatçı olmak", "boğazın iki yanı"],
    "خ ص م": ["tartışmak", "çekişmek", "hasım olmak", "davalı taraf"],
    "ن س ل": ["nesil, soy", "doğurmak", "hızla koşmak", "tüyün dökülmesi"],
    "س ر ع": ["hızlı olmak", "acele etmek", "koşmak", "çabuk"],
}

FEMEN = "artık kim | öyleyse kim | | | Fe ve men: şart."
FELA_CINS = "artık yoktur | öyleyse yok | | | Fe ve lâ: cinsi olumsuzlar."
VE_LA_CINS = "ve yoktur | ve yok | | | Ve ve lâ: cinsi olumsuzlar."
ALEYKUM = "size | üzerinize | aleyhinize | | Alâ ve kum."
FE_IZA = "artık -dığında | ... zaman | ansızın | | Fe ve izâ."
FEZKURU = "anın | hatırlayın ; zikredin | övün ; anlatın | ذ ك ر | Fe: sonuç; emir."
HARAM = "Harâm | dokunulmaz ; saygın ; kutsal | yasak ; haram | ح ر م"
ALLAHTAN = "Allah'tan | Allah'ı | | ء ل ه"
GAFUR = "çok bağışlayandır | Gafûr ; günahları örten | | غ ف ر"
MEN_ = "kimi | kimse ; öyleleri var ki | kim? | | Men: ilgi zamiri."
YEKULU = "der | söyler | | ق و ل"
RABBENA = "Rabbimiz | ey Rabbimiz | | ر ب ب | Seslenme; -nâ: bizim."
ATINA = "bize ver | bize getir | | ء ت ي | Emir; -nâ: bize."
DUNYA = "dünyada | dünya ; yakın olan | alçak olan | د ن و"
AHIRE = "âhirette | âhiret ; sonraki hayat | son | ء خ ر"
HASENE = "iyilik | güzellik ; güzel şey | sevap ; nimet ; bolluk | ح س ن"
IHSM = "günah | vebal ; suç | | ء ث م"
ALEYHI = "ona | üzerine | aleyhine | | Alâ ve hi."
TEKA = "sakındı | korundu ; takvâ sahibi oldu | çekindi | و ق ي"
YUHIBB = "sever | sevgi besler | beğenir | ح ب ب"

K = {
    (2, 197): [
        "hac | hac ibadeti | kastetme | ح ج ج",
        "aylardır | aylar | | ش ه ر",
        "bilinen | belli ; malum | | ع ل م",
        FEMEN,
        "üzerine farz kılarsa | kendine gerekli kılarsa ; ihrama girerek başlarsa | belirlerse ; kesip ayırırsa | ف ر ض",
        "onlarda | o aylarda | | | Fî ve hunne.",
        "haccı | hac | kastetme | ح ج ج",
        FELA_CINS,
        "kadına yaklaşmak | cinsel ilişki | çirkin söz ; açık saçık konuşma | ر ف ث",
        VE_LA_CINS,
        "yoldan çıkmak | günaha dalmak ; fısk | itaatten çıkma ; sövme | ف س ق",
        VE_LA_CINS,
        "kavga etmek | tartışma ; çekişme | münakaşa | ج د ل",
        FI_DE,
        "hacda | hac | | ح ج ج",
        "ve ne | ve her ne | ve -madı | | Ve ve mâ: şart.",
        "yaparsanız | işlerseniz | | ف ع ل",
        "-den | olarak | | | Min: açıklama.",
        "hayır | iyilik | mal ; daha iyi | خ ي ر",
        "onu bilir | onu bilecek | onu tanır | ع ل م | -hu: onu.",
        ALLAH_ONE,
        "ve azık edinin | ve hazırlık yapın ; ve yol azığı alın | | ز و د | Emir.",
        "şüphesiz | muhakkak | | | Fe ve inne.",
        "en hayırlısı | en iyisi | hayır ; mal | خ ي ر",
        "azığın | yol azığının ; hazırlığın | | ز و د",
        "takvâdır | sakınmadır ; korunmadır | Allah'a saygı ; çekinme | و ق ي",
        "ve Benden sakının | ve Benden korunun | | و ق ي | Sondaki kesre: beni, yâ düşmüştür.",
        "ey sahipleri | ey ... olanlar | | ء و ل | Yâ: seslenme; ulû: sahipleri.",
        "akılların | özlerin ; derin akıllar | iç ; öz ; çekirdek | ل ب ب",
    ],
    (2, 198): [
        "yoktur | değildir | | | Leyse: olumsuzluk fiili.",
        ALEYKUM,
        "bir günah | bir sakınca ; vebal | kanat ; yan, taraf ; meyil | ج ن ح",
        "-manızda | ki | | | En: fiili isim yapar.",
        "aramanız | istemeniz ; peşine düşmeniz | haddi aşmanız | ب غ ي",
        "lütuf | bolluk ; kazanç ; ticaret kârı | üstünlük ; artan | ف ض ل",
        MIN,
        "Rabbinizden | sahibinizden ; efendinizden | | ر ب ب | -kum: sizin.",
        FE_IZA,
        "akın ettiğinizde | toplu olarak ayrıldınız ; sel gibi aktınız | taşırdınız ; daldınız | ف ي ض",
        "-den | | | | Min edatı.",
        "Arafat | Arafat'tan | tanınan yerler | ع ر ف | Mekke yakınında vakfe yeri.",
        FEZKURU, ALLAHI,
        "yanında | yakınında ; katında | nezdinde | | İnde edatı.",
        "Meş'ar'in | nişanenin ; ibadet yerinin | duyu organı | ش ع ر | Meş'ar-i Harâm: Müzdelife'deki vakfe yeri.",
        HARAM,
        "ve O'nu anın | ve O'nu hatırlayın | ve O'nu övün | ذ ك ر | -hu: O'nu.",
        "gibi | nasıl ki ; -dığı için | | | Ke ve mâ.",
        "size yol gösterdi | sizi doğru yola iletti | | ه د ي | -kum: sizi.",
        "oysa gerçekten | ve doğrusu | ve eğer ; ve değil | | Ve ve in: hafifletilmiş inne.",
        "idiniz | olmuştunuz | | ك و ن",
        "-den | | | | Min edatı.",
        "daha önce | ondan önce | karşı ; taraf | ق ب ل | -hi: onun.",
        "elbette -den | kesinlikle -dan | | | Le: pekiştirme; min: -den.",
        "sapanlar | yolunu kaybedenler ; şaşıranlar | bilmeyenler ; kaybolanlar | ض ل ل",
    ],
    (2, 199): [
        SUMME,
        "akın edin | toplu olarak ayrılın ; sel gibi akın | | ف ي ض | Emir.",
        "-den | | | | Min edatı.",
        "yerden | nereden | nerede ; çünkü | | Haysü: yer edatı.",
        "akın etti | toplu ayrıldı | taşırdı | ف ي ض",
        NAS_U,
        "ve bağışlanma dileyin | ve af isteyin ; ve istiğfar edin | | غ ف ر | Emir.",
        ALLAHTAN, INNE, ALLAH_ONE, GAFUR, RAHIM,
    ],
    (2, 200): [
        FE_IZA,
        "bitirdiniz | tamamladınız ; yerine getirdiniz | hükmettiniz ; ödediniz | ق ض ي",
        "hac ibadetlerinizi | ibadetlerinizi ; menasikinizi | kurban yerleri ; ibadet yerleri | ن س ك | -kum: sizin.",
        FEZKURU, ALLAHI,
        "andığınız gibi | anmanız gibi | övmeniz gibi | ذ ك ر | Ke: gibi; -kum: sizin.",
        "atalarınızı | babalarınızı | | ء ب و | -kum: sizin.",
        "hatta | ya da ; veya | -inceye kadar | | Ev edatı.",
        "daha güçlü | daha şiddetli ; daha çok | en çetin | ش د د",
        "anışla | anma bakımından ; zikir | şan, şeref ; öğüt | ذ ك ر",
        "artık -den | ve -den | | | Fe ve min.",
        NAS, MEN_, YEKULU, RABBENA, ATINA, FI_DE, DUNYA,
        "ve yoktur | ve değil | ve ne | | Ve ve mâ olumsuzluk.",
        "onun | onun için | | | Li ve hu.",
        FI_DE, AHIRE,
        "hiç | hiçbir | | | Min: olumsuzluğu genelleştirir.",
        "nasip | pay ; hisse | ahlak ; eskimiş | خ ل ق",
    ],
    (2, 201): [
        "ve onlardan | ve içlerinden | | | Ve, min ve hum.",
        MEN_, YEKULU, RABBENA, ATINA, FI_DE, DUNYA, HASENE,
        "ve -de | ve içinde | | | Ve ve fî.",
        AHIRE, HASENE,
        "ve bizi koru | ve bizi sakındır ; ve bizi esirge | | و ق ي | Emir; -nâ: bizi.",
        "azabından | azabı ; cezası | | ع ذ ب",
        "ateşin | ateş ; cehennem | | ن و ر",
    ],
    (2, 202): [
        ULAIKE, LEHUM,
        "bir pay | bir nasip ; hisse | | ن ص ب",
        "-den | şeylerden ; -dıklarından | | | Min ve mâ.",
        "kazandılar | kazandıkları ; elde ettiler | işlediler | ك س ب",
        VALLAHU,
        "çabuktur | hızlı ; tez | | س ر ع",
        "hesabı | hesap görmesi | sayma ; yeterli olan | ح س ب",
    ],
    (2, 203): [
        "ve anın | ve hatırlayın ; ve zikredin | ve övün | ذ ك ر | Emir.",
        ALLAHI, FI_DE,
        "günlerde | günler | zamanlar | ي و م",
        "sayılı | belirli sayıda ; az | sayılan | ع د د",
        FEMEN,
        "acele ederse | çabuk davranırsa | | ع ج ل",
        "-de | içinde | | | Fî edatı.",
        "iki gün | iki günde | | ي و م | İkil.",
        FELA_CINS, IHSM, ALEYHI,
        "ve kim | ve her kim | | | Ve ve men: şart.",
        "geri kalırsa | gecikirse ; ertelerse | | ء خ ر",
        FELA_CINS, IHSM, ALEYHI,
        "kimse içindir | kimse için | | | Li ve men.",
        TEKA,
        "ve sakının | ve korunun ; ve takvâ sahibi olun | ve çekinin | و ق ي | Emir.",
        ALLAHTAN,
        "ve bilin | ve iyi bilin ; ve öğrenin | | ع ل م | Emir.",
        "sizin ... olduğunuzu | ki siz | | | Enne ve kum.",
        "O'nun huzurunda | O'na | | | İlâ ve hi.",
        "toplanacaksınız | bir araya getirileceksiniz ; sevk edileceksiniz | | ح ش ر | Edilgen.",
    ],
    (2, 204): [
        "ve -den | ve arasından | | | Ve ve min.",
        NAS,
        "öylesi var ki | kimse | kim? | | Men: ilgi zamiri.",
        "hoşuna gider | seni hayran bırakır ; seni şaşırtır | | ع ج ب | -ke: seni.",
        "sözü | onun sözü ; konuşması | görüşü | ق و ل | -hu: onun.",
        FI_DE,
        "hayatı | yaşam | canlılık | ح ي ي",
        "dünya | yakın olan | alçak olan | د ن و",
        "ve şahit tutar | ve tanık gösterir | ve hazır bulundurur | ش ه د",
        ALLAHI,
        "-e | üzerine | hakkında | | Alâ edatı.",
        MA_SEY, FI_DE,
        "kalbinde | yüreğinde | öz ; akıl ; çevirme | ق ل ب | -hi: onun.",
        "oysa o | ve o | | | Ve ve huve: hâl bildirir.",
        "en yamanıdır | en azılı ; en inatçı | en çok tartışan | ل د د",
        "düşmanların | hasımların ; çekişenlerin | düşmanlık ; tartışma | خ ص م",
    ],
    (2, 205): [
        VE_IZA,
        "dönüp gittiğinde | yüz çevirdi ; ayrıldı | yönetime geçti ; başa geçti | و ل ي",
        "koşar | çalışır ; çabalar | yürür | س ع ي",
        FI_DE,
        "yeryüzünde | yerde | ülke | ء ر ض",
        "bozgunculuk yapmaya | fesat çıkarmak için ; bozmak için | | ف س د | Li: amaç.",
        FIHA,
        "ve yok etmeye | ve helak etmeye | ve öldürmeye | ه ل ك",
        "ekini | tarlayı ; ürünü | kazanç ; eş | ح ر ث",
        "ve nesli | ve soyu ; ve yavruları | | ن س ل",
        VALLAHU,
        "-mez | değil | | | Lâ olumsuzluk edatı.",
        YUHIBB,
        "bozgunculuğu | fesadı ; bozukluğu | çürüme | ف س د",
    ],
}
