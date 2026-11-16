# Gelaende-Pipeline (swisstopo -> Blender)

Baut den Spielausschnitt um die Schiessanlage Oberwil-Lieli (LV95 E 2671800-2673200, N 1242300-1243700, 1400 x 1400 m).
Voraussetzungen: Python 3.13, numpy, scipy, rasterio, Pillow, `bpy` (pip install bpy).
Die Skripte erwarten ihre Arbeitsordner unter `/home/claude/work/` (dl, ortho, data, out, out2); Pfade am Dateianfang anpassen.

Reihenfolge:
1. `fetch.py <zielordner>`: swissALTI3D und swissSURFACE3D (0,5 m) ueber die STAC-API laden. Luftbild per WMS (ch.swisstopo.images-swissimage, 4 Kacheln zu 700 m, 0,25 m/px, BBOX in E,N-Reihenfolge) nach `ortho/` laden.
2. `process.py`: DEM/DSM mosaikieren, Luftbild zu 5600 px zusammensetzen.
3. `fetch_vectors.py`: swissTLM3D Strassen/Wege und Gewaesser.
4. `landcover.py`: Bodenbedeckung (Gras/Stoppel/Acker/Wald) aus dem Luftbild. Masken ohne Alpha speichern (PIL verrechnet sonst Farbe mit Alpha).
5. `build2.py`: Blender-Szene (Terrain, Gebaeude, Baeume, Strassen, Gewaesser, Himmel, Kameras) und Masken fuer die Engine.
6. `pack2.py`: Textur in die .blend packen. `export_heightmap.py`: Heightmap fuer die Engine.

7. `baumpositionen.py` exportiert die Baumpositionen (nach `build2.py` laufen lassen), `baeume_blender.py` baut die Baum-Varianten und verteilt sie in Blender. Die alten Kegelbäume in `build2.py` sind damit ersetzt (in der abgelegten .blend bereits entfernt).

8. `gebaeude_inventar.py` zerlegt die Gebäudemaske in Einzelhäuser und schreibt das Inventar (CSV/JSON/GeoJSON, Karte). `haeuser_blender.py` baut daraus die detaillierten Häuser in Blender und entfernt die alten Klötze.

9. `schiessanlage_blender.py` baut Schiessplattform am Schützenhaus H100 und die Scheibenanlage (nach `haeuser_blender.py` ausführen).

10. `haeuser_module.py` (Platzierung, ohne Blender) und `haeuser_baukasten_blender.py` (Module + Zusammenbau) ersetzen `haeuser_blender.py`.
11. Unreal-Export und Aufbau: siehe `tools/unreal/README_unreal.md`.

Hinweis: Das Bodenmaterial mit Nahdetail wurde danach direkt in Blender gebaut (siehe `docs/gelaende-swisstopo-blender.md`) und ist in der abgelegten .blend enthalten, aber noch nicht in `build2.py`.
Quelle der Daten: swisstopo. Nutzungsbedingungen vor Veroeffentlichung pruefen.
