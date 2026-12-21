# Fahrzeuge: UH-60 Blackhawk, spielbar (Stand 30.11.2026)

Auftrag von Christian:
- 29.11.: «importier doch mal den Blackhawk ins Spiel» (erster Test mit einem DAZ-Asset, zuerst als Kulisse).
- 30.11.: «lass uns den Helikopter spielbar machen». Entscheide: Flugmodell **halbrealistisch wie OFP/Arma**; erste Runde mit Spieler fliegt selbst, Sitze und Türschützen, KI-Pilot per Kartenbefehl, wählbar im Missionsplaner; **abschiessbar** (einfach).

## Lizenz: vorhanden (30.11.2026)
- Quelle: «UH60 Blackhawk» von KuroKuma, Daz Original, SKU 2711 (2004). Für Spiele braucht es eine **DAZ Interactive License**.
- 30.11., 01:17: Christian meldet «ich habe die Lizenzen».
- Darum ist die Cook-Sperre aufgehoben: In `Sakura/Config/DefaultGame.ini` ist die Zeile `+DirectoriesToNeverCook=(Path="/Game/Sakura/Fahrzeuge/Blackhawk")` auskommentiert, mit Vermerk. Ab dem nächsten iPad- oder TestFlight-Build ist das echte Modell drin statt des grauen Kastens.
- Sicherung der alten Datei: `_sicherung/DefaultGame_2026-11-30_vor_Blackhawk_Lizenz.ini`.
- Der Rotorklang `S_Rotor_Blackhawk` ist selbst erzeugt (`392_rotor_erzeugen.py`) und frei.

## Steuerung
| | Mac (Tastatur/Maus) | iPad (Touch) |
|---|---|---|
| Nick und Rollen (Knüppel) | W/S, A/D | Stick links |
| Kollektiv hoch / runter | Leertaste / Strg | HOCH / RUNTER rechts |
| Pedale (Gieren) | Q / E | PEDAL L / PEDAL R neben dem Stick |
| Ein- und aussteigen, Sitz | B, N, Strg+1..9 | wie bei den Autos |

- Der Knüppel gibt die **Neigung** vor (gehalten = geneigt, bis 30° Nick bzw. 40° Querneigung), losgelassen richtet sich die Maschine auf. Fahrt und Höhe muss der Pilot selbst halten. Das **Kollektiv bleibt stehen**, wo man es loslässt.
- Rotor läuft 8 s hoch, sobald ein Pilot sitzt. Schweben bei ca. 60 % Kollektiv.
- HUD (Pilot): `BLACKHAWK · PILOT · km/h · HÖHE m · ±m/s · KOLLEKTIV % · ROTOR % · ZUSTAND %`.
- Aussteigen nur am Boden (oder unter 1,5 m). Einsteigen nur am Boden und nicht in ein Wrack.
- Pilot: E (Anschlag) ist im Helikopter das rechte Pedal, kein Zielen.

## Flugmodell (`SakuraHeli.cpp`)
- Auftrieb = Kollektiv × 1,6 g × Wirkung. Wirkung = Drehzahl², +15 % Translationsauftrieb (ab 15 m/s), +12 % Bodeneffekt (unter 7,5 m), −18 % unter 25 % Zustand, −50 % als Wrack.
- Luftwiderstand: horizontal 0,02·v + 9,6e−6·v² (Höchstfahrt ca. 290 km/h bei 30° Nick), vertikal 0,5·v + 3,5e−4·v² (Steigen und Sinken je ca. 9–10 m/s). Wrack fällt mit bis zu ca. 30 m/s.
- Windfahne: ab 36 km/h dreht die Nase in die Flugrichtung, Kurven fliegt man über die Querneigung.
- Fahrwerk: 2 Haupträder (x 456, y ±134) und Spornrad (x −497). Aufsetzen: Schaden über 6,5 m/s Sinken, über 54 km/h Fahrt oder über 30° Schräglage. Rollt am Boden aus.
- Kollision: Kasten 12 × 2,4 × 2,1 m um die Kabine. Stoss gegen Häuser/Bäume über 4,5 m/s und Aufprall über 6,5 m/s kostet Zustand. Flächen mit Neigung unter ca. 50° gelten als Boden (Dachlandung möglich).
- Rotorschlag: 8 Strahlen im Rotorkreis (7,4 m), Treffer an Baum, Haus oder Boden kostet Zustand.
- Wasser: Notwasserung endet als Explosion.

