# Wiki 04 – Offene Punkte und Ideen

Stand 2026-11-17. Reihenfolge ist ein Vorschlag, keine Festlegung.

## Neu: Reuss-Korridor (Daten fertig, UE-Import offen)
- 36 Kacheln entlang des ganzen Reuss-Laufs im Raster (15 Kacheln mit Fluss + 1 Kachel Umland) sind auf L0: Höhenmodell, Nass-/Wassermaske, Heightmap (r16), Luftbild. Strassen für den ganzen Korridor liegen in `derived/strassen_fluss.json` (831 Linien, 13 000 Punkte).
- Der Fluss läuft von NW (Spalte 0–2, Zeilen 5–6) über den Geisshof (Spalten 3–4) nach SO und dann nach Süden (Spalte 6, Zeilen 0–2). Übersichtsbild: `export/unreal/_log/fluss_uebersicht.png`.
- Die **Reuss-Brücke** ist gefunden: Strassen queren den Fluss bei ca. E 2'670'640–2'670'680 / N 1'241'337 (Kachel `E2670500_N1241000`, 25 m im Wasser). Eine zweite, lange Querung (80 m) bei E 2'668'790 / N 1'242'913 muss geprüft werden (Brücke oder Fehler in den Daten).
- Neue Strassenklassen im Korridor: Objektart 9, 10 und 20 (zusätzlich zu 11, 15, 16). Bedeutung und Breiten sind noch ungeprüft.
- Skript: `110_fluss_kacheln.py` (siehe `wiki-02-skripte`). Noch nicht gemacht: Import der Kacheln in UE (World Partition oder mehrere Landscapes), Strassen/Objekte für den Korridor, Fluss modellieren.

## Als Nächstes
1. **Korridor in UE**: Landscapes für die 36 Kacheln anlegen (Plan für World Partition oder Proxies, Test auf iPad).
2. **Rebellen als festen Spawn**: GameMode so anpassen, dass die Figur bei `Start_Rebellen` startet (aktuell zufällig).
3. **Weitere Haustypen** in Blender: Scheune, Schopf, Wohnhaus. Dann Typ pro Haus zuordnen (Grösse/Seitenverhältnis).
4. **Texturen** statt Einzelfarben (Putz, Holz, Ziegel), gemeinsames Atlas-Material für Mobile.
5. **Bäume**: Platzhalter durch Low-Poly-Bäume (Nadel/Laub) mit LOD ersetzen.
6. **Auto fahrbar** machen (einfaches Fahrzeug-Pawn oder Chaos-Vehicle).
7. **Abendstimmung** feinjustieren (wärmer, weniger violett).

## Gelände und Daten
- Echte **Landscape-Layer** mit Physical Materials (Python kann Layer-Namen nicht setzen, UI-Weg oder Render-Target-Import nötig)
- **Flussbett und Ufer modellieren**: swissALTI3D zeigt den Wasserspiegel flach, das Bett fehlt (Profil entlang der Mittellinie)
- swissALTI3D: Nähte durch verschiedene Aufnahmejahre prüfen (im Korridor mehrere 1-km-Kacheln)
- Strassenbreiten (Objektart 9/10/11/15/16/20) prüfen
- Wald-Layer (`swisstlm3d-wald`) ist per identify nicht abfragbar
- Sichtlinie zwischen den beiden Startpunkten berechnen
- Nur 33 ha spielbares Land im Geisshof-Block, evtl. zu klein (mit dem Korridor gelöst, wenn er importiert ist)
- Sechs Squad-Plätze pro Seite um die Startpunkte
- `tile_status.csv`: nachgeführt, 36 Korridor-Kacheln + Oberwil (2) auf L0

## Technische Schulden
- Veraltetes Asset `M_Geisshof` im Ordner `/Game/Sakura/World/Materials` (nicht löschbar), ungenutzte Materialien `M_GeisshofTerrain`, `LI_*`, `M_Haus_Wand/Dach`, `M_Baum_*` evtl. aufräumen
- `GameDefaultMap` auf `Geisshöfe` stellen
- Das Bauernhaus-Modell ist jetzt als Skript `blender_bauernhaus_bauen.py` reproduzierbar (noch nicht erneut ausgeführt)
- Die Rohdaten-Skripte können vorhandene `.tif`-Dateien in `derived/` nicht überschreiben (Löschrechte). `110_fluss_kacheln.py` überspringt deshalb `10_dem.py`, wenn die Datei schon existiert

## Ideen
- Mehr Häuser fiktionalisieren (L3): Grundrisse leicht verändern, damit nichts 1:1 ein reales Gebäude ist
- Deckung in Gebäuden: Innenraum-Box hinter Fenstern
- Taktikkarte aus denselben Daten
