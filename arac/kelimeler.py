# Kelime kelime anlamlar. HİÇBİR ANLAM ATLANMAZ; parantez kullanılmaz.
# Öğe: "bağlam satırları ; | yakın anlamlar ; | başka anlamlar ; | kök | not"
#   bağlam: bu ayette kastedilen anlam, ilk satır ana anlamdır
#   yakın: aynı anlamın başka söylenişleri
#   başka: kelimenin bu ayette kastedilmeyen ya da tefsirde ihtimal olan anlamları, kıraat farkları
#   kök: KOKLER'deki anahtar; edatlarda boş
# "2× ..." iki Arapça kelimeyi tek birim yapar (ör. لَمۡ يَلِدۡ).

SURELER = {
    1: "Fâtiha", 103: "Asr", 108: "Kevser", 112: "İhlâs", 113: "Felak", 114: "Nâs",
}

KOKLER = {
    "س م و": ["yüksek olmak", "yücelmek", "gök", "ad, isim", "Kûfe dilcilerine göre kök و س م: işaret koymak, damgalamak"],
    "ء ل ه": ["ibadet etmek", "kulluk etmek", "sığınmak", "yönelmek", "özlemle bağlanmak", "hayran kalıp şaşırmak"],
    "ر ح م": ["merhamet etmek", "acımak", "şefkat göstermek", "esirgemek", "iyilik etmek", "bağışlamak", "ana rahmi", "akrabalık"],
    "ح م د": ["övmek", "hamd etmek", "beğenmek", "şükretmek", "razı olmak", "övgüye layık bulmak"],
    "ر ب ب": ["terbiye etmek", "yetiştirmek", "besleyip büyütmek", "ıslah etmek", "sahip olmak", "efendi olmak", "idare etmek", "bir yerde kalıp yerleşmek", "toplamak"],
    "ع ل م": ["bilmek", "öğrenmek", "işaret", "alamet", "iz", "sancak"],
    "م ل ك": ["sahip olmak", "mülk edinmek", "hükmetmek", "egemen olmak", "gücü yetmek", "elinde tutmak", "yönetmek"],
    "ي و م": ["gün", "gündüz", "vakit", "zaman", "dönem"],
    "د ي ن": ["borçlanmak", "borç vermek", "karşılık vermek", "hesaba çekmek", "yargılamak", "boyun eğmek", "itaat etmek", "hükmetmek", "âdet edinmek", "bir yolu benimsemek"],
    "ع ب د": ["kulluk etmek", "ibadet etmek", "tapmak", "boyun eğmek", "alçalmak", "itaat etmek", "köle olmak", "yolu çiğneyip düzlemek"],
    "ع و ن": ["yardım etmek", "destek olmak", "arka çıkmak", "yardımlaşmak"],
    "ه د ي": ["yol göstermek", "doğru yola iletmek", "kılavuzluk etmek", "önden gitmek", "hediye vermek", "kurbanlık göndermek"],
    "س ر ط": ["yutmak", "hızla yutmak", "yolcuları yutarcasına geniş yol"],
    "ق و م": ["kalkmak", "ayağa kalkmak", "doğrulmak", "dikilmek", "ayakta tutmak", "düzeltmek", "değer biçmek", "topluluk, kavim"],
    "ن ع م": ["nimet vermek", "iyilik etmek", "bolluk içinde olmak", "rahat yaşamak", "yumuşak olmak", "evet demek"],
    "غ ي ر": ["değiştirmek", "başkalaşmak", "başka olmak", "kıskanmak, gayret göstermek"],
    "غ ض ب": ["öfkelenmek", "gazaplanmak", "kızmak", "sert davranmak"],
    "ض ل ل": ["sapmak", "yolunu kaybetmek", "şaşırmak", "kaybolmak", "yok olmak", "gizlenmek", "boşa gitmek", "unutmak"],
    "ع ص ر": ["sıkmak", "suyunu çıkarmak", "zaman", "çağ", "ikindi vakti", "sığınmak", "yağmur yüklü bulut"],
    "ء ن س": ["alışmak", "kaynaşmak", "yakınlık duymak", "görmek", "hissetmek", "sezmek"],
    "خ س ر": ["zarar etmek", "kaybetmek", "eksiltmek", "helak olmak", "aldanmak"],
    "ء م ن": ["güvenmek", "emin olmak", "güvende olmak", "korkudan kurtulmak", "inanmak", "tasdik etmek", "emanet etmek", "güvence vermek"],
    "ع م ل": ["iş yapmak", "çalışmak", "amel etmek", "etki etmek", "yönetmek"],
    "ص ل ح": ["iyi olmak", "düzgün olmak", "yararlı olmak", "uygun olmak", "barışmak", "düzeltmek"],
    "و ص ي": ["öğüt vermek", "tavsiye etmek", "vasiyet etmek", "emretmek", "birleştirmek, bitiştirmek"],
    "ح ق ق": ["gerçek olmak", "sabit olmak", "hak etmek", "gerekli olmak", "doğrulamak", "kesinleşmek"],
    "ص ب ر": ["sabretmek", "dayanmak", "katlanmak", "kendini tutmak", "hapsetmek", "bağlamak"],
    "ع ط و": ["vermek", "bağışlamak", "elini uzatıp almak"],
    "ك ث ر": ["çok olmak", "çoğalmak", "artmak", "bolluk"],
    "ص ل و": ["dua etmek", "namaz kılmak", "bağışlanma dilemek", "övmek", "rahmet etmek", "bazı dilcilere göre kök ص ل ي: ateşte ısıtmak"],
    "ن ح ر": ["deveyi göğsünden keserek kurban etmek", "boğazlamak", "göğüs, boğazın alt kısmı", "karşısına geçmek, yönelmek"],
    "ش ن ء": ["nefret etmek", "kin beslemek", "buğzetmek", "düşmanlık etmek"],
    "ب ت ر": ["kesmek", "kuyruğunu kesmek", "soyu kesilmek", "eksik bırakmak"],
    "ق و ل": ["söylemek", "demek", "söz", "görüş bildirmek"],
    "و ح د": ["bir olmak", "tek olmak", "yalnız kalmak", "birlemek"],
    "ص م د": ["yönelmek", "kastetmek", "sağlam durmak", "içi dolu olmak", "yüksek ve sert yer"],
    "و ل د": ["doğurmak", "doğmak", "çocuk", "türemek", "meydana gelmek"],
    "ك و ن": ["olmak", "var olmak", "meydana gelmek", "bulunmak"],
    "ك ف ء": ["denk olmak", "eşit olmak", "karşılığını vermek"],
    "ع و ذ": ["sığınmak", "korunmak", "himaye aramak", "yapışıp tutunmak"],
    "ف ل ق": ["yarmak", "ikiye ayırmak", "çatlatmak", "açığa çıkarmak", "şafak sökmek"],
    "ش ر ر": ["kötü olmak", "zarar vermek", "kötülük", "kıvılcım saçmak"],
    "خ ل ق": ["yaratmak", "ölçüp biçmek", "takdir etmek", "eskimek", "huy, ahlak", "uydurmak"],
    "غ س ق": ["kararmak", "karanlığın bastırması", "akmak, sızmak"],
    "و ق ب": ["çukura girmek", "karanlığın her şeye girmesi", "batmak", "çukur, oyuk"],
    "ن ف ث": ["üflemek", "hafifçe tükürerek üflemek", "ağızdan atmak", "içe atmak"],
    "ع ق د": ["düğümlemek", "bağlamak", "sözleşmek", "antlaşma yapmak", "kararlaştırmak", "katılaşmak"],
    "ح س د": ["kıskanmak", "haset etmek", "başkasındaki nimetin yok olmasını istemek"],
    "و س و س": ["fısıldamak", "gizlice konuşmak", "kötü düşünce vermek", "hafif ses çıkarmak, şıngırdamak"],
    "خ ن س": ["geri çekilmek", "gizlenmek", "sinmek", "saklanmak", "geride kalmak", "yıldızın batıp gizlenmesi"],
    "ص د ر": ["göğüs", "çıkmak", "dönmek", "baş, ön taraf", "kaynaklanmak", "meydana gelmek"],
    "ج ن ن": ["örtmek", "gizlemek", "gözden saklamak", "karanlığın basması", "delirmek", "bahçe", "cenin"],
}