## Sitze (10)
| Sitz | Platz | schiesst |
|---|---|---|
| 0 | Pilot (rechts) | nein |
| 1 | Kopilot | nein |
| 2, 3 | Türschütze links/rechts, steht halb draussen (kann getroffen werden) | **M134 Minigun** (kommt mit dem Sitz), ±80° zur Seite, bis 75° nach unten |
| 4–9 | Laderaum, je drei pro Seite | eigene Waffe durch die Schiebetür, ±55° |

- M134 (`m134` in `SakuraWeapons.cpp`): 3000 Schuss/min, Gurt 1500, 7,62 mm, Leuchtspur jede 5. Nicht in der Ausrüstung wählbar. `USakuraArmory::SetMountedWeapon` fügt sie beim Hinsetzen an und nimmt sie beim Aufstehen wieder weg.
- Einsteige-Reihenfolge der KI: Türschützen, Laderaum, Kopilot, Pilot.

## KI-Pilot
- **Kartenbefehl:** Sitzt der Spieler nicht am Steuer, fliegt der KI-Pilot zum Punkt und landet. Landeplatz = freier, ebener Platz 15 × 15 m nahe am Ziel (bis 90 m daneben), nicht im Wasser.
- **Mission (KI-Squad):** Wegpunkte werden durchflogen, am letzten wird gelandet und abgesessen.
- Reiseflug 60 m über dem höchsten Gelände voraus, bis 180 km/h. Erst steigen, dann Fahrt. Anflug ab 70 m, Bremsweg mit 1,5 m/s².
- Wartet am Boden bis 40 s auf zusteigende Kameraden.
- Folgen (zweiter Helikopter des Spieler-Squads): fliegt zum Teamleiter, wenn er über 80 m weg ist.

## Schaden
- Zustand 100. Gewehrtreffer am Rumpf ca. 4, MG ca. 6 (Faktor 0,12 auf den Geschossschaden), Sprengwirkung Faktor 0,5 (RPG-Volltreffer ca. 130). Eigene Leute schaden nicht.
- Unter 50: Rauch aus dem Triebwerk. Unter 25: weniger Leistung.
- 0: **abgeschossen**. Rotor läuft aus, die Maschine dreht sich (Heckrotor) und stürzt. Beim Aufschlag oder unter −60: Explosion (14 m Splitter), alle Insassen tot, Wrack brennt und bleibt dunkel stehen.
- Radfahrzeuge bleiben unzerstörbar.

## Missionsplaner und Missionen
- Planer: dritter Knopf «Blackhawk · 10 Plätze». JSON: `"fahrzeugtyp": "blackhawk"`.
- Startaufstellung: aufgesessen 22 m Abstand je Helikopter, geparkt 17 m hinter dem Squad, 20 m seitlich. Startplatz mit Rotorkreis frei (`FindFreeVehicleSpot`).
- Testmissionen in `Saved/Missionen`: `bk_test_heli` (Spieler-Squad im Blackhawk, Wiese bei −853/88585), `bk_test_heli_ki` (KI-Helikopter der Regierung fliegt 2 Wegpunkte und setzt ab, Spieler bei 20000/104000).

## Getestet (im Spiel, Log und Fotos `Saved/Fotos/h*.png`)
- Spieler als Pilot (`?FotoHeli=7,8,6`): Rotor 8 s, abheben bei ca. 0,6 Kollektiv, Steigen 7,7 m/s, vorwärts mit 18° Nick auf 100 km/h, Kurve. Foto im Flug über der Reuss.
- Kartenbefehl mit KI-Pilot (Spieler im Laderaum, `?FotoSitz=4?FotoZiel=12000,84000`): Start, 125 m Flug, Landung mit 0,9 m/s, «am Ziel gelandet».
- KI-Route (`bk_test_heli_ki`): Wegpunkt durchflogen, Anflug, Landung 0,9 m/s, Besatzung sitzt ab. Die Türschützen-Minigun hat dabei den 35 m entfernten Spieler in 1 s getötet.
- Abschuss (`?FotoHeli=9,6,0,24`): Zustand −25, Absturz drehend, Aufschlag 29 m/s, Explosion, 4 Insassen tot, Foto Wrack mit Feuer und Rauch.
- Touch-Oberfläche im Foto (`?FotoUI=1`): Stick, Pedale, HOCH/RUNTER, Sitzknöpfe 1–10, HUD-Zeile.
- Nicht geprüft: iPad-Gerät, Mehrspieler (Client-Anzeige), Feind schiesst gezielt auf den Helikopter, Dachlandung, Notwasserung.

