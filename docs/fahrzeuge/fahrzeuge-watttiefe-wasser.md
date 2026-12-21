# Fahrzeuge: Piranha fuhr über das Wasser (behoben 01.12.2026, 18:45)

Meldung von Christian (01.12., 18:22): «Piranha fährt noch über's Wasser.»

## Ursache
- Die Räder suchen den Boden mit einem Strahl nach unten auf Objekte vom Typ `WorldStatic` (`ASakuraVehicle::GroundAt`).
- Die Wasserfläche (`SM_BK_Wasser`, Profil `Wasser`) ist auch `WorldStatic`. Ihre Kollision ist «komplex als einfach». Der Strahl traf darum den Wasserspiegel und nahm ihn als Boden.
- Folge: Das Fahrzeug fuhr auf dem Wasserspiegel. Die Watttiefe (`WaterDepthAt`) mass 0 cm, die Sperre «tiefes Wasser» griff nie.
- Betroffen waren alle Radfahrzeuge (Eagle und Piranha), nicht nur der Piranha.

## Messung (Brückenkopf, Raster 10 m, 3 × 3 km)
- 4'181 Wasserpunkte. Davon waren 3'446 (82 %) befahrbar, obwohl das Wasser tiefer ist als die Watttiefe. Grund bei allen: Treffer auf die Wasserfläche.
- 735 Punkte bleiben befahrbar: Ufer und flache Stellen bis 1,0 m (echte Furt).

## Änderung
- `SakuraVehicle.cpp`, `GroundAt`: Treffer auf ein Bauteil, das den Kanal `Wasser` (`ECC_GameTraceChannel2`) blockiert, zählen nicht als Boden. Der Strahl sucht darunter weiter (höchstens 4 Mal).
- Sonst nichts geändert. Watttiefe: Eagle 80 cm, Piranha 100 cm. Tieferes Wasser wirkt wie eine Wand (Tempo 0).
- Der Helikopter nutzt `WaterDepthAt` mit dem gleichen Boden und misst jetzt auch richtig.

## Test
- Mission `bk_test_pinz_wasser` (Start −2000 / 88500, Blick West), Skript `Gelaende/scripts/test_wasser.sh`.
- Vorher: Der Piranha fährt über die Reuss bis ans andere Ufer (x −15'569). Foto `x_wasser_alt`.
- Nachher: Er rollt die Böschung hinunter und hält im flachen Wasser am Ufer (x −4'762). Foto `x_wasser_neu`.

## Offen
- Nur Brückenkopf geprüft. Geisshöfe und Reusstal nutzen den gleichen Code, sind aber nicht einzeln getestet.
- Die Sperre prüft die Fahrzeugmitte, 60 cm voraus. An steilen Ufern steht der Bug schon im tieferen Wasser.
- KI-Fahrer: Sie halten am Wasser an, melden «kommt nicht voran» und planen neu. Ein Umweg über die Brücke wurde nicht geprüft.
