# Missionsplaner auf dem iPad (Touch-Fix, 24.11.2026)

## Problem

Auf dem iPad liess sich im Missionsplaner nichts setzen:
- kein Startpunkt per Tippen;
- Startpunkte liessen sich nicht verschieben;
- keine Wegpunkte.

Ursachen:
- Ein Tipp galt nur, wenn sich der Finger höchstens 9 px bewegte. Ein Finger wackelt fast immer mehr, deshalb wurde jeder Tipp als Verschieben der Karte gewertet.
- Marker ziehen gab es gar nicht.

## Lösung (Code)

- **`SakuraMaps.h/.cpp` (`FSakuraMapControl`):**
  - neue Felder `bTouch` und `PressTime`;
  - Touch-Schwelle `TouchSlop` = 30 px;
  - ein kurzer Touch (unter 0,35 s, Endpunkt höchstens 45 px vom Startpunkt) zählt immer als Tipp, auch wenn er schon als Ziehen erkannt war.
- **`SakuraPlanner.h/.cpp` (`SSakuraPlannerMap`):**
  - `HitMarker` mit Trefferradius 34 px bei Touch und 18 px mit Maus. Zuerst werden Wegpunkte und Start des gewählten Squads geprüft, danach die Starts der anderen Squads.
  - `BeginMarkerDrag`, `MoveMarker` und `IsDraggingMarker`: Start- und Wegpunkte lassen sich mit Finger oder Maus ziehen. Endet der Zug im Wasser oder ausserhalb der Karte, springt der Marker zurück und es erscheint eine Meldung.
  - Hinweiszeile: «Werkzeug wählen, dann auf die Karte tippen. Start- und Wegpunkte lassen sich ziehen.»
  - Protokollzeilen `SAKURA PLANER: Tipp bei …` und `… gezogen nach …`.
- Sicherung des alten Stands: `_sicherung/Source_2026-11-24_vor_PlanerTouch`.

## Test auf dem Mac

Getestet im Spiel im Fenster, mit Touch-Emulation (`-ini:Input:[/Script/Engine.InputSettings]:bUseMouseForTouch=True`). Hintergrund-Klicks des Computer-Use-Werkzeugs kommen im Spiel nicht an, dafür braucht es Vordergrund-Steuerung.

Ablauf und Ergebnis, alles erfolgreich:
- Werkzeug «Start setzen», Tipp auf die Karte: Start gesetzt.
- Start der Moorkrähen gezogen: verschoben.
- Falke gewählt, Werkzeug «Wegpunkt anfügen», zwei Tipps: zwei Wegpunkte gesetzt.
- Wegpunkt gezogen: verschoben.

## iPad

Nach dem Fix neu gebaut und aufgespielt mit `scripts/ipad_build.sh`.
