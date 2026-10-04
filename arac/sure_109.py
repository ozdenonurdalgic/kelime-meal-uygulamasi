from kelimeler import KUL

AD = "Kâfirûn"

KOK_EK = {
    "ك ف ر": ["örtmek", "gizlemek", "inkâr etmek", "nankörlük etmek", "tohumu toprağa gömmek", "günahı örtmek, kefaret"],
}

LA = "-mam ; değil | asla ; hiç | yok ; yapma | | Lâ geniş zamanı ve geleceği olumsuz yapar."
VE_LA = "ve değil | ne de ; ve asla | ve yapma | | Ve bağlacı ile lâ olumsuzluk edatı."
ENTUM = "siz | | | | Zamir, çoğul."
ABIDUN = "tapanlar | kulluk edenler ; ibadet edenler ; boyun eğenler | | ع ب د"
MA = "şeye | -dığı şey ; neye | ne ; değil | | Mâ burada ilgi zamiridir."
ABUDU = "taptığım | kulluk ettiğim ; ibadet ettiğim | | ع ب د"

K = {
    (109, 1): [
        KUL,
        "ey | hey ; ey siz | | | Yâ ve eyyühâ: seslenme edatları.",
        "kâfirler ; inkâr edenler | inkârcılar ; hakkı örtenler ; nankörler | çiftçiler | ك ف ر | Kâfir sözlükte örten demektir; çiftçi tohumu toprakla örttüğü için kâfir diye anılır.",
    ],
    (109, 2): [
        LA,
        "taparım ; kulluk ederim | ibadet ederim ; boyun eğerim ; itaat ederim | | ع ب د",
        MA,
        "taptığınız | kulluk ettiğiniz ; ibadet ettiğiniz | | ع ب د",
    ],
    (109, 3): [VE_LA, ENTUM, ABIDUN, MA, ABUDU],
    (109, 4): [
        VE_LA,
        "ben | | | | Zamir, tekil.",
        "tapan | tapacak olan ; kulluk eden ; ibadet eden | | ع ب د",
        MA,
        "taptığınız | tapmış olduğunuz ; kulluk ettiğiniz | | ع ب د | Geçmiş zaman.",
    ],
    (109, 5): [VE_LA, ENTUM, ABIDUN, MA, ABUDU],
    (109, 6): [
        "size | sizindir ; sizin için | | | Li: için, -e; kum: siz.",
        "dininiz | yolunuz ; inancınız | karşılığınız ; hesabınız ; cezanız | د ي ن",
        "ve bana | ve benim için ; ve benimdir | | | Ve, li ve ya: ben.",
        "dinim | yolum ; inancım | karşılığım ; hesabım | د ي ن | Sondaki ya düşmüştür: dînî, dinim.",
    ],
}
