# Fahrzeuge aus Meshy: neuer Eagle und Mowag Piranha (Stand 01.12.2026, 02:50)

Auftrag von Christian (01.12.):
- Ein Meshy-Modell (gepanzerter 4×4-Geländewagen) wird der neue **Eagle**.
- Ein zweites Meshy-Modell (Radpanzer mit Turm, 6×6) ersetzt den **Pinzgauer**. Name ab jetzt **Mowag Piranha**.
- Lizenz: Christian hat ein bezahltes Meshy-Konto. Die Modelle gehören ihm (TestFlight ok).

## Quellen
- Eagle: `~/Downloads/Meshy_AI_Highly_Detailed_3D_Model_20261130_texture_obj/` (OBJ 623 MB, 5,6 Mio. Dreiecke, Textur 4096², nur Farbe).
- Piranha: `~/Downloads/Meshy_AI_Modern_8x8_armored_personnel_carrier_20260417_texture_obj/` (OBJ 112 MB, 1,1 Mio. Dreiecke). Trotz Dateiname 6×6 (3 Achsen).
- Meshy liefert ein einziges zusammenhängendes Mesh. Räder sind nicht getrennt, keine Scheiben, kein Innenraum.

## Aufbereitung (Blender -b, Skripte in `Gelaende/scripts`)
| Skript | Inhalt |
|---|---|
| `600_meshy_ansicht.py` | Ansicht: Import, Bounds, 4 Renderings (`MESHY_SRC`, `MESHY_SUB`) |
| `601_meshy_eagle_a.py`, `602_meshy_eagle_b.py` | Eagle: auf 4 % reduzieren, drehen, Räder schneiden, exportieren |
| `603_meshy_fahrzeug.py` | allgemein (Piranha): `MESHY_SRC`, `MESHY_NAME`, `MESHY_LAENGE`, `MESHY_FRONT_NEG_X`; Achsen aus dem Bodenkontakt, Radius geschätzt |
| `604_meshy_fahrzeuge_import.py` | Unreal-Import (über `st_job.sh`, ohne Level) |
| `meshy_piranha.sh`, `meshy_fotos.sh`, `meshy_fotos2.sh` | Läufe und Fotos |

Ablauf:
1. OBJ importieren. Achtung: Der OBJ-Import dreht das Objekt (Y oben → Z oben). Zuerst `transform_apply`, dann drehen.
2. Front liegt bei beiden Modellen bei −X → 180° um Z, damit vorne +X ist.
3. Achsen: Bodenkontakt-Punkte (unterste 2,5 cm) nach x gruppieren. Radius: Ausdehnung im Reifenband auf Höhe der Radmitte.
4. Räder schneiden: Flächen mit allen Ecken im Zylinder (Achse y, Radius × 1,03) und ausserhalb von |y| = Reifen innen − 8 cm. Das vordere linke Rad (Blender +Y = UE −Y) wird das Rad-Mesh, die anderen fallen weg.
5. Reduzieren: Rumpf 60'000 Dreiecke, Rad 5'000. Textur auf 2048² (`sips`).
6. Massstab auf die Länge, Ursprung Rumpf = Boden unter der Mitte, Ursprung Rad = Radmitte. FBX mit `FBX_SCALE_UNITS`.

| | Eagle (neu) | Piranha |
|---|---|---|
| Länge (gesetzt) | 5,44 m | 5,97 m |
| Breite / Höhe | 2,42 m / 2,78 m (mit Dachträger) | 2,70 m / ca. 2,65 m (ohne Antenne) |
| Rad-Ø | 1,12 m | 1,09 m |
| Achsen x (cm) | +180 / −159 | +166 / −129 / −213 |
| Spur y (cm) | ±107 | ±108 |
| Dreiecke Rumpf / Rad | 60'000 / 5'000 | 60'000 / 5'000 |

## Unreal
- Assets: `/Game/Sakura/Fahrzeuge/Meshy/`: `SM_EagleM_Karosserie`, `SM_EagleM_Rad`, `SM_PiranhaM_Karosserie`, `SM_PiranhaM_Rad`, `T_EagleM`, `T_PiranhaM`.
- Material `M_FzM_Basis`: Textur, darüber die Teamfarbe über die Helligkeit (`Farbe` × Helligkeit × `Verstaerkung` 4,5, gemischt mit `Staerke`), `Rauheit`.
  - Instanzen `MI_<Name>M_lack` (Staerke 0,55 Eagle / 0,6 Piranha, der Name enthält «lack» → `ApplyPaint` setzt `Farbe`) und `MI_<Name>M_rad` (ohne Teamfarbe).
- Die alten Modelle (`SM_Eagle_*`, `SM_Pinz_*`) bleiben liegen, für den Rückweg.

## Code (Sicherung `_sicherung/Source_2026-12-01_vor_Meshy_Fahrzeuge/`)
- `GEagle`: Kasten 272 × 110 × 82, Mitte 152 cm, Räder 56 cm, Radstand 340, neue Meshes. Dachluke (Sitz 3) jetzt auf (−40, 30, 240).
- `GPinz` = **Piranha** (Typ intern weiter `Pinzgauer`, Anzeigename und Schlüssel `piranha`, `TypeFromKey` nimmt auch `pinzgauer`):
  - Kasten 298 × 125 × 80, Mitte 135 cm, 6 Räder (55 cm), Radstand 337, Höchsttempo 2700 (97 km/h), Watttiefe 100 cm, Motor-Tonhöhe 0,95.
  - 12 Plätze: Fahrer, Kommandant in der **Turmluke** (steht sichtbar, schiesst rundum, kann getroffen werden, Sitz (−34, 0, 222)), 10 im Kampfraum (geschützt).
- Planer: Knopf «Piranha · 12 Plätze», neue Beschreibungen. `FSakuraMission::VehicleName` → «Piranha».

## Geprüft (Mac, Brückenkopf, 01.12.)
- `mz_eagle1/2`, `mz_pir1/2/3` (Saved/Fotos): beide stehen richtig auf den Rädern, fahren und lenken, Rebellenfarbe sichtbar, Schütze in Dach- bzw. Turmluke.

## Offen
- Der Turm des Piranha dreht sich nicht und hat keine eigene Waffe. Der Kommandant schiesst mit seiner Handwaffe.
- Keine Innenansicht: Von innen sieht man durch die Rückseiten der Flächen. Beim Einsteigen schaltet die Kamera ohnehin nach aussen.
- Durch die Reduktion wirken manche Flächen (Turm des Piranha) leicht zerknittert. Bei Bedarf höher auflösen (z. B. 90'000) und auf dem iPad prüfen.
