import SwiftUI

struct SurelerGorunum: View {
    @AppStorage("tema") private var tema: Tema = .sistem
    /// Uygulama kapanırken açık olan sûre; açılışta oraya dönülür.
    @AppStorage("acikSure") private var acikSure = 0
    @State private var yol: [Int] = []
    @State private var ayarlar = false
    @State private var istatistik = false

    var body: some View {
        NavigationStack(path: $yol) {
            List(Veri.sureler) { sure in
                NavigationLink(value: sure.no) {
                    HStack {
                        Text("\(sure.no)")
                            .font(.footnote.monospacedDigit())
                            .foregroundStyle(.secondary)
                            .frame(width: 32, alignment: .leading)
                        Text(sure.ad).font(.body)
                        Spacer()
                        Text(konumYazisi(sure))
                            .font(.footnote.monospacedDigit())
                            .foregroundStyle(.secondary)
                    }
                }
                .listRowBackground(tema.arkaPlan)
            }
            .listStyle(.plain)
            .navigationTitle("Sûreler")
            .toolbar {
                ToolbarItem(placement: .topBarLeading) {
                    Button { istatistik = true } label: { Image(systemName: "chart.bar") }
                }
                ToolbarItem(placement: .topBarTrailing) {
                    Button { ayarlar = true } label: { Image(systemName: "textformat.size") }
                }
            }
            .navigationDestination(for: Int.self) { no in
                if let sure = Veri.sureler.first(where: { $0.no == no }) { SureOkuma(sure: sure) }
            }
            .temaArkaPlani(tema)
        }
        .sheet(isPresented: $ayarlar) { AyarlarGorunum() }
        .sheet(isPresented: $istatistik) {
            IstatistikGorunum { sure, ayet in
                Konum.kaydet(sure, ayet)
                istatistik = false
                yol = [sure]
            }
        }
        .onAppear {
            DokunusIzleyici.kur()
            if yol.isEmpty, acikSure > 0 { yol = [acikSure] }
        }
        .onChange(of: yol) { acikSure = yol.last ?? 0 }
    }

    private func konumYazisi(_ sure: Sure) -> String {
        let k = Konum.ayet(sure.no)
        return k > 1 ? "\(k) / \(sure.ayetler.count)" : "\(sure.ayetler.count) ayet"
    }
}
