# Konzept: Missionsplaner v3 — Wegpunkte, Filme, Kampagnen, Inhalte vom Server (Entwurf v0.1, 21.12.2026)

Wunsch von Christian (21.12.2026, 00:33): Den ganzen Missionsplaner komplett überarbeiten. Neu dazu:

1. **Wegpunkte**, die dem Spieler während der Mission zeigen, was er jetzt zu tun hat.
2. **Zwischenfilme**, in wenigen Schritten produzierbar; die Spielfiguren übermitteln darin Texte und Aufgaben, die der Spieler danach in der Mission löst.
3. **Ganze Kampagnen im Planer**: mehrere Missionen, verschiedene Karten, verschiedene Aufgaben; eine abgeschlossene Mission schaltet die nächste frei.
4. **Einfacher Missionsbau**: Gebiete und Aufgaben leichter verknüpfen — Spieler erreicht Gebiet, Aktion läuft automatisch.
5. **Kampagnen vom Server auf die iPads**, ohne iPad-Update.
6. **Karten gleich behandeln**: neue Karte auf dem Server, die App bietet sie zum Download an.

Sprache: Deutsch, wie `konzept-kampagnen-editor`. Die Umsetzungs- und Release-Dokumente bleiben in ASD-STE100.
Dieses Dokument ist ein Vorschlag. Gebaut ist nur, was in Abschnitt 1 steht.

Baut auf: `konzept-kampagnen-editor`, `web-missionsplaner-v2`, `editor-etappe-1`, `editor-etappe-2-kampagne`, `ausloeser-regeln-kampagne-reusstal`, `missionsreihe-freischaltung`, `kampagne-dunkler-wald`, `missionsplaner-v2-layout`, `ipad-build`, `reusstal-streaming`, `mehrspieler-konten`.

---

## 1. Stand heute (geprüft am 21.12.2026)

### Was schon da ist

| Teil | Stand |
|---|---|
| Missionsdatei (Format 1) | Squads, Rollen, Ausrüstung je Figur, Fahrzeuge, geparkte Fahrzeuge, Routen mit Wartezeit, Verhalten, Erscheinen nach Zeit/Zone/Auslöser, vier Zieltypen, CTF, Tageszeit, Wetter, Nebelsicht, Wolken |
| Aufgabenliste | `aufgaben` mit Zuständen versteckt/offen/erfüllt/gescheitert, Anzeige oben links im HUD, Limit 16 |
| Regel-Engine v1 | Bedingungen `zone`, `zeit`, `squad_gefallen`, `squad_staerke`, `merker`, `aufgabe`, `im_fahrzeug`; Aktionen `erscheinen`, `funk`, `merker`, `sieg`, `zeit_plus`, `text`, `aufgabe`, `umgebung`; Schleifen, Verzögerung, Wiederholung. Limits 24 Gebiete, 64 Regeln |
| Abspann | genau eine Form: `sieg` mit `"abspann": "abflug"` (Heli startet, feste Bodenkamera folgt 20 s) |
| Web-Planer v2 | online auf `zentralesakura.systems/planer`, zehn Schritte, sieben Vorlagen, neun fertige Bausteine, alle vier Karten inkl. Dunkler Wald |
| Planer im Spiel (v2-Layout) | Squad, Route, Ziel, Regeln, Briefing, Squad-Planer mit Ausrüstung. **Kann Gebiete, Auslöser und Aufgaben nicht bearbeiten**, behält sie aber beim Speichern |
| Missions-Austausch | `POST /api/missions`, Teilen-Code, Bibliothek im Spiel, Download nach `Saved/Missionen/u_<id>.json` |
| Kampagnen-API | **live auf dem VPS** (am 21.12. geprüft: `GET /api/campaigns` → `{"campaigns": []}`). Entwurf/Veröffentlicht, Bearbeiten-Schlüssel, Versionen, Tabelle `campaign_progress` |
| Konten | seit 0.2.10 live. Spieler-ID `k<id>`, Rangliste, Missionen gehören einem Konto |
| Missionsreihe | `kampagne.json` mit fester Dateiliste, Fortschritt = Zahl der gewonnenen Missionen in `Saved/Spielstand.json` |

### Was fehlt (= dieses Konzept)

- Keine Marker und keine Wegpunkte für den Spieler. Er sieht die Aufgabe als Text, aber nirgends, **wo** sie ist.
- Keine Filmszenen. Nur Texteinblendungen und der eine fest verdrahtete Abflug-Abspann.
- Kampagne im Spiel: nicht begonnen. Die API ist live und leer, der Planer kann speichern, das Spiel kann nichts damit anfangen.
- Gebiet, Aufgabe und Auslöser sind drei getrennte Listen, die man von Hand aufeinander zeigen lässt.
- Kampagnen und Karten kommen nur mit einem neuen iPad-Build ins Spiel.
- Der Planer im Spiel und der Web-Planer können Unterschiedliches. Das ist die Hauptursache der Verwirrung.

---

## 2. Leitsätze für v3

