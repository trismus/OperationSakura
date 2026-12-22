# Gelände-Pipeline v1.4: Kachelsystem für die ganze Karte (Stand 17.11.2026, Geisshof-Block mit Objekten, Himmel und Spielfigur in UE)

Ersetzt den Abschnitt "Ausschnitt" in `gelaende-swisstopo-blender` (dort 1400 × 1400 m). Assets, Hausmodule und Schiessanlage aus diesem Dokument gelten weiter. Die Arbeitsweise, den Skriptkatalog und die Objekte beschreiben die Seiten `wiki-00-index` bis `wiki-04-offene-punkte`.

## Entscheide (16.11.2026)
- **Ausschnitt:** In map.geo.admin.ch gezeichnet: NW E 2'667'800 / N 1'243'774, SO E 2'673'712 / N 1'240'680 (ca. 5,9 × 3,1 km, laut Karte 18,66 km²). Der Südrand liegt an der Reuss-Brücke, im Osten ist das Waldstück hinter Oberwil dabei.
- **Kachelraster:** **500-m-Kacheln, 13 × 7 = 91 Kacheln**, E 2'667'500–2'674'000, N 1'240'500–1'244'000 (22,75 km²).
- **Erst gross und grob:** Zuerst Höhenprofil und Gelände, dann Strassen und Wege, dann Vegetation, am Schluss Häuser. Dörfer vielleicht nur teilweise oder umgebaut.
- **Sumpf und Moor genau erfassen:** als Boden-Maske, als Form (Wasser, Gräben) und als Spielmechanik.
- **Blender nur für Vorschau und Assets.** Wahrheit sind georeferenzierte Raster pro Kachel, Gelände geht per Skript direkt als Heightmap nach UE.
- **Modular:** Kachel für Kachel ausbauen, Start in Oberwil.

## Kachelraster
- Weltgitter LV95 (EPSG:2056), Ursprung SW-Ecke E 2'667'500 / N 1'240'500, Spalten 0 bis 12, Zeilen 0 bis 6. Kachel-ID = SW-Ecke in Metern: `E2672500_N1242500`.
- **Weltursprung für Blender und UE** = Gitter-Mitte E 2'670'750 / N 1'242'250. UE-x = (E − Eo) · 100 cm, UE-y = −(N − No) · 100 cm, UE-z = (h − 500 m) · 100 cm. Das entspricht der Konvention des früheren Pakets (Z = h − 500 m).
- Oberwil-Startkacheln: `E2672000_N1242500` (Schützenhaus H100) und `E2672500_N1242500` (Scheibenanlage). Der alte Oberwil-Ausschnitt liegt komplett im Raster.

## Heightmap-Export (UE)
- Pro Kachel **505 × 505 Samples** (504 Quads = 8 Komponenten à 63 Quads), Abstand 500/504 = 0,992 m, **Kantenvertices werden mit der Nachbarkachel geteilt** (getestet: Differenz an der Nahtstelle 0). Alternative: 252 Quads (ca. 2 m) per `--quads 252`.
- 16 Bit: 0 = 300 m, 65535 = 700 m (feste Welt-Skala, Auflösung 6 mm). In UE: Scale Z 78,125, Scale XY 99,206 cm, Location Z 0. Landscape-Location = NW-Ecke der Kachel, steht pro Kachel im `manifest.json`.
- Datei pro Kachel: `export/unreal/<kachel>/heightmap_q504.r16` (und .png), `manifest.json`, Masken `layer_moor/nasswald/aue/wasser.png`.
- Handarbeit: `edits/<kachel>/height_delta.tif` wird beim Export addiert.

