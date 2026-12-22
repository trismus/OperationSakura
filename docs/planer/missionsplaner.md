# Missionsplaner (Entwurf v0.1, 20.11.2026)

Entscheid von Christian (20.11.2026): Der Missionsplaner kommt **von Anfang an** ins Projekt. Jeder Spieler soll eigene Missionen bauen können, der Planer ist fester Bestandteil des Spiels und kein späteres Zusatzwerkzeug.

Baut auf `konzept-operation-sakura` (Abschnitt Missionseditor), `taktik-befehle-und-karte`, `karte-wasser-szenario` und `ipad-steuerung-und-gui` auf. Alles unter «Entwurf» ist Vorschlag, nichts davon ist im Code.

## Grundsätze

1. **Eine Mission ist eine Datei.** Alles, was eine Mission ausmacht, steht in Daten (JSON), nichts im Code. Das Spiel lädt die Datei und baut daraus das Match.
2. **Wir bauen unsere eigenen Missionen mit demselben Planer.** Das Demo «Geisshof» wird die erste Missionsdatei. Was der Planer nicht kann, gibt es im Spiel nicht.
3. **Planer und Taktikkarte sind dieselbe Karte.** Gleiche Darstellung, gleiche Bedienung (antippen, ziehen), nur andere Werkzeuge. Wer Befehle geben kann, kann auch Missionen bauen.
4. **Läuft auf dem iPad.** Der Planer ist im Spiel, mit Touch bedienbar. Kein separates PC-Werkzeug.
5. **Sofort testen.** Aus dem Planer mit einem Knopf in die Mission springen und zurück.

## Was heute fest verdrahtet ist

| Heute im Code | Wird zu Missionsdaten |
|---|---|
| Startpunkte aus zwei `PlayerStart` im Level | Startpunkt je Squad in der Datei |
| Zielpunkt = Mitte zwischen den Starts | Ziele mit Ort, Art und Bedingung |
| `PlanningSeconds 120`, `TimeLimitSeconds 1800` | Regeln der Mission |
| Zwei Squads zu je 6, feste Rollen | Squads, Grösse und Zusammensetzung je Seite |
| Regierung läuft Zielpunkt → Hof | Wegpunkte und Auftrag je KI-Squad |
| Sieg = Gegner ausgeschaltet oder Zeit um | Sieg- und Niederlagebedingungen |
| Tageszeit im Level (14:00) | Tageszeit und Wetter der Mission |

Es gibt bereits einen Entwurf `Gelaende/scenarios/demo_geisshof.json` (Kacheln, Startpunkte, Regeln). Er wird zum Ausgangspunkt des Formats.

## Bausteine einer Mission (Entwurf)

| Baustein | Inhalt |
|---|---|
| **Kopf** | Name, Autor, Beschreibung, Formatversion, Karte/Geländeblock, Spielart (Solo, Koop, PvP), Spielerzahl |
| **Regeln** | Planungszeit, Zeitlimit, Tageszeit, Wetter/Sicht, Schwierigkeit der KI |
| **Squads** | Seite, Name, Startpunkt und Blickrichtung, Mitglieder (Rolle, Bewaffnung), spielbar oder KI |
| **Wegpunkte** | Route je KI-Squad: Ort, Tempo, Haltung, Feuerregel, Auftrag am Punkt (halten, beobachten, angreifen, warten) |
| **Zonen und Marker** | Flächen und Punkte mit Namen (Hof, Furt, Sammelpunkt), für Ziele und Auslöser |
| **Ziele** | Art (Zone halten, Punkt erreichen, Gegner ausschalten, überleben, Person/Objekt schützen), wem es gehört, Pflicht oder Zusatz |
| **Auslöser** | «Wenn … dann …»: Bedingung (Zeit, Zone betreten, Squad-Verluste, Ziel erfüllt) → Aktion (Squad losschicken, Verstärkung, Funkmeldung, Ziel aktivieren, Mission beenden) |
| **Briefing** | Lage, Auftrag, Karte mit Markern; Texte für Funkmeldungen |

Beispiel (gekürzt), so sähe das heutige Demo als Datei aus:

```json
{
  "format": 1,
  "name": "Geisshof halten",
  "karte": "geisshof_1km",
  "regeln": { "planung_s": 120, "zeitlimit_s": 1800, "tageszeit": "14:00" },
  "squads": [
    { "id": "moorkraehen", "seite": "rebellen", "spielbar": true,
      "start": { "x": -134000, "y": -51900, "blick": 290 },
      "mitglieder": ["teamleiter", "schuetze", "mg", "scharfschuetze", "sanitaeter", "spezialist"] },
    { "id": "falke", "seite": "regierung", "spielbar": false,
      "start": { "x": -115476, "y": 397, "blick": 250 },
      "wegpunkte": [
        { "x": -125000, "y": -27000, "auftrag": "queren" },
        { "zone": "hof", "auftrag": "angreifen" } ] }
  ],
  "zonen": [ { "id": "hof", "x": -134000, "y": -51900, "radius": 6000 } ],
  "ziele": [
    { "seite": "rebellen", "art": "zone_halten", "zone": "hof", "bis": "zeitlimit" },
    { "seite": "regierung", "art": "zone_einnehmen", "zone": "hof" } ],
  "ausloeser": [
    { "wenn": { "phase": "start" }, "dann": { "funk": "Falke setzt über die Reuss." } } ]
}
```

