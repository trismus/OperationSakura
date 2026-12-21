# Wiki 09 – Projektordner auf dem Mac (19.11.2026)

**Gearbeitet wird nur noch in `~/Operation Sakura`.** Das Unreal-Projekt liegt in `~/Operation Sakura/Sakura`.

Wo ältere Docs (`squad-charaktere-animation`, `haltungen-umsetzung`, `wiki-08-licht`) `~/Documents/Operation Sakura` als Ort des laufenden Projekts nennen, ist das überholt.

## Was passiert ist
Am 19.11. lief der Editor aus `~/Documents/Operation Sakura/Sakura`, während Skripte, FBX-Exporte und MCP-Konfiguration in `~/Operation Sakura` lagen. Die heutige Arbeit im Projekt (Figuren auf dem Mannequin-Skelett, Tageslicht, Haltungen im C++) landete deshalb in Documents. Am Abend zusammengeführt:

- alter Windows-Stand in `~/Operation Sakura/Sakura` → umbenannt in `Sakura_alt_windows`
- aktuelles Projekt aus Documents → kopiert nach `~/Operation Sakura/Sakura` (Vergleich danach: identisch, 315 Dateien in `Content`)
- nicht mitkopiert, weil neu erzeugbar: `Intermediate`, `DerivedDataCache`, alle Win64-Binaries
- `_sicherung` (C++-Stand vor dem Haltungs-Umbau) mitkopiert
- Skripte `170_build_mac.py` und `171_neustart.py` auf den neuen Pfad gestellt
- geprüft: Editor aus dem neuen Ordner geöffnet, Level `Geisshöfe` geladen, im Play Tageslicht, texturierte Figur und Liegen gesehen

## Ordner
| Pfad | Inhalt |
|---|---|
| `~/Operation Sakura/Sakura` | Unreal-Projekt (Quelle der Wahrheit) |
| `~/Operation Sakura/Gelaende` | Geländedaten, Skripte (`scripts/`), Logs (`export/unreal/_log/`) |
| `~/Operation Sakura/Charaktere` | Figuren: `UE_Export_v3` (aktuelle FBX), `Skripte/rerig_mannequin.py`, `Mixamo/` (Animationen, noch leer) |
| `~/Operation Sakura/_sicherung` | Code-Sicherungen |
| `~/Operation Sakura/Sakura_alt_windows` | alter Windows-Stand, kann weg |
| `~/Documents/Operation Sakura` | Kopie von heute Abend, nicht mehr benutzen, kann weg, sobald alles bestätigt ist |

## Editor öffnen
- Projektdatei: `~/Operation Sakura/Sakura/Sakura.uproject`.
- Dialog «Convert Project»: **More Options → Skip conversion** (nie «Open a copy»). Ursache ist die `EngineAssociation` vom Windows-PC in der Projektdatei.
- Der Editor startet im Vorlagen-Level. `py "~/Operation Sakura/Gelaende/scripts/172_level.py"` lädt `Geisshöfe`.

## Offen
- Nach dem ersten C++-Build im neuen Ordner entsteht `Intermediate` neu; der erste Build dauert länger.
- `EngineAssociation` dauerhaft auf die Mac-Installation setzen, Startlevel auf `Geisshöfe` stellen.
- Dateinamen mit Umlaut (`Geisshöfe.umap`) sind auf dem Mac in zwei Unicode-Schreibweisen möglich. In Skripten den Pfad `/Game/Geisshöfe` verwenden, nicht den Dateinamen vergleichen.
