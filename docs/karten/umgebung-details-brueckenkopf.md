# Umgebung & Details Brückenkopf (Stand 2026-11-23)

## Was dazukam
- **Grundstücke (888 Wohnhäuser):** Vorplatz (Rasengitter/Verbund/Kies) auf der Strassenseite mit Zufahrt bis zum Strassenrand, Gartenweg ab Haustür, Briefkasten, grüner Container. Gartenränder pro Seite (stoppen an Strasse, Wasser, Nachbarhaus/Mittellinie).
- **Einfriedungen** nach Street-View-Beobachtung: Thuja-/Lorbeerhecke, Lattenzaun, Staketenzaun, Maschendraht, Mauer oder keine – mit Lücken für Einfahrt und Gartentor.
- **Gartenobjekte:** Bäume, Sträucher, Gartenhaus, Holzbeige, Bank, Wäschespinne, Trampolin.
- **OSM:** Parkplätze (Asphalt), Zufahrten (driveway/parking_aisle), Pools, Bäume/Baumreihen, Bänke, Bushaltestellen, Strommasten/-leitungen, Post- und Abfallkästen.
- **Strassenmöblierung:** Laternen alle ~33 m im Dorf, Leitpfosten ausserorts, Hydranten.
- **Fahrbahnmarkierungen** (Hauptstrassen TLM-Art 9/20/21): Mittellinie 3/6 m gestrichelt, Randlinien mit Lücken an Einmündungen, gelbe Fussgängerstreifen an OSM-Crossings (18 Stück). 2300 Quads.
- **Signale:** Ortstafeln Rottenschwil/Unterlunkhofen (Ein- und Ausfahrt), «Kein Vortritt» an Einmündungen in Hauptstrassen, Fussgängerstreifen-Signale.
- **ARA:** 1.8 m Maschendrahtzaun mit Tor, Baumreihe Nord, Geländer an allen Becken, Räumerbrücken (Becken 0/1/4/5), gelb gerahmte Abdeckungen (2/3), Stege, Treppen, Rohre, Tank-Geländer und Leitern, Laternen. (Keine Street View vorhanden – Details aus Luftbild.)
- **Vegetation neu:** Laub-/Nadelbäume und Büsche als Karten-Modelle mit Foliage-Shading (Subsurface), echte Blattkarten-Texturen, Rinde mit vertikalen Furchen. Ersetzt die alten SM_Laub/Tanne/Busch in **beiden** Karten. 176 322 Grasbüschel mit Wiesenblumen, nur wo das Luftbild grün ist.
- **Untergrund:** «ruhiges» Luftbild – Gebäude und deren Schatten wegretuschiert (Inpainting), Schatten aufgehellt; dazu Detail-Textur (4 m Kachelung), matt.

## Mengen im Spiel
63 Kachel-Actors; 862 Laternen, 481 Briefkästen, 260 Container, 227 Leitpfosten, 196 Hydranten, 173 Gartenhäuser, 28 Vortritt-, 45 Fussgänger-Signale, 18 Ortstafeln, 2110 Garten-/OSM-Bäume, 2942 Sträucher, 176k Grasbüschel.

## Skripte (Gelaende/scripts)
- 360_bk_umgebung.py – Planung aller Objekte (numpy/scipy) → umgebung.npz/json, gras.json
- 310_bk_strassen.py – zusätzlich markierung.npz (Sicherung: _sicherung_310_bk_strassen.py)
- 361_blender_umgebung.py – 20 Props SM_UM_*, Boden-/Zaun-/Markierungskacheln, SM_UM_ARA
- 362_bk_umgebung_import.py – UE-Import, Materialien UM_*, Instanzen
- 364_bk_texturen.py – Schilder-Atlas, Boden- und Zauntexturen
- 365/366/370 – Vegetations-Texturen, Blender-Modelle, Import
- 368/369 – ruhiges Luftbild + Bodenmaterial
- 371 Diagnose, 372 setzt Instanz-Flag; umgebung_runde.sh = kompletter Lauf

## Lehren
- Materialien auf HISM brauchen `used_with_instanced_static_meshes=True`, sonst grau.
- Blueprint im Commandlet: `spawn_actor_from_class(BP.generated_class(), …)`.

## Grenzen / offen
- Rottenschwiler Dorfstrasse ist TLM-Art 10 → keine Mittellinie (wie real oft auch).
- Schilf-Modell noch alt; alte LODs von SM_Laub übernommen.
- Quellen: OSM (ODbL), swisstopo TLM/Luftbild, Street View nur als visuelle Referenz.
