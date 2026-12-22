# Applikation: Hauptmenü, Briefing, mehrere Squads (Stand 20.11.2026, 03:05)

Wunsch von Christian (20.11.): mehrere Squads pro Seite, den Rest des Missionsplaners erarbeiten und «die Applikation erstellen»: Startbildschirm mit Auswahl der Missionen oder Missionsplaner, Squad zusammenstellen. Ergänzt `missionsplaner-umsetzung.md`, `missionsplaner-stufe-2-ziele.md` und `gui-umsetzung.md`.

## Ablauf der Applikation

```
Play / Spielstart
   └─ HAUPTMENÜ ── Missionen ── Mission wählen ── BRIEFING (Squad zusammenstellen) ── Planung starten
        │                └─ Neue Mission / Im Planer ── MISSIONSPLANER ── Testen ──┐
        └─ Missionsplaner ─────────────────────────────┘                          ▼
                                                                              MISSION
                                      Rücktaste = PAUSE (Weiter, Neu starten, Planer, Hauptmenü)
                                      Ende = ERGEBNIS (Nochmals, Missionsplaner, Hauptmenü)
```

Ohne Startoption `?Mission=` zeigt das Spiel jetzt **zuerst das Hauptmenü** und startet kein Match. Wer im Editor Play drückt, landet also im Menü. Abschalten: am GameMode `bStartInMenu` auf false.

## Bildschirme (nach den Mockups «Menü/Lobby» und «Briefing/Ende»)

| Bildschirm | Inhalt |
|---|---|
| **Hauptmenü** | Logo, vier Einträge (Missionen, Mehrspieler *folgt*, Missionsplaner, Einstellungen *folgt*), rechts die zuletzt gespielte Mission mit «Spielen» und «Im Planer» |
| **Missionen** | Liste aller Missionen (mitgelieferte und eigene) mit Art und Dauer, rechts Karte der gewählten Mission, unten «Zurück» und «Neue Mission» |
| **Briefing** | Lage, Auftrag, Zeit, Erwartet; Karte mit Zone, eigenem Start und den Squads der Regierung, die von Anfang an da sind; rechts **dein Squad zum Zusammenstellen**; «Planung starten» |
| **Pause** (Rücktaste) | hält das Spiel an: Weiter, Neu starten, Missionsplaner, Hauptmenü |
| **Missionsende** | Ergebnis in Worten («GEISSHOF EINGENOMMEN»), Dauer, Verluste, Gegner ausgeschaltet, Ziele, Zustand jeder Figur; Nochmals, Missionsplaner, Hauptmenü |

**Squad zusammenstellen im Briefing:** Tipp auf eine Rolle wechselt sie, «–» entfernt, «+ Mitglied» fügt an (1 bis 6). Platz 1 führt der Spieler. Die Wahl gilt für diesen Start (auch für «Nochmals») und ändert die Missionsdatei nicht.

«Zuletzt gespielt» merkt sich das Spiel über Starts hinweg (Einstellungsdatei des Spiels).

## Mehrere Squads pro Seite

Eine Mission hat jetzt bis zu **8 Squads und 40 Figuren**: genau ein Squad des Spielers (Rebellen) und beliebige KI-Squads auf beiden Seiten.

| Je KI-Squad einstellbar | Werte |
|---|---|
| Seite | Regierung oder Rebellen (verbündete KI) |
| Mitglieder | 1 bis 12, Rolle je Platz |
| Start | Punkt auf der Karte |
| Wegpunkte | bis 12, je Wegpunkt eine **Wartezeit** in Sekunden (die Figuren knien solange ab) |
| Verhalten | «greift an» oder «hält Stellung» |
| **Erscheint** | von Anfang an · **nach Zeit** (Sekunden nach Ende der Planung) · **bei Zone** (wenn ein Gegner dieses Squads die Zone betritt, plus Sekunden) |

«Nach Zeit» und «bei Zone» sind die Verstärkung und damit die erste Form von Auslösern (Stufe 3). Eigene Verstärkung meldet sich im Funk («Dohlen: Sind eingetroffen.»), gegnerische nicht.

Eine Seite gilt erst als ausgeschaltet, wenn auch **keine Verstärkung mehr aussteht**.

Das HUD, die Taktikkarte, die Tasten 1–6 und Tab betreffen nur das eigene Squad. Verbündete KI-Squads handeln nach ihrer Route.

### Im Planer

- Abschnitt **SQUADS**: Liste zum Anwählen, «+ Regierung (KI)», «+ Rebellen (KI)».
- Abschnitt **GEWÄHLT**: Name, «Squad löschen», Werkzeuge «Start setzen» / «Wegpunkt anfügen», Verhalten, Erscheinen, Wegpunkte mit Wartezeit, Mitglieder.
- Neu: Feld **Lage** (Text fürs Briefing) und Knopf **Neu**.
- Karte: alle Squads, das gewählte hervorgehoben; rund = Spieler, eckig = KI; Wegpunkte mit Nummer und Wartezeit; «nach 240 s» / «bei Zone» am Squad.
- Speichern, Testen, Laden, Schliessen bleiben unten stehen, der Rest rollt.

### Format (weiter `format: 1`)

```json
"beschreibung": "Lage fürs Briefing",
"squads": [
  { "id": "Bussard", "seite": "regierung", "spielbar": false,
    "start": { "x": -96000, "y": -51600 },
    "mitglieder": ["teamleiter", "schuetze", "schuetze", "mg"],
    "wegpunkte": [ { "x": -112000, "y": -50500, "warten_s": 20 }, { "x": -128500, "y": -51000 } ],
    "verhalten": "angriff", "erscheint": "zeit", "nach_s": 240 }
]
```
`erscheint`: `start` (Standard), `zeit`, `zone`. `nach_s` in Sekunden. Startoption fürs Squad des Spielers: `?Squad=teamleiter,mg,schuetze`.