## Bedienung (Entwurf)

- Einstieg im Hauptmenü: **Missionen** (spielen, eigene, neue Mission).
- Planer = Karte im Vollbild mit Werkzeugleiste: Squad setzen, Wegpunkt, Zone, Ziel, Auslöser, Regeln, Briefing.
- Setzen: Werkzeug wählen, auf die Karte tippen. Ziehen verschiebt, Tippen öffnet die Eigenschaften rechts (gleiches Panel wie das Befehlspanel der Taktikkarte).
- Prüfung vor dem Speichern: Start auf festem Boden und begehbar, jede Seite hat ein Ziel, Mission ist beendbar. Fehler werden auf der Karte markiert.
- **Testen** startet die Mission sofort, **Zurück** führt in den Planer an dieselbe Stelle.

## Speichern und Teilen

- Missionen liegen als `.json` im Benutzerordner des Spiels (auf dem iPad über die Dateien-App erreichbar), mitgelieferte Missionen im Spielinhalt.
- Teilen in Stufe 1 als Datei (AirDrop, Mail, Chat). Die Dateien sind wenige Kilobyte gross.
- Mehrspieler: Der Host wählt die Mission, das Spiel schickt die Datei beim Beitritt an die Mitspieler.
- Später möglich: Missionsbibliothek auf dem eigenen Server (hochladen, durchsuchen, bewerten).

## Grenzen der ersten Version

- Missionen spielen auf vorhandenem Gelände (heute der Block Geisshof, 1 km²). Der Planer verändert weder Gelände noch Gebäude.
- Keine frei platzierbaren Objekte (Sandsäcke, Fahrzeuge, Sperren) in Stufe 1 bis 3.
- Kein Skripting. Auslöser decken einfache «Wenn-dann»-Fälle ab.
- Die KI kann heute: laufen, halten, Haltung wählen, schiessen. Aufträge wie flankieren, niederhalten oder Deckung suchen kann der Planer erst anbieten, wenn die KI sie beherrscht.

## Baureihenfolge (Vorschlag)

| Stufe | Inhalt | Ergebnis |
|---|---|---|
| **0 Missionsdatei** | Format v1, Laden im GameMode, Demo «Geisshof» als Datei, PlayerStarts und feste Werte fallen weg | Das Spiel startet aus einer Datei. Missionen lassen sich von Hand schreiben |
| **1 Planer v1** | Karte, Squads und Startpunkte setzen, Regeln, speichern/laden, Testen-Knopf | Erste eigene Mission ohne Texteditor |
| **2 Wegpunkte und Ziele** | KI-Routen mit Auftrag, Zonen, Ziele, Sieg/Niederlage aus Daten | Angriff, Verteidigung, Patrouille baubar |
| **3 Auslöser** | Wenn-dann, Verstärkung, Funkmeldungen | Missionen mit Verlauf |
| **4 Briefing und Teilen** | Briefing-Bildschirm, Export/Import, Übertragung im Mehrspieler | Missionen weitergeben |
| **5 Später** | Objekte platzieren, Bibliothek auf dem Server, Kampagnen, Skripting | |

Stufe 0 ist klein und macht alles Weitere möglich. Sie lohnt sich auch ohne Planer, weil damit Szenario-Änderungen keinen Neubau des Codes mehr brauchen.

## Abhängigkeiten

- **Karte:** Der Planer nutzt die Taktikkarte. Der Wechsel vom Luftbild auf den swisstopo-Landeskartenstil (`ipad-steuerung-und-gui`) betrifft beide gleichzeitig.
- **HUD-Technik:** Die Karte ist heute direkt ins HUD gezeichnet (Canvas). Für Panels, Listen und Texteingabe braucht der Planer UMG-Widgets. Der Umbau der Karte auf UMG steht damit vor Stufe 1 an.
- **Taktik:** Aufträge an Wegpunkten sind dieselben wie die Befehle des Spielers (Bewegen, Halten, später Feuerregel, Sektor, Formation). Ein Befehlssatz, zwei Verwendungen.
- **Mehrspieler:** Format von Anfang an mit Seiten und spielbaren Squads, auch wenn zuerst nur Solo gebaut wird.

## Offen (Entscheid Christian)

1. Dürfen Spieler in Stufe 1 schon die Zusammensetzung der Squads ändern (Grösse, Rollen, Waffen), oder zuerst nur Ort und Auftrag?
2. Sollen Objekte (Sperren, Sandsäcke, Fahrzeuge) früher kommen als in Stufe 5?
3. Teilen: reicht die Datei, oder soll eine Bibliothek auf dem Server früh dazu?
4. Dateisprache: Schlüssel auf Deutsch (wie im Beispiel) oder Englisch?
5. PvP: Baut der Planer Missionen für beide Seiten als Spieler, oder zuerst nur Spieler gegen KI?
