# Strassenlampen bei Nacht und Geisshof-Detaillierung (Stand 2026-11-23, abends)

## Strassenlampen (beide Karten)
- `ASakuraSky::ApplyStreetLights` (C++, `SakuraSky.cpp`): sucht alle Instanzen von `SM_UM_Laterne`, setzt am Leuchtglas (`UM_lampe`, Regler `Leuchten`) eine dynamische Materialinstanz und legt einen Pool von 24 Spotlights an (nach unten, Kegel 38°/68°, Reichweite 26 m, warmweiss). Alle 0,4 s wandern die Lichter zu den 24 Laternen, die der Kamera am nächsten sind; die 4 nächsten werfen Schatten.
- Werte: Nacht Glas 220 / Licht 260 cd, Abend Glas 90 / Licht 160 cd, Morgen/Mittag Glas 0,3, kein Licht.
- Nacht-Belichtung von −1,5 auf −2,3 Blenden, damit die Lichtkegel sichtbar werden.
- `373_lampe_material.py`: `UM_lampe` mit Skalar-Parameter `Leuchten`, zweiseitig (die Glasfläche zeigte nach oben und war von unten unsichtbar).
- Geprüft im Spiel: Lichtkegel auf Strasse und Trottoir, leuchtende Köpfe (Fotos `lampen_bogen2.jpg`).
- Sicherung: `_sicherung/Source_2026-11-23_vor_Lampen`.
- Offen: auf dem iPad nicht gemessen (24 dynamische Lichter evtl. zu viel → `LampLightCount` senken). Keine Fensterbeleuchtung.

## Eine Pipeline für beide Karten: `scripts/karte.py`
- Umgebungsvariable `SAKURA_KARTE=bk` (Vorgabe) oder `gh`; im UE-Stapel über `"karte": "gh"` in `job.json` (`ue_job.py` setzt die Variable).
- Enthält Raster, NW-Ecke, Kacheln (bk 9×4, gh 2×2), Pfade, UE-Ordner, Level, Planungsdateien, Luftbild.
- Umgestellt: 310, 311, 312, 322 (terr), 323, 324, 330, 331, 353, 360, 361, 362, 368, 369; neu 374 (Gras ins Level), 375 (Geisshof aufräumen).
- Regressionstest: Brückenkopf-Ausgaben (strassen/markierung/umgebung/gras/Gebäudeplan) nach dem Umbau byte-gleich (md5).
- Sicherung der Skripte vorher: `_sicherung/scripts_2026-11-23_vor_karte`.

## Geisshöfe (Level `/Game/Geisshöfe`)
- Daten: `export/unreal/_geisshof/` (Heightmap und Wassermaske aus `_test_geisshof`, Luftbild 4096², beruhigtes Luftbild).
- Gebäude: 16 OSM-Umrisse (`raw/gebaeude/osm_gh.json`, © OSM, ODbL). Kein Street View am Geisshof (Privatstrasse) → Aussehen von Hand nach Luftbild in `330` (`GH_HAND`): alles Satteldach, Wohnhäuser verputzt mit grünen Läden, Scheunen aus Holz, eine mit Blechdach (Solar), Schützenhaus Hermetschwil. 9 begehbar mit Türen. Assets `/Game/Sakura/World/Geisshof/Gebaeude`.
- Strassen: 50 Linien, 7,2 km (Asphalt/Kies), keine Markierungen (keine Hauptstrasse im Ausschnitt).
- Umgebung: Vorplätze, Zufahrten, Thuja/Latten/Maschendraht, Gartenhäuser, Holzbeigen, Bänke, Hydranten, Strommasten, 7 Hoflampen (im Weiler nur nahe Wohnhäusern, ≥ 45 m Abstand), 24 Garten-/OSM-Bäume, Sträucher, 15'456 Grasbüschel.
- Boden: neues Material `M_GeisshoefeBoden` (beruhigtes Luftbild + Detailtextur, matt) auf dem Landscape. `M_GeisshofVorschau` mit Nass-Masken bleibt als Asset erhalten.
- Entfernt: `Welt_Haeuser` (13 Platzhalter) und `Welt_Strassen` (Quader).
- Testmission `gh_test_haus.json`; Fotos `gh_bogen1.jpg`.

## Offen
- Vielzweckbau (30 m) wirkt mit Fenstern über die ganze Länge wie ein Wohnblock; Tenn-/Stallteil fehlt.
- Neue Gebäudekachel `SM_GH_Geb_K_0_1` ist das Schützenhaus im Süden.