1. **Eine Mission bleibt eine Datei.** Alles Neue (Marker, Filme, Etappen) sind Daten, kein Code. Nur so kommen Inhalte ohne App-Update aufs iPad.
2. **Zwei Werkzeuge mit klarer Aufgabe.** Der **Web-Planer ist der volle Editor** (Kampagne, Film, Ablauf — braucht einen grossen Bildschirm). Der **Planer im Spiel ist der schnelle Editor** (Squads, Routen, Gebiete, einfache Aufgaben) und **spielt alles ab**, was der Web-Planer baut. Das spart den doppelten Bau der Film- und Kampagnen-Oberfläche auf Touch. → Entscheid 1 in Abschnitt 9.
3. **Der Spieler weiss immer, was er jetzt tun soll.** Jede offene Hauptaufgabe hat einen Ort. Kompass, Karte und Bildmarke zeigen dorthin.
4. **Gebaut wird in Sätzen, nicht in Feldern.** Der Planer zeigt jede Verknüpfung als Satz («Wenn der Spieler Sengelen erreicht, dann …») und erzeugt die drei Listen im Hintergrund.
5. **Jede Mission sagt, was sie braucht.** Eine ältere App lehnt sie mit klarem Text ab, statt Filme und Marker still zu übergehen.
6. **Vorlagen statt leerer Felder.** Ein Film, eine Etappe und eine Kampagne entstehen aus einer Vorlage und werden danach angepasst.

---

## 3. Wegpunkte und Marker

### 3.1 Format

Neue Liste `marker` und zwei neue Felder an der Aufgabe:

```json
"marker": [
  { "id": "sengelen", "art": "punkt", "symbol": "ziel", "x": 250250, "y": -58100,
    "titel": "Sengelen", "seite": "rebellen", "sichtbar": true },
  { "id": "anflug", "art": "pfeil", "von": {"x": 310000, "y": 32000},
    "nach": {"x": 257500, "y": 7500}, "titel": "Anflug", "seite": "rebellen", "sichtbar": false }
],
"aufgaben": [
  { "id": "sengelen", "titel": "Zum Waldrand bei Sengelen", "seite": "rebellen",
    "zustand": "offen", "marker": "sengelen", "wegpunkt": true, "art": "haupt" }
]
```

| Feld | Bedeutung |
|---|---|
| `art` | `punkt`, `pfeil`, `linie`, `flaeche`, `text` |
| `symbol` | `ziel`, `sammelpunkt`, `landezone`, `gefahr`, `fahrzeug`, `person` — bestimmt nur das Zeichen |
| `seite` | wer ihn sieht (`rebellen`, `regierung`, `alle`) |
| `sichtbar` | beim Start sichtbar; sonst per Auslöser einblenden |
| `aufgabe.marker` | verknüpft Aufgabe und Ort |
| `aufgabe.wegpunkt` | `true` = diese Aufgabe führt den Spieler aktiv |
| `aufgabe.art` | `haupt` oder `neben` (Nebenaufgaben führen nicht) |

Ein Gebiet (`gebiete`) darf auch direkt als Marker dienen: `"marker": { "titel": "Brücke", "symbol": "ziel" }` am Gebiet erspart den doppelten Eintrag.

### 3.2 Neue Auslöser-Aktionen

| Aktion | Felder | Wirkung |
|---|---|---|
| `marker` | `marker`, `zeigen` (true/false) | Marker ein- oder ausblenden |
| `wegpunkt` | `marker` oder `aufgabe`, leer = aus | Setzt den aktiven Wegpunkt von Hand |

Die bestehende Aktion `aufgabe` bekommt damit automatisch Ortsbezug: Wird eine Aufgabe mit `wegpunkt` auf `offen` gesetzt, wandert der Pfeil dorthin. Wird sie `erfuellt`, springt er zur nächsten offenen Hauptaufgabe.

### 3.3 Anzeige im Spiel

- **Kompassband** (gibt es schon): die aktive Wegpunkt-Marke als Sakura-Raute auf dem Band, mit Abstand in Metern darunter.
- **Bildmarke:** eine schwebende Raute am Ort, mit Titel und Abstand. Sie wird durch Gelände verdeckt gezeichnet (gedämpft), damit man die Richtung auch hinter einem Hügel kennt.
- **Taktikkarte und Briefing-Karte:** alle sichtbaren Marker der eigenen Seite; die aktive Hauptaufgabe mit Linie vom eigenen Standort.
- **Aufgabenliste oben links:** die führende Aufgabe trägt vorn ein Richtungszeichen und den Abstand.
- Im Umkreis des Ziels (Gebietsradius, mindestens 25 m) verschwindet die Bildmarke, damit sie im Gefecht nicht stört.
- Eigene Befehlsmarken der Taktikkarte bleiben amber. Wegpunkte der Mission sind Sakura-farben, damit man «was ich befohlen habe» von «was die Mission will» unterscheidet.

### 3.4 Aufwand

Format und Planer: klein. Spielcode (HUD, Bildmarke, Karte, zwei Aktionen, Replikation an die Clients): mittel. Braucht einen iPad- und einen Linux-Server-Build.

---

## 4. Zwischenfilme

