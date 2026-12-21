# Brückenkopf: Gebäude der ganzen Karte (Stand 22.11.2026)

Ergänzt `strassen-gebaeude-brueckenkopf` (dort: die 38 von Hand gestalteten Bauten an der Brücke). Damit ist der dortige und der in `karte-brueckenkopf` stehende Punkt «übrige ca. 390 Gebäude fehlen» erledigt — es waren 1162.

## Stand
- Alle Gebäude im Block stehen: **1162 automatisch gebaute** (Dorfkern Rottenschwil, Unterlunkhofen am Osthang, Höfe, Weiler im Westen) plus die 38 von Hand. Zusammen rund 127'000 Dreiecke für die automatischen.
- Verteilung auf 23 der 36 Kacheln; die dichtesten: Unterlunkhofen (Spalten 6–8) und Rottenschwil (Spalten 3–4, Zeile 2–3).
- Nicht gebaut: 24 Kleinstbauten unter 14 m², 4 schmaler als 2,5 m, 5 die über den Kartenrand ragen.

## Ablauf
1. Umrisse: OpenStreetMap über Overpass, ganzer Block → `raw/gebaeude/osm_karte.json` (© OpenStreetMap-Mitwirkende, ODbL). Der Hauptserver gab mehrfach 502/Timeout; funktioniert hat der Spiegel `maps.mail.ru/osm/tools/overpass`.
2. `330_bk_gebaeude_karte.py`: rechnet nach Welt-m, lässt die 38 Handbauten aus (über die OSM-Nummer) und vergibt je Gebäude Art, Farben und Höhen. Zufall ist fest an die OSM-Nummer gebunden — ein neuer Lauf gibt dasselbe Dorf. Ergebnis `derived/gebaeude_karte_plan.json`.
3. `331_blender_gebaeude_karte.py` (in Blender): nutzt die Bauteile aus `322_blender_gebaeude.py`, ein Mesh je 500-m-Kachel `SM_BK_Geb_K_<Spalte>_<Zeile>`.
4. `323_bk_gebaeude_import.py` importiert alle `SM_BK_Geb_*`; die Kachel-Actors liegen in `Objekte/Gebaeude/Karte`. Danach `324_bk_veg_freistellen.py` (liest jetzt beide Pläne): 265 Bäume/Büsche/Schilf in oder an Häusern entfernt.

## Regeln der Automatik (`330`)
- Unter 30 m² oder `roof`/`carport`: Schopf bzw. offenes Dach.
- Unter 60 m² oder `garage`: Garage (Tor).
- Über 700 m² oder gewerblich/landwirtschaftlich getaggt: Halle — Holz mit Satteldach (Hof) oder Blech mit Flachdach (Gewerbe), Traufe aus der nDSM-Höhe (4,5–9 m).
- 300+ m², langgestreckt, ohne Angabe: zur Hälfte Scheune.
- Sonst Wohnhaus: 2 Stockwerke, grössere teils 3; Stockwerke aus der nDSM-Höhe, wo sie deutlich abweicht. Sattel bei rechteckigem Umriss, sonst Walm; 3-Stöcker teils Flachdach mit Attika. Putz weiss/creme/beige/grau, Ziegel rot/braun/dunkel, gut ein Fünftel mit grünen Läden.
- Kirche/Kapelle nach OSM-Angabe: hohes Satteldach, aber **ohne Turm**.
- Boden: Erdgeschoss auf der höchsten Geländehöhe am Umriss, Sockel bis unter die tiefste (186 Häuser stehen so am Hang mit über 3 m Sockel).

## Bekannte Grenzen
- Art und Farbe sind geraten, nicht nach Street View — nur die 38 an der Brücke sind nachgesehen.
- Keine Kirchtürme, keine markanten Einzelbauten (Schulhaus, Gemeindehaus) als solche erkennbar.
- Häuser am Hang haben einen hohen blinden Sockel statt eines Untergeschosses.
- iPad nicht geprüft; ein Mesh je Kachel ohne LOD.

## Nebenbei
- Die Hilfsskripte liegen jetzt auch im Projekt: `scripts/ue_job.sh` (Commandlet-Stapel) und `scripts/ue_foto.sh <Name> "<Optionen>"` (Entwicklerlauf mit Foto).
- Korrektur zu `strassen-gebaeude-brueckenkopf`: Die Strassen liegen in 34 Kacheln, nicht 35.
- `324` prüft jetzt nach dem Entfernen die Instanzzahl. Der Lauf vom 21.11. hatte seine 29 Entfernungen nicht behalten (Ursache unklar); der Lauf vom 22.11. hat gegriffen (Kontrolllauf: 0 übrig).
