# Missionsplaner Stufe 2: Zone, Ziel und Verhalten der KI (Stand 20.11.2026)

Ergänzt `missionsplaner-umsetzung.md` (Stufe 0 und 1). Mit Stufe 2 entscheidet die Missionsdatei, **worum es geht** und **was das KI-Squad tut**.

## Drei Missionsarten

| Ziel im Planer | Wer gewinnt wie |
|---|---|
| **Gegner ausschalten** | Wie bisher: Squad der Gegenseite ausgeschaltet. Nach dem Zeitlimit unentschieden |
| **Rebellen halten die Zone** | Regierung gewinnt, wenn sie die Zone einnimmt. Rebellen gewinnen, wenn die Zeit abläuft |
| **Rebellen nehmen die Zone ein** | Umgekehrt: Rebellen müssen einnehmen, Regierung hält bis zum Zeitlimit |

In allen drei Arten gilt weiter: Wer das andere Squad ganz ausschaltet, gewinnt sofort.

**Einnehmen** heisst: Mindestens eine lebende Figur des Angreifers steht in der Zone und **kein** lebender Verteidiger. Dann läuft die Uhr hoch (einstellbar, Standard 30 s).
- Stehen beide Seiten in der Zone, ist sie **umkämpft** und die Uhr bleibt stehen.
- Verlässt der Angreifer die Zone, läuft die Uhr doppelt so schnell zurück.

## Verhalten der Regierung (KI)

| Einstellung | Was das Squad tut |
|---|---|
| **greift an** | läuft die Wegpunkte ab, sucht danach den Gegner (zwischen Zone und Start der Gegenseite) |
| **hält Stellung** | läuft die Wegpunkte ab und geht am letzten in Stellung (MG und Scharfschütze liegen, die anderen knien). Ohne Wegpunkte bleibt es am Start |

## Im Planer

- Abschnitt **ZIEL** mit den drei Arten. Bei einem Zonenziel erscheinen Name der Zone, Radius (10–300 m) und Einnahme (5–600 s).
- Werkzeug **Zone setzen**: auf die Karte tippen. Die Zone erscheint als Amber-Kreis mit Namen.
- Abschnitt **REGIERUNG (KI)** mit «greift an» / «hält Stellung».
- Prüfung vor Speichern und Testen: Zonenziel braucht eine Zone; der Angreifer darf nicht in der Zone starten.

## Im Spiel

- HUD oben links: «Auftrag: …» aus Sicht des eigenen Squads.
- HUD oben Mitte, sobald etwas passiert: «GEISSHOF WIRD EINGENOMMEN · 4 / 10 S» (grün, wenn wir angreifen) bzw. «GEHT VERLOREN» (rot), dazu «UMKÄMPFT».
- Taktikkarte: Zone als Kreis mit Namen.
- Ergebnis-Tafel nennt den Grund («Geisshof wurde eingenommen.» / «… wurde bis zum Schluss gehalten.»).

## Format (Ergänzung zu v1, `format` bleibt 1)

```json
"zonen": [ { "id": "zone1", "name": "Geisshof", "x": -132000, "y": -51500, "radius": 6000 } ],
"ziele": [
  { "seite": "regierung", "art": "zone_einnehmen", "zone": "zone1", "dauer_s": 30 },
  { "seite": "rebellen",  "art": "zone_halten",    "zone": "zone1" }
],
"squads": [ { "…": "…", "verhalten": "angriff" } ]
```

- Gelesen wird die **erste** Zone. Das Ziel `zone_einnehmen` bestimmt den Angreifer, die andere Seite hält. Ohne Zone oder ohne `zone_einnehmen` gilt «Gegner ausschalten».
- `verhalten`: `angriff` (Standard) oder `halten`, nur für KI-Squads.
- Radius in cm (1000–30000), `dauer_s` 5–600.

Die mitgelieferte Mission `geisshof_halten.json` hat jetzt eine Zone «Geisshof» (60 m um den Hof): **Rebellen halten, Regierung nimmt ein.** Damit endet das Demo nach 30 Minuten nicht mehr unentschieden, sondern mit einem Sieg der Rebellen, wenn der Hof gehalten wurde.

## Getestet (Play im Editor)

- Demo zeigt «Auftrag: Geisshof halten bis zum Zeitlimit», Zone im Planer und auf der Taktikkarte.
- Testmission «Test Einnahme» im Planer gebaut: Rebellen nehmen ein, Zone 170 m nördlich des Hofs, Einnahme 10 s, Planung 10 s, Regierung hält Stellung. Squad per Tablet in die Zone geschickt → «SIEG · Geisshof wurde eingenommen.»

Nicht geprüft: Regierung nimmt die Zone ein (Niederlage), umkämpfte Zone, Zurücklaufen der Uhr, Sieg durch Halten bis zum Zeitlimit, ob die Regierung bei «hält Stellung» wirklich am Ort bleibt und in Stellung geht, Laden alter Missionen ohne Zone im Planer.

## Grenzen

- Eine Zone, ein Zonenziel. Mehrere Zonen, Zusatzziele, «Punkt erreichen», «Person schützen» fehlen.
- Die KI weiss nichts von der Uhr: Sie verteidigt die Zone nicht gezielt und zieht sich nicht zurück, um sie freizukämpfen.
- Wegpunkte weiterhin ohne Auftrag, Tempo und Haltung; das Verhalten gilt fürs ganze Squad.
- Die Zone hat keinen Marker in der 3D-Welt, man sieht sie nur auf Karte und Planer.
- Der Zonenname der Testmission blieb «Geisshof», weil ich ihn nicht geändert habe; die Datei `Saved/Missionen/test_einnahme.json` liegt noch dort (wie `testmission_ost.json`).

## Technik

- `SakuraMission`: `ESakuraMissionType`, Zone (`bHasZone`, `ZoneCenter`, `ZoneRadius`, `ZoneName`, `CaptureSeconds`), `AttackerTeam()`, `bHold` je Squad; Laden und Speichern von `zonen`, `ziele`, `verhalten`.
- `SakuraGameMode`: `UpdateZone()` (jede Sekunde im Tick der laufenden Phase), `GetObjectiveText()`, `IsHoldSquad()`, `GetCaptureProgress()`, `ResultReason`; Zeitlimit mit Zonenziel = Sieg des Verteidigers.
- `SakuraAIController`: Squad mit «halten» bekommt am Ende der Route den Auftrag Halten.
- `SSakuraPlanner`: Abschnitt Ziel, Werkzeug Zone, Verhalten. `SSakuraHud`: Auftrag und Zonenanzeige. `SSakuraTablet`: Zone auf der Karte.
- Sicherung vor dem Umbau: `_sicherung/Source_2026-11-20_vor_Zielen`.

## Als Nächstes (Vorschlag)

1. Wegpunkte mit Auftrag (warten, in Stellung gehen, angreifen) und Zeit.
2. Mehrere Squads pro Seite (z. B. Patrouille plus Verstärkung).
3. Auslöser (Stufe 3): «wenn Zone betreten, dann Verstärkung».
4. Planer-Komfort: Punkte ziehen, Missionen löschen, Hauptmenü mit Missionsliste.