RAHMAN = "Rahmân ; merhameti bol olan | çok merhametli ; rahmeti her şeyi kuşatan ; rahmeti sonsuz olan | | ر ح م | Yalnız Allah için kullanılan isim."
RAHIM = "Rahîm ; esirgeyen | merhamet eden ; çok merhametli ; acıyan ; şefkatli ; rahmetini sürekli kılan | | ر ح م"
MIN = "-den | -dan ; -in içinden | bazısı ; -den dolayı ; cinsinden ; -den beri | | Min edatı."
VE_MIN = "ve -den | ve -dan ; ve -in içinden | ve bazısı ; ve -den dolayı ; ve cinsinden | | Ve bağlacı ile min edatı."
SERR = "kötülüğü | şerri ; zararı ; fenalığı ; kötü yanı | | ش ر ر"
FI = "içine | -e ; -de ; içinde | hakkında ; -den dolayı ; arasında ; ile birlikte | | Fî edatı."
IZA = "-dığı zaman | -dığında ; iken ; zaman | ansızın, bir de baktın ki | | İzâ edatı."
KUL = "de ki | söyle ; de | | ق و ل | Emir."
EUZU = "sığınırım | korunma dilerim ; himaye isterim ; iltica ederim | | ع و ذ"
NAS = "insanların | halkın ; insanoğlunun ; topluluğun | | ء ن س | Bazı dilcilere göre kök ن و س: hareket etmek, sallanmak."
INNE = "şüphesiz | muhakkak ; gerçekten ; kesinlikle | | | Pekiştirme edatı; cümleyi kesinleştirir."
ELLEZINE = "kimseler | o kişiler ; onlar ki | | | İlgi zamiri, çoğul."
ALEYHIM = "kendilerine | onlara ; üzerlerine | aleyhlerine ; onların zararına | | Alâ edatı: üzerine, -e karşı; -him: onlar."
TEVASAV = "ve birbirlerine tavsiye ettiler | ve birbirlerine öğütlediler ; ve birbirlerine vasiyet ettiler ; ve birbirlerini teşvik ettiler | | و ص ي"
SIRAT = "yoluna | caddesine ; geniş yoluna ; ana yoluna | sırat köprüsü | س ر ط | ص ile yazılır, aslı س ر ط."

