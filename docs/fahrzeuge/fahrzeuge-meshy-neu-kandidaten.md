# Neue Fahrzeuge: Pinzgauer 712, Little Bird, Leopard 1, Patrouillenboot (Stand 05.12.2026, 03:00)

Auftrag von Christian (05.12., 02:20): die vier Meshy-Modelle in dieser Reihenfolge einbauen. Little Bird und Leopard gibt es für Rebellen und Regierung, mit kleinen Unterschieden in der Lackierung, zum Beispiel einem Rebellen-Logo.

Sicherung des Codes vor dem Umbau: `_sicherung/Source_2026-12-05_vor_neuen_Fahrzeugen/`.

## Modelle (Download 05.12., 02:00, über Chrome auf dem Mac)

| Modell | Datei (`~/Downloads`) | Quelle / Lizenz | Original | Im Spiel |
|---|---|---|---|---|
| Pinzgauer 712 M 6×6 mit Plane | `Meshy_AI_pinzgauer_712m_model_20261205_image-to-3d-texture.glb` | eigener Meshy-Agent-Chat, bezahltes Konto | 4,4 Mio. Dreiecke | Rumpf 60'000, Rad 5'000 |
| Little Bird (MD 500 / MH-6, schwarz) | `Meshy_AI_Midnight_Recon_Helicopter_20260816_texture.glb` | Community (ev.email.workspace), **CC0** | 1,6 Mio. | Rumpf 55'000, Hauptrotor 4'000, Heckrotor 1'500 |
| Leopard 1 | `Meshy_AI_Leopard_1_Tank_20260821_image-to-3d-texture.glb` | Community (j.v.vilo), **CC0** | 3,1 Mio. | Wanne 55'000, Turm 9'000, Rohr 1'700 |
| Patrouillenboot mit MG | `Meshy_AI_Military_Patrol_Boat_20261031_texture.glb` | Community, **CC0** | 0,5 Mio. | Rumpf 55'000 |
| Transportheli «Rotor Shadows» (AW101-ähnlich) | `Meshy_AI_Rotor_Shadows_20261116_texture.glb` | Community (Dorian Calloway), **CC0** | 0,35 Mio. | nicht eingebaut (überschneidet sich mit dem Blackhawk) |

Texturen je 2048 px (`T_Pinz712M`, `T_LittleBirdM`, `T_LeopardM`, `T_BootM`).

## Ablauf (Skripte in `Gelaende/scripts`)
1. `631_meshy_glb_zu_obj.py` (`meshy_neu_konvert.sh`): GLB → OBJ + Farbtextur, auf 400'000 Dreiecke reduziert. Ablage `export/assets/fahrzeuge/meshy_neu/`.
2. Pinzgauer 712: `603_meshy_fahrzeug.py` (wie Piranha): Räder heraustrennen, Länge 5,0 m, Achsen +149 / −21 / −141 cm, Radradius 63 cm.
3. Leopard, Little Bird, Boot: `632_meshy_vorbereiten.py` (`meshy_neu_prep.sh`): Front nach +X, Massstab (Leopard Breite 3,3 m, Little Bird Höhe 2,6 m, Boot Länge 10 m), Rissbilder mit 0,5-m-Raster unter `_log/meshy/<name>/riss_*.png`.
4. `633_meshy_teile.py` (`meshy_neu_teile.sh`): Leopard-Turm (alles über z 1,64 m im Turmbereich) und Rohr (im Modell 10,7° angehoben, wird waagrecht gelegt); Wanne um 1 m nach vorne verschoben (mittig im Kasten). Little-Bird-Rotoren (Hauptrotor über z 2,30 m, Heckrotor um die Nabe), Kabine mittig (Bug bei x 1,75 m). Auf Zielzahl reduziert.
5. `636_meshy_neu_import.py` (Commandlet, `st_job.sh`): Meshes, Texturen, Lack-Instanzen `MI_<N>M_lack` (Teamfarbe wie Eagle/Piranha), Rebellen-Logo.
6. `637_logo_beidseitig.py`: Logo-Material beidseitig. `638_logo_flaeche_messen.py`: Rumpfbreite an der Logo-Stelle.

## Rebellen-Logo
- Gesprühtes Wappen: weisse Krähe mit ausgebreiteten Flügeln in einem pinken Ring, mit Laufnasen und Sprühnebel (eigene Zeichnung, `export/assets/fahrzeuge/T_Logo_Rebellen.png`, 1024 px mit Alpha).
- Im Spiel: `M_Logo_Rebellen` (maskiert, beidseitig) auf `SM_Logo_Flaeche` (Kopie der Engine-Fläche), Komponenten `LogoL`/`LogoR` am Rumpf (`ASakuraVehicle::ApplyLogo`).
- Nur bei Team 0 (Rebellen) sichtbar. Lage aus der Spec (`LogoPos`, `LogoSize`): Leopard an der Seitenschürze hinten (85 cm), Little Bird an der Rumpfseite hinter der Kabine (42 cm).
- Lackierung wie bisher über die Teamfarbe: Rebellen erdbraun übermalt, Regierung oliv. Beim Leopard deutlich zu sehen. Beim schwarzen Little Bird wirkt die Teamfarbe kaum; dort unterscheidet nur das Logo.

