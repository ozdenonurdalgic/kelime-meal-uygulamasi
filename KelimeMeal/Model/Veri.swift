import Foundation

struct Sure: Codable, Identifiable, Hashable {
    let no: Int
    let ad: String
    let ayetler: [Ayet]
    var id: Int { no }
}

struct Ayet: Codable, Identifiable, Hashable {
    let no: Int
    let arapca: String
    let okunus: String
    let meal: String
    let kelimeler: [Kelime]
    var id: Int { no }
}

struct Kelime: Codable, Hashable {
    let arapca: String
    let okunus: String
    /// Bu ayette kastedilen anlam; ilk satır hep görünür.
    let anlamlar: [String]
    /// Aynı anlamın başka söylenişleri.
    let yakinAnlamlar: [String]
    /// Bu ayette kastedilmeyen ya da ihtimal olan anlamlar, kıraat farkları.
    let farkliAnlamlar: [String]
    let kok: String?
    let kokAnlamlari: [String]
    let not: String?

    var acilirMi: Bool {
        anlamlar.count > 1 || !yakinAnlamlar.isEmpty || !farkliAnlamlar.isEmpty || kok != nil || not != nil
    }
}

enum Veri {
    static let sureler: [Sure] = {
        guard let url = Bundle(for: Kayit.self).url(forResource: "sureler", withExtension: "json"),
              let data = try? Data(contentsOf: url),
              let s = try? JSONDecoder().decode([Sure].self, from: data) else { return [] }
        return s
    }()
}
