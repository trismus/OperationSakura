# DAZ Fern Lake und Generator & Lighting Rig: Analyse für Sakura (30.11.2026)

Ordner `~/Downloads/FernLake`, 2 Produkte, ca. 950 MB. Der Ordner mischt beide Produkte: `Content/` im Hauptordner ist die DAZ-Studio-Installation von Fern Lake, die `IM000…`-Ordner sind die DIM-Pakete, `Blender_/C4D_/MAX_…` sind Zusatzformate des Lighting Rig.

| Produkt (SKU) | Inhalt | Interactive License |
|---|---|---|
| Fern Lake, Stonemason (29256) | Szene 32 × 33 m (Teich, Ufer, Farne), 19 Einzel-Props, 63 Texturen, OBJ-Paket | **ja, $50** |
| Generator and Lighting Rig, ForbiddenWhispers (46357) | Stromaggregat auf Anhänger, Lichtmast-Anhänger, Morphs, Licht-Materialien EIN/AUS | **ja, $35** |

## Fern Lake
Die Szene ist ein kleines Render-Diorama, kein Spielgelände. Die Szenen-Objekte (`fpsFerns01–07`, `fpsWeeds01–09`, `fpsGrass1–2`, `fpsTwigs`, `fpsRocks01`) sind fest verschmolzene Pflanzenteppiche mit 30'000–310'000 Dreiecken pro Stück, `fpsBackdrop` ist ein Bild-Hintergrund (5000 × 1505). Für Sakura nicht verwendbar; Gelände kommt von swisstopo.

Brauchbar sind die 19 Einzel-Props (Dreiecke aus `.dsf`, Grössen in m):

| Prop | Dreiecke | Grösse | Eignung |
|---|---|---|---|
| Rock 01–04 | 629–1'170 | 0,5–1,0 m | **gut**, direkt verwendbar (Ufer, Bachbett, Wald) |
| GrassWeed 01–06 | 104–1'374 | 0,3–1,6 m | **gut**, Grasbüschel/Unkraut für Foliage |
| Weed 01–03 | 452–2'424 | 0,6–2,5 m | **gut** (Weed01 = hohe Staude 2,5 m) |
| Fern Small | 5'886 | 0,7 × 1,0 m | ok mit LOD |
| Fern Medium | 8'778 | 1,7 m | ok mit LOD, für iPad halbieren |
| Fern Large | 24'618 | 3,8 m | reduzieren (Ziel < 5'000) |
| Tree 03 | 79'496 | 4,7 m | zu schwer, nur mit starker Reduktion |
| Tree 02 | 109'036 | 7,2 m | zu schwer |
| Tree 01 | 550'483 | 8,5 m | unbrauchbar für Echtzeit |

Texturen (`Content/Runtime/Textures/Stonemason/fps`):
- Felsen `fpsRocksColor/Normal` 4096², `smRocks01Roughness` 4096², `sfpRock1*` 2048². Für iPad auf 1024–2048 verkleinern.
- **Bodentexturen `fpsGround01–05`**: 1024² mit Color, Normal, Roughness, Displacement. Brauchbar als Detail-Layer für das Landscape-Material (Waldboden, Erde, Laub).
- Blätter/Pflanzen 256–512² mit Translucence-Maps (passt für Foliage-Shader).
- Wasser nur 512² Color/Normal, ohne Nutzen.

Hinweis OBJ-Paket: aus 3ds Max exportiert, Einheit 0,1 mm (Faktor 0,0001 → m). Besser die `.dsf` (JSON, cm) einlesen wie beim Blackhawk.

## Generator and Lighting Rig
| Teil | Dreiecke | Grösse | Materialzonen |
|---|---|---|---|
| Generator (Aggregat-Anhänger) | 95'392 | 2,6 × 1,5 × 1,0 m | 15 |
| Lighting Rig (Lichtmast-Anhänger) | 111'016 | 2,9 × 1,6 × 4,1 m | 18 |
| Big Wheels | 38'532 | 1,4 m Achse | 5 |
| Jockey-Rad | 3'132 | 0,35 m | 4 |

- Morphs Lighting Rig: Mast hoch/runter (`All Up`, `Arm`, `Arm Lower`, `Rigretract`), Lampenkopf drehen (`Tableturn`), 4 Hydraulik-Stützen, Stützrad. Generator: Stützrad hoch/drehen, Räder drehen.
- Licht-Materialien: Hauptscheinwerfer, Warnleuchte, Nummernschildlicht je EIN/AUS.
- Texturen: 26 × 4096², nur Diffuse, Bump, Specular (Dateien `*SSS.jpg`). Keine Normal-/Roughness-Maps → beim Reduzieren Normal Map aus dem High-Poly backen.
- Farbe: Generator sandfarben, Lichtmast orange (Baustelle). Für Militär auf Oliv umfärben.
- `.blend` (Blender 2.82), `.c4d` und `.max` enthalten **nur den Lighting Rig**, nicht den Generator. Der Generator ist nur als DAZ-/Poser-Datei da.

Eignung: **gut** für Feldlager, Checkpoint, Brückenkopf bei Nacht (Lichtmast als echte Lichtquelle, Aggregat als Ziel/Deckung). Für iPad auf 8'000–15'000 Dreiecke je Anhänger reduzieren, Texturen auf 2048².

## Empfehlung
1. Generator & Lighting Rig: Lizenz $35 lohnt sich (passt ins Setting, wenig Alternativen).
2. Fern Lake: Lizenz $50 nur wenn die Felsen, Grasbüschel, Stauden, Farne und Bodentexturen gebraucht werden. Bäume und Szene nicht übernehmen.
3. Ablauf wie bei UltraScenery/Blackhawk: `.dsf` in Blender einlesen, cm → m, Decimate + Normal-Bake, LODs, FBX, Commandlet-Import.
