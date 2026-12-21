# Kartenregister und Landeskarte 1:25'000 (Stand 21.11.2026)

Briefing, Missionsplaner und Taktikkarte (Tablet) zeigen statt des Luftbilds die **swisstopo-Landeskarte 1:25'000** (Pixelkarte PK25). Gilt für beide Karten (Geisshöfe und Brückenkopf). Jede Mission gehört zu einer Karte; der Missionsstart lädt das passende Level.

## Entscheid
- Christian will in der Planung die Original-Landeskarte 1:25'000, kein Satellitenbild. Das Luftbild bleibt nur als Bodentextur des Geländes (Entwicklungsansicht).
- Quelle: swisstopo WMS, Layer `ch.swisstopo.pixelkarte-farbe-pk25.noscale`, EPSG:2056. Freie Geodaten (OGD), Quellenangabe «© swisstopo» steht in der Kartenlegende.

## Kartenbilder
- Abruf genau auf den Kartenausschnitt (Norden oben):
  - Geisshöfe: BBOX E 2'669'000–2'670'000 / N 1'242'000–1'243'000, 2048 × 2048 px → `T_Geisshof_Karte`.
  - Brückenkopf: BBOX E 2'668'000–2'672'500 / N 1'240'500–1'242'500, 4500 × 2000 px (1 m/px) → `T_Brueckenkopf_Karte`.
- URL-Muster: `https://wms.geo.admin.ch/?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap&LAYERS=<Layer>&STYLES=&CRS=EPSG:2056&BBOX=minE,minN,maxE,maxN&WIDTH=..&HEIGHT=..&FORMAT=image/png`.
- Dateien: `Gelaende/export/unreal/_karten/` (`lk25_*_rgb.png`, Vorschauen). Import: `Gelaende/scripts/300_karten_import.py` nach `/Game/Sakura/World/Textures/`, als UI-Textur (ohne Mips, TEXTUREGROUP_UI, unkomprimiert). Speicher Brückenkopf ca. 36 MB — für das iPad später evtl. komprimieren oder kacheln.

## Code: `SakuraMaps.h/.cpp` (neu)
- `FSakuraMapDef`: Schlüssel (`karte`-Feld), Titel, Level, Textur, NW-Ecke und Grösse in Welt-cm, Vorgabe-Starts für neue Missionen, Menü-Kamera.
  - `geisshof_1km` → `/Game/Geisshöfe`, Ursprung −175000/−75000, 100000 × 100000.
  - `brueckenkopf` → `/Game/Brueckenkopf`, Ursprung −275000/−25000, 450000 × 200000, Menü-Kamera (3000/87500/−9300, Blick 162°/−9°).
- `FSakuraMapView`: quadratischer Ausschnitt (Ursprung, Kantenlänge, Brush mit UV-Region). `ToMap`, `ToWorld`, `Px`, Raster auf runden LV95-Koordinaten (100 m bis 1,5 km Kantenlänge, sonst 500 m), `Pan`, `Zoom`.
- `SakuraMaps::MissionView(Mission)`: kleine quadratische Karte (Geisshöfe) ganz; grosse Karte (Brückenkopf) als Ausschnitt um Zone, Starts und Wegpunkte (mind. 1 km, höchstens Kartenhöhe 2 km). Das Tablet nimmt zusätzlich die Positionen des eigenen Squads dazu.
- Neue Karte hinzufügen = ein Eintrag in `SakuraMaps::All()` + Kartenbild importieren.

## Was umgestellt wurde
- `FSakuraMission::MapKey`: wird aus `karte` gelesen und wieder geschrieben (vorher wurde immer `geisshof_1km` geschrieben und das Feld nie gelesen).
- `StartMission`: lädt das Level der Karte der Mission (`SakuraMaps::Find(MapKey).Level`) statt des aktuellen Levels. Geprüft: aus dem Brückenkopf-Level «Geisshof halten» gestartet → Level Geisshöfe.
- Briefing (`SakuraScreens.cpp`), Planer (`SakuraPlanner.cpp`), Tablet (`SakuraTablet.cpp`): zeichnen über `FSakuraMapView`; die festen `MapOriginX/Y`, `MapWorldSize` in `SakuraPlayerController.h` werden nicht mehr benutzt (stehen noch drin).
- Planer: neue Zeile unten «Karte: <Name>» (wechselt die Karte und legt eine neue Mission dort an) und bei grossen Karten Ausschnitt-Knöpfe `−  +  W  O  N  S`.
- Legende/Massstab liegen auf dunklem Balken, weil die Landeskarte hell ist; Raster in dunkler Linie.
- Hauptmenü: fester Kamerablick je Karte (Brückenkopf), sonst fällt die Kamera-Figur zu Boden.
- Sicherung vor der Änderung: `_sicherung/Source_2026-11-21_vor_Kartenregister/`.

## Geprüft in PIE (21.11.)
- Briefing Brückenkopf und Geisshof: Landeskarte, Zone, eigener Start, Gegner an der richtigen Stelle.
- Tablet auf beiden Karten; Planer auf Brückenkopf inkl. Zoom.
- Nicht geprüft: iPad-Build (beide Level und die neuen Texturen müssen in den Cook), Speichern einer neuen Brückenkopf-Mission aus dem Planer.

## Offen
- `IsWaterAt` im Planer tastet das geladene Level ab — wer im Geisshof-Level eine Brückenkopf-Mission plant, bekommt keine Wasserwarnung.
- Marken und Namen auf der hellen Karte sind teils schwer lesbar (helle Schrift); Abdunklung über den Tint greift offenbar nicht.
- Ganze Brückenkopf-Karte im Planer geht nur bis 2 km Kantenlänge (quadratischer Ausschnitt), der Rest per Verschieben.
- In der Projektdatei: beide Karten in «Maps to cook» aufnehmen (iPad).
