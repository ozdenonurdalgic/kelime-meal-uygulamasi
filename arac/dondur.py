"""'=' öğelerini sözlükteki karşılıklarıyla dosyaya sabitler: python3 dondur.py sure_002_05.py
Böylece sonradan eklenen kayıtlar bu kelimelerin anlamını değiştiremez."""
import sys, json, pathlib, importlib, re
from ortak import arapca_kelimeler, anahtar, sozluk_kur
from kelimeler import K as K_TEMEL

ar = {tuple(map(int, l.split("|")[:2])): l.split("|", 2)[2] for l in open("arapca.txt").read().splitlines()}


def sozluk_eski_usul(dahil):
    """Yazım anındaki sözlük: bütün kayıtlar ayet sırasına göre, ilk açık kayıt geçerli."""
    K = dict(K_TEMEL)
    for y in dahil:
        K.update(importlib.import_module(y.stem).K)
    return sozluk_kur([K], ar)


def dondur(yol, sozluk):
    m = importlib.import_module(yol.stem)
    cozulen = []
    for (s, a), ogeler in m.K.items():
        w = arapca_kelimeler(ar[(s, a)])
        i = 0
        for oge in ogeler:
            n = 2 if oge.startswith("2× ") else 1
            if oge == "=":
                cozulen.append(sozluk[anahtar(w[i])])
            i += n
    metin = yol.read_text()
    parcalar = metin.split('"="')
    assert len(parcalar) - 1 == len(cozulen), (yol, len(parcalar) - 1, len(cozulen))
    yeni = parcalar[0] + "".join(json.dumps(c, ensure_ascii=False) + p for c, p in zip(cozulen, parcalar[1:]))
    yol.write_text(yeni)
    return len(cozulen)


if __name__ == "__main__":
    from ortak import modul_sirasi
    tum = list(modul_sirasi(pathlib.Path(".").glob("sure_*.py")))
    for ad in sys.argv[1:]:
        print(ad, dondur(pathlib.Path(ad), sozluk_kur([dict(K_TEMEL)] + [importlib.import_module(y.stem).K for y in tum], ar)))