## Stand der Umsetzung (Ordner `Documents/OperationSakura/Gelaende/`)
- Skripte in `scripts/`: `welt.py`, `00_init.py` (Status-Tabelle), `00_download.py` (swissALTI3D über STAC, neuestes Jahr pro 1-km-Kachel), `05_inventare.py` (Feuchtgebiete und Gewässer über geo.admin.ch), `10_dem.py` (Mosaik und Zuschnitt), `20_masks.py` (Nassmaske), `30_export_ue.py`, `31_stitch_test.py`, `40_blender_preview.py` und `41_blender_geisshof.py` (laufen in Blender), `50_luftbild.py` (swissIMAGE 2024), `60_strassen.py` und `61_strassen_drape.py` (swissTLM3D Strassen und Wege), `80_startpunkte.py`, `90_objekte.py` (Häuser und Bäume aus swisstopo-Daten ableiten), `70`–`73`, `81`, `91`–`100_*.py` (laufen im UE-Editor, Details im Wiki `wiki-02-skripte`), `blender_bauernhaus_bauen.py` und `blender_export_haus.py` (laufen in Blender), `90_preview.py` (Quicklook-Bild).
- **8 Kacheln auf Stufe L0** (Oberwil, Reuss/Moor, Geisshof-Block). Die übrigen sind noch leer. `tile_status.csv` führt den Stand (die vier Geisshof-Kacheln `E2669000/E2669500 × N1242000/N1242500` sind dort noch nicht nachgetragen).
- Rohdaten: swissALTI3D 0,5 m, rund 16 MB pro 1-km-Kachel, Mosaik ohne Lücken. Nachbarkacheln haben teils unterschiedliche Jahrgänge (2021 und 2026), Nähte noch prüfen.

## Befunde aus dem Testlauf
- **Wasser im Höhenmodell:** swissALTI3D zeigt Wasserflächen als **flache Oberfläche** (Wasserspiegel), nicht als Flussbett. Wassertiefe und Flussbett müssen wir selbst modellieren (zum Beispiel Profil entlang der Mittellinie in `edits/`).
- **Reuss-Ufer:** Das Höhenmodell hat dort Streifen und Artefakte am Wasserrand. Ufer müssen nachgearbeitet werden.
- **Brücken:** Im Geisshof-Block quert keine Strasse die Reuss. Die Brücke liegt weiter südlich (Kachel `E2670500_N1240500` oder östlich davon), noch nicht geprüft.

## Blender und Unreal: Stand 17.11.2026 (Geisshof-Block, 1 × 1 km)
- **Blender:** `Gelaende/export/blender/geisshof_vorschau.blend` mit Sammlung `Welt_Vorschau` (4 Kachel-Meshes, jede 4. Zeile, Luftbild als Textur) und `Welt_Strassen` (135 Strassen und Wege als Bänder, 40 cm über dem Boden). Das Luftbild passt auf das Höhenmodell (Reuss, Auenwald, Hofgebäude). Typ-Codes der Strassen 11, 15, 16 sind als 3, 2 und 1 m Breite **angenommen**, nicht an der Doku geprüft.
- **Unreal:** Projekt `Documents/OperationSakura/Sakura`, **Engine UE 5.8 aus dem Launcher** (`Program Files\Epic Games\UE_5.8`, kein Source-Build; für den Dedicated Server später relevant). Level `Geisshöfe` mit `Landscape_0` (1009 × 1009, 16 × 16 Komponenten à 63 Quads, 256 Komponenten).
- **Import-Eigenheit:** Im Import-Dialog wird "Ort" als **Mitte** des Landscapes verwendet, nicht als NW-Ecke. Nach dem Import muss die Actor-Position auf die NW-Ecke (−175000 / −75000 / 0) gesetzt werden.
- **Höhen geprüft** (Line-Trace im Editor): Geisshof −11999,8 cm (Soll −12000), Reuss −11963,9 cm (Soll −11964). Position und Skala stimmen auf den Zentimeter.
- **Python im Editor funktioniert** (Konsolenbefehl `py "<Pfad>\<skript>.py"`, Ausgabe im Output-Log, Filter "Python"). Skripte schreiben Ergebnisse nach `export/unreal/_log/`.
- **Echte Weight-Layer (Moor, Nasswald, Aue, Wasser) per Python nicht sauber möglich:** der Layer-Name der LayerInfo-Objekte ist schreibgeschützt. Als Vorschau liegt stattdessen Material `M_GeisshofVorschau` (Luftbild + Maskentextur mit Parameter `MaskStaerke`) auf dem Landscape. Die echten Layer mit Physical Materials für die Spielmechanik sind noch offen (Weg über die Landscape-Oberfläche).
- Assets in `/Game/Sakura/World/`: `Textures/T_Geisshof_Luftbild` (4096²), `Textures/T_Geisshof_Maske` (RGBA = Moor, Nasswald, Aue, Wasser), `Materials/M_GeisshofVorschau`, `Materials/M_GeisshofTerrain` und `LI_*` (Gras, Moor, Nasswald, Aue, Wasser; Layer-Infos noch ohne Namen), `Meshes/SM_Bauernhaus` mit `Haus_*`-Materialien, `BP_InstanzTraeger`.
- Config: `DefaultEngine.ini` steht auf Mobile-Einstellungen (Lumen/GI aus, Nanite aus, virtuelle Schatten aus, Raytracing aus, statisches Licht an). Die Standardkarte ist noch das OpenWorld-Template.

