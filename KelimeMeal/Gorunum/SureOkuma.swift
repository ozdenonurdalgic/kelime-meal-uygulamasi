import SwiftUI

/// Bir sûreyi ayet ayet gösterir; sağa/sola kaydırarak ayetler arasında geçilir.
/// Her sayfa iki bölge: üstte ayetin tamamı, altta kapatılabilen kelime kartları.
struct SureOkuma: View {
    let sure: Sure
    @State private var secili: Int
    @State private var sayac = Sayac()
    @AppStorage("tema") private var tema: Tema = .sistem
    @AppStorage("kartlarAcik") private var kartlarAcik = true
    @Environment(\.scenePhase) private var evre
    private let saat = Timer.publish(every: 5, on: .main, in: .common).autoconnect()

    init(sure: Sure) {
        self.sure = sure
        _secili = State(initialValue: min(max(Konum.ayet(sure.no), 1), sure.ayetler.count))
    }

    var body: some View {
        VStack(spacing: 0) {
            ProgressView(value: Double(secili), total: Double(sure.ayetler.count))
                .tint(.secondary)
                .padding(.horizontal)

            TabView(selection: $secili) {
                ForEach(sure.ayetler) { ayet in
                    AyetSayfasi(sure: sure.no, ayet: ayet, kartlarAcik: $kartlarAcik).tag(ayet.no)
                }
            }
            .tabViewStyle(.page(indexDisplayMode: .never))
        }
        .navigationTitle(sure.ad)
        .navigationBarTitleDisplayMode(.inline)
        .toolbar {
            ToolbarItem(placement: .topBarTrailing) {
                Text("\(secili) / \(sure.ayetler.count)")
                    .font(.footnote.monospacedDigit())
                    .foregroundStyle(.secondary)
            }
        }
        .sensoryFeedback(.selection, trigger: secili)
        .onChange(of: secili) { Konum.kaydet(sure.no, secili) }
        .onAppear { DokunusIzleyici.kur(); sayac.sifirla() }
        .onDisappear { sayac.tik(sure: sure.no) }
        .onReceive(saat) { _ in if evre == .active { sayac.tik(sure: sure.no) } }
        .onChange(of: evre) { _, yeni in
            if yeni == .active { sayac.sifirla() } else { sayac.tik(sure: sure.no) }
        }
        .temaArkaPlani(tema)
    }
}

struct AyetSayfasi: View {
    let sure: Int
    let ayet: Ayet
    @Binding var kartlarAcik: Bool
    @State private var acik: Set<Int> = []

    var body: some View {
        VStack(spacing: 0) {
            TamAyet(ayet: ayet, genis: !kartlarAcik)
            AyetCubugu(sure: sure, ayet: ayet.no, kartlarAcik: $kartlarAcik)
            if kartlarAcik {
                ScrollView {
                    AkisDuzeni(yatay: 10, dikey: 20) {
                        ForEach(Array(ayet.kelimeler.enumerated()), id: \.offset) { i, kelime in
                            KelimeSutunu(kelime: kelime, acik: acik.contains(i))
                                .onTapGesture {
                                    guard kelime.acilirMi else { return }
                                    withAnimation(.snappy(duration: 0.25)) {
                                        if acik.contains(i) { acik.remove(i) } else { acik.insert(i) }
                                    }
                                }
                        }
                    }
                    .padding(.horizontal, 16)
                    .padding(.vertical, 24)
                }
                .transition(.opacity)
            }
        }
    }
}

/// Ayetin tamamı, okunuşu ve meali. Kartlar açıkken sabit yükseklikte kayar; kapalıyken ekranı doldurur.
struct TamAyet: View {
    let ayet: Ayet
    let genis: Bool

    var body: some View {
        ScrollView {
            VStack(spacing: genis ? 16 : 6) {
                ArapcaYazi(metin: ayet.arapca, boyut: genis ? 30 : 21, olceklenir: genis)
                Text(ayet.okunus)
                    .font(.system(size: genis ? 18 : 15, design: .serif).italic())
                    .foregroundStyle(.secondary)
                Text(ayet.meal)
                    .font(.system(size: genis ? 21 : 17))
            }
            .multilineTextAlignment(.center)
            .frame(maxWidth: .infinity)
            .padding(.horizontal, 16)
            .padding(.vertical, genis ? 24 : 8)
        }
        .frame(height: genis ? nil : 192)
        .frame(maxHeight: genis ? .infinity : nil)
        .scrollIndicators(.hidden)
    }
}

/// Üst bölge ile kartlar arasındaki ince çubuk: renk kodu, favori, kartları aç/kapa.
struct AyetCubugu: View {
    let sure: Int
    let ayet: Int
    @Binding var kartlarAcik: Bool

    var body: some View {
        let kayit = Kayit.ortak
        let renk = kayit.renk(sure, ayet)
        let favori = kayit.favoriMi(sure, ayet)
        HStack(spacing: 4) {
            ForEach(AyetRengi.allCases) { r in
                Button { kayit.renkSec(r, sure, ayet) } label: {
                    Circle()
                        .fill(renk == r ? r.renk : .clear)
                        .overlay(Circle().stroke(r.renk.opacity(renk == r ? 1 : 0.55), lineWidth: 1.5))
                        .frame(width: 13, height: 13)
                        .frame(width: 30, height: 30)
                        .contentShape(.rect)
                }
                .accessibilityLabel(r.ad)
            }
            Button { kayit.favoriDegistir(sure, ayet) } label: {
                Image(systemName: favori ? "star.fill" : "star")
                    .foregroundStyle(favori ? AnyShapeStyle(.tint) : AnyShapeStyle(.secondary))
                    .frame(width: 30, height: 30)
                    .contentShape(.rect)
            }
            .accessibilityLabel("Favori")
            Spacer()
            Button {
                withAnimation(.snappy(duration: 0.3)) { kartlarAcik.toggle() }
            } label: {
                HStack(spacing: 4) {
                    Text("kelimeler")
                    Image(systemName: kartlarAcik ? "chevron.down" : "chevron.up")
                }
                .font(.caption)
                .foregroundStyle(.secondary)
                .frame(height: 30)
                .contentShape(.rect)
            }
        }
        .buttonStyle(.plain)
        .sensoryFeedback(.selection, trigger: renk)
        .sensoryFeedback(.selection, trigger: favori)
        .padding(.horizontal, 12)
        .overlay(alignment: .bottom) { if kartlarAcik { Divider().opacity(0.5) } }
    }
}
