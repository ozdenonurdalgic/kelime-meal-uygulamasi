import SwiftUI

/// Kelimeleri sağdan sola dizer, satır dolunca alta geçer. Satırdaki sütunlar üstten hizalanır.
struct AkisDuzeni: Layout {
    var yatay: CGFloat = 8
    var dikey: CGFloat = 12
    var enGenisSutun: CGFloat = 160

    func sizeThatFits(proposal: ProposedViewSize, subviews: Subviews, cache: inout ()) -> CGSize {
        let genislik = proposal.width ?? 360
        let satirlar = satirla(subviews, genislik: genislik)
        let yukseklik = satirlar.reduce(0) { $0 + $1.yukseklik } + dikey * CGFloat(max(satirlar.count - 1, 0))
        return CGSize(width: genislik, height: yukseklik)
    }

    func placeSubviews(in bounds: CGRect, proposal: ProposedViewSize, subviews: Subviews, cache: inout ()) {
        var y = bounds.minY
        for satir in satirla(subviews, genislik: bounds.width) {
            // Satırı ortala; ilk kelime en sağda.
            var x = bounds.maxX - (bounds.width - satir.genislik) / 2
            for (i, boyut) in zip(satir.indeksler, satir.boyutlar) {
                x -= boyut.width
                subviews[i].place(at: CGPoint(x: x, y: y), proposal: ProposedViewSize(boyut))
                x -= yatay
            }
            y += satir.yukseklik + dikey
        }
    }

    private struct Satir {
        var indeksler: [Int] = []
        var boyutlar: [CGSize] = []
        var genislik: CGFloat = 0
        var yukseklik: CGFloat = 0
    }

    private func satirla(_ subviews: Subviews, genislik: CGFloat) -> [Satir] {
        var satirlar: [Satir] = []
        var s = Satir()
        for i in subviews.indices {
            var boyut = subviews[i].sizeThatFits(.unspecified)
            if boyut.width > enGenisSutun {
                boyut = subviews[i].sizeThatFits(ProposedViewSize(width: enGenisSutun, height: nil))
            }
            boyut.width = max(boyut.width, 44)
            let ek = s.indeksler.isEmpty ? boyut.width : s.genislik + yatay + boyut.width
            if ek > genislik, !s.indeksler.isEmpty {
                satirlar.append(s)
                s = Satir()
            }
            s.genislik = s.indeksler.isEmpty ? boyut.width : s.genislik + yatay + boyut.width
            s.indeksler.append(i)
            s.boyutlar.append(boyut)
            s.yukseklik = max(s.yukseklik, boyut.height)
        }
        if !s.indeksler.isEmpty { satirlar.append(s) }
        return satirlar
    }
}