Das ist der grösste neue Teil. Entscheidend ist die Bauweise: **ein Film ist eine Liste von Einstellungen in der Missionsdatei**, kein Sequencer-Asset. Nur dann lässt er sich im Browser bauen, über den Server ausliefern und ohne App-Update spielen.

### 4.1 Format

```json
"filme": [
  { "id": "ankunft", "titel": "Ankunft im Moor", "ueberspringbar": true,
    "einstellungen": [
      { "dauer_s": 5,
        "blende": "auf",
        "einblendung": { "form": "ort", "text": "Fronwald, 05:40" },
        "kamera": { "art": "fahrt",
                    "von": { "x": 259000, "y": 11000, "z": 2500 },
                    "nach": { "x": 257800, "y": 8200, "z": 600 },
                    "blick": { "art": "figur", "squad": "Alpha", "platz": 0 },
                    "brennweite": 40 } },
      { "dauer_s": 7,
        "kamera": { "art": "schulter", "figur": { "squad": "Alpha", "platz": 0 },
                    "blick": { "art": "figur", "squad": "Alpha", "platz": 3 } },
        "reden": [ { "wer": "Alpha:3", "text": "Sengelen, zwei Kilometer. Dort brennt es schon.", "dauer_s": 3.5 },
                   { "wer": "Alpha:0", "text": "Dann gehen wir dem Rauch nach.", "dauer_s": 2.5 } ] },
      { "dauer_s": 4, "blende": "zu",
        "kamera": { "art": "verfolgen", "ziel": { "squad": "Kolibri" }, "abstand_m": 60, "hoehe_m": 15 } }
    ],
    "danach": [ { "art": "aufgabe", "aufgabe": "sengelen", "zustand": "offen" },
                { "art": "marker", "marker": "sengelen", "zeigen": true } ] }
]
```

### 4.2 Kameraarten

| `kamera.art` | Was sie tut |
|---|---|
| `fest` | steht an einem Punkt und schaut auf `blick` |
| `fahrt` | fährt von `von` nach `nach`, Blick bleibt auf `blick` (weiche Beschleunigung) |
| `orbit` | kreist um `blick`, `radius_m` und `grad` |
| `schulter` | hinter der Schulter einer Figur, Blick auf eine zweite — das Standardbild für Gespräche |
| `verfolgen` | hängt an einer Figur oder einem Fahrzeug, `abstand_m` und `hoehe_m` — für Heli-Abflug und Kolonnen |
| `aus_figur` | Ego-Blick einer Figur |

`blick` zielt auf `{ "art": "punkt" | "figur" | "fahrzeug" | "richtung" }`. Mehr braucht es nicht; alles, was OFP an Zwischensequenzen hatte, lässt sich daraus bauen.

### 4.3 Wie die Figuren etwas übermitteln

- `reden` ist eine Liste aus Sprecher, Text und Dauer. Der Sprecher ist eine Figurenreferenz (`Alpha:3`), also kennt das Spiel **Name, Rolle und Comic-Portrait** aus den Setcards. Die Zeile erscheint unten als Untertitel mit Portrait links und Namen — dieselbe Leiste wie der Funk, nur mit Bild.
- `danach` setzt Aufgaben, Marker, Merker, Wetter, lässt Squads erscheinen: dieselben Aktionen wie bei den Auslösern. Damit endet ein Film genau so, wie Christian es beschreibt — **die Figuren geben im Film die Aufgabe, und danach steht sie in der Aufgabenliste mit Wegpunkt.**
- Ton: zuerst nur Funkknacken und Untertitel. Gesprochene Stimmen und Musik kommen in Etappe 5 (Abschnitt 8).

### 4.4 Wo ein Film läuft

| Ort | Feld |
|---|---|
| Vor der Mission, vor dem Briefing | `"vorspann": "ankunft"` in der Mission; in der Kampagne auch je Mission |
| Mitten in der Mission | Auslöser-Aktion `{ "art": "film", "film": "ankunft" }` |
| Nach der Mission, je Ende | `"abspann": "abflug"` am Ende der Kampagne oder an der `sieg`-Aktion |

Der heutige fest verdrahtete Abflug-Abspann wird zu einer **Vorlage** dieses Systems und bleibt rückwärtskompatibel: `"abspann": "abflug"` ohne passenden Film-Eintrag erzeugt weiter das heutige Verhalten.

### 4.5 Mehrspieler

- Der Server wertet die Regel aus und schickt allen Clients «spiele Film X ab Einstellung 0». Jeder Client rechnet seine Kamera selbst, es wird keine Kamera repliziert.
- **Einzelspieler:** die Welt pausiert während des Films.
- **Mehrspieler:** die Welt läuft weiter. Überspringen gilt nur für den, der überspringt. Wer überspringt, sieht sofort wieder sein Spiel; Aufgaben und Marker aus `danach` bekommt er trotzdem, weil der Server sie setzt und nicht der Film.
- Wer später beitritt, sieht einen laufenden Film nicht mehr; er bekommt den Stand der Aufgaben und Marker (das gibt es schon, alle 5 s).

### 4.6 Produktion in wenigen Schritten

Das ist der Kern des Wunsches. Vier Wege, die ineinandergreifen:

