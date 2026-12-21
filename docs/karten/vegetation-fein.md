# Vegetation verfeinert (20.11.2026)

Auftrag: Baummodelle feiner, keine Bäume auf Strassen oder an Häusern, mehr Schilf am Ufer, viel mehr Büsche, Tannen feiner.

## Was jetzt im Level steht (Block Geisshof)

| Akteur | Modelle | Anzahl | Kollision |
|---|---|---|---|
| Welt_Baeume_A | SM_Laub1, SM_Laub2 | 768 Bäume zusammen (vorher 962) | ja |
| Welt_Baeume_B | SM_Laub3, SM_Tanne1 | | ja |
| Welt_Baeume_C | SM_Tanne2 | | ja |
| Welt_Buesche | SM_Busch (rund), SM_Busch2 (hoher Strauch, neu) | 1656 (vorher 51) | nein |
| Welt_Schilf | SM_Schilf | 9544 (vorher 3865) | nein |

## Modelle (aus Code gebaut, `Gelaende/scripts/blender_vegetation_fein.py`)

| Modell | Dreiecke vorher | jetzt | Bemerkung |
|---|---|---|---|
| SM_Laub1 | 172 | 932 | Stamm mit Wurzelansatz, 4 Äste, 10 weich schattierte Laubballen |
| SM_Laub2 | 152 | 772 | hoch und schlank |
| SM_Laub3 | 172 | 1092 | breit ausladend |
| SM_Tanne1 | 180 | 637 | 11 dünne, gezackte, hängende Astkränze, schlanker (2.7 m statt 3.9 m) |
| SM_Tanne2 | 232 | 901 | 14 Astkränze, 3.8 m statt 4.8 m breit |
| SM_Busch | 80 | 500 | |
| SM_Busch2 | neu | 404 | mehrstämmiger Strauch, 3.2 m |
| SM_Schilf | 32 | 162 | 30 gebogene Halme, einige Kolben |

- Materialnamen unverändert (Veg_*), Unreal verwendet die vorhandenen Materialien weiter.
- Alle Modelle haben in Unreal LOD-Stufen (Bäume 100 % / 45 % / 16 %), damit das iPad die feineren Modelle verkraftet. Büsche sind ab 160–260 m ausgeblendet, Schilf ab 70–120 m.
- Bäume werden höchstens 1.7-fach hoch und 1.35-fach breit skaliert (vorher 1.9 in alle Richtungen).
- Alte FBX liegen in `Gelaende/export/assets/_alt_2026-11-20/`.

## Verteilung (`Gelaende/scripts/200_vegetation_fein.py` → `derived/vegetation_fein_geisshof.json`)

Rechnet auf dem 1-m-Raster des Blocks mit Strassen (echte Breite), Hausgrundrissen und der Wassermaske.
- Bäume fallen weg, wenn der Stamm näher als 5 m am Strassenrand, näher als 9 m an einer Hauswand oder im Wasser steht: 136 wegen Strassen, 19 wegen Häusern, 49 im Wasser.
- Schilf: 4.5 m breiter Saum an Land, 2.5 m im flachen Wasser, dünner Streifen dahinter, dazu Moor.
- Büsche: Ufergehölz 1.5–16 m vom Wasser, Waldränder 2.5–7 m neben Bäumen, Aue und Nasswald; in Gruppen von 1–3; am Ufer 45 % hohe Sträucher.
- Kontrollbild: `derived/vegetation_fein_geisshof.png` (entfernte Bäume als violette Kreuze).
- Dichte ändern: die Anteile in den beiden Zeilen `teile = [...]`.

## Ins Level (`Gelaende/scripts/201_vegetation_fein.py`)

Importiert die acht FBX neu, setzt LODs, baut Welt_Baeume_A/B/C, Welt_Buesche, Welt_Schilf neu und speichert. Wiederholbar. Log: `export/unreal/_log/veg_fein.txt`. Prüfskript: `202_veg_diag.py`.

## Stolperstein

`set_editor_property` auf einer Komponente eines `BP_InstanzTraeger` baut dessen Komponenten neu. Danach zeigen die Python-Variablen auf tote Komponenten und `add_instance` läuft ins Leere (0 Instanzen, kein Fehler). Nur Funktionen wie `set_collision_enabled`, `set_cast_shadow`, `set_cull_distances` verwenden.

## Offen

- Nur im Editor angeschaut, nicht im Spiel und nicht auf dem iPad gemessen.
- Bäume, die im Luftbild zu sehen sind (Bodentextur), bleiben; sie sind keine Modelle.
- Die Schilfkolben wirken aus der Nähe etwas klobig.
- Die alten Skripte 112, 114, 115, 126, 128 sind für diesen Block überholt.
