# Missionsplaner: Umsetzung (Stand 20.11.2026)

Entwurf und Baureihenfolge stehen in `missionsplaner.md`. Hier steht, was davon gebaut ist: **Stufe 0 (Missionsdatei) und Stufe 1 (Planer v1)**.

## Entscheide von Christian (20.11.2026)

- **Squads selbst zusammenstellen: ja**, schon im Planer v1 (Grösse, Rollen, später Waffen).
- **Objekte platzieren (Sperren, Sandsäcke, Fahrzeuge): noch nicht jetzt.** Bleibt in Stufe 5.
- Noch offen aus `missionsplaner.md`: Teilen über Datei oder Server-Bibliothek, Dateisprache, PvP-Missionen. Bis zu einem Entscheid: Datei, deutsche Schlüssel, Spieler gegen KI.

## Stufe 1: Planer v1 im Spiel

Taste **P** öffnet den Planer (nur Einzelspieler/Host). Das Spiel hält an. Links die Karte, rechts die Eigenschaften.

| Bereich | Was geht |
|---|---|
| Name | frei eintippen (max. 48 Zeichen); daraus wird der Dateiname (`Testmission Ost` → `testmission_ost.json`) |
| Regeln | Planung 0–600 s, Zeitlimit 1–120 min |
| Werkzeug | «Start Rebellen setzen», «Start Regierung setzen», «Wegpunkt Regierung anfügen». Werkzeug wählen, dann auf die Karte tippen |
| Wegpunkte | letzten löschen, alle löschen, höchstens 12 |
| Squads | je Mitglied: Tipp auf die Rolle = nächste Rolle, «–» entfernt, «+ Mitglied» fügt einen Schützen an. Rebellen 1–6, Regierung 1–12 |
| Speichern | schreibt nach `Sakura/Saved/Missionen/` |
| Laden | Liste aller Missionen aus beiden Ordnern |
| Testen ▶ | speichert und startet die Mission sofort. Im Spiel öffnet **P** den Planer wieder mit derselben Mission |
| Schliessen | zurück ins laufende Spiel |

Die Karte zeigt Luftbild, 100-m-Raster, beide Startpunkte mit Squad-Name und Grösse sowie die Route der Regierung mit nummerierten Wegpunkten.

**Prüfung** beim Setzen und vor Speichern/Testen: Start nicht im Wasser, Name vorhanden, Squad-Grösse im erlaubten Bereich, Startpunkte mindestens 50 m auseinander. Probleme stehen rot über den Knöpfen.

### Getestet (Play im Editor, 20.11.)

- Planer öffnet mit der geladenen Mission «Geisshof halten».
- Start im Fluss wird abgelehnt («Dort ist Wasser»).
- Start der Regierung verschoben, Wegpunkte gelöscht und neu gesetzt, ein Mitglied entfernt, eine Rolle gewechselt, Name geändert.
- Speichern erzeugt `testmission_ost.json` mit genau diesen Werten.
- Testen startet die Mission: HUD «Mission: Testmission Ost», Regierung mit 5 Figuren am neuen Startpunkt.
- P im Test öffnet den Planer wieder mit dieser Mission.

Die Testdatei `Sakura/Saved/Missionen/testmission_ost.json` liegt noch dort.

### Nicht geprüft

- Laden einer Mission aus der Liste, «+ Mitglied», Start Rebellen verschieben, Schliessen-Knopf.
- Ob die Regierung die neue Route bis zum Ende abläuft.
- Touch-Bedienung auf dem iPad, Schrift- und Knopfgrössen auf dem Gerät.
- Mehrspieler (Planer ist nur beim Host gedacht).

### Grenzen von Planer v1

- Genau ein Squad pro Seite; Rebellen = Spieler, Regierung = KI. Squads anlegen/löschen und Seitenwahl fehlen.
- Punkte lassen sich nicht ziehen: neu tippen ersetzt den Start, Wegpunkte nur am Ende anfügen/löschen.
- Wegpunkte nur für die Regierung und ohne Auftrag, Tempo, Haltung.
- Keine Blickrichtung einstellbar (Squad schaut zum ersten Wegpunkt bzw. zum Gegner).
- Keine Ziele, Zonen, Auslöser, kein Briefing (Stufen 2–4). Sieg weiter: Gegner ausgeschaltet oder Zeit um.
- Kein Zoom/Verschieben der Karte, noch Luftbild statt Landeskartenstil.
- Missionen lassen sich im Planer nicht löschen oder umbenennen (anderer Name = neue Datei).
- Felder, die der Planer nicht kennt (`autor`, `beschreibung`), gehen beim Speichern verloren.
- Der Planer ist nur aus einem laufenden Spiel erreichbar, es gibt noch kein Hauptmenü.
- Aussehen: Standard-Knöpfe der Engine, kein eigenes Design.

### Technik

