# DAZ UltraScenery: Analyse für Sakura (29.11.2026)

Ordner `~/Downloads/Landscape`, 5 Produkte, 406 MB. UltraScenery ist ein Landschaftsgenerator für DAZ Studio (Plugin `.dse` von HowieFarkes). Die Pakete sind grösstenteils Regeln, Höhenkarten und Masken für diesen Generator, nicht fertige Spiel-Assets.

| Produkt (SKU) | Inhalt | Interactive License |
|---|---|---|
| Realistic Landscape System (67835) | Plugin, 7 Bäume + 3 Proxys, 7 Graspatches, 5 Margeriten, Steine, Kiesel, Laub, Stamm, 8 Ökologien, Bodentexturen (Erde, Wiese, Laub, Kiesel, 2K) | **nein** (nur 3D-Druck $1.99) |
| Ecologies Volume 1 (69639) | 12 Eichen + Proxys, 3 Schilf, Laub, 12 Eichen-Ökologien | **nein** (nur 3D-Druck $1.99) |
| Landscape Features Volume 1 (69755) | 11 Höhenkarten mit Masken (Küste, Insel, See, Hochland), 2 Bootsstege, 2 Palisaden | **ja, $50** |
| Water Pack (72051) | 12 Wasser-Voreinstellungen (nur JSON-Shaderwerte, keine Geometrie) | nicht geprüft, ohne Nutzen für UE |
| Features Volume 3 (80762) | 15 Höhenkarten (Waterways, Streams, Wetlands), Holzbrücke, 7 Stege, Treppe, 2 Plattformen, Reifen, Schild | **ja, $35** |

## Bäume und Gras: nicht verwendbar
- Ohne Interactive License nicht im Spiel erlaubt.
- Zu schwer: Eichen 63'000–368'000 Dreiecke, Bäume 01–03 87'000–117'000. Die Proxys (68–104 Dreiecke) sind nur Vorschau-Kreuze für DAZ.
- Sakura hat schon eigene Vegetation (`SM_Laub1-3`, `SM_Tanne1-2`, `SM_Busch`, `SM_Schilf`).

## Wasser und Features: nicht nötig
Die Features sind 512²-Höhenkarten und Masken für ausgedachtes Gelände. Sakura nimmt das Gelände von swisstopo. Die Wasser-Presets sind Iray-Shaderwerte.

## Brauchbar (nach Lizenzkauf)
| Objekt | Dreiecke | Eignung |
|---|---|---|
| USC Bridge 01 (Holzbrücke) | 7'576 | gut: Fussgängerbrücke über Bach oder Graben |
| USC Boardwalk 01–04, End 01–02 | 500–2'600 | gut: Stege am Reussufer und im Moor |
| usc Boardwalk 05–07, Steps 01 | 1'560–5'340 | gut |
| usc Platform 01 / 02 | 21'828 | Badeplattform oder Bootssteg, reduzieren |
| TA Dock 01 / 02 | 10'492 / 21'368 | Bootsstege, reduzieren |
| usc Tyre / Tyres | 2'448 / 44'064 | Einzelreifen ok, Stapel zu schwer |
| usc Sign 01 | 452 | Holzschild, 6 Beschriftungen |
| TA Palisade innen / aussen | 54'964 / 81'718 | Holzpalisade (Festung), passt nicht ins Setting |

Texturen: Holz 2048² mit Normal und Rauheit, PBR-tauglich.

Ablauf wie beim Blackhawk: Geometrie (`.dsf`, JSON) direkt in Blender einlesen (Parser für `vertices`/`polylist`/`uvs` ist einfach), Massstab cm → m, LODs, FBX, Commandlet-Import.
