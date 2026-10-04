#!/bin/bash
# Derler, "Akşam"a yükler ve çalıştırır. Ekrana yalnız ilk hatayı basar.
set -o pipefail
cd "$(dirname "$0")"
CIHAZ="${CIHAZ:-Akşam}"
{ [ ! -d KelimeMeal.xcodeproj ] || [ project.yml -nt KelimeMeal.xcodeproj/project.pbxproj ]; } && xcodegen -q; mkdir -p build
KIMLIK=$(xcrun devicectl list devices 2>/dev/null | awk -v a="$CIHAZ" '$1==a {print $3}')
[ -z "$KIMLIK" ] && { echo "Cihaz bulunamadı: $CIHAZ"; exit 1; }
xcodebuild -project KelimeMeal.xcodeproj -scheme KelimeMeal -destination "id=$KIMLIK" -derivedDataPath build \
  -allowProvisioningUpdates build > build/son.log 2>&1 || { grep -m1 "error:" build/son.log || tail -5 build/son.log; exit 1; }
APP=build/Build/Products/Debug-iphoneos/KelimeMeal.app
xcrun devicectl device install app --device "$KIMLIK" "$APP" >/dev/null && \
xcrun devicectl device process launch --device "$KIMLIK" com.ozden.kelimemeal >/dev/null && echo "Akşam'da çalışıyor."
