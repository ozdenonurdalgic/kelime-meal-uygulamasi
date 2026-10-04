import SwiftUI

@main
struct KelimeMealApp: App {
    @AppStorage("tema") private var tema: Tema = .sistem

    init() { ArapcaFont.kaydet() }

    var body: some Scene {
        WindowGroup {
            SurelerGorunum().preferredColorScheme(tema.renkSemasi)
        }
    }
}