## Objekte, Umgebung und Spielfigur (neu, 17.11.2026)
Alles im Level `Geisshöfe`, per Skript erzeugt und im Wiki `wiki-03-welt-und-objekte` beschrieben:
- **Häuser:** 13 aus swisstopo-Grundrissen (vec25-Gebäude) abgeleitet, Höhe aus dem Oberflächenmodell (70. Perzentil, 0–13 m). Alle zeigen das Blender-Modell **SM_Bauernhaus** (ca. 2300 Dreiecke), skaliert auf den Grundriss. Daten: `derived/objekte_geisshof.json`.
- **Bäume:** 962 Platzhalter (Zylinder + Kugel) aus lokalen Maxima des Vegetationshöhenmodells (swissSURFACE3D minus Gelände).
- **Strassen:** 135 Linien als 804 «Hartbelag»- und 2678 «Weg»-Quader auf dem Gelände (`95_strassen.py`).
- **Himmel und Licht:** SkyAtmosphere, SkyLight, Höhennebel, Sonne in Abendstimmung (`93_himmel.py`, `94_abend.py`).
- **Spielfigur:** `GM_Sakura` mit `ArchVisCharacter` (Engine-Plugin, in der `.uproject` aktiviert), Test mit Alt+P. Spawn noch nicht fest bei den Rebellen.
- **Auto:** Platzhalter `Auto_01`, nicht fahrbar.
- **Blender → UE:** `Gelaende/export/assets/Bauernhaus.blend` bearbeiten, `blender_export_haus.py` ausführen, in UE `100_haus_import.py` laufen lassen.

