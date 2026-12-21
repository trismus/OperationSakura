# Operation Sakura – Wiki (Index)

Stand: 2026-11-17 · Pflege: nach jeder Arbeitssitzung kurz ergänzen.

## Wo bin ich? (Kurzüberblick)
Taktischer Shooter im Stil von Operation Flashpoint, 2030, Rebellen gegen Regierungsmacht, 6er-Squads, Echtzeit-Taktikkarte, Multiplayer, Zielgerät iPad Air 5, Unreal Engine 5.8 (Launcher-Version). Gelände kommt aus swisstopo-Daten über eine eigene Pipeline.

Daten-Stand (ganze Karte):
- **Alle 91 Kacheln auf L0** (6,5 × 3,5 km): Höhenmodell, Wasser-/Moormaske, Heightmap, Luftbild. `tile_status.csv` komplett.
- Ganzer **Reuss-Lauf** erfasst (Übersicht `export/unreal/_log/karte_uebersicht.png`).
- Für die ganze Karte abgeleitet: **2398 Strassenlinien** (`strassen_karte.json`), **1164 Häuser und 38517 Bäume** (`objekte_karte.json`).
- Noch nicht in UE: die ganze Karte wird als neues Level (Plan: `wiki-05`) importiert. Bisher ist nur der Geisshof-Block im Level `Geisshöfe`.

Stand im Level «Geisshöfe» (Demo-Block, in UE umgesetzt):
- Gelände (2×2 Kacheln, 1009×1009 Heightmap), Luftbild-Vorschau-Material
- Strassen als flache Instanzen, 13 Häuser (Modell **SM_Bauernhaus**), 962 Bäume (Platzhalter)
- Himmel, Sonne (Abendstimmung), Nebel
- Zwei Spielerstarts: `Start_Rebellen`, `Start_Regierung`
- Begehbare Figur (ArchVisCharacter) über `GM_Sakura`, Alt+P zum Testen
- Auto-Platzhalter `Auto_01` (nicht fahrbar)

## Wiki-Seiten
| Seite | Inhalt |
|---|---|
| wiki-00-index | diese Seite |
| wiki-01-arbeitsweise | Wie arbeite ich mit UE, Blender, Skripten, Claude. Typische Fallstricke |
| wiki-02-skripte | Katalog aller Skripte (Nummer, Zweck, Ein-/Ausgabe) |
| wiki-03-welt-und-objekte | Koordinaten, Level-Inhalt, Assets, Häuser/Bäume/Strassen/Himmel |
| wiki-04-offene-punkte | Was noch fehlt, Ideen, bekannte Probleme |
| wiki-05-plan-korridor-in-ue | Plan: ganze Karte als neues Level in UE (World Partition) |

Weitere Projekt-Dokumente: `konzept-operation-sakura`, `gelaende-pipeline` (v1.4), `gelaende-swisstopo-blender`, `demo-szenario-geisshof` (v0.3), `squad-design`, `squad-charaktere`, `operation-1-stellung-halten`, `unreal-setup`, `unreal-mcp-setup`.

## Wichtige Pfade (Windows)
| Was | Pfad |
|---|---|
| Gelände-Pipeline | `C:\Users\admin\Documents\OperationSakura\Gelaende\` |
| Skripte | `...\Gelaende\scripts\` |
| UE-Projekt | `C:\Users\admin\Documents\OperationSakura\Sakura\` (`Sakura.uproject`) |
| UE-Level | `/Game/Geisshöfe` |
| Logs der UE-Skripte | `...\Gelaende\export\unreal\_log\` |
| Blender-Assets | `...\Gelaende\export\assets\` (`SM_Bauernhaus.fbx`, `Bauernhaus.blend`) |
| Abgeleitete Daten | `...\Gelaende\derived\` (`objekte_karte.json`, `strassen_karte.json`, je Kachel Luftbild und Masken) |
| UE-Engine | `C:\Program Files\Epic Games\UE_5.8` |

## Glossar
- **LV95 / EPSG:2056**: Schweizer Landeskoordinaten (E, N in Metern)
- **Kachel (Tile)**: 500 m × 500 m; Weltraster 13×7 = 91 Kacheln
- **Block**: 4 Kacheln = 1009×1009 Heightmap = ein UE-Landscape (Test Geisshof)
- **Weltursprung**: E2670750 / N1242250, z_ref 500 m
- **L0–L3**: Detailstufen: L0 Gelände/Wasser/Nässe, L1 Strassen/Wege/Brücken, L2 Vegetation, L3 Häuser/Fiktionalisierung
- **HISM**: Hierarchical Instanced Static Mesh – viele Kopien eines Meshes in einem Actor (Häuser, Bäume, Strassen)
- **PIE**: Play In Editor (Alt+P)
- **MCP**: Schnittstelle, über die Claude Blender und UE steuert
