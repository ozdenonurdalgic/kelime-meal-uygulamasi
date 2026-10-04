"""arapca.txt + meal_*.txt + kelimeler.py -> KelimeMeal/Veri/sureler.json"""
import json, pathlib, importlib, re
from yamalar import YAMALAR
from ortak import arapca_kelimeler, anahtar, sozluk_kur, modul_sirasi
from kelimeler import SURELER, KOKLER, K

# Her yeni sûre ayrı dosyada: sure_NNN.py ya da uzun sûrede parçalar sure_NNN_PP.py -> AD, KOK_EK, K
K_LISTESI = [dict(K)]
for yol in modul_sirasi(pathlib.Path(__file__).parent.glob("sure_*.py")):
    m = importlib.import_module(yol.stem)
    K_LISTESI.append(m.K)
    no = int(yol.stem[5:8])
    SURELER[no] = m.AD
    for kok, anl in m.KOK_EK.items():
        assert kok not in KOKLER or KOKLER[kok] == anl, f"{yol.name}: kök {kok} başka anlamlarla zaten var"
        KOKLER[kok] = anl
    for ayet, deger in m.K.items():
        assert ayet[0] == no, f"{yol.name}: yanlış sûre {ayet}"
        K[ayet] = deger
SURELER = dict(sorted(SURELER.items()))

KOK = pathlib.Path(__file__).parent
arapca = {}
for satir in (KOK / "arapca.txt").read_text().splitlines():
    s, a, metin = satir.split("|", 2)
    arapca[(int(s), int(a))] = metin

okunus = {}
for satir in (KOK / "okunus.txt").read_text().splitlines():
    if satir.count("|") >= 2:
        s, a, metin = satir.split("|", 2)
        okunus[(int(s), int(a))] = metin

def meal(sure):
    d = {}
    for satir in (KOK / f"meal_{sure:03d}.txt").read_text().splitlines():
        s, a, metin = satir.split("|", 2)
        d[int(a)] = metin
    return d

HARFLER = {"elif", "lâm", "mîm", "ṣâd", "râ", "kâf", "hâ", "yâ", "`ayn", "sîn", "ṭâ", "ḳâf", "nûn", "ḥâ", "ṭâ"}

def okunus_bol(m):
    """Ayet okunuşunu Arapça kelimelere böler: boşluk ve tire sınırdır.
    Seslenme yâ'sı sonraki kelimeye bitişik yazılır; kesik harfler (elif-lâm-mîm) tek kelimedir."""
    m = re.sub(r"[.,;:!?]", "", m).strip()
    parca = [x for x in re.split(r"\s+|(?=-)", m) if x]
    sonuc = []
    for x in parca:
        if sonuc and re.fullmatch(r"(ve|fe)?yâ", sonuc[-1]) and not x.startswith("-"):
            sonuc[-1] += " " + x
        elif sonuc and x.startswith("-") and x[1:] in HARFLER and all(
                p.lstrip("-") in HARFLER for p in sonuc[-1].split("-") if p):
            sonuc[-1] += x
        else:
            sonuc.append(x)
    return sonuc

def liste(x):
    return [p.strip() for p in x.split(";") if p.strip()] if x else []

for kok, anlamlar in KOKLER.items():
    assert not any("(" in a for a in anlamlar), f"kök {kok}: parantez var"

SOZLUK = sozluk_kur(K_LISTESI, arapca)
cikti = []
for no, ad in SURELER.items():
    m = meal(no)
    ayetler = []
    for a in sorted(m):
        if (no, a) not in K:
            continue  # sûrenin henüz yazılmamış ayetleri
        sozcukler = arapca_kelimeler(arapca[(no, a)])
        okunuslar = okunus_bol(okunus[(no, a)])
        assert len(okunuslar) == len(sozcukler), f"{no}:{a} okunuş kelimeleri tutmuyor"
        kelimeler, i = [], 0
        for oge in K[(no, a)]:
            oge = YAMALAR.get((no, a, len(kelimeler) + 1), oge)
            if oge == "=":  # daha önce yazılmış kelime: sözlükten al
                k = anahtar(sozcukler[i])
                assert k in SOZLUK, f"{no}:{a} kelime {len(kelimeler) + 1}: sözlükte yok ({sozcukler[i]})"
                oge = SOZLUK[k]
                oge = oge[3:] if oge.startswith("2× ") else oge
                assert not SOZLUK[k].startswith("2× "), f"{no}:{a}: iki kelimelik birim '=' ile alınamaz"
            n = 1
            if oge.startswith("2× "):
                n, oge = 2, oge[3:]
            yer = f"{no}:{a} kelime {len(kelimeler) + 1}"
            assert "(" not in oge, f"{yer}: parantez var"
            p = [x.strip() for x in oge.split("|")] + [""] * 4
            kok = p[3]
            assert not kok or kok in KOKLER, f"{yer}: bilinmeyen kök {kok}"
            kelimeler.append({
                "arapca": " ".join(sozcukler[i:i + n]),
                "okunus": " ".join(okunuslar[i:i + n]),
                "anlamlar": liste(p[0]), "yakinAnlamlar": liste(p[1]),
                "farkliAnlamlar": liste(p[2]),
                "kok": kok or None, "kokAnlamlari": KOKLER.get(kok, []),
                "not": p[4] or None,
            })
            i += n
        assert i == len(sozcukler), f"{no}:{a} kelime sayısı tutmuyor ({i} / {len(sozcukler)})"
        ayetler.append({"no": a, "arapca": arapca[(no, a)], "okunus": okunus[(no, a)], "meal": m[a], "kelimeler": kelimeler})
    cikti.append({"no": no, "ad": ad, "ayetler": ayetler})

metin = json.dumps(cikti, ensure_ascii=False, indent=1)
(KOK.parent / "KelimeMeal/Veri/sureler.json").write_text(metin)
android = KOK.parent.parent / "kelime-meal-android/app/src/main/assets/sureler.json"
if android.parent.exists():
    android.write_text(metin)
print(f"{len(cikti)} sûre, {sum(len(s['ayetler']) for s in cikti)} ayet, {len(KOKLER)} kök -> iOS + Android")
