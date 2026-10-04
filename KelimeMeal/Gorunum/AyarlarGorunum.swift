import SwiftUI

struct AyarlarGorunum: View {
    @AppStorage("tema") private var tema: Tema = .sistem
    @AppStorage("arapcaFont") private var font: ArapcaFont = .hafs
    @AppStorage("arapcaBoyut") private var carpan = 1.0
    @Environment(\.dismiss) private var kapat

    private let ornek = "بِسۡمِ ٱللَّهِ ٱلرَّحۡمَٰنِ ٱلرَّحِيمِ"

    var body: some View {
        NavigationStack {
            Form {
                Section("Tema") {
                    LazyVGrid(columns: [GridItem(.adaptive(minimum: 88), spacing: 10)], spacing: 10) {
                        ForEach(Tema.allCases) { t in
                            Button { tema = t } label: { TemaKutusu(tema: t, secili: tema == t) }
                                .buttonStyle(.plain)
                        }
                    }
                    .padding(.vertical, 6)
                }
                Section("Arapça yazı") {
                    ForEach(ArapcaFont.allCases) { f in
                        Button { font = f } label: {
                            HStack {
                                VStack(alignment: .leading, spacing: 2) {
                                    Text(f.ad).font(.footnote).foregroundStyle(.secondary)
                                    Text(f.metin(ornek)).font(f.font(22))
                                        .frame(maxWidth: .infinity, alignment: .trailing)
                                        .environment(\.layoutDirection, .rightToLeft)
                                }
                                Image(systemName: "checkmark").opacity(font == f ? 1 : 0)
                            }
                        }
                        .tint(.primary)
                    }
                }
                Section("Arapça boyutu") {
                    Slider(value: $carpan, in: 0.8...1.6, step: 0.1) {
                        Text("Boyut")
                    } minimumValueLabel: { Text("A").font(.caption) } maximumValueLabel: { Text("A").font(.title3) }
                    ArapcaYazi(metin: "ٱلۡحَمۡدُ لِلَّهِ", boyut: 30).frame(maxWidth: .infinity)
                }
            }
            .navigationTitle("Görünüm")
            .navigationBarTitleDisplayMode(.inline)
            .toolbar { ToolbarItem(placement: .confirmationAction) { Button("Tamam") { kapat() } } }
            .temaArkaPlani(tema)
        }
        .preferredColorScheme(tema.renkSemasi)
    }
}

/// Temanın küçük önizlemesi: arka plan, yazı ve vurgu rengi.
private struct TemaKutusu: View {
    let tema: Tema
    let secili: Bool

    var body: some View {
        let p = tema.palet
        VStack(spacing: 4) {
            HStack(spacing: 4) {
                Text("Aa").font(.headline)
                Circle().fill(p?.vurgu ?? .accentColor).frame(width: 7, height: 7)
            }
            .foregroundStyle(p?.yazi ?? .primary)
            .frame(maxWidth: .infinity, minHeight: 44)
            .background(p?.arka ?? Color(.systemBackground), in: .rect(cornerRadius: 10))
            .environment(\.colorScheme, tema == .koyu ? .dark : tema == .acik ? .light : colorScheme)
            .overlay(RoundedRectangle(cornerRadius: 10).stroke(secili ? Color.accentColor : .secondary.opacity(0.3),
                                                               lineWidth: secili ? 2.5 : 1))
            Text(tema.ad).font(.caption2).lineLimit(1).minimumScaleFactor(0.8)
        }
    }

    @Environment(\.colorScheme) private var colorScheme
}
