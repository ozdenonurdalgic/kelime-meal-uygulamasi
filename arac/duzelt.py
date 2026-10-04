"""Donmuş sûre dosyasında tek öğeyi değiştirir: python3 duzelt.py sure_062.py 8 16 '"-dığınızı | şeyi | | | Bi ve mâ."'"""
import re, sys
yol, ayet, sira, yeni = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
s = open(yol).read()
sure = int(re.search(r"\((\d+), \d+\):", s).group(1))
i = s.index(f"({sure}, {ayet}):"); j = s.index("\n    ],", i)
bas = s.index("[", i) + 1
m = list(re.finditer(r'"(?:[^"\\]|\\.)*"|\b[A-Z_]+\b', s[bas:j]))[sira - 1]
open(yol, "w").write(s[:bas + m.start()] + yeni + s[bas + m.end():])