1. **Vorlagen.** «Film einfügen» fragt zuerst nach der Art: *Ankunft per Helikopter*, *Lagebesprechung im Kreis*, *Abflug*, *Gegner zeigen*, *Zeitsprung mit Schwarzblende*, *Anfangsbild mit Ort und Uhrzeit*. Die Vorlage legt 3 bis 5 Einstellungen mit fertigen Kamerawegen an, bezogen auf einen Punkt, den man auf der Karte antippt, und auf ein Squad, das man wählt.
2. **Nur noch Text füllen.** Danach sind meist nur die Sprechzeilen offen: Sprecher aus einer Liste der Figuren der Mission, Text, Dauer wird aus der Zeichenzahl vorgeschlagen.
3. **Vorschau im Browser.** Storyboard: je Einstellung eine Karte von oben mit Kamerapunkt, Blickkegel und Fahrtlinie, dazu ein Zeitbalken mit den Sprechzeilen. Man erkennt zu lange Einstellungen und Kameras im Wald, bevor man das iPad anfasst.
4. **Im Spiel aufnehmen** (Etappe 5, der schnellste Weg zu schönen Bildern): im Spiel die freie Kamera fliegen, Taste drücken, die aktuelle Kamera wird als Einstellung in die Missionsdatei geschrieben. Zwei Aufnahmen hintereinander ergeben eine Fahrt.

### 4.7 Grenzen, die klar benannt gehören

- Keine Gesichtsanimation, keine Lippensynchronität. Die Figuren stehen, gehen oder sitzen in vorhandenen Animationen und reden über Untertitel.
- Keine eigenen Animationen im Editor. Was es im Spiel nicht gibt, kann der Film nicht zeigen.
- Lange Filme kosten Textmenge in der Missionsdatei, nicht Rechenleistung. Die API erlaubt 256 KB je Mission; ein Film mit 10 Einstellungen und 20 Sprechzeilen liegt bei rund 4 KB. Das reicht bequem.

---

## 5. Einfacher Missionsbau: die «Ablauf»-Ansicht

Heute zeigt Gebiet → Auslöser → Aufgabe mit drei Listen und drei Namensbezügen aufeinander. Neu baut man eine Mission als **Kette von Etappen**.

### 5.1 Was eine Etappe ist

| Feld in der Etappe | Wird daraus erzeugt |
|---|---|
| Name («Zum Waldrand») | Titel der Aufgabe |
| Ort auf der Karte + Radius | Eintrag in `gebiete` **und** `marker` |
| Aufgabentext für den Spieler | Eintrag in `aufgaben` mit `wegpunkt: true` |
| «Wenn der Spieler ankommt, dann …» | Auslöser mit Bedingung `zone` und den gewählten Aktionen |
| «Erst nach Etappe N» / «Nur wenn Merker …» | zusätzliche Bedingung |

Die Aktionen wählt man aus einer Liste in Alltagssprache, nicht aus Feldnamen:

> Film abspielen · Funkspruch · Text einblenden · Aufgabe erfüllt · Neue Aufgabe · Squad erscheint · Verstärkung in Wellen · Wetter wechselt · Zeit dazu · Marker zeigen · Mission gewonnen mit Ende «…»

### 5.2 Darstellung

- Linke Spalte: die Etappen als nummerierte Kette, jede als ein Satz. Ziehen ändert die Reihenfolge.
- Karte in der Mitte: die Etappe, die gerade gewählt ist, leuchtet; Linien zeigen die Verknüpfungen (Gebiet → Squad, das dadurch erscheint; Etappe → Film).
- Zeitleiste unten: alle zeitgebundenen Auslöser, dazu Tageslicht und Wetter.

### 5.3 Rückweg in die Datei

Erzeugte Einträge bekommen eine gemeinsame Kennung, damit der Planer sie beim nächsten Öffnen wieder als Etappe zeigt:

```json
{ "id": "e2_waldrand", "gruppe": "e2", ... }
```

`gruppe` ist ein neues, vom Spiel ignoriertes Feld. Das Missionsformat bleibt also unverändert gültig, und eine von Hand gebaute Mission (wie Christians 64X3UC) lässt sich weiter öffnen: sie erscheint dann in der Expertenansicht mit den rohen Auslösern, und einzelne Teile lassen sich per Knopf «als Etappe zusammenfassen» übernehmen.

Die Expertenansicht mit den rohen Wenn-Dann-Blöcken bleibt vollständig erhalten.

### 5.4 Neue Limits

Die heutigen Grenzen sind für Kampagnenmissionen zu eng:

| Grenze | heute | neu |
|---|---|---|
| Gebiete | 24 | 48 |
| Auslöser | 64 | 128 |
| Aufgaben | 16 | 32 |
| Marker | — | 48 |
| Filme je Mission | — | 16, zusammen höchstens 64 Einstellungen |

Figuren und Fahrzeuge bleiben bei 80 und 12 — das ist die iPad-Grenze, nicht die Editor-Grenze.

---

## 6. Kampagnen

### 6.1 Was schon steht

Das Format aus `editor-etappe-2-kampagne` passt und bleibt: Kampagnendatei mit Startmission, je Mission ein `vorher`-Text, die vollständige Mission und benannte Enden mit `weiter`. Die API ist live. Der Kampagnenmodus im Web-Planer ist gebaut.

