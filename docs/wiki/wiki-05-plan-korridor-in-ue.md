# Wiki 05 – Plan: Reuss-Korridor in Unreal (Vorschlag, noch nicht umgesetzt)

Stand 2026-11-17. Ziel: die 36 Korridor-Kacheln (Wiki 04) als eine spielbare Karte in UE 5.8, die auch auf dem iPad Air 5 läuft.

## Ausgangslage
- Korridor liegt in den Spalten 0–7, Zeilen 0–6 des Rasters (56 Kacheln im Rechteck, 36 davon mit Daten).
- Rechteck = 8 × 7 Kacheln zu 504 Quads → **4033 × 3529 Samples** Heightmap (ca. 28 MB als 16 Bit).
- Per Python lässt sich die Landscape nicht importieren. Der Import läuft über den Landscape-Dialog in UE (wie beim Geisshof). Ein einziger Import ist viel besser als 36.

## Vorschlag
1. **Eine grosse Landscape statt 36 kleiner.** Alle `heightmap_q504.r16` werden per Skript zu einer Datei zusammengesetzt (Kachelränder werden geteilt, Nähte sind schon geprüft). Leere Rechteck-Flächen ohne Daten werden mit der nächstliegenden Höhe aufgefüllt und weich ausgeblendet (kein Kliff am Rand), und im Spiel durch Nebel, Wald und Karten-Grenze verdeckt.
2. **World Partition einschalten** (neues Level, WP aktiv, Landscape automatisch in Zellen gestreamt). Zellgrösse 504 m = eine Kachel, Ladeabstand ca. 1 km. Dedicated Server braucht das ebenfalls (Hostinger KVM 2 hat wenig RAM).
3. **Import im Dialog:** 4033 × 3529, Sektionen 63 Quads, 2×2 Subsections (wie Geisshof, 63 Quads pro Komponente), Z-Skala 78.125, XY-Skala 99.20635. Danach Position per Skript auf die NW-Ecke setzen (Ort = Mitte-Eigenheit, siehe Wiki 01).
4. **Material:** Luftbild nur als Entwicklungs-Ansicht. Für die Mobile-Fassung kommt ein Layer-Material (Gras, Acker, Wald, Weg, Moor, Wasserrand) mit wenigen Texturen. Das Luftbild der 36 Kacheln hat sonst ca. 600 MB und überfordert das iPad.
5. **Objekte pro Kachel streamen:** Häuser, Bäume, Strassen kommen weiter als Instanz-Actors, aber pro Kachel ein Actor (Ordner `Objekte/<kachel>`), damit World Partition sie mit der Kachel lädt. `90_objekte.py` läuft dafür für den ganzen Korridor.
6. **Fluss:** Wasserfläche als Fluss-Mesh/Wasser-Material auf Höhe des Wasserspiegels, Flussbett aus Profil entlang der Mittellinie in `edits/` (Wiki 04).
7. **Level:** Ein neues Level `Reuss` statt `Geisshöfe`. `Geisshöfe` bleibt als Test-Level.

## Reihenfolge
1. Skript `120_stitch_korridor.py`: Heightmap + Wassermaske zusammensetzen → `export/unreal/_korridor/` (Heightmap .r16, Layer-PNGs, Manifest mit Position). Ich kann es ohne UE machen.
2. Du (oder Claude per Computer-Use): in UE neues Level mit World Partition anlegen, Landscape importieren.
3. Skripte: Position setzen, Material, Himmel/Licht (bestehende Skripte), Objekte pro Kachel.
4. Strassen und Brücken (Brücke bei E 2'670'660 / N 1'241'337) einsetzen.
5. Test auf dem iPad (Frameraten, Speicher).

## Offene Entscheide
- **Auflösung:** 1 m (504 Quads/Kachel, wie jetzt) oder 2 m (252 Quads, 4× weniger Daten) für den Rand weit weg von den Einsatzgebieten?
- **Kartengrenze:** harte Grenze am Rand des Korridors oder Wald/Nebel?
- **Welche Kachel zuerst** spielbar machen (Geisshof ist bereit, Rest braucht Objekte).
