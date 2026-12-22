# KI fährt auf Strassen + Mission «Hinterhalt am Waldrand» (Stand 2026-11-24, nachts)

## Problem vorher
Die KI-Fahrer fuhren schnurgerade von Wegpunkt zu Wegpunkt. Zwischen Häusern, Gärten und Kurven verkeilten sie sich. Nach 20 s ohne Annäherung galt das Ziel als «erreicht», und die Besatzung sass mitten im Dorf ab (im ersten Test 880 m vor dem Ziel).

## Strassennetz und Navigation (beide Seiten, Route und Kartenbefehl)
- `Gelaende/scripts/380_strassennetz.py` (SAKURA_KARTE=bk|gh) erzeugt `Sakura/Content/Strassen/<karte>.json`.
  - Quelle swissTLM3D. Fahrbar sind Art 20/21/9/10/11 sowie 15 (Feldweg, Faktor 2,2), Kies ×1,25.
  - Knoten auf 1,5 m zusammengelegt. Offene Enden bis 8 m angeschlossen, an fremde Teilnetze bis 35 m (die Daten sind an Kachelgrenzen zerschnitten).
  - Brückenkopf: 9483 Knoten, Hauptnetz 8446. Geisshöfe: 1193 Knoten, 2 Teile (Fluss ohne Brücke).
  - Gepackt über `DefaultGame.ini`: `DirectoriesToAlwaysStageAsUFS=(Path="Strassen")`.
- `SakuraRoads.h/.cpp` (`FSakuraRoadNet`):
  - Netz je Karte einmal laden, Kanten in einem 50-m-Raster.
  - A* von der nächsten Strasse beim Start zur nächsten beim Ziel.
  - Direkt gefahren wird unter 120 m oder wenn der Weg zur Strasse länger ist als 80 % der Luftlinie.
- `ASakuraVehicle`:
  - Neu geplant wird bei Zielwechsel und nach dem 2. Festfahren.
  - Pure Pursuit, Vorausschau 6,5–22 m, in engen Kurven bis 3 m.
  - Abbremsen vor Kurven bis etwa 8 km/h bei 90°.
  - Ziel hinter dem Fahrzeug: zurücksetzen und gegenlenken (Wenden).
  - Ausweichwinkel auf der Strasse nur 12° bzw. 25°.
  - Klemm-Erkennung ab 10 % Gas.
  - Mit Strassenweg wird nicht aufgegeben, sondern nach 15 s ohne Fortschritt neu geplant.
  - **Am letzten Wegpunkt erst anhalten, dann absitzen.** Vorher rollte das Fahrzeug über die eigenen Leute.
  - Eigene Fahrzeuge schaden der eigenen Seite nicht.
- Hindernisse:
  - Kleine Gegenstände (unter 1,7 m Höhe, 3,2 m Grundfläche) werden überfahren.
  - Gartenzäune, Hecken und Mauersockel (`*_Zaun_*`) werden umgefahren, mit Tempoverlust.
  - Häuser, Bäume, Laternen und Fahrzeuge bleiben feste Hindernisse.
- Umgebung (`360`):
  - Gartenbäume und -sträucher halten mindestens 3 m Abstand zum Fahrbahnrand (264 entfernt).
  - Masten, Hydranten, Briefkästen und Schilder stehen nicht mehr in der Fahrbahn und halten im Kreuzungsbereich (10 m) mindestens 1 m Abstand zum Rand (301 entfernt; Laternen 862 → 700).
  - `362` ruft danach immer `373` auf, sonst geht der Nachtregler der Laternen verloren.
- Diagnose im Log alle 3 s: `SAKURA FAHRZEUG … Gas Lenk Soll Weg=Stück/Punkte Block=<Hindernis>`.

## Scharfschützen, Beschuss, Stellungen
- Sichtweite je Rolle:
  - Scharfschütze 300 m (Sichtfeld 50°, Treffgenauigkeit wie der Spieler);
  - MG 120 m;
  - sonst 80 m.