### 6.2 Ergänzungen für v3

```json
{ "format": 2, "name": "Dunkler Wald", "beschreibung": "…", "bild": "dw_titel",
  "min_app": "0.3.0", "braucht": ["film", "marker", "etappen"],
  "optionen": { "verluste_uebernehmen": true, "reihenfolge": "frei_nach_sieg" },
  "start": "m1",
  "kapitel": [ { "id": "k1", "titel": "Erster Tag", "missionen": ["m1", "m2"] } ],
  "missionen": [
    { "id": "m1", "titel": "Willkommen im Wald", "karte": "dunkler_wald",
      "vorspann": { "film": "ankunft", "text": "…" },
      "mission": { … },
      "enden": [ { "id": "sieg", "titel": "Abgeholt", "abspann": { "film": "abflug" }, "weiter": "m2" },
                 { "id": "niederlage", "titel": "Squad verloren", "weiter": "m1" } ] } ] }
```

| Neu | Wofür |
|---|---|
| `kapitel` | Gliederung im Kampagnen-Bildschirm; eine Kampagne über vier Karten wird sonst unübersichtlich |
| `min_app`, `braucht` | Fähigkeits-Handschlag (Abschnitt 7.3) |
| `vorspann` / `abspann` mit `film` | Zwischenfilme statt nur Text |
| `karte` je Mission | steht schon in der Mission; hier zusätzlich im Kopf, damit der Kampagnen-Bildschirm **vor dem Laden** weiss, welche Karten die Kampagne braucht, und fehlende zum Download anbieten kann |
| `optionen.reihenfolge` | `streng` (nur die nächste Mission) oder `frei_nach_sieg` (jede gewonnene Mission bleibt wiederspielbar) |

### 6.3 Was im Spiel zu bauen ist (fehlt ganz)

1. **Hauptmenü → Kampagnen.** Liste der installierten Kampagnen mit Fortschrittsbalken, dazu «Kampagne holen» (Code oder Liste vom Server).
2. **Kampagnen-Bildschirm.** Titelbild, Kapitel, Missionen als Karten mit Zustand *gesperrt / offen / erledigt*, dazu welche Karte jede Mission braucht und ob sie auf dem Gerät ist.
3. **Ablauf einer Mission in der Kampagne:** Vorspann (Film oder Text) → Briefing → Mission → Ende ermitteln → Abspann → nächste Mission freischalten → zurück zum Kampagnen-Bildschirm.
4. **Benannte Enden.** `sieg` mit `"ende": "<id>"` wird gelesen; ohne Angabe gilt Sieg → `sieg`, Niederlage → `niederlage`.
5. **Fortschritt.** Jetzt, wo es Konten gibt, hängt der Fortschritt am Konto: `campaign_progress` mit `konto_id`, Kampagnen-Code, erledigten Missionen und Kampagnen-Merkern. Lokal in `Spielstand.json` gespiegelt, damit es ohne Netz weitergeht; beim nächsten Anmelden wird der höhere Stand übernommen. → Entscheid 3.
6. **Koop.** Der Host spielt seine Kampagne, die Mitspieler steigen in die laufende Mission ein. Der Fortschritt zählt beim Host; Mitspieler bekommen die Mission als erledigt gutgeschrieben, wenn sie am Ende dabei waren.
7. **Übernahme von Verlusten** (`verluste_uebernehmen`): Gefallene bleiben in der nächsten Mission gefallen. Dafür braucht die Kampagne einen Zustand je Squad-Mitglied.

### 6.4 Die Missionsreihe wird eine Kampagne

`kampagne.json` mit fester Dateiliste fällt weg. Die sechs Missionen «Dunkler Wald» werden zu `Content/Kampagnen/dunkler_wald.json` im Kampagnenformat. Der Fortschritt aus `Spielstand.json` (`KampagneStand`) wird einmalig umgerechnet, damit niemand von vorn anfängt. Damit gibt es nur noch **eine** Kampagnenmechanik, für mitgelieferte und für geladene Kampagnen.

---

## 7. Inhalte vom Server

### 7.1 Kampagnen ohne iPad-Update — geht, und zwar bald

Kampagnen sind reiner Text. Alles Nötige ist da: API live, Bibliothek und Download im Spiel vorhanden, Teilen-Code eingeführt.

| Schritt | Inhalt |
|---|---|
| App | Bibliothek um den Reiter «Kampagnen» erweitern: Liste, Code holen, installieren nach `Saved/Kampagnen/<code>.json`, aktualisieren, entfernen |
| Server | `GET /api/campaigns` (gibt es), dazu `braucht` und `min_app` in der Liste, damit die App vor dem Download filtern kann |
| Spiel | Eine installierte Kampagne verhält sich wie die mitgelieferte |
| Veröffentlichen | Im Planer «Veröffentlichen» drücken. Die Kampagne ist sofort in der App sichtbar, ohne Build, ohne TestFlight |