K = {
    (1, 1): [
        "adıyla | ismiyle ; adını anarak ; adı ile başlarım | adına ; adının yardımıyla | س م و | Bi edatı: ile; ism: ad, bir şeyi belirten işaret.",
        "Allah'ın | | | ء ل ه | Allah özel isimdir; türemediğini söyleyen âlimler de vardır.",
        RAHMAN,
        RAHIM,
    ],
    (1, 2): [
        "hamd ; övgü | övme ; şükür ; minnetle övme ; beğeni | | ح م د",
        "Allah'adır ; Allah'a aittir | Allah içindir ; Allah'ındır ; Allah'ın hakkıdır | | ء ل ه | Li edatı: için, -e, aitlik.",
        "Rabbi | sahibi ; efendisi ; terbiye edeni ; yetiştireni ; besleyip büyüteni ; idare edeni ; ıslah edeni | | ر ب ب",
        "âlemlerin | varlıkların ; dünyaların ; bütün yaratılmışların ; her türden varlığın | insanların ; akıl sahiplerinin ; cinlerin ve insanların | ع ل م | Âlem, Yaratıcı'yı bildiren işaret demektir.",
    ],
    (1, 3): [RAHMAN, RAHIM],
    (1, 4): [
        "sahibi | mâliki ; hükmü elinde tutanı ; egemeni ; tasarruf edeni ; gücü yeteni ; yöneteni | hükümdarı ; kralı ; meliki | م ل ك | Âsım kıraatinde mâlik: sahip. Nâfi ve başka kıraatlerde melik: hükümdar.",
        "gününün | vaktinin ; zamanının | döneminin ; savaş gününün | ي و م",
        "karşılığın ; hesabın | cezanın ; ödülün ve cezanın ; yargının ; hükmün | dinin ; inancın ; itaatin ; boyun eğmenin ; yolun ; âdetin | د ي ن",
    ],
    (1, 5): [
        "yalnız Sana | ancak Sana ; sadece Seni | | | İyyâ zamiri öne alındığı için sınırlama anlamı katar.",
        "kulluk ederiz | ibadet ederiz ; tapınırız ; boyun eğeriz ; itaat ederiz | | ع ب د",
        "ve yalnız Sen'den | ve ancak Sen'den ; ve sadece Sen'den | | | Ve bağlacı ile iyyâ zamiri.",
        "yardım dileriz | yardım isteriz ; yardım bekleriz ; destek dileriz | | ع و ن",
    ],
    (1, 6): [
        "bizi ilet | bize yol göster ; bizi doğru yola ilet ; bizi hidayete erdir ; bize kılavuzluk et | bizi yolda sabit kıl | ه د ي | Emir.",
        "yola | caddeye ; geniş yola ; ana yola | sırat köprüsü | س ر ط | ص ile yazılır, aslı س ر ط.",
        "dosdoğru | düz ; doğru ; eğrisi olmayan ; sapmayan ; dengeli | | ق و م",
    ],
    (1, 7): [
        SIRAT,
        "kimselerin | o kişilerin ; onların ki | | | İlgi zamiri, çoğul.",
        "nimet verdiğin | lütufta bulunduğun ; iyilik ettiğin ; bol ihsanda bulunduğun ; ikramda bulunduğun | | ن ع م",
        ALEYHIM,
        "olmayan | başka ; dışındaki ; -den gayrı ; hariç | | غ ي ر",
        "gazaba uğramış | öfkeye uğramış ; kendisine kızılmış | | غ ض ب",
        ALEYHIM,
        "ve ne de | ve değil ; ve de olmayan | ve yok ; ve yapma | | Lâ olumsuzluk edatı; burada öncekini pekiştirir.",
        "sapmışların | yolunu şaşırmışların ; yolunu kaybedenlerin ; doğru yoldan ayrılanların | kaybolanların ; yitiklerin | ض ل ل",
    ],
    (103, 1): [
        "andolsun asra ; andolsun zamana | andolsun çağa ; andolsun devre ; andolsun uzun zamana | andolsun ikindi vaktine ; andolsun ikindi namazına ; andolsun gündüzün sonuna ; andolsun gece ile gündüze ; ve asır | ع ص ر | Baştaki ve yemin edatıdır; ve bağlacı anlamına da gelir.",
    ],
    (103, 2): [
        INNE,
        "insan | insanoğlu ; insanlar | | ء ن س | Bazı dilcilere göre kök ن س ي: unutmak.",
        "elbette içindedir | kesinlikle içindedir ; muhakkak içindedir | hakkında ; -den dolayı ; arasında | | Le pekiştirme edatı, fî içinde demektir.",
        "ziyanın | kaybın ; zararın ; hüsranın ; eksilmenin ; helakin ; aldanmanın | | خ س ر",
    ],
    (103, 3): [
        "ancak | hariç ; dışında ; müstesna | -den başka ; eğer ... değilse | | İstisna edatı.",
        ELLEZINE,
        "iman ettiler | inandılar ; güvendiler ; tasdik ettiler ; emin oldular | güvence verdiler | ء م ن",
        "ve yaptılar | ve işlediler ; ve çalıştılar ; ve amel ettiler | | ع م ل",
        "iyi işleri | salih amelleri ; yararlı işleri ; yerinde işleri ; uygun işleri ; düzeltici işleri | | ص ل ح",
        TEVASAV,
        "hakkı | doğruyu ; gerçeği ; adaleti ; sabit olanı | Allah'ı, el-Hakk ismiyle ; hak edilen payı | ح ق ق",
        TEVASAV,
        "sabrı | dayanmayı ; direnmeyi ; katlanmayı ; sebatı ; kendini tutmayı | | ص ب ر",
    ],
    (108, 1): [
        "şüphesiz Biz | muhakkak Biz ; gerçekten Biz | | | İnne ve nâ: Biz. Azamet için çoğul.",
        "sana verdik | sana bağışladık ; sana ihsan ettik ; sana lütfettik | | ع ط و",
        "Kevser'i ; bol hayrı | pek çok iyiliği ; bolluğu ; çokluğu ; sonsuz hayrı | cennetteki Kevser ırmağını ; Kevser havzını ; peygamberliği ; Kur'an'ı ; soyun çokluğunu ; çok sayıda ümmeti | ك ث ر | Kevser, kesret yani çokluk kelimesinin abartı biçimidir.",
    ],
    (108, 2): [
        "öyleyse namaz kıl | o hâlde namaz kıl ; artık namaz kıl | dua et ; salât et ; rahmet dile | ص ل و | Namaz anlamı dinî terimdir, sözlük anlamı duadır.",
        "Rabbin için | Rabbine ; Rabbinin rızası için | | ر ب ب",
        "ve kurban kes | ve kurban et ; ve deve kes ; ve boğazla | ve namazda ellerini göğsünün üstüne koy ; ve tekbirde ellerini göğüs hizasına kaldır ; ve kıbleye yönel | ن ح ر",
    ],
    (108, 3): [
        INNE,
        "sana kin besleyen | sana buğzeden ; sana düşmanlık eden ; seni sevmeyen ; senden nefret eden | | ش ن ء",
        "o | ta kendisi ; odur | | | Burada yüklemi pekiştirir.",
        "soyu kesik olan ; ebter | sonu kesik ; arkası kesik ; hayırdan kesilmiş ; anılmayan ; kuyruğu kesik | çocuksuz ; erkek çocuğu olmayan | ب ت ر",
    ],
    (112, 1): [
        KUL,
        "O | odur | iş şudur ki | | Bazı dilcilere göre durumu bildiren zamir.",
        "Allah'tır | | | ء ل ه",
        "tektir ; birdir | eşsizdir ; benzersizdir ; bölünmez birdir | hiç kimse | و ح د | Olumsuz cümlede hiç kimse anlamı verir.",
    ],
    (112, 2): [
        "Allah | | | ء ل ه",
        "Samed'dir ; her şeyin Kendisine yöneldiği | hiçbir şeye muhtaç olmayan ; herkesin muhtaç olduğu ; ihtiyaç için başvurulan ; ebedî olan ; içi boş olmayan ; kendisine gidilen efendi | yüksek ve sert yer | ص م د",
    ],
    (112, 3): [
        "2× doğurmadı | kimseyi doğurmadı ; çocuk sahibi olmadı ; baba olmadı ; türetmedi | | و ل د | Lem, sonraki fiili geçmiş zamanda olumsuz yapar.",
        "2× ve doğurulmadı | ve doğmadı ; ve kimseden olmadı ; ve bir babadan gelmedi | | و ل د",
    ],
    (112, 4): [
        "2× ve olmadı | ve olmamıştır ; ve bulunmadı | | ك و ن",
        "O'na | O'nun için ; O'nun | | | Li: için, -e; hu: o.",
        "denk | eş ; benzer ; dengi ; eşit ; akran | nikâhta denk | ك ف ء",
        "hiçbir kimse | hiç kimse ; hiçbir şey | tek ; bir | و ح د",
    ],
    (113, 1): [
        KUL,
        EUZU,
        "Rabbine | Rabbinin himayesine ; Rabbi ile | | ر ب ب | Bi edatı: ile, -e.",
        "sabah aydınlığının ; felakın | tan yerinin ; şafağın ; sabahın ; yarılıp açılmanın | yaratılan her şeyin ; yarılıp çıkan her şeyin ; cehennemde bir kuyunun ; iki dağ arasındaki çukurun | ف ل ق",
    ],
    (113, 2): [
        MIN,
        SERR,
        "şeylerin | şeyin ; neyi | ne ; değil ; -dığı sürece | | Mâ edatı.",
        "yarattığı | var ettiği ; ölçüp biçtiği ; meydana getirdiği | uydurduğu | خ ل ق",
    ],
    (113, 3): [
        VE_MIN,
        SERR,
        "karanlığın | gecenin ; kararan gecenin ; karanlık bastıran gecenin | ayın ; ay tutulduğunda ayın | غ س ق",
        IZA,
        "çöktüğü | bastırdığı ; karardığı ; içeri girdiği ; her şeyi kapladığı | battığı ; tutulduğu ; kaybolduğu | و ق ب",
    ],
    (113, 4): [
        VE_MIN,
        SERR,
        "üfleyenlerin | düğümlere üfleyenlerin ; üfürükçülerin ; tükürerek okuyanların ; büyücülerin | üfleyen kadınların ; kötülük üfleyen nefislerin ; laf taşıyıp arayı bozanların | ن ف ث",
        FI,
        "düğümler | bağlar ; düğüm noktaları | ahitler ; antlaşmalar ; akitler ; kararlar ; azimler ; insanlar arasındaki bağlar | ع ق د",
    ],
    (113, 5): [
        VE_MIN,
        SERR,
        "hasetçinin ; kıskancın | çekemeyenin ; nimetin elinden gitmesini isteyenin | | ح س د",
        IZA,
        "haset ettiği ; kıskandığı | çekemediği ; hasedini gösterdiği ; hasedini uyguladığı | | ح س د",
    ],
    (114, 1): [KUL, EUZU, "Rabbine | Rabbinin himayesine ; Rabbi ile | | ر ب ب | Bi edatı: ile, -e.", NAS],
    (114, 2): [
        "hükümdarına | padişahına ; kralına ; melikine ; egemenine ; hükmü elinde tutanına | | م ل ك | Burada melik okunur: hükümdar.",
        NAS,
    ],
    (114, 3): [
        "ilâhına ; ibadet edilenine | mabuduna ; kendisine kulluk edilenine ; tanrısına ; sığınılanına | | ء ل ه",
        NAS,
    ],
    (114, 4): [
        MIN,
        SERR,
        "vesvesecinin ; içe kötü düşünce fısıldayanın | fısıldayanın ; kışkırtanın ; kötü düşünce verenin ; şeytanın | vesvesenin kendisinin ; fısıltının ; takı şıngırtısının | و س و س",
        "sinip sinip geri çekilenin | hannâsın ; gizlenenin ; sinsinin ; geri kaçanın ; pusuya çekilenin | | خ ن س",
    ],
    (114, 5): [
        "o ki | ki o ; o kimse ki | | | İlgi zamiri, tekil.",
        "vesvese verir | fısıldar ; kötü düşünce sokar ; kışkırtır ; içe atar | | و س و س",
        FI,
        "göğüslerine | kalplerine ; içlerine ; gönüllerine | önlerine ; başlarına ; meclislerin başköşelerine | ص د ر",
        NAS,
    ],
    (114, 6): [
        "-den | arasından ; -dan | bazısı ; cinsinden ; -den dolayı | | Min edatı; burada vesveseciyi açıklar.",
        "cinler | gizli varlıklar ; görünmeyen varlıklar | delilik | ج ن ن",
        "ve insanlar | ve halk ; ve insanoğlu | | ء ن س",
    ],
}

