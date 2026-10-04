import SwiftUI
import Observation
import UIKit

enum AyetRengi: String, CaseIterable, Identifiable {
    case kirmizi, yesil, sari
    var id: String { rawValue }

    var ad: String {
        switch self {
        case .kirmizi: "Kırmızı"
        case .yesil: "Yeşil"
        case .sari: "Sarı"
        }
    }

    var renk: Color {
        switch self {
        case .kirmizi: Color(hex: 0xE0453A)
        case .yesil: Color(hex: 0x34A853)
        case .sari: Color(hex: 0xF2B705)
        }
    }
}

/// Ayet işaretleri (renk, favori) ve günlük okuma süreleri; UserDefaults'ta tutulur.
@Observable
final class Kayit {
    static let ortak = Kayit()

    private(set) var renkler: [String: AyetRengi] = [:]
    private(set) var favoriler: Set<String> = []
    /// gün (yyyy-MM-dd) -> sûre no -> saniye
    private(set) var sureler: [String: [String: Double]] = [:]

    /// Tek başına uygulamada standart ayarlar; Bağ'ın içinde diğer modüllerle karışmasın diye ayrı dosya.
    static let depo = UserDefaults(suiteName: Bundle.main.bundleIdentifier == "com.ozden.kelimemeal" ? nil : "bag.meal")!

    @ObservationIgnored private let d = Kayit.depo

    private init() {
        if let r = d.dictionary(forKey: "renkler") as? [String: String] {
            renkler = r.compactMapValues(AyetRengi.init(rawValue:))
        }
        favoriler = Set(d.stringArray(forKey: "favoriler") ?? [])
        if let v = d.data(forKey: "sureler"),
           let s = try? JSONDecoder().decode([String: [String: Double]].self, from: v) {
            sureler = s
        }
    }

    static func anahtar(_ sure: Int, _ ayet: Int) -> String { "\(sure):\(ayet)" }

    /// "2:255" -> (2, 255)
    static func coz(_ k: String) -> (sure: Int, ayet: Int)? {
        let p = k.split(separator: ":").compactMap { Int($0) }
        return p.count == 2 ? (p[0], p[1]) : nil
    }

    func renk(_ sure: Int, _ ayet: Int) -> AyetRengi? { renkler[Self.anahtar(sure, ayet)] }

    /// Aynı renge yeniden dokununca renk kalkar.
    func renkSec(_ r: AyetRengi, _ sure: Int, _ ayet: Int) {
        let k = Self.anahtar(sure, ayet)
        renkler[k] = renkler[k] == r ? nil : r
        d.set(renkler.mapValues(\.rawValue), forKey: "renkler")
    }

    func favoriMi(_ sure: Int, _ ayet: Int) -> Bool { favoriler.contains(Self.anahtar(sure, ayet)) }

    func favoriDegistir(_ sure: Int, _ ayet: Int) {
        let k = Self.anahtar(sure, ayet)
        if favoriler.contains(k) { favoriler.remove(k) } else { favoriler.insert(k) }
        d.set(Array(favoriler), forKey: "favoriler")
    }

    func ekle(_ saniye: Double, sure: Int) {
        guard saniye > 0 else { return }
        sureler[Self.gun(Date()), default: [:]][String(sure), default: 0] += saniye
        if let v = try? JSONEncoder().encode(sureler) { d.set(v, forKey: "sureler") }
    }

    static func gun(_ tarih: Date) -> String { gunBicimi.string(from: tarih) }

    private static let gunBicimi: DateFormatter = {
        let f = DateFormatter()
        f.locale = Locale(identifier: "en_US_POSIX")
        f.dateFormat = "yyyy-MM-dd"
        return f
    }()
}

/// Okuma süresini sayar. Son dokunuştan sonraki ilk dakika sayılır; ekran açık unutulursa gerisi sayılmaz.
final class Sayac {
    private var sonTik = Date()

    func sifirla() {
        sonTik = Date()
        DokunusIzleyici.son = sonTik
    }

    func tik(sure: Int) {
        let simdi = Date()
        let bitis = min(simdi, DokunusIzleyici.son.addingTimeInterval(60))
        Kayit.ortak.ekle(bitis.timeIntervalSince(sonTik), sure: sure)
        sonTik = simdi
    }
}

/// Penceredeki her dokunuşun zamanını not eder; dokunuşları engellemez.
final class DokunusIzleyici: UIGestureRecognizer {
    static var son = Date()
    private static var kuruldu = false

    override func touchesBegan(_ touches: Set<UITouch>, with event: UIEvent) {
        Self.son = Date()
        state = .failed
    }

    static func kur() {
        guard !kuruldu, let pencere = UIApplication.shared.connectedScenes
            .compactMap({ ($0 as? UIWindowScene)?.keyWindow }).first else { return }
        let g = DokunusIzleyici()
        g.cancelsTouchesInView = false
        g.delaysTouchesBegan = false
        g.delaysTouchesEnded = false
        pencere.addGestureRecognizer(g)
        kuruldu = true
    }
}

func sureYazisi(_ saniye: Double) -> String {
    let s = Int(saniye)
    if s < 60 { return "\(s) sn" }
    if s < 3600 { return "\(s / 60) dk" }
    return "\(s / 3600) sa \((s % 3600) / 60) dk"
}