**Damit ist Christians Wunsch «eine Kampagne launchen ohne iPad-Update» erfüllt** — unter einer Bedingung: die Kampagne darf nur Bausteine verwenden, die die installierte App kennt. Dafür der Handschlag in 7.3.

### 7.2 Karten vom Server — hier liegt die Hürde

Heute ist eine Karte ein gekochtes Unreal-Level, fest im App-Paket (`-map=Geisshöfe+Brueckenkopf+Reusstal+DunklerWald`). Die App ist 1,2 GB gross, das Reusstal allein braucht im Betrieb rund 4,4 GB von 5 GB, die iOS einer App zugesteht. Eine Karte ist also nicht nur «eine Datei mehr».

Drei mögliche Wege:

| Weg | Wie | Urteil |
|---|---|---|
| **A: DLC-Pak** | Karte in einen eigenen Chunk kochen, `.pak` herunterladen, zur Laufzeit einhängen (`MountPak`) | Technisch möglich. Aber: das Pak passt nur zu genau diesem Basis-Build und dieser Engine-Version. Jedes App-Update macht alle Karten-Paks ungültig. Also **kein** echtes «ohne Update», sondern «Kartenpaket je App-Version» |
| **B: On-Demand Resources von Apple** | Inhalte mit Marken versehen, Apple lädt sie nach | **Fällt aus.** Die Inhalte müssen beim Bauen schon im Paket sein. Neue Karten nach dem Build gehen damit grundsätzlich nicht |
| **C: Datenkarte** | Die Karte ist eine Datenbeschreibung. Das Spiel baut sie zur Laufzeit aus einem Baukasten, der schon in der App ist | **Der einzige Weg, der den Wunsch wirklich erfüllt.** Und er passt zum Projekt: jede bestehende Karte ist ohnehin aus swisstopo-Daten durch Skripte entstanden |

#### Datenkarte, Format (Entwurf)

```json
{ "format": 1, "id": "aaretal", "titel": "Aaretal",
  "ursprung": { "e": 2665000, "n": 1245000 }, "groesse_m": { "x": 4500, "y": 2000 },
  "hoehe": { "datei": "aaretal_h.r16", "aufloesung_m": 1, "min_m": 340, "max_m": 712 },
  "karte": "aaretal_lk25.jpg",
  "boden": [ { "typ": "wiese", "maske": "aaretal_wiese.png" },
             { "typ": "wald_boden", "maske": "aaretal_wald.png" } ],
  "wasser": "aaretal_wasser.json",
  "strassen": "aaretal_strassen.json",
  "gebaeude": [ { "typ": "hof_a", "x": 287000, "y": -58400, "blick": 120 } ],
  "pflanzen": [ { "typ": "fichte", "orte": "aaretal_fichte.bin" } ] }
```

- `typ` zeigt immer auf einen Baustein, der **schon in der App** ist (Gebäudetypen, Baumarten, Strassenprofile, Bodenmaterialien). Über das Netz kommen nur Zahlen und Bilder, nie ausführbarer Code — das ist auch die Linie, die Apple zieht.
- Grössenordnung: Höhenmodell 4,5 × 2 km bei 1 m = 9 Mio. Werte zu 2 Byte = 18 MB roh, gepackt deutlich weniger. Landeskartenbild 2 bis 4 MB. Pflanzenorte als Binärliste wenige MB. Eine Karte liegt realistisch bei **20 bis 60 MB** — herunterladbar.
- Die Erzeugung ist grösstenteils vorhanden: die Skripte in `Gelaende/scripts`, die heute Unreal-Assets bauen, schreiben stattdessen diese Dateien. Daraus wird ein Werkzeug «neue Karte aus einem Polygon in map.geo.admin.ch».
- Voraussetzung im Spiel: Landscape zur Laufzeit aus dem Höhenmodell, Instanzen für Pflanzen und Gebäude, Strassen als Spline-Meshes, Navigationsdaten zur Laufzeit. Das ist der grosse Brocken.
- Voraussetzung ohnehin: **World-Partition-Streaming** (siehe `reusstal-streaming`) und eine Kartenverwaltung im Spiel mit Installieren und Entfernen, sonst sprengt die dritte geladene Karte den Speicher.

#### Empfehlung

Reihenfolge: **zuerst Kampagnen vom Server** (billig, sofort nützlich), **Karten als eigener, späterer Strang**. Als Zwischenlösung Weg A akzeptieren und ehrlich benennen: «Kartenpaket zur App-Version 0.3.x». Weg C ist das Ziel. → Entscheid 5.

### 7.3 Fähigkeits-Handschlag (gilt für alles vom Server)

Ohne das wird die Server-Auslieferung gefährlich: eine ältere App würde Filme und Marker still übergehen, und der Spieler stünde ohne Aufgabe im Wald.

- Mission und Kampagne tragen `min_app` und `braucht` (z. B. `["film", "marker", "etappen", "wegpunkt"]`).
- Die API prüft die Liste beim Hochladen und gibt sie in der Übersicht mit.
- Die App vergleicht mit ihrer eigenen Liste. Fehlt etwas: die Kampagne erscheint grau mit «Braucht App 0.3.0 oder neuer» statt kaputt zu laufen.
- Der Planer warnt schon beim Bauen: «Dieser Film braucht App 0.3.0. Spieler mit 0.2.10 können die Kampagne nicht starten.»

