"""Yazmadan önce: python3 goster.py 109 2:21-38 -> ayetleri numaralı kelimelerle ve mealle gösterir.
Sözlükte olan kelimeler ✓ ile işaretlenir; onlar için '=' yazmak yeter (bağlam farklıysa elle yaz)."""
import sys, pathlib, importlib
from ortak import arapca_kelimeler, anahtar, sozluk_kur, modul_sirasi
from kelimeler import K

ar = {tuple(map(int, l.split("|")[:2])): l.split("|", 2)[2] for l in open("arapca.txt").read().splitlines()}
K_LISTESI = [dict(K)] + [importlib.import_module(y.stem).K for y in modul_sirasi(pathlib.Path(__file__).parent.glob("sure_*.py"))]
sozluk = sozluk_kur(K_LISTESI, ar)

AYRINTI = "-v" in sys.argv  # ✓ kelimelerin sözlükteki bağlam anlamını da yaz
for arg in [x for x in sys.argv[1:] if x != "-v"]:
    s, _, aralik = arg.partition(":")
    s = int(s)
    bas, _, son = aralik.partition("-")
    meal = {int(l.split("|")[1]): l.split("|", 2)[2] for l in open(f"meal_{s:03d}.txt").read().splitlines()}
    for a in sorted(meal):
        if aralik and not (int(bas) <= a <= int(son or bas)):
            continue
        w = arapca_kelimeler(ar[(s, a)])
        print(f"{s}:{a} [{len(w)}] " + "  ".join(f"{i+1}.{x}{'✓' if anahtar(x) in sozluk else ''}" for i, x in enumerate(w)))
        print(f"   {meal[a]}")
        if AYRINTI:
            print("   ✓ " + " | ".join(f"{i+1}={sozluk[anahtar(x)].split('|')[0].strip()}" for i, x in enumerate(w) if anahtar(x) in sozluk))
