# Karte 3 «Reusstal» – ganze Karte (Stand 30.11.2026, 23:15)

Auftrag von Christian (30.11., 00:51): «lass uns nun die ganze Karte generieren», Gebiet als Fünfeck in map.geo.admin.ch gezeichnet (KML «Operation Sakura»). **Stand: spielbar im Editor, im Entwicklerlauf und auf dem iPad Air 5, im Planer wählbar. Sichtbarer Boden seit 30.11. 23:07 korrekt (vorher flach, siehe «Fehler: flacher Boden»).**

## Entscheide (30.11.)
- **Auflösung:** 2 m für die ganze Karte, Kern (Brückenkopf + Geisshof) 1 m.
- **Umfang:** alles inkl. Gebäude.
- **Level:** neues Level `/Game/Reusstal`, Geisshöfe und Brückenkopf bleiben.
- **Rand:** ganzes Rechteck statt Fünfeck.
- Name «Reusstal» ist ein Arbeitsname.

## Ausschnitt
- KML-Fünfeck in LV95: E 2'665'908–2'673'766, N 1'238'901–1'246'235 (ca. 50 km²).
- Raster auf 500 m aufgerundet: **E 2'665'500–2'674'000, N 1'238'500–1'246'500 = 17 × 16 Kacheln, 8,5 × 8 km (68 km²)**. Gleicher Weltursprung wie bisher (E 2'670'750 / N 1'242'250), darum liegen alle Brückenkopf-Daten an derselben Stelle.
- Enthält Bremgarten (Altstadt, Reuss-Schleifen, Kraftwerk), Hermetschwil-Staffeln, Fischbach-Göslikon, Zufikon, Oberwil-Lieli, Unterlunkhofen, Rottenschwil, Flachsee, beide bestehenden Karten. Höhen 355–677 m.
- `karte.py`: neuer Eintrag `rt` (SAKURA_KARTE=rt), `S = 500/252` (1,984 m), `W, H = 4285, 4033`, NW-Ecke Welt-m (−5250 / 4250), Kern `KERN = dict(...)`.

## Gelände
- **Zwei Landscapes** im selben Level:
  - `Landscape_Reusstal`: 4285 × 4033 Samples, 2-m-Raster, 68 × 64 Komponenten à 63 Quads (4352), Skala 198,4127 / 198,4127 / 78,125, NW (−525000 / −425000) cm. WP-Gitter 4 Komponenten = 500 m → 272 Streaming-Proxies.
  - `Landscape_Reusstal_Kern`: 4537 × 2521, 1-m-Raster (wie Brückenkopf), E 2'668'000–2'672'500 / N 1'240'500–1'243'000, NW (−275000 / −75000), 72 × 40 Komponenten, 45 Proxies. Inhalt: Brückenkopf-Bett unverändert + neuer Streifen N 1'242'500–1'243'000 aus swissALTI3D 0,5 m (mit Bett).
  - Im Kern liegt die 2-m-Landscape **4 m tiefer** (ab 2 Vertices vom Rand). Am Kernrand sind beide deckungsgleich: jeder 2. Kern-Vertex fällt auf einen 2-m-Vertex, die Zwischenwerte sind gemittelt → keine Naht.