## Fahrzeuge im Spiel (neue Typen, `ESakuraVehicleType`, nur hinten angehängt)

| Typ | Schlüssel (Mission) | Plätze | Besonderheiten |
|---|---|---|---|
| `Pinzgauer712` | `pinzgauer712` (auch `pinz712`, `lastwagen`) | 10: Fahrer, Beifahrer, 8 Ladefläche | ungepanzert (Gewehrkugeln wirken), Beifahrer und Ladefläche schiessen zur eigenen Seite, 83 km/h |
| `LittleBird` | `littlebird` (auch `md500`) | 6: Pilot, Kopilot, 4 Bankplätze aussen | Flugmodell des Blackhawk, keine Türen, Bankplätze schiessen direkt zur Seite (±85°, steil nach unten), 1,5-mal verwundbarer als der Blackhawk |
| `Leopard` | `leopard` (auch `panzer`) | 4: Fahrer, Richtschütze (Turm), Kommandant (Luke, schiesst), Ladeschütze | Turm 40°/s, Rohr −9° bis +20°, Kanone `kan105` (ein Schuss je 7 s, Splitterkreis 7 m, 220 Schaden). Panzerung: Treffer bis 500 Schaden wirken nicht (nur Kanone, Panzerabwehr), Sprengwirkung × 0,18. 65 km/h |
| `Boot` | `boot` (auch `patrouillenboot`) | 7: Steuermann, MG-Schütze, Beifahrer, 4 Deck | schwimmt (Tiefgang 55 cm), fährt nur, wo das Wasser mindestens 80 cm tief ist, sonst hält es wie ein Auto am Ufer. Schaukelt leicht, hebt den Bug bei Fahrt, krängt in der Kurve. MG `m2hb` (12,7 mm). KI fährt direkt, nicht über Strassen. 54 km/h |

- Missionsplaner: Fahrzeugwahl in zwei Reihen: «FAHRZEUG» (Eagle, Pinzgauer, Piranha, Leopard) und «LUFT / WASSER» (Blackhawk, Little Bird, Boot).
- Boot beim Missionsstart: sucht im Umkreis von 400 m eine Stelle, wo Bug, Heck und Mitte mindestens 1,2 m Wasser haben (Log `SAKURA FAHRZEUG: Boot-Platz … m vom Wunschort`).
- Technik: Die Spec (`FSakuraVehicleSpec`) trägt jetzt Turm (Meshes, Drehpunkt, Schildzapfen, Rohrlänge, Waffe, Richtwerte), Rotoren (Meshes, Naben), Panzerung, Boot und Logo. Piranha und Blackhawk nutzen dieselben Felder (vorher fest im Code). `HasTurret()` = Spec hat Turm, `HasDoors()` = nur Blackhawk.

## Test (Mac, Brückenkopf, Skript `test_neue_fz.sh`)
- Missionen in `Saved/Missionen`: `bk_test_pinz712`, `bk_test_leo_reb`, `bk_test_lb_reb`, `bk_test_boot`, Lackierung `bk_test_lack_leo_r/_g`, `bk_test_lack_lb_r/_g` (ein Fahrzeug, Spieler zu Fuss daneben), `bk_test_lack_leo` (beide Seiten).
- Pinzgauer fährt und lenkt (51 km/h nach 7 s). Leopard: Turm folgt dem Richtschützen. Mit zwei Leoparden beider Seiten hat der KI-Richtschütze den anderen Panzer selbständig beschossen und zerstört.
- Little Bird: Rotor läuft hoch, steigt auf 80 m, fliegt mit 86 km/h. Logo sichtbar.
- Boot: fährt 77 m über die Reuss und hält am anderen Ufer.
- Fotos `Saved/Fotos/nf_*.png`.

## Offen
- Nicht auf dem iPad gespielt (nur gebaut). Speicher mit mehreren neuen Fahrzeugen nicht gemessen.
- Aussteigen aus dem Boot mitten auf dem Fluss: die Figur landet im Wasser (nicht geprüft, was dann passiert).
- Kettenfahrzeug fährt mit dem Radmodell (lenkt wie ein Auto, dreht nicht auf der Stelle), Ketten bewegen sich nicht.
- Turmdrehpunkt des Leopard ist der Mittelwert der Turmpunkte (−0,03 m), der Drehkranz liegt eher bei +0,3 m: Turm wandert beim Drehen leicht.
- Keine Innenansicht für die neuen Typen (Ego-Sicht von innen durch die Wände).
- Transportheli nicht eingebaut.
- Wasserflächen im Reusstal und in den Geisshöfen nicht mit dem Boot geprüft.
