# Befehl Aufsitzen / Absitzen und selbständige Bordschützen (Stand 03.12.2026, 17:45)

Auftrag von Christian (03.12., 17:03): Ein Befehl, der dem Squad sagt, in den Heli einzusteigen; gleich für alle Fahrzeuge. Zwei Kameraden übernehmen im Heli die Bordschützen. Sie schiessen selbständig aus dem Heli oder dem Panzer.

Sicherung vor dem Umbau: `_sicherung/Source_2026-12-03_vor_Aufsitzen/`.

## Befehl Aufsitzen / Absitzen
- **Taste J**, iPad-Knopf **SQUAD AUF / SQUAD AB**, Tablet-Karte: Knopf «Auf- / Absitzen» unter «3 Sofort».
- Der Befehl gilt für die Auswahl (Tasten 1–6) oder für alle (0), wie die anderen Befehle.
- Der iPad-Knopf erscheint nur, wenn ein brauchbares Fahrzeug in 150 m steht oder ein Kamerad schon aufgesessen ist.
- **Aufsitzen** (kein Kamerad der Auswahl sitzt in einem Fahrzeug):
  - Fahrzeug: das eigene, wenn der Teamleiter schon drin sitzt. Sonst das angeschaute Fahrzeug (12° um die Blickrichtung). Sonst das nächste. Reichweite 150 m.
  - Brauchbar ist ein Fahrzeug, das leer ist oder dem eigenen Team gehört, freie Plätze hat, kein Wrack ist und nicht fliegt.
  - Die Kameraden laufen hin und steigen ein. Reihenfolge der Plätze: zuerst die **Bordschützen-Plätze** (Blackhawk: Tür-MG rechts und links; Piranha: Turm; Eagle: Dachluke), dann die Mitfahrer-Plätze.
  - Der Fahrer- oder Pilotenplatz bleibt für den Teamleiter frei. Ein Platz ist für ihn reserviert.
  - Wer keinen Platz bekommt, nimmt ein anderes Fahrzeug im Umkreis von 80 m (wie bisher, der Erste fährt).
  - Die Kameraden bleiben sitzen, auch wenn der Teamleiter daneben zu Fuss ist (`bSeatByOrder`). Vorher stiegen sie in diesem Fall sofort wieder aus.
  - Funk: «Verstanden, sitzen auf (Blackhawk).» oder «Kein freies Fahrzeug in der Nähe.»
- **Absitzen** (mindestens ein Kamerad der Auswahl sitzt in einem Fahrzeug):
  - Alle gewählten Kameraden steigen aus. Im fliegenden Heli geht das nicht («Geht nicht, wir sind in der Luft.»).
  - Bleibt der Teamleiter im Fahrzeug, halten die Abgesessenen ihre Stellung (Befehl Halten). So kann der Spieler als Pilot das Squad absetzen und weiterfliegen.
- Wie bisher: Steigt der Teamleiter mit F ein, steigen die folgenden Kameraden zu. Steigt er aus, steigen sie aus.

## Bordschützen
- Wird ein Bordschützen-Platz frei, rückt ein Mitfahrer nach (alle 1–2 s geprüft). Fahrer und Pilot bleiben.
- Ohne Fahrer rutscht wie bisher ein Kamerad ans Steuer. Neu: zuerst einer ohne Bordwaffe. Auf Befehl aufgesessen und der Teamleiter ist noch draussen: das Steuer bleibt frei.
- Der Spieler sitzt hinten, niemand fährt, Befehl «Dorthin»: Ein Kamerad wechselt ans Steuer und fährt los.
- Heli-Laderaum: Sind die Schiebetüren zu und ein Feind ist gemeldet (400 m), öffnen die Kameraden die Türen selbst. Dann können sie hinausschiessen.

## Turmschütze (KI) im Piranha: drei Fehler behoben
1. Der KI-Schütze wählte nur Ziele, auf die das Rohr schon zeigte. Er fand darum fast nie ein Ziel. Neu: jedes sichtbare Ziel im Höhenbereich des Rohrs (−8° bis +45°), der Turm dreht dann hin.
2. Der Turm richtete am Hang bis 0,6° daneben (Näherung für die Wannenneigung). Neu rechnet `TickTurret` die Zielrichtung im Koordinatensystem der Wanne. Das gilt auch für den Spieler.
3. Der Schütze sah das Ziel vom Sitz aus, das Rohr schoss aber in eine Geländekuppe. Neu: Sicht und Schussbahn werden vom Rohr aus geprüft. Ist die Brust verdeckt, hält er auf den Kopf. Ist auch der Kopf verdeckt, feuert er nicht. Feuer erst, wenn das Rohr auf 1,5° liegt.

## Test (Mac, Brückenkopf)
- Missionen `bk_test_auf_heli`, `bk_test_auf_pir`: Squad zu Fuss, Fahrzeug geparkt, vier Gegnergruppen (Verhalten «ziel») erscheinen nach 25 s in 70 m Abstand rundum.
- Skript `Gelaende/scripts/test_aufsitzen.sh [bauen|-] [heli pir]`. Neue Foto-Option `?FotoAufsitzen=<s>[,<s>]` gibt den Befehl zu diesen Zeiten.
- Blackhawk: 4 von 4 sitzen auf (Türschütze rechts, Türschütze links, 2 × Laderaum), Pilotenplatz bleibt frei. Türschütze und Laderaum treffen (21 Treffer, 6 Gegner). Absitzen: 4 von 4.
- Piranha: Turmschütze und 3 × Kampfraum, Fahrerplatz bleibt frei. Der Turmschütze schaltet 7 Gegner aus (vorher 0 bis 1). Absitzen: 4 von 4.
- iPad-Knopf SQUAD AUF auf dem Foto `x_auf_ui` geprüft (Lage rechts der Mitte).

## Technik
- `SakuraPlayerController`: `OrderMount`, `Server_OrderMount`, `FindMountVehicle`, `IsSquadMounted`; Eingabe `OrderMount` (J) in `DefaultInput.ini`.
- `SakuraCharacter.h`: `bBoardOrdered`, `bSeatByOrder`. `SakuraVehicle.h`: `IsGunSeat`, `FindFreeGunSeat`.
- `SakuraAIController.cpp`: `RunBoarding` (Platzwahl), `TickSeated` (Nachrücken, Türen, Schussbahn Turm), `FindVisibleEnemy` (Turm).
- `SakuraVehicle.cpp` (Steuer-Nachrücken), `SakuraVehicleExtras.cpp` (`TickTurret`), `SakuraTouch.*` (`EKey::Mount`), `SakuraTablet.cpp`.
- Log: `SAKURA BEFEHL: Aufsitzen …`, `SAKURA BEFEHL: Absitzen …`, `SAKURA FAHRZEUG: … uebernimmt Bordschuetzen-Platz …`.

## Offen
- Im Flug nicht geprüft: Türschützen aus dem fliegenden Heli (Test nur am Boden). Die Logik ist dieselbe wie bei der Heli-Besatzung der Missionen.
- Mehrspieler (Client) nur gebaut, nicht geprüft.
- Der linke Türschütze hatte im Test kein Ziel im Schussfeld. Tür-MG decken je nur eine Seite (±80°).
- Eagle: Mitfahrer schiessen wie bisher aus den Fenstern; nicht neu geprüft.
- KI-Squads der Missionen (ohne Spieler) nutzen den Befehl nicht.
