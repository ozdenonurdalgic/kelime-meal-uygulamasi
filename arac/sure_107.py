from kelimeler import ELLEZI, ELLEZINE, HUM, ALA, AN

AD = "Mâûn"

KOK_EK = {
    "ك ذ ب": ["yalan söylemek", "yalanlamak", "doğru çıkmamak", "aldatmak"],
    "د ع ع": ["sertçe itmek", "kovmak", "itip kakmak"],
    "ي ت م": ["yetim kalmak", "babasız kalmak", "yalnız kalmak", "tek olmak"],
    "ح ض ض": ["teşvik etmek", "kışkırtmak", "özendirmek"],
    "ط ع م": ["yemek", "tatmak", "doyurmak", "yiyecek", "tat"],
    "س ك ن": ["durmak", "sakinleşmek", "oturmak, yerleşmek", "huzur bulmak", "yoksulluktan hareketsiz kalmak"],
    "و ي ل": ["vay, yazık", "helak", "bela, felaket"],
    "س ه و": ["yanılmak", "unutmak", "dalgın olmak", "gafil olmak"],
    "م ن ع": ["engellemek", "alıkoymak", "esirgemek", "korumak, savunmak", "erişilmez olmak"],
    "م ع ن": ["kolay olmak", "az şey", "suyun akması"],
}

K = {
    (107, 1): [
        "gördün mü | baktın mı ; bildin mi ; ne dersin ; haber ver bakalım | | ر ء ي | E soru edatıdır; ne dersin anlamında da kullanılır.",
        "o kimseyi | o kişiyi ki ; kimseyi | | | İlgi zamiri, tekil.",
        "yalanlayan | yalan sayan ; inkâr eden | | ك ذ ب",
        "dini | inancı ; yolu | hesabı ; karşılığı ; ceza gününü ; itaati | د ي ن | Bi edatı yalanlamanın nesnesini gösterir.",
    ],
    (107, 2): [
        "işte o | öyleyse o ; bu | | | Fe: işte, öyleyse; zâlike: o, uzağı gösterir.",
        "kimsedir ki | o kişidir ki | | | İlgi zamiri, tekil.",
        "itip kakan | sertçe iten ; kovan ; hor gören ; hakkını vermeyip geri çeviren | | د ع ع",
        "yetimi | öksüzü ; babasız çocuğu | tek olanı ; eşsizi | ي ت م",
    ],
    (107, 3): [
        "ve -mez | ve değil | ve yapma | | Ve bağlacı ile lâ olumsuzluk edatı.",
        "teşvik eder | özendirir ; yüreklendirir ; iyiye sevk eder | kışkırtır | ح ض ض",
        ALA,
        "doyurmaya ; yemeğine | yedirmeye ; yiyeceğine ; azığına | tat | ط ع م",
        "yoksulun | düşkünün ; çaresizin ; muhtacın ; hareketsiz kalmış fakirin | | س ك ن | Miskin, yoksulluk yüzünden hareketsiz kalmış kişi demektir.",
    ],
    (107, 4): [
        "vay hâline | yazıklar olsun ; eyvah ; helak olsun | cehennemde bir vadi | و ي ل | Fe: işte, öyleyse.",
        "namaz kılanların | namaz kılanlara | dua edenlere | ص ل و | Li: -e, için.",
    ],
    (107, 5): [
        ELLEZINE,
        HUM,
        AN,
        "namazları | salâtları | duaları ; rahmet dilekleri | ص ل و | -him: onların.",
        "gafildirler | dalgındırlar ; unutkandırlar ; umursamazdırlar | vaktini kaçıranlardır | س ه و",
    ],
    (107, 6): [
        ELLEZINE,
        HUM,
        "gösteriş yaparlar | riyakârlık ederler ; iki yüzlülük ederler ; başkaları görsün diye yaparlar | | ر ء ي",
    ],
    (107, 7): [
        "ve esirgerler | ve engellerler ; ve vermezler ; ve alıkoyarlar | ve korurlar | م ن ع",
        "ufak yardımı ; mâûnu | gündelik eşyayı ; ödünç verilen ev eşyasını ; küçük iyiliği | zekâtı ; malın hakkını ; su, tuz, ateş gibi paylaşılan şeyleri | م ع ن | Bazı dilcilere göre kök ع و ن: yardım.",
    ],
}