**Demo «Geisshof halten»** hat jetzt eine Lage und ein drittes Squad: **Bussard** (4 Figuren) kommt 4 Minuten nach Ende der Planung von Osten.

## Getestet (Play im Editor)

- Hauptmenü → Missionen → Briefing → Squad geändert (Rolle gewechselt, ein Mitglied entfernt) → Mission startet mit genau diesem Squad.
- Pause mit Rücktaste; von dort in den Planer und ins Hauptmenü.
- Planer zeigt drei Squads mit Routen, Wartezeit und «nach 240 s».
- Testmission «Test Verstärkung»: Falke (hält Stellung) bleibt am Start, kniend und liegend; Bussard erscheint nach 15 s und läuft seine Route; verbündete Dohlen laufen ihre Route. HUD zeigt nur das eigene Squad.
- «Test Einnahme» bis zum Ende: Ergebnis-Bildschirm «GEISSHOF EINGENOMMEN», 0:40, 0 von 6, Squad-Liste; «Nochmals» startet neu.

Nicht geprüft: «bei Zone» als Auslöser, Wartezeit genau nachgemessen, Niederlage und Unentschieden im Ergebnis-Bildschirm, «Squad löschen» und «+ Squad» im Planer, «Neu», Planer aus dem Hauptmenü mit Rückkehr ins Menü (nur einmal unabsichtlich gesehen), gepacktes Spiel, iPad, Mehrspieler.

## Bekannte Schwächen

- **Gleiche Rolle, gleicher Name:** Zwei MG-Schützen im Squad heissen beide «Kessel», weil der Name aus der Rolle kommt.
- Öffnet man den Planer aus einer laufenden Mission, zeigt er das Squad aus dem Briefing. Speichern schreibt dann diese Zusammenstellung in die Datei.
- Verbündete KI-Squads lassen sich nicht befehligen.
- Im Briefing ist die «Ausrüstung» aus dem Mockup nicht drin (es gibt noch keine wählbare Bewaffnung), ebenso die «Nachbesprechung» am Ende.
- Mehrspieler und Einstellungen sind im Menü sichtbar, aber gesperrt.
- Die Karte ist überall noch das Luftbild.
- Haken-Zeichen fehlen in der Schrift Barlow; Ziele stehen darum als «Erfüllt: …» / «Nicht erfüllt: …».
- Eingaben, die ich beim Testen ins Cmd-Feld tippen wollte, landeten teils im Spiel. Beim Testen darum zuerst die Karte (M) öffnen, dann ist die Maus frei.

## Technik

- `SakuraScreens.h/.cpp`: `SSakuraMenu` (drei Seiten), `SSakuraDialog` (Pause, Ende).
- `SakuraPlayerController`: `ShowMenu`, `StartMission`, `RestartMission`, `GoToMenu`, `TogglePause`, `ShowEnd`, `OpenPlannerWith`, `GetLastMission`; Zeitgeber prüft alle 0,5 s das Missionsende und zeigt 2 s danach das Ergebnis. `IsMine()` begrenzt Auswahl, Befehle und Tab auf das eigene Squad.
- `SakuraMission`: `FSakuraWaypoint`, `ESakuraSpawn`, `Description`, `Check()`, `MakeDefault()`, `ObjectiveText()`, `RolesToString/FromString`; Grenzen `MaxSquads 8`, `MaxFigures 40`.
- `SakuraGameMode`: `IsMenuMode()`, `bStartInMenu`, Squads als Liste (`SpawnSquad(Index)`, `UpdateReserves`, `HasReserves`, `Routes` je Squad, `GetWaypointWait`, `IsHoldSquad`, `IsPlayerSquad`), `GetEndCause`, `GetFielded`. Ohne Missionsdatei wird aus den PlayerStarts eine Standardmission gebaut, damit alles denselben Weg geht.
- `SakuraCharacter::MissionSquad` (repliziert). `SakuraAIController`: Route und Verhalten je Squad, Warten am Wegpunkt.
- `SakuraStyle`: `Text` (einzeilig), `Para` (Umbruch), `Upper` (Versalien mit Umlauten).
- `DefaultInput.ini`: `PauseMenu = BackSpace`.
- **Falle:** `PI` ist in Unreal ein Makro. Eine Variable namens `PI` gibt unverständliche Fehler.
- **Editor beenden:** über das Menü «Quit Unreal Editor». `pkill` lässt den Absturz-Dialog von Unreal aufgehen, auch wenn nichts kaputt ist.
- Sicherung vor dem Umbau: `_sicherung/Source_2026-11-20_vor_App`.

## Was vom Missionsplaner noch offen ist

1. Auslöser mit mehr Wirkungen (Funkmeldung, Ziel aktivieren, Mission beenden) und mehr Bedingungen (Squad-Verluste, Ziel erfüllt).
2. Mehrere Zonen und Zusatzziele.
3. Wegpunkte mit Haltung, Tempo, Feuerregel.
4. Punkte auf der Karte ziehen, Blickrichtung, Missionen löschen und umbenennen.
5. Spieler auf der Seite der Regierung, PvP.
6. Objekte platzieren (von Christian zurückgestellt).
7. Teilen: Import/Export-Knopf, später Bibliothek auf dem Server.