## Moor- und Nassgebiete: was die Daten hergeben
Layer-IDs sind geprüft (geo.admin.ch). Im Raster liegen:
- **6 Flachmoore** (Bundesinventar): Rottenschwilermoos (13,8 ha), Stille Reuss (15,3 ha), Giriz Rottenschwil (7,1 ha), Schnäggematte (9,1 ha), Fronwald (2,6 ha), Friedgraben/Hangried Oberlunkhofen (10,3 ha).
- **2 Auengebiete** (Bundesinventar): Rottenschwiler Moos (77 ha) und Still Rüss–Rickenbach (207 ha, reicht über das Raster hinaus).
- **Auen-Vegetationskarte** (`ch.bafu.auen-vegetationskarten`): 187 Flächen mit Primärvegetation, darunter Wasser (47 ha), Flachmoore (30 ha), Ulmen-Eschenwald, Auenwälder, Erlenbruch, Kulturland. Das ist die genaueste Quelle für die Reuss-Ebene.
- **Keine** Hochmoore, Moorlandschaften, Ramsar-Gebiete und keine Auen ausserhalb des Bundesinventars im Raster.
- **Geisshof** liegt in Unterlunkhofen (E 2'669'410 / N 1'242'736). Die inventarisierten Nassgebiete beginnen rund 900 m weiter südöstlich (Rottenschwiler Moos). In Geisshof selbst ist im Inventar nichts verzeichnet. Ob dort nicht inventarisierter Nassboden liegt, zeigt das Luftbild oder das Feuchtflächenpotential der Kulturlandschaft (Agroscope, als Layer vorhanden, aber nicht über die gleiche Abfrage erreichbar, anderer Zugang nötig).
- **swissTLM3D-Bodenbedeckung** (Klasse "Sumpf") ist über die geo.admin.ch-Abfrage nicht erreichbar. Das Gewässernetz ist verfügbar. Die Bodenbedeckung bräuchte den grossen Download-Datensatz, noch offen. Verfügbar über die Abfrage sind ausserdem `ch.swisstopo.swisstlm3d-wald` (Wald; per identify nicht abfragbar, Fehler 400), `ch.swisstopo.vec25-gebaeude` (Gebäude, älterer Stand) und das BAFU-Vegetationshöhenmodell (nur als Karte geprüft).

**Maske** (`20_masks.py`, auf dem Heightmap-Raster): Klassen 1 Moor/Ried, 2 Nass-/Auenwald, 3 Aue, 4 Wasser. Priorität Wasser > Moor > Nasswald > Aue. Quellen-Bits pro Pixel. Anteile im Geisshof-Block: Moor 4,6 %, Nasswald 3,4 %, Aue 2,8 %, Wasser 14,9 %.

## Detailstufen pro Kachel
| Stufe | Inhalt |
|---|---|
| L0 | Gelände (Heightmap), Gewässer, Moor-/Nassmaske |
| L1 | + Strassen, Wege, Brücken (swissTLM3D) |
| L2 | + Vegetation (Wald, Einzelbäume, Hecken) |
| L3 | + Häuser, Siedlung, Fiktionalisierung, Assets |

Geisshof-Block: L0 plus Luftbild, Strassen (L1 ohne Brücken), Bäume (Platzhalter, L2) und Häuser (Modell, L3 erster Stand) in UE.

## Nächste Schritte
1. Rebellen als festen Spawn, weitere Haustypen (Scheune, Schopf), Texturen und Low-Poly-Bäume, fahrbares Auto (siehe `wiki-04-offene-punkte`).
2. Echte Landscape-Layer mit Physical Materials in UE (über die Oberfläche), Maskentexturen als Weight-Maps.
3. Reuss-Brücke finden (Kachel östlich, TLM-Brücken und Strassen laden), prüfen ob das Höhenmodell sie enthält.
4. Fluss und Ufer: Flussbett aus Mittellinie und Profil, Uferartefakte glätten (`edits/`).
5. Alle 91 Kacheln auf L0 (Download rund 35 1-km-Kacheln, ca. 600 MB, plus Masken), `tile_status.csv` nachführen.
6. Gebäude für weitere Kacheln: Objekte-Skript `90_objekte.py` je Block laufen lassen, danach Hausmodule und Fiktionalisierung.

## Offen
- Das frühere Landscape-Paket (Heightmap .r16, Gewichtskarten, `baeume.csv`, `strassen.json`) war auf dem Entwicklungsrechner nicht zu finden. Die neuen Skripte ersetzen es.
- Strassen-Typ-Codes (11, 15, 16) und ihre Breiten prüfen.
- Technik-Test auf dem iPad (World Partition oder Proxies, 1 m oder 2 m, Wasser, Häuser/Bäume als Instanzen) steht noch aus.
- Nutzungsbedingungen: swissALTI3D, swissIMAGE, swissTLM3D und BAFU-Inventare sind frei nutzbar, Quellenangabe nötig (swisstopo, BAFU).
- Fiktive Ortsnamen und Umbau der Dörfer: erst bei L3.
