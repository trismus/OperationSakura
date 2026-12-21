# Begehbare Wohnhäuser – Brückenkopf

Stand 22.11.2026. Alle Wohnhäuser der Karte Brückenkopf sind von innen begehbar. Spieler und KI können hinein, und der Spieler kann über die Treppen in alle Geschosse.

## Umfang
- **Karte (automatisch):** 975 von 976 Wohnhäusern sind begehbar. Alle haben vollständige Treppen bis ins oberste Geschoss. 173 davon haben Aussenstufen, weil sie am Hang stehen.
- **Von Hand gebaut (Brücke):** 15 Häuser sind begehbar, darunter Restaurant Hecht (3 Geschosse), MFH 240–242, Hof 25 und 167.
- **Nicht begehbar:** ARA, Scheunen, Garagen, Schuppen und Häuser mit stock 0. Diese sind weiterhin geschlossene Hüllen.
- **Bedingung für "begehbar":** `stock ≥ 1`, Dachart sattel, walm oder flach, Grundriss mindestens 4 × 5 m.

## Bauregeln (`haus_begehbar` in 322)
- **Wände:** 0.24 m dick, Aussen- und Innenhaut mit Laibungen.
- **Geschosshöhe:** H = traufe / stock, mindestens 2.45 m. Brüstung 0.9 m, Fenstersturz min(2.25, H − 0.3).
- **Fenster:** offene Löcher, Anzahl k = int((L − 1) / 3.1) pro Wand. Keine Fenster an Wänden kürzer als 3.4 m und an Wänden, die an ein anderes Gebäude grenzen.
- **Tür:** 1.4 m breit, ohne Türblatt. Das Navmesh braucht diese Breite: bei 1.1 m ging die KI um das Haus herum.
  - Die Tür kommt in die Wand mit dem kleinsten Abstand zum Gelände. Erlaubt ist ein Abstand von −0.35 bis 4.3 m.
  - Bei mehr als 0.35 m Abstand gibt es Aussenstufen aus Beton (0.3 m Auftritt).
- **Treppen:** gerade Läufe, 1.0 m breit mit 0.27 m Auftritt (Ersatz: 0.9 / 0.25), Steigung etwa 0.19 m.
  - Die Suche probiert beide Hausachsen, beide Richtungen und Bandlagen in 0.5-m-Schritten.
  - Vor und hinter dem Lauf müssen je 0.6 m frei sein.
  - Die erste Treppe hält Abstand zur Tür. Jede weitere beginnt nahe dem Austritt der vorherigen.
- **Decken:** Oberseite 'boden', Unterseite 'decke' 0.2 m tiefer, Treppenloch mit Seitenflächen.
- **Dächer:**
  - Flachdach mit Attika (geschlossen).
  - Satteldach mit Giebeln und Überstand.
  - Walmdach: nur der Überstand-Ring ist als Unterseite modelliert.

## Lehren
- **Treppenloch nicht an die Wand legen:** `tessellate_polygon` füllt ein Loch, das die Aussenkontur berührt. Das Loch muss deshalb 0.01 m nach innen eingerückt sein (nicht 0.05 m nach aussen erweitert). Sonst schlägt man auf Stufe 5 mit dem Kopf an.
- **Unterseiten werden schwarz:** Das SkyLight hat eine schwarze untere Hemisphäre, Flächen mit Normale nach unten bleiben dunkel. Lösung über Emissive in den Materialien:
  - 'decke' k = 0.32
  - 'innen', 'boden', 'treppe' k = 0.12
- **Alte Duplikate prüfen:** Unter `/Brueckenkopf/Strassen/` lagen alte, nicht begehbare Kopien von SM_BK_Geb_ARA, _Hof, _HofNord und _Rottenschwil. Sie hatten WorldGridMaterial und eigene Actors im Level.
  - Folge: Z-Fighting an den Fassaden, und die Fenster sahen von aussen zu aus.
  - Mit `327_bk_geb_aufraeumen.py` entfernt (Actors und Assets).

## Tests (im Spiel gemessen)
- **Hineinlaufen:** Hecht, Hanghaus (über die Aussenstufen), 3-Geschosser und Normalhaus. Alle Figuren standen 12–14 m hinter der Tür auf Erdgeschosshöhe.
- **Treppen:** alle vier Häuser erreichen das OG, z. B. Hecht 387.80 m bei Soll 387.78 m.
- **2. OG:** Hecht 390.60 / 390.58, 3-Geschosser 412.06 / 412.04.
- **KI:** Mission `bk_test_ki_haus` (2 Mann, Wegpunkt 6 m im Hecht). Beide stehen danach im Haus.

## Kosten
- Gebäude der Karte: etwa 695k Dreiecke, vorher etwa 127k. Für das iPad ist das viel. Noch nicht auf dem iPad gemessen. Kandidaten für LOD oder HLOD.

## Grenzen / offen
- Offene Grundrisse ohne Innenwände, keine Möbel.
- Fenster ohne Glas, Türen ohne Türblatt.
- Estrich und Flachdächer nicht begehbar.
- Kein eigenes Innenlicht. Die Helligkeit kommt nur vom Emissive.

## Skripte
- `322_blender_gebaeude.py`: Handbau-Meshes inkl. `haus_begehbar`, schreibt `derived/haeuser_begehbar_bruecke.json`.
- `331_blender_gebaeude_karte.py`: Kachel-Meshes `SM_BK_Geb_K_<c>_<r>`, schreibt `derived/haeuser_begehbar_karte.json` (Laufzeit ca. 70 s).
- `323_bk_gebaeude_import.py`: UE-Import inkl. Emissive-Materialien.
- `324_bk_veg_freistellen.py`: Vegetation aus Gebäuden entfernen (265 Instanzen).
- `327_bk_geb_aufraeumen.py`: alte Duplikate entfernen.
- Tests: `haus_tests*.sh`, `haus_fotos*.sh`, `derived/haus_tests.json`.

## Korrekturen an anderen Docs
- `karte-brueckenkopf`: Der Punkt "Offen: ~390 Gebäude" ist überholt. Es sind 1200 Gebäude (38 von Hand + 1162 automatisch).
- Strassen liegen in 34 Kacheln, nicht in 35.