- **Höhen geprüft** (`522_rt_hoehen_pruefen.py`, Line-Trace an 10 Punkten von 372 bis 649 m): Abweichung höchstens 11 cm. ⚠ Ein Line-Trace prüft nur die **Kollision**, nicht die sichtbare Fläche. Sichtbare Fläche zusätzlich mit `560_rt_landscape_info.py` (Render-Bounds der Proxies) und Fotos am Boden prüfen.
- **Landscape-Import ohne Dialog:** C++-Werkzeug `USakuraEditorTools::ImportLandscapeR16` (`Source/OperationSakura/SakuraEditorTools.*`, nur im Editor), aus Python `unreal.SakuraEditorTools.import_landscape_r16(world, r16, sx, sy, loc_nw, scale, material, label, 63, 1, grid)`. Ruft `ALandscape::Import` und `ULandscapeSubsystem::ChangeGridSize` wie der Dialog «New Landscape». **Danach immer `rt_merge.sh` (561) ausführen**, siehe unten.
- `USakuraEditorTools::SetWorldPartitionStreaming(world, false)`: Streaming ist **aus** (alles geladen, wie die anderen Karten). Mit Streaming an lud das Spiel nur eine 500-m-Zelle um die Figur.
- Wasser: Maske aus OSM (Wasserflächen, Bäche gepuffert), BAFU-Auenvegetation, im Brückenkopf die bearbeitete BK-Maske. Wasserspiegel je Vertex (Minimumfilter 22 m, geglättet) → folgt dem Gefälle und den Stufen (Kraftwerk Bremgarten). Bett wie `270` (Reuss 2,6 m, sonst 1,2 m). Wassermesh in 58 Blöcken à 1 km (4-m-Zellen, 203'000 Dreiecke), Profil `Wasser`, Material `M_Wasser`.
- Boden: `M_ReusstalBoden` = beruhigtes Luftbild 8192² (≈1 m/px, Gebäude wegretuschiert mit `368`) + Detailtextur, auf beiden Landscapes.

## Fehler: flacher Boden (gefunden und behoben 30.11., 23:07)
- **Symptom** (Christian auf dem iPad): Luftbild nicht bündig mit dem Boden, alles milchig, Boden «durchsichtig». Auch auf dem Mac (PC- und Mobil-Renderer) so.
- **Ursache:** `520` hat die Landscapes per Commandlet **ohne Rendering** importiert. Mit Edit-Layers rechnet Unreal die Render-Heightmap erst im Editor auf der GPU zusammen. Das passierte nie. Die Kollision hatte die richtigen Höhen, die sichtbare Fläche lag flach auf 300 m (z = −20000, Render-Bounds aller 317 Proxies −20078..−19922). Figuren, Bäume und Häuser standen auf unsichtbarem Boden, das Luftbild lag 80–350 m tiefer.
- **Fix:** `rt_merge.sh` startet den echten Editor mit `-ExecCmds="py /tmp/561.py"`. `561_rt_landscape_merge.py` ruft `USakuraEditorTools::LandscapeMergeAndSave(world, 0)` (`ForceLayersFullUpdate`), wartet ca. 60 s Ticks, dann `LandscapeMergeAndSave(world, 1)` (`ForceUpdateLayersContent`, `UE::Landscape::MarkModifiedLandscapesAsDirty`, `SaveModifiedLandscapes`) und `save_dirty_packages`. Ergebnis: 317 Proxies gespeichert, keine flachen Proxies mehr. Fotos `rt_boden_kern_*`, `rt_boden_aussen_*`: Figur steht auf dem sichtbaren Boden.
- `rt_merge_bauen.sh`: baut zuerst das Editor-Modul (ohne Editorstart), dann `rt_merge.sh`.
- Sicherung C++ vor der Änderung: `_sicherung/SakuraEditorTools_2026-11-30_vor_Merge.{h,cpp}`.
- Fotos vor 23:07 (u. a. `rt_luft3`, `rt_altstadt2`, `rt_wald2`, `rt_mob_*`) zeigen den Fehler. Die frühere Deutung «Kamera im Hügel» war falsch.

## Strassen, Brücken, Netz
- swissTLM3D: 7'803 Linien (`raw/strassen/rt.geojson` → `derived/strassen_rt.json`), Bänder wie Brückenkopf (`310`, `311`, `312` mit SAKURA_KARTE=rt), 274 Actors.
- Wasserquerungen: < 30 m Betonplatte 0,5 m (114 Stück); im Reusstal auch lange Querungen (bis 400 m) als **Brückenplatte 1,2 m mit Geländer** (9 Stück, u. a. die Reuss-Brücken in Bremgarten). Die zwei Brückenkopf-Brücken (Fachwerk, Steg) und Rampen sind übernommen.
- KI-Strassennetz `Sakura/Content/Strassen/reusstal.json` (`380` mit rt): 54'887 Knoten, 692 km.

## Vegetation
- Bäume aus nDSM (swissSURFACE3D 0,5 m minus swissALTI3D) je 1-km-Block (`541_rt_objekte.py`, altes Raster aus `objekte_karte.json`): 160'470 Rohpunkte → nach Strassen/Häuser/Wasser und Ausdünnen grosser Wälder **66'232 Bäume** (Wald 1'598 ha).
- Büsche 146'136 (Ufer, Inseln, Waldrand), Schilf 112'304 (`540_rt_vegetation.py`, Logik wie `260`), gesetzt mit `542_rt_veg_level.py`.
- Fern Lake (`402`/`403` mit rt, `FL_NUR=rt`): 70'500 Instanzen (Farne 26'000, Steine 8'500, Kraut 16'000, Gras 20'000). ⚠ Lizenz offen (Tag `Lizenz_offen`). ⚠ `M_FL_Fels` kompiliert auf iOS nicht (Fallback auf Standardmaterial, Log «Failed to compile Material for platform SF_METAL_ES3_1_IOS»).

## Gebäude
- OSM 10'541 Gebäude → Plan `derived/gebaeude_rt_plan.json` (`330` mit rt): 9'728 (Satteldach 5'858, Walm 2'224, Flach 1'646). Höhen aus nDSM je OSM-Id (`541`), bis 5 Geschosse. Die 38 von Hand gebauten an der Brückenkopf-Brücke kommen aus den BK-Assets (`543_rt_bk_uebernahme.py`).
- Meshes je 500-m-Kachel `SM_RT_Geb_K_<c>_<r>` (`331` mit rt): 197 Kacheln. Begehbar (mit Innenräumen und Kollision) nur im Kern-Rechteck −2750..1750 × −1750..750 m (iPad-Entlastung, siehe unten), ausserhalb geschlossene Hüllen.

## Spieleinbindung
- `SakuraMaps::All()` Eintrag 3: Schlüssel `reusstal`, Level `/Game/Reusstal`, Textur `T_Reusstal_Karte`, NW (−525000 / −425000), 850000 × 800000 cm. Starts: Rebellen wie Brückenkopf (−1500 / 91000), Regierung Bremgarten (−259000 / −269000). Menü-Kamera über Bremgarten. `ForLevel` und `Find` kennen `reusstal`, `Crossings` gibt die Brückenkopf-Übergänge auch für das Reusstal. Sicherung: `_sicherung/Source_2026-11-30_vor_Reusstal`.
- `SakuraMaps::IsAvailable`: Die Sperre für iOS/Android ist seit 30.11. 22:10 aufgehoben (Zeile auskommentiert), im iPad-Build ab 22:28. Sicherung: `_sicherung/SakuraMaps_2026-11-30_vor_Freigabe_Reusstal.cpp`.
- Landeskarte 1:25'000, 2 m/px, 4250 × 4000, BC1 komprimiert (`551`).
- Testmissionen `Content/Missionen/reusstal_test.json` («Reusstal: Brücke halten (Test)») und `Saved/Missionen/rt_test.json` (`karte: reusstal`), seit 30.11. 22:24 **Mittag + klar** (vorher Morgen + Nebel, von `brueckenkopf_halten` übernommen). Planer geprüft: ganze Karte, Kartenknopf «Reusstal», Zone und Squads an der Brückenkopf-Brücke.

## iPad (Air 5, Jetsam-Grenze ca. 5 GB je Prozess)
- 30.11. 02:50: erster Versuch → Jetsam (per-process-limit). Memreport auf dem Mac: Gebäude, BodySetup (komplexe Kollision) und NavCollision am grössten.
- **Entlastung `rt_leicht`** (`rt_leicht.sh`): `331` begehbar nur im Kern; `544_rt_ipad_leicht.py` setzt Strassen und Wasser auf `has_navigation_data = False`, Strassen (ohne Rampen/Bachplatten) auf `CTF_USE_SIMPLE_AS_COMPLEX`. Mac-Prozess 11,4 → 7,6 GB.
- `DefaultGame.ini`: NeverCook-Zeile für das Reusstal auskommentiert (Sicherung `_sicherung/DefaultGame_2026-11-30_vor_Reusstal_iPad.ini`).
- **Tests 30.11. 22:06 und 22:28** (Start direkt in `/Game/Reusstal?Mission=reusstal_test`): läuft. Speicher konstant **4,31–4,34 GB, ca. 785–805 MB frei**, Spitze 4339 MB, kein neues JetsamEvent. Beide Tests noch mit flachem Boden. Build mit korrigiertem Boden ab 23:11.
- Skripte: `ipad_build_rt.sh` (Build mit Reusstal), `ipad_rt_test.sh` (Build + Start + Log), `ipad_rt_start.sh` (nur Start + Log, ohne Build). Start über Blender-MCP `subprocess … nohup &`. Das iPad muss entsperrt sein, sonst `launch 1 … Locked`.
- Reserve ist knapp (ca. 800 MB). Viele Fahrzeuge, Explosionen oder mehr Squads können sie aufbrauchen. Wenn es wieder Jetsam gibt: Streaming-Plan in `claude/reusstal-streaming.md`.

## Fotos (Saved/Fotos)
- Gültig (nach 23:07): `rt_boden_kern_mobil/_pc` (Feld im Kern, −150000 / 20000), `rt_boden_aussen_mobil/_pc` (Westrand, −300000 / 100000).
- Mit flachem Boden (nicht als Referenz verwenden): `rt_luft3`, `rt_altstadt2`, `rt_wald2`, `rt_wald`, `rt_altstadt`, `rt_mob_*`. `rt_planer2` (Planer) ist unabhängig davon.
- Fotoskripte: `rt_foto_mobil.sh` (Wetter-Vergleich, Mobil/PC), `rt_foto_boden.sh` (Figur am Boden an zwei Orten, Mobil/PC). Mobil-Renderer auf dem Mac: `-featureleveles31`.

## Skripte (Gelaende/scripts)
| Skript | Wo | Inhalt |
|---|---|---|
| `500_rt_daten.py` | Mac (_tools/py) | Downloads: swissALTI3D 2 m, swissIMAGE 1 m, Landeskarte 2 m, OSM (Overpass), TLM-Strassen/Bahn, BAFU |
| `510_rt_gelaende.py` | Mac | Heightmaps 2 m + Kern, Masken, Bett, Wassermesh, Luftbild |
| `511_rt_blender_wasser.py` | Blender -b | Wasser-OBJ → FBX |
| `520_rt_level.py`, `521_rt_streaming.py`, `522_rt_hoehen_pruefen.py` | rt_job | Level, Landscapes, Wasser, Himmel / Streaming aus / Höhenprüfung (nur Kollision) |
| `530_rt_strassen_daten.py` | Py | TLM → strassen_rt.json |
| `540_rt_vegetation.py`, `541_rt_objekte.py`, `542_rt_veg_level.py` | Mac / rt_job | Vegetation |
| `543_rt_bk_uebernahme.py` | rt_job | BK-Brücken und Handgebäude |
| `544_rt_ipad_leicht.py` | rt_job | Strassen/Wasser ohne Nav, Strassen einfache Kollision |
| `551_rt_karte_import.py` | rt_job | Landeskarte `T_Reusstal_Karte` |
| `560_rt_landscape_info.py` | rt_job | Diagnose: Proxies, Transform, Render-Bounds, Line-Trace (nur lesen) |
| `561_rt_landscape_merge.py`, `rt_merge.sh`, `rt_merge_bauen.sh` | Editor (nicht Commandlet) | Edit-Layers zusammenrechnen und speichern |
| `rt_job.py`, `rt_job.sh` | Mac | eigener Commandlet-Stapel (`_log/rt_job.json`), stört `job.json` anderer Arbeiten nicht |
| `rt_runde.sh`, `rt_leicht.sh` | Mac | Vegetation, Gebäude, Fern Lake rechnen und setzen / iPad-Entlastung |
| `ipad_build_rt.sh`, `ipad_rt_test.sh`, `ipad_rt_start.sh` | Mac | iPad-Build und Test |
| `rt_foto_mobil.sh`, `rt_foto_boden.sh` | Mac | Fotos im Spiel, Mobil- und PC-Renderer |
- Python-Umgebung auf dem Mac: `~/Operation Sakura/_tools/py` (uv, Python 3.12, numpy, scipy, rasterio, pyproj, shapely). Der VM-Shell fehlen RAM und Pakete für die grossen Raster.
- Angepasst für rt (Sicherungen `_sicherung_*_vor_rt.py`): `karte.py`, `310`, `330`, `331`, `368`, `369`, `380`, `402`, `403`.
- `karte.HM` für rt = `heightmap_sicht.r16`: sichtbare Oberfläche (2-m-Bett, im Kern die 1-m-Höhen), damit Strassen, Häuser und Pflanzen im Kern nicht 4 m zu tief liegen.

## Gelernt
- **Landscape per Commandlet importieren → Render-Heightmap bleibt flach.** Kollision stimmt trotzdem, darum fällt es bei Line-Traces nicht auf. Nach jedem Import im echten Editor zusammenrechnen und speichern (`rt_merge.sh`). Automatische Landscape-Änderungen sind nicht «dirty»: `MarkModifiedLandscapesAsDirty` nötig, sonst speichert `save_dirty_packages` nichts.
- `-ExecutePythonScript=` beendet den Editor sofort nach dem Skript (keine Ticks). Für Skripte mit Tick-Callback: `-ExecCmds="py /tmp/x.py"`.
- `pgrep -f UnrealEditor` trifft auch `UnrealEditorServices`. Besser: `pgrep -f "UnrealEditor.app/Contents/MacOS/UnrealEditor"`.
- Die VM-Sicht auf den Mac-Ordner zeigt Änderungszeiten manchmal veraltet. Für mtime-Prüfungen auf dem Mac selbst `find -newermt` ausführen.
- Spiel-Logs von `-game`-Läufen auf dem Mac: `~/Library/Logs/Sakura/Sakura.log`, Editor: `~/Library/Logs/Unreal Engine/SakuraEditor/Sakura.log`.
- `device_commit_files` überschreibt eine bestehende Datei manchmal nicht, obwohl es «written» meldet. Neue Dateien gehen; Änderungen per `device_bash` (sed/python) oder unter neuem Namen + `mv`.
- Commandlet: Skriptpfad mit Leerzeichen bei `-script=` → nach `/tmp` kopieren. Unreal-Python hat kein numpy.
- `LevelEditorSubsystem.new_level(path, True)` legt ein World-Partition-Level an. `enable_streaming` ist aus Python nicht setzbar → C++.
- Lange Läufe nie blockierend in der Blender-MCP-Sitzung warten lassen (Zeitüberschreitung, Server fällt aus). Immer `nohup … &` und Logs abfragen.
- `368`: Verschiebungen in Pixeln mit `max(1, …)`, sonst leere Slices bei ~1 m/px.
- iPad-Speicher: Kollision und Navigation der Gebäude und Strassen kosten mehr als die Vegetation. Begehbare Häuser nur dort, wo gespielt wird.

## Offen
- iPad-Test mit korrigiertem Boden (Build 23:11) und Speicher erneut messen.
- Nebel-Stimmung auf dem iPad sehr dicht (fast keine Sicht). Frage an Christian: allgemein lichter machen?
- `M_FL_Fels` (Fern-Lake-Felsen) auf iOS reparieren.
- Längerer iPad-Test mit Fahrzeugen und mehr Squads (Reserve ca. 800 MB). Bei Bedarf Streaming, HLODs, Gebäude-LODs.
- Bremgarter Holzbrücke (gedeckt), Bahn (BDWM) inkl. Brücke, Kirchtürme, Altstadt-Charakter: nur generisch bzw. fehlt.
- Brückenkopf-Umgebung (Zäune, Laternen, Gärten, Wiesengras aus `360`/`374`) und Türen (`353`) für rt noch nicht gerechnet.
- Eigene Missionen für das Reusstal, Startpunkte für Rebellen und Regierung festlegen.
- Kartenrand: keine Grenze (Gelände endet am Rechteck).
- Fern-Lake-Lizenz vor TestFlight klären.
