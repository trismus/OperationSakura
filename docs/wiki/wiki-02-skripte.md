# Wiki 02 – Skriptkatalog

Alle Skripte: `C:\Users\admin\Documents\OperationSakura\Gelaende\scripts\`. «UE» = im UE-Editor per `py "..."` ausführen, «Py» = normales Python, «Bl» = in Blender.

## Pipeline (Daten)
| Nr. | Skript | Wo | Zweck |
|---|---|---|---|
| – | `welt.py` | Py | Weltkonstanten (Raster, Ursprung, Höhenbereich) |
| 00 | `00_init`, `00_download` | Py | Projekt anlegen, swisstopo-Daten laden |
| 05 | `05_inventare` | Py | Inventare (Moor, Auen, Gewässernetz) |
| 10 | `10_dem` | Py | Höhenmodell aufbereiten |
| 20 | `20_masks` | Py | Masken (Wasser, Nässe, Klassen) |
| 30 | `30_export_ue` | Py | Heightmap r16 und Texturen für UE |
| 31 | `31_stitch_test` | Py | Kacheln zusammensetzen (Test) |
| 40/41 | `40_blender_preview`, `41_blender_geisshof` | Bl | Blender-Vorschau |
| 50 | `50_luftbild.py` | Py | swissIMAGE je Kachel → `derived/<kachel>/luftbild.png` |
| 60 | `60_strassen.py NAME E0 N0 E1 N1` | Py | Strassen holen → `raw/strassen/<name>.geojson` |
| 61 | `61_strassen_drape.py NAME KACHEL...` | Py | Strassen verdichten, auf Gelände legen → `derived/strassen_<name>.json` |
| 80 | `80_startpunkte.py` | Py | Spielerstarts aus Daten wählen |
| 90 | `90_objekte.py NAME E0 N0 E1 N1 KACHEL...` | Py | Häuser und Bäume ableiten → `derived/objekte_<name>.json` |
| 110 | `110_fluss_kacheln.py plan\|download\|bauen [N]` | Py | Reuss-Korridor / mit `ALLE=1` ganze Karte auf L0 |
| 111 | `111_objekte_karte.py plan\|bauen [N]\|merge` | Py | Häuser/Bäume je 1-km-Block für die ganze Karte |
| 112 | `112_schilf.py NAME TILE...` | Py | Schilf-Standorte aus Nass-Maske → `derived/schilf_<name>.json` |
| 114 | `114_buesche.py NAME TILE...` | Py | ~50 Busch-Standorte → `derived/buesche_<name>.json` |

## Unreal-Skripte
| Nr. | Skript | Zweck |
|---|---|---|
| 70 | `70_ue_check.py` | Höhen-Check per Line Trace |
| 71 | `71_ue_api.py` | Landscape-API-Namen auflisten |
| 72 | `72_ue_material.py` | `M_GeisshofTerrain` und Layer-Infos anlegen |
| 73 | `73_ue_vorschau.py` | Luftbild + Maske, `M_GeisshofVorschau` am Landscape (aktiv) |
| 81 | `81_ue_startpunkte.py` | `Start_Rebellen`, `Start_Regierung` setzen |
| 91 | `91_ue_objekte.py` | Platzhalter-Objekte (ersetzt durch 101/126) |
| 92 | `92_ue_kamera.py` | Viewport-Kamera aus `_log/kamera.json` |
| 93 | `93_himmel.py` | SkyAtmosphere, SkyLight, Nebel, Sonne (Grundaufbau) |
| 94 | `94_abend.py` | Abendstimmung |
| 95 | `95_strassen.py` | Strassen als flache Quader-Instanzen (`Welt_Strassen`) |
| 96/99 | `96_api.py`, `99_api.py`, `99_eingabe.py` | API-Abfragen, WASD/Maus-Eingabe |
| 97 | `97_auto.py` | Platzhalter-Auto `Auto_01` |
| 98 | `98_spieler.py` | `GM_Sakura` (Pawn ArchVisCharacter), GameMode-Override |
| 100 | `100_haus_import.py` | nur SM_Bauernhaus, `Welt_Haeuser` (ersetzt durch 101) |
| 101 | `101_haeuser_mix.py` | SM_Bauernhaus + SM_Scheune, Häuser nach Grösse (≥20 m → Scheune) |
| 113 | `113_vegetation.py` | 2-Modell-Bäume + Schilf (ersetzt durch 126 für Bäume) |
| 115 | `115_ue_buesche.py` | SM_Busch importieren, `Welt_Buesche` |
| 117/119/120 | Abendlicht + Nebelschwaden (LocalFogVolume), Feintuning (siehe wiki-03) |
| 122–125 | Himmel: Wolkenkuppel, Volumetric, Default (siehe wiki-06) |
| 126 | `126_vegetation5.py` | 5 Baummodelle (SM_Laub1/2/3, SM_Tanne1/2) in `Welt_Baeume_A/B/C`, gewichtet verteilt |
| 127 | `127_fundamente.py` | 3-m-Fundament unter jedes Haus (`Welt_Fundamente`), ans Haus gehängt, gegen schwebende Gebäude |

## Blender
| Skript | Zweck |
|---|---|
| `blender_bauernhaus_bauen.py` | Baut SM_Bauernhaus aus Code und exportiert `SM_Bauernhaus.fbx` |
| `blender_export_haus.py` | Nur Export des gewählten Mesh als `SM_Bauernhaus.fbx` |

Per MCP-Skript in der Blender-Sitzung gebaut (Code in der Chat-Historie, noch nicht als `.py` abgelegt): `SM_Scheune`, `SM_Laub1/2/3`, `SM_Tanne1/2`, `SM_Schilf`, `SM_Busch` (FBX in `export/assets`). Hinweis: die Blender-MCP-Verbindung setzt nach einem exec die Szene oft zurück → Modelle immer im selben exec exportieren.

## Nützliches
- **Screenshot ohne Claude-Fenster-Überlagerung:** Kamera mit `92_ue_kamera.py`, dann UE-Konsole `HighResShot 1600x900` → `Sakura/Saved/Screenshots/WindowsEditor/`. Nach einem Import den Inhaltsbrowser schliessen (verdeckt das Cmd-Feld). Vor Editor-Python PIE mit Escape beenden.
- **Nicht zweimal** `computer_open_application "Unrealeditor"` kurz nacheinander: startet eine zweite UE-Instanz (Projekt-Browser), schliessen.
- **device_bash (Datei schreiben) und UE-Konsolenlauf nicht im selben Schritt parallel** starten – UE liest sonst die alte Skriptversion.
- Computer-Zugriff läuft nach ~30 min Pause ab → `computer_resolve_access` + `computer_request_access` neu.

## Szenario-Datei
`scenarios/demo_geisshof.json`: Kacheln, Level, Startpunkte beider Seiten, Regeln.

## Konventionen
- Ergebnisse von UE-Skripten in `export\unreal\_log\<name>.txt`
- Weltkoordinaten in Daten: Meter ab Weltursprung (x Ost, y Nord, z Höhe − 500 m)
- Umrechnung nach UE: x·100, **−y·100**, z·100 (Zentimeter)
- Objekt-Actors im Level: `Welt_Strassen`, `Welt_Haeuser`, `Welt_Fundamente`, `Welt_Baeume_A/B/C`, `Welt_Schilf`, `Welt_Buesche` (Ordner Objekte)