- Gemeldete Gegner sieht die KI bis 350 m. Ziel ist die Brust, laufende Gegner werden leicht vorgehalten.
- `ReportUnderFire` und `NotifyShot`:
  - Treffer oder gehörte Schüsse (300 m) melden den Schützen ungefähr (4–12 % Fehler).
  - Funk: «Beschuss aus Osten, etwa 300 m!».
- **Feuerstellung** (`FindFirePosition`): Wer einen gemeldeten Feind 3 s nicht sieht, sucht in 4–15 m Abstand einen Punkt mit freier Sichtlinie und wechselt hin. Gilt auch bei «halten», höchstens 18 m von der Halteposition. Log: `SAKURA STELLUNG`.
- **Beobachtungsposten** (`RunOverwatch`, nur Scharfschützen ohne Kontakt):
  - Gesucht wird im Raster bis 16 m vor dem Teamleiter bzw. der Halteposition, in dessen Blickrichtung.
  - Gewählt wird der Punkt mit der grössten freien Sicht über einen 60°-Fächer bis 300 m (Bodenstrahl unter den Baumkronen).
  - Die Schützen gehen dort liegend in Stellung. Im Test bezogen sie Posten mit bis zu 300 m freier Sicht.

## Mission «Hinterhalt am Waldrand» (`hinterhalt_waldrand.json`, Test `bk_test_hinterhalt.json`)
- Ort: Feldstrasse nordöstlich über Unterlunkhofen (Brückenkopf) mit einem Waldgürtel östlich davon. Rechnerisch gewählt: Sichtlinie frei von Gelände, Bäumen, Büschen und Häusern, 262 m. Bild: `Gelaende/derived/hinterhalt_ort.jpg`.
- Rebellen «Moorkrähen» (Spieler): 5 Scharfschützen, Versteck x 114320 / y −1780, Blick 180, Verhalten halten.
- Regierung:
  - Falke, Bussard und Sperber, je 6 Mann in einem Pinzgauer, aufgesessen.
  - Start am Dorfrand Unterlunkhofen, 1,3 km Fahrt über das Strassennetz.
  - Haltepunkte gestaffelt auf der Feldstrasse, 262 / 285 / 305 m vor dem Versteck.
  - Nach dem Absitzen Angriff.
- Zone «Sammelplatz» (x 87000 / y 1000, 60 m): Die Regierung muss sie 180 s halten.
- Morgen, klar, 60 s Planung.

## Tests (Log, ohne Eingriff des Spielers)
- **Regierung, 3 Pinzgauer:** Alle kommen nach 1:45–2:20 min an, mit 0–2 kurzen Rangiermanövern. Die Besatzungen sitzen im Stand ab.
- **Rebellen, KI-Trupp «Dohlen» im Eagle** (`bk_test_rebellen_fahren.json`): 631 m durchs Dorf zur Brücke, bis 59 km/h, kein Festfahren, Ankunft nach 57 s.
- **Hinterhalt, letzter Lauf:**
  - Die Scharfschützen beziehen Beobachtungsposten am Waldrand.
  - Beim Absitzen fallen 3 Regierungssoldaten innerhalb von 10 s auf etwa 260 m.
  - Die Regierung meldet den Beschuss und greift den Wald an.
  - Nach 200 s: Regierung 11 von 18, Rebellen 4 von 5.
- **Testfallen:**
  - Bei `?FotoOrt` die Höhe über dem Gelände wählen. Am Waldhang liegt der Boden bei Z ≈ +300…+1360. Mit Z −2000 fiel der Spieler endlos, mit Z 3500 landete er in einer Baumkrone.
  - Alle Mitglieder eines Squads mit gleicher Rolle heissen gleich (5× «Geist»).

## Offen
- Enge 90°-Knicke in 4-m-Strassen schafft der Pinzgauer nur mit Rangieren. Der dritte Wagen kommt teils 30 s später an.
- Keine Fahrspur rechts (Fahrt auf der Mittellinie), kein Ausweichen bei Gegenverkehr ausser Warten.
- Feindliche Fahrzeuge werden nicht als Kontakt gemeldet.
- Beobachtungsposten werden oft neu gesucht (Log-Rauschen), Stellungen ohne echte Deckungsbewertung.
- Geisshöfe: Netz in 2 Teilen.
