import SwiftUI

/// Üstte Arapça kelime, altında bağlamdaki anlam; dokununca bütün anlamlar ve kök alt alta açılır.
struct KelimeSutunu: View {
    let kelime: Kelime
    let acik: Bool

    var body: some View {
        VStack(spacing: 4) {
            ArapcaYazi(metin: kelime.arapca, boyut: 30)
            Text(kelime.okunus)
                .font(.caption2).italic()
                .foregroundStyle(.secondary)
                .padding(.bottom, 2)

            ForEach(acik ? kelime.anlamlar : Array(kelime.anlamlar.prefix(1)), id: \.self) {
                Text($0).font(.subheadline.weight(acik ? .semibold : .light))
            }

            if acik {
                VStack(spacing: 3) {
                    bolum("yakın anlam", kelime.yakinAnlamlar, renk: .secondary)
                    bolum("başka anlamı", kelime.farkliAnlamlar, renk: .orange)
                    if let kok = kelime.kok {
                        Divider().padding(.vertical, 4)
                        baslik("kök", renk: .secondary)
                        ArapcaYazi(metin: kok, boyut: 20)
                        ForEach(kelime.kokAnlamlari, id: \.self) {
                            Text($0).font(.footnote).foregroundStyle(.secondary)
                        }
                    }
                    if let not = kelime.not {
                        Text(not).font(.caption).italic().foregroundStyle(.secondary).padding(.top, 6)
                    }
                }
                .transition(.opacity.combined(with: .move(edge: .top)))
            } else if kelime.acilirMi {
                Circle().fill(.secondary.opacity(0.5)).frame(width: 4, height: 4)
            }
        }
        .multilineTextAlignment(.center)
        .fixedSize(horizontal: false, vertical: true)
        .padding(.horizontal, 8)
        .padding(.vertical, 8)
        .background(acik ? Color.secondary.opacity(0.08) : .clear, in: .rect(cornerRadius: 12))
        .contentShape(.rect)
    }

    @ViewBuilder
    private func bolum(_ ad: String, _ satirlar: [String], renk: Color) -> some View {
        if !satirlar.isEmpty {
            baslik(ad, renk: renk)
            ForEach(satirlar, id: \.self) {
                Text($0).font(.footnote).foregroundStyle(renk)
            }
        }
    }

    private func baslik(_ ad: String, renk: Color) -> some View {
        Text(ad).font(.caption2.smallCaps()).foregroundStyle(renk.opacity(0.8)).padding(.top, 6)
    }
}