---

## 8. Etappen

Jede Etappe ist für sich brauchbar und endet mit etwas Spielbarem. Spielcode-Änderungen sind zu Releases gebündelt, weil jede einen iPad- **und** einen Linux-Server-Build braucht.

| # | Etappe | Inhalt | Spielcode | Aufwand |
|---|---|---|---|---|
| 1 | **Marker und Wegpunkte** | Format `marker`, Aufgabe mit `marker`/`wegpunkt`/`art`, Aktionen `marker` und `wegpunkt`, Anzeige in HUD, Bildmarke und Karte, Fähigkeits-Handschlag, neue Limits | ja | mittel |
| 2 | **Planer v3: Ablauf-Ansicht** | Etappen-Kette, Aktionen in Alltagssprache, Verknüpfungslinien auf der Karte, Zeitleiste, Expertenansicht bleibt, `gruppe`-Kennung, Rückweg für alte Missionen | nein | mittel |
| 3 | **Filme** | Format `filme`, Abspieler im Spiel (sechs Kameraarten, Blenden, Untertitel mit Portrait, `danach`-Aktionen), Mehrspieler-Verhalten, Film-Editor mit sechs Vorlagen und Storyboard-Vorschau, Abflug-Abspann wird Vorlage | ja | gross |
| 4 | **Kampagne im Spiel** | Kampagnen-Bildschirm, Vorspann/Abspann, benannte Enden, Fortschritt am Konto, Kampagnen-Bibliothek mit Download, «Dunkler Wald» als Kampagnendatei, `kampagne.json` abgelöst | ja | gross |
| 5 | **Feinschliff Film** | Kamera im Spiel aufnehmen, Ton und Musik, Gespräch als eine Aktion, Schwarzblende mit Text, Probelauf im Browser | ja | mittel |
| 6 | **Karten vom Server** | Datenkartenformat, Erzeuger aus den swisstopo-Skripten, Aufbau zur Laufzeit, Kartenverwaltung im Spiel, Streaming als Voraussetzung | ja | sehr gross |

**Release-Bündel:**

- **0.3.0** = Etappen 1 + 3 (Marker, Wegpunkte, Filme). Danach kann Christian eine Mission bauen, in der die Figuren im Film eine Aufgabe übergeben und der Spieler einem Wegpunkt folgt — das ist der Kern des Wunsches.
- **0.3.1** = Etappe 4 (Kampagne im Spiel und vom Server). Danach lassen sich Kampagnen launchen, ohne ein iPad-Update anzustossen.
- Etappe 2 braucht keinen Build und kann jederzeit dazwischen online gehen.
- Etappe 6 ist ein eigener Strang über mehrere Wochen.

---

## 9. Entscheide

### Entschieden (Christian, 21.12.2026, 00:5x)

1. **Werkzeugteilung: ja, wie vorgeschlagen.** Der Web-Planer wird der volle Editor (Kampagne, Film, Ablauf). Der Planer im Spiel bleibt der schnelle Editor für Squads, Routen, Gebiete und einfache Aufgaben und spielt alles Übrige ab. Er zeigt Felder aus dem Web-Planer als «hier nicht bearbeitbar», statt sie zu verstümmeln.
2. **Filmart: echte 3D-Kameraszenen** in der Engine, mit den sechs Kameraarten aus Abschnitt 4.2. Keine Standbild-Variante.
3. **Reihenfolge: 0.3.0 mit Marker, Wegpunkten und Filmen zuerst.** Die Kampagne im Spiel folgt als 0.3.1.
4. **Karten: Datenkartenformat ist das Ziel** (Weg C in Abschnitt 7.2). Eigener Strang, Etappe 6.

### Noch offen

5. **Kampagnen-Fortschritt:** am Konto oder weiter pro Gruppe mit Kampagnen-Code? Bis zu einem anderen Entscheid wird **am Konto** gebaut, lokal in `Spielstand.json` gespiegelt. Der Entscheid vom 05.12. für Gruppencodes stammt aus der Zeit vor den Konten. Fällt erst mit Etappe 4 an.
6. **Alte Missionen:** Christians Missionen aus dem Planer (u. a. 64X3UC, LNXTWF) in Etappen umwandeln, oder in der Expertenansicht lassen?

---

## 10. Risiken

