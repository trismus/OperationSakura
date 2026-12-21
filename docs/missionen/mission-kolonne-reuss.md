# Mission «Kolonne an der Reuss» (Stand 23.11.2026)

Wunsch von Christian (23.11.):
- Die Regierungs-KI kommt mit drei Mowag Eagle und zwei Pinzgauern angefahren, hält vor der Brücke und sitzt ab.
- Die Rebellen (Spieler) liegen am Ostufer bei der ARA, ohne Fahrzeuge.
- Am Westufer sichert ein zweites Rebellen-Squad die Brücke.

Datei: `Saved/Missionen/brueckenkopf_kolonne.json`. Testkopie mit 3 s Planung: `bk_test_kolonne.json`.

## Aufbau

| Squad | Seite | Wo | Was |
|---|---|---|---|
| Moorkrähen (Spieler, 6) | Rebellen | ARA-Nordwestecke, x 6500 / y 101500 | zu Fuss, halten den Brückenkopf |
| Dohlen (KI, 6) | Rebellen | Westende der Brücke bei den Häusern, x −17500 / y 90600 | halten |
| Falke (KI, 12) | Regierung | Hauptstrasse Rottenschwil, x −73000 / y 122300 | 3 Eagle aufgesessen, Route über die Strasse, Halt bei x −30500 / y 98100, dann Angriff |
| Bussard (KI, 8) | Regierung | 130 m dahinter | 1 Pinzgauer, Halt bei x −35800 / y 101500 |
| Sperber (KI, 8) | Regierung | weitere 120 m dahinter | 1 Pinzgauer, Halt bei x −40000 / y 106000 |

- Die Wegpunkte liegen auf der Hauptstrasse (swissTLM3D, `derived/strassen_karte.json`, dort y mit umgekehrtem Vorzeichen in m). Die drei Haltepunkte liegen 190–300 m vor dem Westende der Brücke, hintereinander gestaffelt, damit sich die Fahrzeuge nicht stauen.
- Pinzgauer je in einem eigenen Squad: Die Verteilung setzt die Leute der Reihe nach in die Fahrzeuge. Bei 12 Plätzen wäre ein zweiter Pinzgauer im selben Squad leer geblieben und hätte keinen Fahrer gehabt.
- Zone «Brückenkopf Ost» (x 0 / y 96000, Radius 90 m). Regierung muss sie 60 s halten, Rebellen sie verteidigen. Morgen, klar, 90 s Planung, 30 min Zeitlimit.

## Test (ohne Eingriff des Spielers)

- Die Kolonne fährt mit 30–60 km/h auf der Strasse und hält Abstand.
- Alle fünf Fahrzeuge erreichen ihren Haltepunkt nach etwa 25–30 s, und die Besatzungen sitzen ab.
- Feuergefecht mit den Dohlen am Westende, die Dohlen fallen. Danach stösst die Regierung über die Brücke an den Brückenkopf vor.
- Ohne Spieler verlieren die Rebellen nach 146 s; 7 Regierungssoldaten überleben. Mit aktivem Spieler ist die Mission offen.

## Dabei gefundener Fehler im Fahrmodell (behoben)

- Der zweite Pinzgauer wich hinter dem ersten seitlich aus, geriet in eine Senke und fiel durch die Landschaft (47 m).
- Ursache: Die Bodenabtastung suchte nur 1,3 m über bis 6 m unter der letzten Höhe. Lag der Boden darüber, gab es keinen Treffer, und das Fahrzeug fiel endlos.
- Fix in `ASakuraVehicle::GroundAt`: Findet der erste Strahl nichts, folgt ein zweiter von 8 m darüber bis 30 m darunter.
- Fix in `Simulate`: Rettung zur letzten guten Lage, wenn kein Rad Boden hat und das Fahrzeug über 8 m darunter liegt (Log «faellt … zurueck an»).
