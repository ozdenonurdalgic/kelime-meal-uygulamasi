import SwiftUI

/// Günlük okuma süreleri ve işaretli ayetler. Ayete dokununca oraya gidilir.
struct IstatistikGorunum: View {
    let ac: (_ sure: Int, _ ayet: Int) -> Void
    @AppStorage("tema") private var tema: Tema = .sistem
    @Environment(\.dismiss) private var kapat

    var body: some View {
        let kayit = Kayit.ortak
        let bugun = kayit.sureler[Kayit.gun(Date())] ?? [:]
        let tumu = kayit.sureler.values.reduce(into: [String: Double]()) { t, g in
            for (s, sn) in g { t[s, default: 0] += sn }
        }
        let gunler = sonGunler(7)
        let enCok = max(gunler.map(\.sn).max() ?? 0, 1)

        NavigationStack {
            List {
                Section("Bugün") {
                    satir("Toplam", bugun.values.reduce(0, +), kalin: true)
                    ForEach(sirali(bugun), id: \.0) { satir(sureAdi($0.0), $0.1) }
                }
                Section("Son 7 gün") {
                    ForEach(gunler, id: \.ad) { g in
                        HStack {
                            Text(g.ad).frame(width: 44, alignment: .leading)
                            ProgressView(value: g.sn / enCok)
                            Text(sureYazisi(g.sn))
                                .font(.footnote.monospacedDigit())
                                .foregroundStyle(.secondary)
                                .frame(width: 72, alignment: .trailing)
                        }
                    }
                }
                if !tumu.isEmpty {
                    Section("Tüm zamanlar") {
                        satir("Toplam", tumu.values.reduce(0, +), kalin: true)
                        ForEach(sirali(tumu), id: \.0) { satir(sureAdi($0.0), $0.1) }
                    }
                }
                isaretBolumu(Text("Favoriler"), kayit.favoriler)
                ForEach(AyetRengi.allCases) { r in
                    isaretBolumu(
                        Text("\(Image(systemName: "circle.fill"))").foregroundStyle(r.renk) + Text(" " + r.ad),
                        Set(kayit.renkler.filter { $0.value == r }.keys))
                }
            }
            .navigationTitle("İstatistik")
            .navigationBarTitleDisplayMode(.inline)
            .toolbar { ToolbarItem(placement: .confirmationAction) { Button("Tamam") { kapat() } } }
            .temaArkaPlani(tema)
        }
        .preferredColorScheme(tema.renkSemasi)
    }

    @ViewBuilder
    private func isaretBolumu(_ baslik: Text, _ anahtarlar: Set<String>) -> some View {
        let liste = anahtarlar.compactMap(Kayit.coz).sorted { ($0.sure, $0.ayet) < ($1.sure, $1.ayet) }
        if !liste.isEmpty {
            Section {
                ForEach(liste, id: \.ayet.self) { k in
                    Button { ac(k.sure, k.ayet) } label: {
                        VStack(alignment: .leading, spacing: 2) {
                            Text("\(sureAdi(String(k.sure))) \(k.ayet)")
                            if let meal = mealBasi(k.sure, k.ayet) {
                                Text(meal).font(.footnote).foregroundStyle(.secondary).lineLimit(1)
                            }
                        }
                    }
                    .tint(.primary)
                }
            } header: { baslik }
        }
    }

    private func satir(_ ad: String, _ sn: Double, kalin: Bool = false) -> some View {
        HStack {
            Text(ad).fontWeight(kalin ? .semibold : .regular)
            Spacer()
            Text(sureYazisi(sn)).font(.body.monospacedDigit()).foregroundStyle(.secondary)
        }
    }

    private func sirali(_ d: [String: Double]) -> [(String, Double)] {
        d.sorted { $0.value > $1.value }.map { ($0.key, $0.value) }
    }

    private func sureAdi(_ no: String) -> String {
        Veri.sureler.first { String($0.no) == no }?.ad ?? no
    }

    private func mealBasi(_ sure: Int, _ ayet: Int) -> String? {
        Veri.sureler.first { $0.no == sure }?.ayetler.first { $0.no == ayet }?.meal
    }

    private func sonGunler(_ n: Int) -> [(ad: String, sn: Double)] {
        let tk = Calendar.current
        let bicim = DateFormatter()
        bicim.locale = Locale(identifier: "tr_TR")
        bicim.dateFormat = "EEE"
        return (0..<n).reversed().compactMap { geri in
            guard let t = tk.date(byAdding: .day, value: -geri, to: Date()) else { return nil }
            let sn = Kayit.ortak.sureler[Kayit.gun(t)]?.values.reduce(0, +) ?? 0
            return (geri == 0 ? "Bugün" : bicim.string(from: t), sn)
        }
    }
}
