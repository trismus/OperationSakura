# Vegetation: Fern-Lake-Props in beiden Karten (30.11.2026)

Auftrag von Christian: «importier doch mal die Farnlake Assets und setze sie in den beiden Karten ein». Quelle: DAZ «Fern Lake» von Stonemason (SKU 29256), Analyse in `daz-fernlake-generator-analyse`.

## ⚠ Lizenz offen
- Interactive License für Fern Lake ($50) ist **noch nicht gekauft**.
- Alle Actors tragen die Tags `FernLake` und `Lizenz_offen`. Vor `ipad_build.sh` (TestFlight/App Store) entfernen oder Lizenz kaufen, und `/Game/Sakura/World/FernLake` vom Packaging ausschliessen (wie beim Blackhawk).

## Stand
| Karte | Instanzen | Farne | Steine | Kraut | Grasbüschel |
|---|---|---|---|---|---|
| Geisshöfe | 5'650 | 1'400 | 850 | 1'400 | 2'000 |
| Brückenkopf | 26'500 | 9'000 | 3'500 | 6'000 | 8'000 |

Im Spiel fotografiert (`Saved/Fotos/fl_bk_farn.png`, `fl_bk_stein.png`, `fl_gh_farn.png`, `fl_gh_farn2.png`): Farne im Wald, Steine am Ufer, richtige Grösse, stehen auf dem Boden. Nicht auf dem iPad gemessen.

## Modelle (`/Game/Sakura/World/FernLake`)
| Mesh | Quelle | Dreiecke | Grösse |
|---|---|---|---|
| SM_FL_Stein1–4 | Rock01–04 | 629–1'170 | 0,5–1,0 m, Kollision (einfach, auto) |
| SM_FL_Gras1–6 | GrassWeed1–6 | 104–1'374 | 0,3–1,6 m |
| SM_FL_Kraut1–3 | Weed01–03 | 452–2'424 | Kraut1 = Staude 2,5 m |
| SM_FL_Farn1 | SmallFern | 1'599 (von 5'886) | 0,7 m |
| SM_FL_Farn2 | MediumFern | 2'400 (von 8'778) | 1,7 m |
| SM_FL_Farn3 | LargeFern | 4'500 (von 24'618) | 3,8 m, im Level 0,45–0,7× |

- Alle Meshes mit LOD-Gruppe `SmallProp` (4 LODs, automatisch).
- Materialien `M_FL_Fels` (Farbe, Normal, Rauheit), `M_FL_Gras`, `M_FL_Farn` (mit Normal), `M_FL_FarnGross`, `M_FL_Stiel`, `M_FL_Kraut`, `M_FL_Kraut2`: Pflanzen zweiseitig, Two Sided Foliage, Blattfarbe abgedunkelt (× 0,58/0,62/0,52, die DAZ-Farben sind für Iray zu hell).
- Texturen `T_FL_*` begrenzt: Fels 2048, Gras/Farn 1024, Rest 512.
- Bäume (Tree01–03, 80'000–550'000 Dreiecke), Szenen-Teppiche, Wasser und Backdrop nicht übernommen.

## Verteilung (`402_fernlake_plan.py`, SAKURA_KARTE=gh|bk)
| Art | Lebensraum |
|---|---|
| Farne | Waldboden (≥ 3 Bäume im Umkreis 12 m), 0,8–7 m vom Stamm, Nasswald/Aue nahe Bäumen |
| Steine | Uferstreifen 0–2,5 m, wenige im Wald, 0,5–1,8×, 30 % eingesunken, ±10° gekippt |
| Kraut | Waldrand (bis 6 m), Ufer 1–8 m, Nasswald/Aue bis 12 m vom nächsten Baum |
| Grasbüschel | Ufer 0,5–6 m, Waldrand bis 4 m |

Abstand: Strasse ≥ 1,5 m, Gebäude ≥ 4 m (Steine 2 m), nie im Wasser. Bäume aus `derived/vegetation_brueckenkopf.json` bzw. `vegetation_fein_geisshof.json`. Zielmengen in `ZIEL = …`. Kontrollbilder `derived/fernlake_gh.png`, `fernlake_bk.png`.

## Im Level (`403_fernlake_import.py`, Commandlet)
- Actors in `Objekte/FernLake`, je ein `BP_InstanzTraeger` mit 2 HISM: `FL_Steine_A/B` (Kollision, Schatten), `FL_Farne_A` (Farn1/2), `FL_Farne_B` (Farn3, Kraut1), `FL_Kraut`, `FL_Gras_A/B/C` (ohne Kollision und Schatten).
- Ausblenden: Steine 90–120 m, Farn3/Kraut1 60–80 m, Farne/Kraut 40–55 m, Gras 30–45 m.
- Wiederholbar: löscht alte Actors mit Tag `FernLake`. `FL_NUR=gh|bk` nur eine Karte, `FL_NUR=keine` nur Assets, `FL_OHNE_ASSETS=1` nur Instanzen.

## Ablauf
1. `400_blender_fernlake.py` (Blender im Hintergrund: `blender -b --factory-startup --python …`): OBJ aus `export/assets/fernlake/quelle` (Einheit 0,1 mm, Y oben), Slots umbenennen, Farne reduzieren, Ursprung Mitte unten, FBX. Log `_log/fernlake_blender.txt`. Vorschau: `401_blender_fernlake_vorschau.py` → `export/assets/fernlake/vorschau.png`.
2. `SAKURA_KARTE=gh python3 402_fernlake_plan.py`, dann `SAKURA_KARTE=bk …` → `_geisshof/fernlake.json`, `_brueckenkopf/fernlake.json`.
3. `403_fernlake_import.py` nach `/tmp/fl_import.py` kopieren und `UnrealEditor-Cmd Sakura.uproject -run=pythonscript -script=/tmp/fl_import.py -unattended` (Editor zu). Log `_log/fernlake_import.txt`.

## Gelernt
- `-script=` mit Leerzeichen im Pfad (`Operation Sakura`) startet das Skript nicht, ohne Fehlermeldung. Immer nach `/tmp` kopieren (wie `ue_job.sh`).
- Blender im Hintergrund statt der laufenden Blender-Sitzung: andere Szenen bleiben unberührt.
- `FbxStaticMeshImportData.static_mesh_lod_group = 'SmallProp'` erzeugt LODs auch im Commandlet (wo `StaticMeshEditorSubsystem` fehlt).
- Fern-Lake-Pflanzen sind ausmodellierte Blätter ohne Alpha-Masken: Material opak und zweiseitig, kein Masked nötig.

## Offen
- Lizenz (siehe oben).
- iPad: Leistung im Wald messen (Brückenkopf ~9'000 Farne). Falls zu schwer: `ZIEL` senken oder Cull-Distanzen kürzer.
- Bodentexturen `fpsGround01–05` (liegen in `export/assets/fernlake/tex`, Ground01) noch nicht im Landscape-Material.
- Keine Kollision für Farne/Kraut (man läuft durch). Steine haben einfache Kollision; KI-Navigation nicht geprüft.
