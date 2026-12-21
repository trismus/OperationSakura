# Reuss-Brücken Brückenkopf (Stand 21.11.2026, abends)

Die zwei Brücken, die bei der Reuss-Brücke (Rottenschwil AG) über den Fluss gehen, nachgebaut, mit massiven Übergängen ans Ufer. Gehört zu Stufe L1 (Strassen/Wege/Brücken) der Karte «Brückenkopf» (`karte-brueckenkopf.md`). Strassen und Gebäude rundherum: `strassen-gebaeude-brueckenkopf.md`.

## Vorlage
- Street-View-Link des Nutzers: Rottenschwil, Hauptstrasse, Kamera bei WGS84 47.3191501 / 8.3741738 → LV95 E 2'670'730 / N 1'241'341 (UE x≈−2000 / y≈90900), genau am Ostende der Brücken.
- Im Luftbild (swissIMAGE) und in Street View sind es **zwei parallele Brücken** über die Reuss, Achse Ost-West:
  - **Strassenbrücke** (Hauptstrasse, einspurig): genietete **Stahl-Fachwerkbrücke mit halbparabolischem Obergurt** (grau-grün). Welt-y ≈ −913,5.
  - **Fussgänger-/Velobrücke**: flaches Deck mit Betonpfosten + Metallgeländer, ~7,5 m nördlich daneben, Welt-y ≈ −906.
- Die echte Strassenbrücke ist ca. 90 m lang (TLM-Segment x −130,6…−41 Welt-m); gebaut sind 80 m Deck (x −125…−45), der Rest sind die Rampen. Deck ~3 m über dem Wasserspiegel (380 m). Bett unter den Brücken ~377 m.

## Umsetzung
- Modelle parametrisch in Blender (Szene `bruecke_bau`), FBX in `export/assets/bruecken/`:
  - `SM_Bruecke_Fachwerk` (1024 Verts): Deck 80 × 4,2 m, zwei Fachwerkträger, Obergurt parabolisch von 1,2 m auf 5,2 m, 10 Felder.
  - `SM_Bruecke_Steg` (2352 Verts): Deck 80 × 2,8 m, Geländer, zwei Betonpfeiler 16 m tief.
- In UE unter `/Game/Sakura/World/Brueckenkopf/`, Materialien `M_Bruecke_Stahl`, `M_Bruecke_Beton`, Kollision komplex-als-einfach, Profil BlockAll. Actors `Bruecke_Fachwerk` (Deck 383,2 m), `Bruecke_Steg` (Deck 383,0 m) im Ordner `Objekte/Bruecken`, Startpunkt UE x=−12500, 80 m nach Osten.
- **Übergänge (21.11. abends, ersetzt die Widerlager):** Die alten `Widerlager_*`-Blöcke standen neben einer Lücke — das Deck endete 4–6 m vor dem Land über dem abgesenkten Ufer, die Brücke war nicht begehbar. Jetzt `Bruecken_Rampen` (`SM_BK_Rampen`): je Ende ein massiver Betonkörper mit Auflagerbank, Rampe vom Deck bis auf Geländehöhe (Landpunkte x −131,5 und −40,5), 9 m tief, mit Brüstungen. Erzeugt in `310_bk_strassen.py` (Abschnitt Rampen) → `311_blender_strassen.py` → `312_bk_strassen_import.py`.
- **Begehbar, gemessen:** Spielerfigur läuft über beide Brücken von Ufer zu Ufer; die KI-Gruppe Falke überquert sie ebenfalls (siehe `strassen-gebaeude-brueckenkopf.md`).
- **Brücken aus dem Luftbild retuschiert:** `luftbild_8192x4096.jpg` ohne die aufgemalten Brücken, `282_luftbild_reimport.py`. Dabei die korrigierte Maske `layer_wasser.png` nutzen.
- Skripte: `280_bruecken_import.py` (Brücken), `310`/`311`/`312` (Rampen zusammen mit den Strassen), `282` (Textur). `281_widerlager.py` ist überholt — nicht mehr ausführen, es würde die alten Blöcke wieder setzen.

## Offen / zum Verfeinern
- Flügelmauern schräg ins Ufer, Fahrbahn-Markierung, Geländer feiner; Geländer des Stegs bis über die Rampe ziehen.
- Retusche lässt eine minimale Rechteck-Kante im Luftbild; nach einem Neu-Stitch (`250_bk_stitch.py`) muss sie erneut laufen.
- Zweite Querung weiter nördlich (E 2'668'790 / N 1'242'913) liegt knapp ausserhalb des Blocks — nicht gebaut.
