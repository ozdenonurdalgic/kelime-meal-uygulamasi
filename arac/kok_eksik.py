"""Tanımsız kökleri listeler: python3 kok_eksik.py sure_075"""
import sys, importlib, pathlib
from kelimeler import KOKLER
from ortak import modul_sirasi
k = set(KOKLER)
for y in modul_sirasi(pathlib.Path(__file__).parent.glob("sure_*.py")):
    k |= set(getattr(importlib.import_module(y.stem), "KOK_EK", {}))
m = importlib.import_module(sys.argv[1])
eksik = set()
for v in m.K.values():
    for o in v:
        p = [x.strip() for x in o.split("|")]
        if len(p) > 3 and p[3] and p[3] not in k:
            eksik.add(p[3])
print(sorted(eksik))
