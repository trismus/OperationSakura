# Gelände Oberwil-Lieli in Unreal Engine 5

Stand: vorbereitet, **in Unreal noch nicht getestet**. Das Blender-Skript und die Datenskripte sind gelaufen, die FBX-Dateien sind geprüft (Namen, Anzahl). Das Unreal-Skript `aufbau_unreal.py` ist neu und noch nie ausgeführt worden. Fehler erscheinen pro Schritt im Output Log.

## Dateien

| Datei | Zweck |
|---|---|
| `tools/unreal/daten_fuer_unreal.py` | erzeugt Landscape-Dateien, `baeume.csv`, `strassen.json` (ohne Blender) |
| `tools/unreal/export_blender_unreal.py` | Blender: FBX, `haeuser.csv`, `materialien.json` |
| `tools/unreal/aufbau_unreal.py` | Unreal: Materialien, Meshes, Häuser, Bäume, Splines |
| `Gelaende/oberwil-lieli/unreal/landscape/` | `heightmap_1009.r16`, `schicht_*.png` (Gras, Stoppel, Acker, Wald, Strasse), `landscape_parameter.json` |
| `Gelaende/oberwil-lieli/unreal/baeume.csv` | 11'465 Bäume in Unreal-Koordinaten (cm), Variante, Drehung, Skalierung, Farbe |
| `Gelaende/oberwil-lieli/unreal/strassen.json` | 198 Strassen-/Bachlinien mit Höhe (cm) |
| `Gelaende/oberwil-lieli/unreal/haeuser_module.csv` | 10'727 Hausmodule (Modul, Position, Drehung, Skalierung, Putz-/Dachfarbe) in Unreal-Koordinaten |
| `Gelaende/oberwil-lieli/unreal/blender/` | `baukasten.fbx` (30 Module), `schiessanlage.fbx`, `gebaeude_rest.fbx`, `baeume_varianten.fbx`, `materialien.json` |
| `tools/gelaende/haeuser_module.py`, `haeuser_baukasten_blender.py` | Modulbaukasten: Platzierung aus dem Inventar, Module und Zusammenbau in Blender |

## Koordinaten

Blender: 1 Einheit = 1 m, X Ost, Y Nord, Z = Höhe über Meer − 500 m, Nullpunkt = Gebietsmitte (LV95 E 2672500 / N 1243000).
Unreal: cm, Y gespiegelt. `x_ue = x·100`, `y_ue = −y·100`, `z_ue = z·100`. Norden zeigt also nach −Y.
FBX-Export mit Forward −Y, Up Z, Skalierung «FBX All».

## 1. Landscape importieren (von Hand)

Landscape-Modus, Manage, New, Import from File:

- Heightmap File: `heightmap_1009.r16` (oder die PNG `heightmap_1009_16bit.png`)
- Resolution 1009 × 1009, Section Size 63 × 63 Quads, 1 Section pro Component, 16 × 16 Components
- Location X −70000, Y −70000, Z 5464.59
- Scale X 138.8889, Y 138.8889, Z 23.6547
- Layer: Gras, Stoppel, Acker, Wald, Strasse, je mit der passenden `schicht_*.png`

Die Werte stehen auch in `landscape/landscape_parameter.json`. Z 23.6547 und Location Z 5464.59 sind so gerechnet, dass der Rohwert 0 bei 494,09 m und 65535 bei 615,20 m liegt und der Blender-Nullpunkt (500 m) bei Z = 0 bleibt.
Das Landscape-Material mit den 5 Layern ist noch nicht gebaut.

## 2. Rest aufbauen (Skript)

1. Plugin «Python Editor Script Plugin» aktivieren.
2. Pfade am Anfang von `aufbau_unreal.py` prüfen (`ROOT`).
3. Unreal-Konsole: `py "C:\...\OperationSakura\tools\unreal\aufbau_unreal.py"`, oder Tools, Execute Python Script.
4. Das Skript legt Materialien (`M_Einfach`, `M_Folie`, `M_Baum` und je eine Instanz pro Blender-Material), die 130 Häuser als Modulbaukasten (30 Module, 10'727 Instanzen, Putz- und Dachfarbe pro Haus als Custom Data), die Schiessanlage, die Gebäudereste, 11'465 Bäume (Instanced Static Mesh, Farbe pro Instanz) und 198 Splines unter `/Game/Sakura/Operation1` an.
5. Level speichern.

## 3. Kontrolle

- Schützenhaus H100 steht bei etwa X −9485, Y 9766 (Modul-Instanzen mit `haus` = H100), die Schiessplattform zeigt Richtung Scheibenanlage.
- Scheibenanlage bei etwa X 17270, Y 24500, Z 6830 (300 m vom Haus).
- Die Nummern 1 bis 11 am Schiessstand sind lesbar und nicht gespiegelt.
- Häuser stehen auf dem Landscape, nicht darin oder darüber. Die Sockelmodule füllen Hänge bis 4 m auf. Bei Abweichungen von mehr als etwa 1 m prüfen, ob die Heightmap-Pixel um eine halbe Zelle verschoben sind (Resize von 2800 auf 1009 Pixel).
- Falls alles gespiegelt wirkt: FBX-Achsen im Export ändern (Forward Y statt −Y) und neu exportieren.

## Bekannte Lücken

- Landscape-Material (5 Schichten, Nahdetail) fehlt.
- Blender-Shader werden nicht übernommen: Farben aus `materialien.json`, Baumfarbe per Custom Data (falls der Node `PerInstanceCustomData3Vector` in deiner UE-Version fehlt, nur Parameterfarbe).
- `Gebaeude` (Komplexfälle) hat nur eine graue Einheitsfarbe, keine Luftbild-Textur.
- Keine Kollision, kein Nanite, keine LODs. Für die Bäume später Nanite-Foliage oder PCG prüfen.
- Strassen sind nur Splines ohne Mesh, Bäche ebenso.
- Himmel, Licht und Nebel fehlen (Sky Atmosphere, Directional Light, Height Fog).
