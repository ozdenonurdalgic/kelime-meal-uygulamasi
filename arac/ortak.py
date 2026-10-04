"""veri_uret.py ile goster.py'nin paylaştığı yardımcılar."""
import re, unicodedata

DURAK = re.compile("[ۖ-ۜ۞۩]")  # durak işaretleri, ۞ ve secde işareti


def arapca_kelimeler(metin):
    """Ayeti kelimelere böler; hareke ile başlayan parça (veride yanlış boşluk) öncekine eklenir."""
    sonuc = []
    for x in metin.split():
        if sonuc and unicodedata.category(x[0]) == "Mn":
            sonuc[-1] += x
        else:
            sonuc.append(x)
    return sonuc


def anahtar(kelime):
    """Sözlük anahtarı: durak işaretleri atılmış Arapça kelime."""
    return DURAK.sub("", kelime)


def modul_sirasi(yollar):
    """Sözlük önceliği: önce tam sûre dosyaları (önce yazıldılar), sonra parça dosyaları (sure_002_01...) sırayla."""
    return sorted(yollar, key=lambda y: (len(y.stem) > 8, y.stem))


def sozluk_kur(K_listesi, arapca):
    """Yazılmış kelimelerden sözlük: Arapça -> öğe. K_listesi öncelik sırasıyla verilir; ilk yazılan geçerlidir.
    Böylece yeni bir kayıt, daha önce '=' ile alınmış kelimelerin anlamını değiştirmez."""
    sozluk = {}
    for K in K_listesi:
        for (s, a) in sorted(K):
            w = arapca_kelimeler(arapca[(s, a)])
            i = 0
            for oge in K[(s, a)]:
                n = 2 if oge.startswith("2× ") else 1
                if oge != "=":
                    sozluk.setdefault(anahtar(" ".join(w[i:i + n])), oge)
                i += n
    return sozluk