# Sonraki sûrelerde tekrar eden edat ve zamirler
FI_DE = "-de | içinde ; -da | hakkında ; -den dolayı ; arasında ; ile birlikte | | Fî edatı."
ALA = "-e | üzerine ; için | karşı ; rağmen ; aleyhine | | Alâ edatı."
AN = "-den | -dan ; hakkında | -den sonra ; yerine ; -den uzak | | An edatı: uzaklaşma."
LA = "-maz | değil ; asla ; hiç | yok ; yapma | | Lâ olumsuzluk edatı."
VE_LA = "ve -maz | ve değil ; ne de | ve yok ; ve yapma | | Ve bağlacı ile lâ olumsuzluk edatı."
ELLEZI = "o kimse | o kişi ki ; ki o | | | İlgi zamiri, tekil eril."
HUM = "onlar | kendileri | | | Zamir, çoğul eril."
INNEHU = "şüphesiz O | muhakkak O ; gerçekten O | şüphesiz o | | İnne ve hu: o."
NAS_I = "insanları | halkı ; insanoğlunu ; topluluğu | | ء ن س | Bazı dilcilere göre kök ن و س: hareket etmek, sallanmak."
ALLAH = "Allah'ın | | | ء ل ه"
VE_MA_SORU = "ve ne | ve hangi şey | ve değil | | Ve bağlacı ile mâ soru edatı."
EDRAKE = "sana bildirdi | seni haberdar etti ; sana öğretti ; sana anlattı | | د ر ي | Vemâ edrâke: sana ne bildirdi, yani bunu nereden bilebilirsin."
MA_NEDIR = "nedir | ne ; nasıl bir şey | | | Mâ soru edatı; burada korkunçluğu vurgular."
KELLA = "hayır | asla ; öyle değil | gerçekten ; iyi bilin ki | | Kellâ: reddetme ve uyarma edatı; bazı âlimlere göre gerçekten anlamı verir."
SUMME = "sonra | ardından ; üstelik | | | Sümme: sıra ve zaman aralığı bildirir; bazen vurgu için gelir."
YEVMEIZIN = "o gün | o vakit ; o zaman | | ي و م | Yevme ve iz: o gün."
HATTA = "-e kadar | -inceye dek ; -e dek | hatta ; ki | | Hattâ edatı."
ILLA = "ancak | hariç ; dışında ; müstesna | -den başka ; eğer ... değilse | | İstisna edatı."
INSAN = "insan | insanoğlu ; insanlar | | ء ن س | Bazı dilcilere göre kök ن س ي: unutmak."
NAS_U = "insanlar | halk ; insanoğlu ; topluluk | | ء ن س | Bazı dilcilere göre kök ن و س: hareket etmek, sallanmak."
KOKLER["د ر ي"] = ["bilmek", "anlamak", "farkına varmak", "hile ile öğrenmek"]
ILA = "-e | -e doğru ; -e kadar | ile birlikte | | İlâ edatı."
ERAEYTE = "gördün mü | baktın mı ; bildin mi ; ne dersin ; haber ver bakalım | | ر ء ي | E soru edatıdır; ne dersin anlamında da kullanılır."
AMILU = "ve yaptılar | ve işlediler ; ve çalıştılar ; ve amel ettiler | | ع م ل"
SALIHAT = "iyi işleri | salih amelleri ; yararlı işleri ; yerinde işleri ; uygun işleri | | ص ل ح"
AMENU = "iman ettiler | inandılar ; güvendiler ; tasdik ettiler ; emin oldular | güvence verdiler | ء م ن"
RABBIKE = "Rabbin | sahibin ; efendin ; seni yetiştiren | | ر ب ب | -ke: sen."
RABBIKE_I = "Rabbinin | sahibinin ; efendinin ; seni yetiştirenin | | ر ب ب | -ke: senin."
LEKE = "senin için | sana | | | Li ve ke: sen."
ULAIKE = "işte onlar | onlar ; şunlar | | | İşaret zamiri, çoğul, uzağı gösterir."
FE_EMMA = "artık ... gelince | amma ; ise | | | Fe ve emmâ: -e gelince."
VE_EMMA = "ve ... gelince | ve amma ; ve ise | | | Ve ve emmâ: -e gelince."
MEN = "kim | kimse ; her kim | kim? | | Men: ilgi ya da şart edatı."
KEFERU = "inkâr ettiler | kâfir oldular ; hakkı örttüler ; nankörlük ettiler | | ك ف ر"
LEKAD = "andolsun | gerçekten ; muhakkak | | | Le: yemin; kad: pekiştirme."
HALAKNA = "yarattık | var ettik ; ölçüp biçtik | | خ ل ق"
EV = "ya da | veya ; yahut | hatta ; -inceye kadar | | Ev edatı."
VEL_LEYL = "ve geceye | ve gece | | ل ي ل"
VEN_NEHAR = "ve gündüze | ve gündüz | | ن ه ر"
HEL = "mı ; var mı | acaba | -dı | | Hel: soru edatı."
ELEM_TERE = "2× görmedin mi | bilmedin mi ; öğrenmedin mi ; haberin olmadı mı | | ر ء ي | Elem: soru ve olumsuzluk, -medi mi. Görmek burada bilmek anlamındadır."
KEYFE = "nasıl | ne şekilde ; ne | | | Soru edatı."
FEALE = "yaptı | etti ; davrandı ; işledi | | ف ع ل"
ALEYHIM_U = "üzerlerine | onlara ; üstlerine | aleyhlerine ; onların zararına | | Alâ edatı ve him: onlar."
FIHA = "orada | onun içinde ; onda | | | Fî ve hâ: onda, dişil."
AHAD = "hiç kimse | bir kimse | tek ; bir | و ح د"
YAKULU = "der | söyler | | ق و ل"
VUCUH = "yüzler | kişiler ; simalar | | و ج ه"
KAD = "muhakkak | gerçekten ; -mış | bazen | | Kad geçmiş zamanla gelince pekiştirir."
BEL = "bilakis | aksine ; hatta | | | Bel: öncekini düzeltme ya da geçiş edatı."
ELLEZI_O = "ki O | o ki | | | İlgi zamiri, tekil."
HALAKA = "yarattı | var etti ; ölçüp biçti | uydurdu | خ ل ق"
HULIKA = "yaratıldı | var edildi | | خ ل ق"
VES_SEMA = "andolsun göğe | ve göğe ; ve semaya | yağmur ; tavan | س م و | Baştaki ve yemin edatıdır."
ZAT = "sahibi ; -li | olan | kendisi ; öz | ذ و ي"
INNEHUM = "şüphesiz onlar | muhakkak onlar | | | İnne ve hum."
LEHUM = "onlar için vardır | onlarındır | | | Li ve hum."
VE_IZA = "ve -dığı zaman | ve -dığında ; ve iken | ve ansızın | | Ve ve izâ."
EYYUHA = "ey | hey ; ey sen | | | Yâ ve eyyühâ: seslenme edatları."
ALLAH_ = "Allah | | | ء ل ه"
VALLAHU = "ve Allah | | | ء ل ه"
KANU = "idiler | -ıyorlardı ; olmuşlardı | | ك و ن | Kâne ile gelen geniş zaman, geçmişte süregelen işi bildirir."
YEFALUN = "yapıyorlar | ediyorlar ; işliyorlar | | ف ع ل"
YUKEZZIBUN = "yalanlıyorlar | yalan sayıyorlar ; inkâr ediyorlar | | ك ذ ب"
KITAB_ = "kitabı | yazısı ; amel defteri | | ك ت ب"
YUMINUN = "inanırlar | iman ederler ; güvenirler ; tasdik ederler | | ء م ن"
KALU = "dediler | söylediler | | ق و ل"
KILE = "denildi | söylendi | | ق و ل | Edilgen."
LEHUM_ = "onlara | onlar için | | | Li ve hum."
ALLAHA = "Allah'a | | | ء ل ه"
ALLAHI = "Allah'ı | | | ء ل ه"
ELA = "iyi bilin ki | dikkat edin ; haberiniz olsun | | | Elâ: dikkat çekme edatı."
LAKIN = "fakat | ama ; lakin | | | Lâkin: ancak, ne var ki."
INNEMA = "ancak | yalnızca ; sadece | | | İnnemâ: sınırlama edatı."
NAHNU = "biz | | | | Zamir, çoğul."
HUMU = "ta kendileri | onlar | | | Zamir, pekiştirir."
YASURUN = "farkında olurlar | sezerler ; anlarlar ; hissederler | | ش ع ر"
YALEMUN = "bilirler | anlarlar | | ع ل م"
KITAB = "Kitap | yazılı kitap ; Tevrat ve İncil | yazı ; mektup ; hüküm, farz | ك ت ب"
VE_LA_ = "ve -maz | ne de | | | Ve ve lâ: olumsuzluk."
VE_LA_NEHY = "ve -mayın | ve yapmayın | | | Ve ve lâ: yasaklama."
HANI = "hani | ve o vakit | | | Ve ve iz: geçmiş zaman edatı."
BU = "bu | işte bu ; o | | | İşaret zamiri."
LENA = "bizim için | bize | | | Li ve nâ."
MA_NE = "ne | nasıl | | | Mâ soru edatı."
MA_SEY = "şeyi | -dığı şey | | | Mâ ilgi zamiri."
VE_MA_NEFY = "ve -madı | ve değil | | | Ve ve mâ olumsuzluk."
ALLAH_ONE = "Allah | | | ء ل ه"
IN_SART = "eğer | şayet | | | İn: şart edatı."
KUNTUM = "iseniz | oldunuz ; idiniz | | ك و ن"
MUMININ_ = "inananlar | müminler | | ء م ن"
