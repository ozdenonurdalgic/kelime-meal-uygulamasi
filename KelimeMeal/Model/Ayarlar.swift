import SwiftUI
import CoreText

/// Özel temanın renkleri; koyu: sistem öğeleri koyu şemayla çizilir.
struct Palet {
    let arka: Color
    let yazi: Color
    let vurgu: Color
    let koyu: Bool

    init(_ arka: UInt32, _ yazi: UInt32, _ vurgu: UInt32, koyu: Bool = false) {
        self.arka = Color(hex: arka)
        self.yazi = Color(hex: yazi)
        self.vurgu = Color(hex: vurgu)
        self.koyu = koyu
    }
}

extension Color {
    init(hex: UInt32) {
        self.init(red: Double((hex >> 16) & 0xFF) / 255, green: Double((hex >> 8) & 0xFF) / 255,
                  blue: Double(hex & 0xFF) / 255)
    }
}

enum Tema: String, CaseIterable, Identifiable {
    case sistem, acik, koyu, sepya, kagit, kum, adacayi, gulKurusu, lavanta, murekkep, gunesAcik, keskinAcik,
         gece, lacivert, zumrut, kehribar, toprak, gunesKoyu, keskinKoyu
    var id: String { rawValue }

    var ad: String {
        switch self {
        case .sistem: "Sistem"
        case .acik: "Açık"
        case .koyu: "Koyu"
        case .sepya: "Sepya"
        case .kagit: "Kâğıt"
        case .kum: "Kum"
        case .adacayi: "Adaçayı"
        case .gulKurusu: "Gül Kurusu"
        case .lavanta: "Lavanta"
        case .murekkep: "Mürekkep"
        case .gunesAcik: "Güneş Açık"
        case .keskinAcik: "Keskin Açık"
        case .gece: "Gece"
        case .lacivert: "Lacivert"
        case .zumrut: "Zümrüt"
        case .kehribar: "Kehribar"
        case .toprak: "Toprak"
        case .gunesKoyu: "Güneş Koyu"
        case .keskinKoyu: "Keskin Koyu"
        }
    }

    /// nil: sistemin kendi renkleri.
    var palet: Palet? {
        switch self {
        case .sistem, .acik, .koyu: nil
        case .sepya: Palet(0xF5EDDB, 0x3B2F22, 0x9A6A2F)
        case .kagit: Palet(0xFAF7F0, 0x2B2B2B, 0xB5651D)
        case .kum: Palet(0xEFE6D2, 0x3A2E1F, 0x8C5A2B)
        case .adacayi: Palet(0xE3ECE1, 0x1F2A1F, 0x3E7B4F)
        case .gulKurusu: Palet(0xF4E8E6, 0x3B2626, 0xA0485A)
        case .lavanta: Palet(0xECE9F5, 0x25203A, 0x6A4FB3)
        case .murekkep: Palet(0xEEF2F7, 0x102A43, 0x1F5FAD)
        case .gunesAcik: Palet(0xFDF6E3, 0x073642, 0xCB4B16)
        case .keskinAcik: Palet(0xFFFFFF, 0x000000, 0x0033CC)
        case .gece: Palet(0x000000, 0xE6E6E6, 0xFFB74D, koyu: true)
        case .lacivert: Palet(0x0E1628, 0xE3E9F5, 0x8AB4F8, koyu: true)
        case .zumrut: Palet(0x0F2A22, 0xE8F3EC, 0x7FD1AE, koyu: true)
        case .kehribar: Palet(0x1C1408, 0xF5D9A8, 0xFFB300, koyu: true)
        case .toprak: Palet(0x2B211B, 0xEADBC8, 0xD9A066, koyu: true)
        case .gunesKoyu: Palet(0x002B36, 0xEEE8D5, 0xB58900, koyu: true)
        case .keskinKoyu: Palet(0x000000, 0xFFFFFF, 0xFFD60A, koyu: true)
        }
    }

    var renkSemasi: ColorScheme? {
        switch self {
        case .sistem: nil
        case .acik: .light
        case .koyu: .dark
        default: palet?.koyu == true ? .dark : .light
        }
    }