- **Speicher auf dem iPad.** Die vierte Karte ist drin, die Reserve ist dünn. Jede weitere Karte und jeder Film mit vielen Figuren drückt gegen die 5-GB-Grenze. Vor 0.3.0 eine Messung mit der schwersten Mission.
- **Doppelte Wahrheit.** Solange der Planer im Spiel und der Web-Planer Unterschiedliches können, bleiben Missionen, die sich im einen öffnen und im anderen verstümmeln. Entscheid 1 löst das; bis dahin gilt: der Planer im Spiel behält unbekannte Felder (tut er heute schon) und zeigt sie als «vom Web-Planer, hier nicht bearbeitbar».
- **Filme im Gefecht.** Ein Film, der im Mehrspieler mitten im Feuergefecht startet, nimmt dem Spieler die Kontrolle. Darum: im Mehrspieler nie die Welt anhalten, und im Planer eine Warnung, wenn ein Film-Auslöser keine Bedingung «kein Feind in 200 m» hat.
- **VPS-Platte.** Am 19.12. waren noch 10 GB frei (90 % voll). Kampagnen mit Bildern brauchen Platz; vorher alte Builds aufräumen.
- **Spielserver beim Kartenwechsel.** Dunkler Wald braucht 51 s zum Laden, in dieser Zeit gilt der Server als offline (`mehrspieler-konten`, Abschnitt 8). Eine Kampagne über vier Karten wechselt oft die Karte — der dort vorgeschlagene Fix («laedt»-Phase im Status) wird mit Etappe 4 zur Pflicht.

---

## 11. Arbeitspakete für Release 0.3.0

Nach den Entscheiden vom 21.12. ist das der Inhalt des nächsten Builds. Reihenfolge so, dass nach jedem Paket etwas Prüfbares da ist.

**Stand 22.12.2026:** Pakete 1, 2, 3, 6 und 7 sind gebaut und geprüft (siehe `planer-v3-etappe-1-marker`, `planer-v3-etappe-3-filme`, `planer-v3-etappe-6-marker-im-planer`, `planer-v3-etappe-7-filme-im-planer`). Offen sind Paket 4 (Abflug-Abspann über den neuen Abspieler), Paket 5 (Fähigkeits-Handschlag) und Paket 8 (Release 0.3.0). Die Planer-Seite auf dem VPS hat die Schritte «Marker» und «Filme» noch nicht; sie geht mit 0.3.0 hoch.

| # | Paket | Dateien (Mac, `~/Operation Sakura`) | Prüfbar durch |
|---|---|---|---|
| 1 | **Format**: `marker`, `aufgabe.marker` / `wegpunkt` / `art`, `filme`, `gruppe`, `min_app`, `braucht`; neue Limits | `SakuraMission.h/.cpp` | Eine von Hand geschriebene Testmission lädt ohne Fehler, Log zeigt Marker- und Filmzahl |
| 2 | **Marker und Wegpunkte im Spiel**: Kompassmarke, Bildmarke mit Abstand, Taktikkarte, Aufgabenliste mit Richtung; Aktionen `marker` und `wegpunkt`; Replikation an die Clients | `SakuraHud`, `SakuraTablet`, `SakuraRules`, `SakuraPlayerController` | Foto im Spiel: Raute im Gelände, Abstand stimmt, Pfeil springt nach «Aufgabe erfüllt» zur nächsten Aufgabe |
| 3 | **Film-Abspieler**: sechs Kameraarten, Blenden, Einblendungen, Untertitel mit Portrait, `danach`-Aktionen, Überspringen; Einzelspieler pausiert, Mehrspieler läuft weiter | neu `SakuraFilm.h/.cpp`, Haken in `SakuraRules` und `SakuraGameMode`, `Client_Film` im Controller | Testmission mit dreiteiligem Film; Fotos je Einstellung; nach dem Film steht die Aufgabe mit Wegpunkt |
| 4 | **Abflug-Abspann wird Vorlage**: `"abspann": "abflug"` läuft über den neuen Abspieler, altes Verhalten bleibt gleich | `SakuraGameMode::StartOutroFlyAway` | Mission 1 «Willkommen im Wald» endet wie bisher |
| 5 | **Fähigkeits-Handschlag**: App meldet ihre Bausteine, Mission und Kampagne nennen `braucht` und `min_app`; Bibliothek blendet Unspielbares grau aus | `SakuraMission`, `SakuraLobby`, `Server/api/app.py` | Eine Mission mit `min_app: 0.4.0` erscheint grau mit Text statt zu starten |
| 6 | **Web-Planer**: Schritt «Marker», Marker-Werkzeug auf der Karte, Aufgabe mit Ort und Wegpunkt-Schalter, Prüfregeln dazu | `Server/planer/planer.js`, `planer.css`, `planer_body.html` | Headless-Browser baut eine Mission mit Marker, das Spiel lädt sie |
| 7 | **Film-Editor**: Schritt «Filme», sechs Vorlagen, Einstellungs-Liste, Sprechzeilen, Storyboard-Vorschau mit Kamerakegeln auf der Karte | dieselben Dateien | Vorlage «Ankunft per Helikopter» erzeugt einen spielbaren Film ohne Nacharbeit |
| 8 | **Release 0.3.0**: Linux-Server-Build, iPad-Archiv, TestFlight, Planer und Wiki hochladen | `Gelaende/scripts/_release_0.3.0.sh` (Kopie von `_release_0.2.10.sh`) | `/api/status` zeigt 0.3.0, Build im Test |

Vor Paket 8 eine Speichermessung mit der schwersten Mission auf dem iPad (siehe Risiken), weil Filme zusätzliche Figuren gleichzeitig sichtbar machen.

Pakete 1 bis 5 brauchen den Mac mit dem Unreal-Projekt. Pakete 6 und 7 brauchen `Server/planer/` auf dem Mac und danach die Freigabe für den Upload auf den VPS.