- `SakuraPlanner.h/.cpp`: `SSakuraPlanner` (Panel) und `SSakuraPlannerMap` (Karte), **reines Slate** statt UMG-Blueprints. Grund: lässt sich vollständig im Code bauen und versionieren, braucht keine Widget-Assets. Die Taktikkarte im Spiel (Taste M) ist weiterhin ins HUD gezeichnet; sie zieht auf dieselbe Kartenfläche um, sobald beide dieselben Funktionen brauchen.
- `SakuraMission`: `Save()`, `ListMissions()`, `FileNameFor()`.
- `SakuraPlayerController`: `TogglePlanner()`, `ClosePlanner()`, `PlannerTest()` (lädt das Level neu mit `?Mission=<datei>`), `IsWaterAt()` (Strahl auf Kanal «Wasser»).
- `SakuraGameMode::GetMissionOrDefault()`.
- `DefaultInput.ini`: `TogglePlanner = P`.
- Zwei schnelle Tipps auf die Karte kamen als Doppelklick an und gingen verloren; behoben (Doppelklick zählt als Tipp), nach dem Fix gebaut, aber nicht nochmals durchgespielt.
- Sicherung vor dem Umbau: `_sicherung/Source_2026-11-20_vor_Planer`.

## Stufe 0: Das Spiel startet aus einer Missionsdatei

- Mitgelieferte Missionen: `Sakura/Content/Missionen/<name>.json`
- Eigene Missionen: `Sakura/Saved/Missionen/<name>.json` (wird zuerst durchsucht, überdeckt gleichnamige mitgelieferte)
- Welche Mission: Eigenschaft `MissionName` am GameMode (Standard `geisshof_halten`), überschreibbar mit der Start-Option `?Mission=<name>`.
- Fehlt die Datei oder ist sie fehlerhaft, schreibt das Spiel den Grund ins Log (`SAKURA MISSION: …`) und fällt auf die `PlayerStart`-Actors im Level zurück.
- Während der Planung zeigt das HUD «Mission: <Name>».

### Format v1

```json
{
  "format": 1,
  "name": "Geisshof halten",
  "regeln": { "planung_s": 120, "zeitlimit_s": 1800 },
  "squads": [
    { "id": "moorkraehen", "seite": "rebellen", "spielbar": true,
      "start": { "x": -134000, "y": -51900 },
      "mitglieder": ["teamleiter", "schuetze", "mg", "scharfschuetze", "sanitaeter", "spezialist"] },
    { "id": "falke", "seite": "regierung", "spielbar": false,
      "start": { "x": -115476, "y": 397 },
      "mitglieder": ["teamleiter", "schuetze", "mg", "scharfschuetze", "sanitaeter", "spezialist"],
      "wegpunkte": [ { "x": -125700, "y": -26500 }, { "x": -126500, "y": -38500 }, { "x": -133000, "y": -50500 } ] }
  ]
}
```

| Feld | Bedeutung |
|---|---|
| `format` | muss 1 sein |
| `name` | Anzeigename |
| `regeln.planung_s` | Planungsphase in Sekunden (0–3600) |
| `regeln.zeitlimit_s` | Zeitlimit in Sekunden (60–14400) |
| `squads[].seite` | `rebellen` oder `regierung` |
| `squads[].spielbar` | `true` = Squad des Spielers |
| `squads[].start` | `x`, `y` in UE-cm (Höhe wird vom Gelände genommen), optional `blick` (Yaw in Grad). Ohne `blick` schaut das Squad zum ersten Wegpunkt, sonst zum anderen Squad |
| `squads[].mitglieder` | Rollen in Reihenfolge der Plätze: `teamleiter`, `schuetze`, `mg`, `scharfschuetze`, `sanitaeter`, `spezialist`. 1–6 beim Spieler-Squad, 1–12 bei der KI |
| `squads[].wegpunkte` | Route der KI, der Reihe nach. Nach dem letzten Punkt sucht das Squad wie bisher zwischen Zielpunkt und Start der Gegenseite |

Unbekannte Felder werden beim Laden überlesen. Koordinaten sind UE-cm (Block-NW-Ecke −175000 / −75000, 100 cm = 1 m, +y = Süden).

### Technik Stufe 0

- `SakuraMission.h/.cpp` (Format, Laden, Prüfen), Modul `Json` in `OperationSakura.Build.cs`.
- `SakuraGameMode`: `LoadMission()` (in `ResolveStarts`), `BuildRoutes()`, `GetRoute(Team)`, `MissionName`; `SpawnSquad` nimmt Rollen und Anzahl aus der Mission.
- `SakuraAIController::GetGoal`: läuft zuerst die Route der Mission ab.
- `DefaultGame.ini`: `DirectoriesToAlwaysStageAsUFS=(Path="Missionen")`, damit die Dateien ins gepackte Spiel kommen (nicht geprüft).
- Sicherung: `_sicherung/Source_2026-11-20_vor_Missionsdatei`.
- Die `PlayerStart`-Actors im Level bleiben als Rückfall. `Gelaende/scenarios/demo_geisshof.json` ist überholt.

## Nächste Schritte

1. **Stufe 2:** Zonen und Ziele (Zone halten/einnehmen, Sieg und Niederlage aus der Datei), Wegpunkte mit Auftrag (halten, angreifen, warten), Wegpunkte auch für das eigene Squad als Vorschlag.
2. Planer-Komfort: Punkte ziehen, Blickrichtung, Karte zoomen, Missionen löschen.
3. Mehrere Squads pro Seite.
4. Hauptmenü mit Missionsliste (spielen, bearbeiten, neu).
5. Eigenes Design für Planer und Karte, Landeskartenstil.