    var arkaPlan: Color? { palet?.arka }
}

/// Veri KFGQPC Hafs kodlamasında; açık tenvinler (ٗ ٖ ٞ) yalnız Hafs fontunda doğru çizilir.
enum ArapcaFont: String, CaseIterable, Identifiable {
    case hafs, amiriQuran, scheherazade, notoNaskh, sistem
    var id: String { rawValue }

    var ad: String {
        switch self {
        case .hafs: "Hafs (Medine)"
        case .amiriQuran: "Amiri Kur'an"
        case .scheherazade: "Scheherazade"
        case .notoNaskh: "Noto Nesih"
        case .sistem: "Sistem"
        }
    }

    private var dosya: String? {
        switch self {
        case .hafs: "hafs"
        case .amiriQuran: "amiri_quran"
        case .scheherazade: "scheherazade"
        case .notoNaskh: "noto_naskh"
        case .sistem: nil
        }
    }

    private var psAdi: String? {
        switch self {
        case .hafs: "KFGQPCHAFSUthmanicScript-Regula"
        case .amiriQuran: "AmiriQuran-Regular"
        case .scheherazade: "ScheherazadeNew-Regular"
        case .notoNaskh: "NotoNaskhArabic-Regular"
        case .sistem: nil
        }
    }

    /// Harf boyları sistem fontuna denk görünsün diye.
    private var olcek: CGFloat {
        switch self {
        case .hafs: 1.1
        case .notoNaskh: 1.05
        default: 1
        }
    }

    func font(_ boyut: CGFloat) -> Font {
        guard let psAdi else { return .system(size: boyut) }
        return .custom(psAdi, fixedSize: boyut * olcek)
    }

    /// Hafs dışındaki fontlar için açık tenvinleri standart tenvine çevirir.
    func metin(_ s: String) -> String {
        guard self != .hafs else { return s }
        var t = s
        for (a, b) in [("\u{0657}", "\u{064B}"), ("\u{065E}", "\u{064C}"), ("\u{0656}", "\u{064D}")] {
            t = t.replacingOccurrences(of: a, with: b)
        }
        return t
    }

    static func kaydet() {
        for f in allCases {
            guard let d = f.dosya, let url = Bundle.main.url(forResource: d, withExtension: "ttf") else { continue }
            CTFontManagerRegisterFontsForURL(url as CFURL, .process, nil)
        }
    }
}

/// Seçili fontla, sağdan sola Arapça metin.
struct ArapcaYazi: View {
    let metin: String
    let boyut: CGFloat
    /// false: kullanıcının boyut ayarı uygulanmaz.
    var olceklenir = true
    @AppStorage("arapcaFont") private var font: ArapcaFont = .hafs
    @AppStorage("arapcaBoyut") private var carpan = 1.0

    var body: some View {
        Text(font.metin(metin))
            .font(font.font(boyut * (olceklenir ? carpan : 1)))
            .environment(\.layoutDirection, .rightToLeft)
    }
}

extension View {
    /// Özel temada arka planı, yazı ve vurgu rengini uygular.
    func temaArkaPlani(_ tema: Tema) -> some View {
        modifier(TemaArkaPlani(tema: tema))
    }
}

private struct TemaArkaPlani: ViewModifier {
    let tema: Tema
    func body(content: Content) -> some View {
        if let p = tema.palet {
            content
                .scrollContentBackground(.hidden)
                .background(p.arka)
                .toolbarBackground(p.arka, for: .navigationBar)
                .foregroundStyle(p.yazi)
                .tint(p.vurgu)
        } else {
            content
        }
    }
}

/// Her sûrede en son bakılan ayet.
enum Konum {
    static func ayet(_ sure: Int) -> Int { UserDefaults.standard.integer(forKey: "konum.\(sure)") }
    static func kaydet(_ sure: Int, _ ayet: Int) { UserDefaults.standard.set(ayet, forKey: "konum.\(sure)") }
}