## Technik
- Gleiche Klasse wie die Autos: `ASakuraVehicle` mit Typ `ESakuraVehicleType::Blackhawk`. `FSakuraVehicleSpec` hat neu `bHeli` und `EngineSound`.
- `SakuraHeli.cpp`: `SimulateHeli`, `AIFly`, `FindLandingSpot`, `GroundBelow`, `TakeDamage`, `HeliDamage`, `ExplodeHeli`, `Multicast_HeliBoom`, `OnRep_Wrecked`, `UpdateHeliVisuals` (Rotoren, Klang, Rauch, Staub im Abwind).
- Eingabe: `SetDriveInput(Vor, Rechts, Flags)`, Flags 4/8 Kollektiv hoch/runter, 16/32 Pedal links/rechts. Achsen `HeliCollective` und `HeliYaw` in `DefaultInput.ini`.
- Repliziert: `RotorRPM`, `RepCollective`, `RepAGL`, `RepClimb`, `Health`, `bWrecked`, `bExploded`, `bHeliOnGround`.
- Treffer: `SakuraBallistics.cpp` gibt Geschosstreffer am Helikopter als Punktschaden weiter, `Blast` trifft auch Helikopter.
- Log alle 1 s: `SAKURA HELI: … Hoehe … Kollektiv … KI=<Zustand>`.
- Foto-Optionen: `?FotoHeli=<steigen>,<vor>,<kurve>[,<abschuss>]` (Sekunden nach dem Hochlaufen; 4. Wert = Abschuss mit 250 Schaden).

## Skripte
| Skript | Inhalt |
|---|---|
| `390_blender_blackhawk.py` | Blender: OBJ → drei FBX (Rumpf 56k, Hauptrotor 9k, Heckrotor 1,7k Dreiecke), Massstab 1,70 m/Poser-Einheit, Materialien nach Farbton |
| `391_blackhawk_import.py` | Commandlet: Textur, Materialien (`M_BH_Basis` + `MI_BH_*`, `M_BH_Glas`, `M_BH_Licht`, `M_BH_Oliv`), Meshes. Setzt auch einen Schau-Helikopter (nicht mehr nötig) |
| `392_rotor_erzeugen.py` | Rotorklang (2-s-Schleife, Blattschlag 17,5 Hz, Turbine) |
| `393_heli_assets.py` | Rotorklang importieren, Schau-Helikopter aus dem Brückenkopf entfernen |
| `394_heli_oliv.py` | Höhenleitwerk dunkler, Parameter `Farbton` |
| `heli_tests1.sh` … `heli_tests6.sh` | Testläufe mit Fotos |
| `werkzeug/patch.py` | Text ersetzen mit Trefferprüfung (für Code-Änderungen) |

Sicherung vor dem Umbau: `_sicherung/Source_2026-11-30_vor_Heli` (mit `DefaultInput.ini`).

## Gelernt
- `EditorActorSubsystem.spawn_actor_from_object` gibt im Commandlet `None`, `spawn_actor_from_class` + `set_static_mesh` geht.
- Die Touch-Fläche ist im `-game` auf dem Mac aktiv und setzt jedes Bild ihre Knöpfe. Testeingaben brauchen eigene Merker (`SetDebugCollective`, `SetDebugCyclic`).
- Während Testläufen nicht im Spielfenster tippen: echte Tasten mischen sich in die Messung (passiert am 30.11.).
- Mit Kollektiv als Zuwachs (statt Zielwert) und vertikalem Luftwiderstand bleibt Schweben gut beherrschbar.

## Offen
- Rumpf 56k Dreiecke: fürs iPad reduzieren, LODs, Normal-Map backen. Mit der Lizenz kommt er jetzt in den iPad-Build; Bildrate dort prüfen.
- Textur trägt «UNITED STATES ARMY» und Kennnummern: übermalen, Lackierung je Seite (vor TestFlight für Freunde).
- KI zielt noch nicht auf den Helikopter selbst (nur auf sichtbare Türschützen).
- Keine Sitz-Animation, Türschützen stehen in der Idle-Pose. Schiebetüren sind immer offen.
- Abseilen (Seilwinde ist im Modell, aber weggelassen), Fallschirm, Autorotation.
- Einstellmenü für Maus-Steuerung des Knüppels (Arma-Art).
