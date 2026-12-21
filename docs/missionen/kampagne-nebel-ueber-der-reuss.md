# Kampagne «Nebel über der Reuss» (Entwurf v0.1, 30.11.2026)

Einzelspieler-Kampagne, die als Geschichte durch beide Karten führt. Wunsch von Christian (30.11.):
- Start an den Geisshöfen. Ein Rebellen-Scharfschützenteam (2 Mann) liegt am Waldrand und beobachtet die Häuser.
- Mission 1: Ein Eagle fährt vor, zwei Offiziere steigen aus. Beide müssen fallen.
- Mission 2: Gleicher Ort. Ein Pinzgauer bringt ein ganzes Squad. Alle ausschalten.
- Mission 3: Gleicher Ort. Ein Blackhawk landet. Wieder alle ausschalten.
- Alles am späten Nachmittag, neblig, die Sonne steht tief.

Akt 1 (Geisshöfe) ist Christians Vorgabe. **Akt 2 (Brückenkopf) ist mein Vorschlag**, noch nicht bestätigt.

---

## Die Geschichte in drei Sätzen

Die Regierung will die Geisshöfe zum Stützpunkt über der Reuss machen. Rabe und Geist, die Vorhut der Moorkrähen, sollen das verhindern – und jede Antwort der Regierung wird grösser: erst zwei Offiziere, dann ein Squad, dann die Elite im Helikopter. Am Ende entkommt Oberleutnant Brand im Blackhawk und schwört Rache an der Brücke (Akt 2).

## Figuren der Kampagne

| Figur | Seite | Rolle in der Geschichte |
|---|---|---|
| **Rabe** (Spieler) | Rebellen | Teamleiter, hier als Beobachter (Spotter) mit Feldstecher und ZFK 55 |
| **Geist** | Rebellen | Scharfschützin (SWD). Kennt das Moor, kennt den Waldrand. Spieler kann jederzeit in sie wechseln |
| **Nest** | Rebellen | Funkstimme der Moorkrähen (Leitstelle). Nur im Funk, nie im Bild |
| **Oberst Imhof** | Regierung | Regionalkommandant. Zielperson in Mission 1 |
| **Kommissär Lüthi** | Regierung | Ziviler Regierungskommissär, soll den Hof «übernehmen». Zielperson in Mission 1 |
| **Gruppe Sperber** | Regierung | Reguläres Squad, Mission 2 |
| **Gruppe Falke** | Regierung | Elite, Mission 3. Keller (Gegen-Scharfschütze) ist hier der gefährlichste Gegner |
| **Oblt Brand** | Regierung | Führer von Falke. Bleibt in Mission 3 an Bord und entkommt → Gegenspieler in Akt 2 |

Alle Namen fiktiv, die Schweiz wird nie genannt (wie im Konzept).

---

## Gemeinsamer Rahmen Akt 1

### Ort
- Karte `geisshof_1km`.
- **Stellung der Rebellen:** Waldrand Nordwest (Brügglihau), aus den Daten berechnet: UE x −165700 / y −69800, Blick 34° (zum Hof). Trocken, flach, 381 m bis zum Geisshof-Punkt. Die Hofgebäude liegen 380–450 m entfernt.
- Gleiche Stellung in allen drei Missionen. Stellungswechsel entlang des Waldrands ist erlaubt und in Mission 2 und 3 überlebenswichtig.
- **Vor dem Bau rechnerisch prüfen** (wie beim «Hinterhalt am Waldrand»): freie Sichtlinie von der Stellung zum Hofplatz und zur Landewiese, frei von Gelände, Bäumen, Büschen und Häusern. Bei Bedarf die Stellung 20–60 m am Waldrand verschieben.

### Stimmung: später Nachmittag, Nebel, tiefe Sonne
- Neue Tageszeit **«nachmittag»** (gibt es noch nicht, nur morgen/mittag/abend/nacht).
- Vorschlag Jahreszeit: Spätsommer. Abendnebel steigt nach einem warmen Tag aus der Reuss.
- **Sonne im Westen (Azimut ca. 285°)**, also fast im Rücken der Rebellen. Wer vom Hof zum Waldrand schaut, schaut ins Licht. Das ist der taktische Vorteil der Rebellen und soll sich im Briefing so lesen.
- **Die Sonne sinkt von Mission zu Mission** und erzählt so die Zeit:

| Mission | Uhrzeit (Spielwelt) | Sonnenhöhe | Nebel |
|---|---|---|---|
| 1 | 17:40 | 14° | Bänke über der Reuss, auf der Terrasse Sicht ca. 550 m |
| 2 | 18:10 | 9° | dichter, Sicht ca. 450 m, Schleier ziehen über die Wiesen |
| 3 | 18:45 | 4° | Sonne nur noch als oranger Fleck im Dunst, Sicht ca. 400 m, Hoflampen gehen an |

- Ton: Grillen, ferne Kuhglocken, Wasser der Reuss. In Mission 3 kündigt sich der Blackhawk lange vorher an: Rotorklang aus dem Süden, über dem Nebel, bevor man ihn sieht.

### Squad der Rebellen (alle drei Missionen)
- 2 Figuren: `["teamleiter", "scharfschuetze"]`, Start liegend.
- Ausrüstung:
  - Rabe: `zfk55:5, makarow:2, rauch_weiss:1` (statt Sturmgewehr; der Feldstecher bleibt)
  - Geist: `swd:6, makarow:2, rauch_weiss:1`
- Niederlage: beide gefallen. Fällt einer, geht die Mission weiter.
- Verluste werden vorerst **nicht** in die nächste Mission übernommen (beide sind wieder da). Später als Option «harte Kampagne».

---

## Mission 1 – «Besuch»

**Briefing (Lage):**
> Seit drei Tagen fahren Vermesser der Regierung zu den Geisshöfen. Heute Abend kommt Oberst Imhof mit Kommissär Lüthi, um den Hof als Stützpunkt zu übernehmen. Von dort beherrscht die Regierung die Reuss bis zur Brücke. Ihr liegt seit Mittag am Waldrand. Lasst sie aussteigen. Dann schlagt zu.

**Auftrag:** Oberst Imhof und Kommissär Lüthi ausschalten.
**Erwartet:** 1 Eagle mit 4 Mann. Fahrer und Mann in der Dachluke bleiben im Fahrzeug.

### Ablauf
1. **Planung 30 s.** Danach ist es ruhig. Geist meldet, was sie sieht (Hof, Weiher, Lampen aus).
2. **Nach ca. 60–90 s:** Motor aus Osten. Der Eagle fährt über die Zufahrt auf den Hofplatz und hält.
3. Die beiden Offiziere steigen aus und gehen eine kleine Runde: Scheune – Wohnhaus – Weiherrand, mit Halten und Zeigen (je 15–25 s).
4. **Nach ca. 3 Minuten** steigen sie wieder ein, und der Eagle fährt weg. Erreicht der Eagle mit einer lebenden Zielperson die Ausfahrt → **Niederlage: «Zielperson entkommen.»**
5. Fällt die erste Zielperson, rennt die zweite zum Eagle. Der Mann in der Luke schiesst in Richtung des gemeldeten Schützen (Meldung mit 4–12 % Fehler, das gibt es schon).
6. Sind beide Offiziere gefallen, fährt der Eagle mit Vollgas davon. → **Sieg.**

### Funk (Beispiele)
- Geist: «Fahrzeug. Ost, fünfhundert. Eagle. Hält auf dem Hofplatz.»
- Geist: «Zwei steigen aus. Keine Helme. Das sind sie.»
- Rabe: «Warte, bis beide stehen. Du links, ich rechts.»
- Nach dem Sieg, Nest: «Nest an Rabe. Verstanden. Bleibt liegen. Die kommen wieder.»

### Spielgefühl
- Kurz und kontrolliert (5–8 min). Lehrt: beobachten, Distanz schätzen, Haltepunkt einstellen (Zeroing ±), Schuss koordinieren.
- Die Offiziere sind nur ausserhalb des Eagle verwundbar (Eagle ist gepanzert, Fahrzeuge sind unzerstörbar). Der Zeitdruck entsteht von selbst.

---

## Mission 2 – «Die Antwort»

**Briefing (Lage):**
> Dreissig Minuten später. Die Regierung schickt die Gruppe Sperber, um die Toten zu bergen und die Schützen zu finden. Nest will, dass ihr bleibt: Wer jetzt flieht, wird im offenen Feld gesehen. Der Nebel wird dichter. Nutzt ihn.

**Auftrag:** Gruppe Sperber vollständig ausschalten.
**Erwartet:** 1 Pinzgauer, 6 Mann (Teamleiter, 2 Schützen, MG, Sanitäter, Pionier mit Panzerfaust). Kein Scharfschütze.

### Ablauf
1. **Planung 60 s.** Gleiche Stellung wie in Mission 1. Auf dem Hofplatz liegen die zwei Gefallenen aus Mission 1 (Deko).
2. **Nach ca. 60 s:** Der Pinzgauer kommt über dieselbe Zufahrt, hält 30 m vor dem Hof, alle sitzen ab.
3. Sperber sichert zuerst den Hof: MG legt sich an die Scheunenecke, zwei bergen die Toten, der Rest kniet in Deckung (Verhalten «halten», 90 s).
4. **Danach sucht Sperber:** zwei Trupps zu je 3 gehen den Waldrand ab, einer von Süden, einer über das Feld (Wegpunkte mit Warten).
5. Jeder Schuss verrät die Rebellen ungefähr. Sperber greift dann den gemeldeten Ort an, das MG hält nieder. Wer nach einem Schuss liegen bleibt, wird gefunden. **Stellung wechseln** (der Waldrand ist lang) ist der Schlüssel.
6. Sieg: alle 6 gefallen. Zeitlimit 15 min (danach Unentschieden = Niederlage in der Kampagne).

### Funk (Beispiele)
- Geist: «Pinzgauer. Sechs Mann. Die bleiben zusammen.»
- Rabe: «Zuerst das MG. Dann den, der funkt.»
- Gegner (hörbar, wenn nah): «Sperber eins: Schütze am Waldrand Nordwest! Feuer und Bewegung!»
- Nach dem Sieg, Nest: «Nest an Rabe. Wir hören Funk aus der Stadt. Sie schicken Falke. Mit dem Helikopter.» – Geist: «Dann bleiben wir.»

### Spielgefühl
- 10–15 min. Das erste echte Gefecht. Vorteil der Rebellen: Distanz, Nebel, Sonne im Rücken. Vorteil von Sperber: Zahl und MG.
- Ohne Scharfschützen sieht Sperber die Rebellen erst nah (80–120 m). Darum ist das fair, **wenn die KI im Nebel nicht weiter sieht als der Spieler** (siehe Umsetzung, Punkt 4).

---

## Mission 3 – «Rotoren im Nebel»

**Briefing (Lage):**
> Die Sonne geht unter. Ein Blackhawk der Regierung kommt mit der Gruppe Falke, der besten Einheit der Region. Ihr Scharfschütze Keller jagt Leute wie euch. Oberleutnant Brand führt aus der Luft. Solange der Helikopter am Boden steht, schweigen eure Gewehre: zwei Miniguns an den Türen.

**Auftrag:** Alle abgesessenen Soldaten der Gruppe Falke ausschalten.
**Erwartet:** 1 Blackhawk. 6 Mann sitzen ab (Keller mit PG 04, Moser mit LMG 05, Hug, Frei, Lang, ein Schütze). Pilot, Kopilot, 2 Türschützen und **Brand** bleiben an Bord.

### Ablauf
1. **Planung 60 s.** Die Hoflampen sind an. Rotorklang aus dem Süden, schon vor dem Ende der Planung.
2. Der Blackhawk kommt tief über die Reuss, durch die Nebelbänke, Sonne als oranger Fleck dahinter. Er kreist einmal über dem Hof und landet auf der Wiese westlich des Hofs (ca. 250–300 m vor der Stellung).
3. Absitzen. Der Helikopter bleibt 40 s am Boden, die Türschützen sichern. **Wer jetzt schiesst, wird gemeldet**, und die Minigun reicht bis zum Waldrand.
4. Der Blackhawk hebt ab und fliegt nach Süden weg. Im Funk: «Falke eins an Gruppe. Ich führe von oben. Findet sie.»
5. Falke geht professionell vor: Keller sucht sich einen Beobachtungsposten mit freier Sicht zum Waldrand (das gibt es schon: `RunOverwatch`), Moser legt sich mit dem MG hin, der Rest geht in zwei Trupps vor.
6. **Duell Geist gegen Keller.** Solange Keller lebt, ist jede Bewegung am Waldrand gefährlich. Rabe als Spotter muss ihn finden (Feldstecher, Funkmeldung mit Distanz).
7. Sieg: alle 6 abgesessenen Soldaten gefallen. Zeitlimit 20 min.

### Funk (Beispiele)
- Rabe: «Kopf runter. Nicht schiessen, solange er steht.»
- Geist: «Er hebt ab … Süd. Weg.»
- Geist: «Glitzern. Scheune Nord, Heuluke. Das ist Keller.»
- Am Ende, Brand (aus dem Helikopter, verrauscht): «Falke eins an Leitstelle. Gruppe verloren. Waldrand Nordwest. … Ich hole sie mir an der Brücke.»
- Nest: «Rabe, Geist: Kommt nach Hause. Morgen früh brauchen wir euch an der Reuss.»

### Spielgefühl
- 15–20 min. Höhepunkt von Akt 1: Bild und Ton (Helikopter im Abendnebel), dann ein ruhiges, tödliches Gegenscharfschützen-Duell.

---

## Akt 2 – Brückenkopf (Vorschlag)

Nächster Morgen, **Morgen + Nebel** (Christians Wunschstimmung). Brand rächt sich und zieht mit einer Kolonne zur Brücke. Rabe und Geist stossen zu den übrigen Moorkrähen (6er-Squad).

| # | Mission | Basis | Kurzbeschreibung |
|---|---|---|---|
| 4 | «Hinterhalt am Waldrand» | gibt es schon (`hinterhalt_waldrand.json`) | Brands Vorhut in 3 Pinzgauern bei Unterlunkhofen. Die Moorkrähen schlagen aus dem Waldgürtel zu |
| 5 | «Kolonne an der Reuss» | gibt es schon (`brueckenkopf_kolonne.json`) | Die Hauptkolonne (3 Eagle, 2 Pinzgauer) erreicht die Brücke. Die Moorkrähen halten den Brückenkopf Ost bei der ARA |
| 6 | «Die Brücke» (neu) | neu | Finale. Brand landet mit dem Blackhawk am Westufer. Zielperson: Brand |

Die beiden bestehenden Missionen bekommen dafür eine Lage-Text-Fassung für die Kampagne und Morgen + Nebel.

---

## Umsetzung: was schon da ist und was fehlt

### Schon da
- Missionsdatei mit Karte, Squads, Rollen, Ausrüstung je Squad, Fahrzeugen (Eagle, Pinzgauer, Blackhawk), Wegpunkten mit Wartezeit, Verhalten halten/angreifen, Erscheinen nach Zeit, Zone.
- KI fährt über das Strassennetz und sitzt am letzten Wegpunkt ab. KI-Helikopter fliegt Wegpunkte, landet, setzt ab.
- Schussmeldung an die KI (`ReportUnderFire`), Beobachtungsposten für Scharfschützen, Stellungssuche.
- Tageszeiten und Nebel (`ASakuraSky`), Hoflampen am Abend.

### Fehlt (Reihenfolge nach Bedarf)

| # | Was | Für | Aufwand |
|---|---|---|---|
| 1 | **Kampagne:** Datei mit Missionsliste und Zwischentexten, Menüeintrag «Kampagne», nächste Mission erst nach Sieg freigeschaltet, Fortschritt gespeichert | alle | mittel |
| 2 | **Ziel «Zielpersonen ausschalten»** je Mitglied (`zielpersonen`), HUD «Zielpersonen 0 / 2», Niederlage «entkommen» (Fahrzeug erreicht Ausfahrt) | M1, M6 | mittel |
| 3 | **Tageszeit «nachmittag»** plus Sonnenstand je Mission (`sonne.azimut`, `sonne.hoehe`) und Nebelsicht (`nebel_sicht_m`) | M1–3 | klein |
| 4 | **KI sieht im Nebel weniger weit** (Sicht = kleiner Wert aus Rolle und Nebelsicht). Optional: Blendung, wer gegen die tiefe Sonne schaut | M2, M3 (Fairness) | klein–mittel |
| 5 | **Abläufe nach dem Absitzen:** Fuss-Wegpunkte nach der Fahrt, «stehend warten» statt knien, «wieder einsteigen und abfahren», Auslöser «wenn Zielperson fällt → Flucht» | M1, M2 | mittel–gross |
| 6 | **Offiziers-Figur:** Mütze statt Helm, Pistole, eigene Namen je Mitglied (heute heissen gleiche Rollen gleich) | M1 | mittel |
| 7 | **Helikopter:** Start in der Luft, Besatzung bleibt an Bord, Truppen eines anderen Squads fliegen mit, nach dem Absetzen abfliegen (Wegpunkte nach der Landung) | M3 | mittel |
| 8 | **Funk-Skript:** Funksprüche mit Auslöser (Zeit, Fahrzeug hält, Zielperson fällt, Sieg) | alle | mittel |
| 9 | Deko-Gefallene auf dem Hofplatz (M2), Zeit und Wetter im Briefing | M2, alle | klein |

### Entwurf Missionsdatei Mission 1 (★ = neues Feld)

```json
{
  "format": 1,
  "karte": "geisshof_1km",
  "name": "Besuch",
  "kampagne": { "id": "nebel_ueber_der_reuss", "teil": 1 },
  "beschreibung": "Seit drei Tagen fahren Vermesser der Regierung …",
  "regeln": { "planung_s": 30, "zeitlimit_s": 600 },
  "umgebung": { "zeit": "nachmittag", "wetter": "nebel",
                "sonne": { "azimut": 285, "hoehe": 14 }, "nebel_sicht_m": 550 },
  "squads": [
    { "id": "Moorkraehen", "seite": "rebellen", "spielbar": true,
      "start": { "x": -165700, "y": -69800, "blick": 34 }, "haltung": "liegen",
      "mitglieder": ["teamleiter", "scharfschuetze"],
      "ausruestung": "zfk55:5,makarow:2,rauch_weiss:1|swd:6,makarow:2,rauch_weiss:1" },
    { "id": "Besuch", "seite": "regierung", "spielbar": false,
      "start": { "x": -77000, "y": -60000 },
      "fahrzeuge": 1, "fahrzeugtyp": "eagle", "aufgesessen": true,
      "mitglieder": ["schuetze", "offizier", "offizier", "mg"],
      "zielpersonen": [ { "platz": 2, "name": "Oberst Imhof" },
                        { "platz": 3, "name": "Kommissär Lüthi" } ],
      "wegpunkte": [ { "x": -128000, "y": -56000 } ],
      "nach_absitzen": { "wer": [2, 3], "runde": "…", "dann": "einsteigen_abfahren", "nach_s": 180 },
      "erscheint": "zeit", "nach_s": 60 }
  ],
  "ziele": [ { "seite": "rebellen", "art": "zielpersonen_ausschalten", "squad": "Besuch" },
             { "seite": "regierung", "art": "entkommen", "punkt": { "x": -77000, "y": -60000 } } ]
}
```

Koordinaten der Zufahrt (Start, Ausfahrt) und des Hofplatzes sind **geschätzt** und kommen beim Bau aus `Content/Strassen/gh.json`. Sitzordnung Eagle: Platz 1 Fahrer, 2 Beifahrer, 3 hinten links, 4 Dachluke.

## Risiken
- **Blackhawk-Lizenz offen:** In iPad- und TestFlight-Builds ist der Blackhawk ein grauer Kasten. Mission 3 ist dort erst nach dem Lizenzkauf schön.
- **KI zielt noch nicht auf den Helikopter**, die Türschützen-Minigun ist sehr tödlich (Spieler im Test in 1 s auf 35 m). Reichweite gegen den Waldrand auf ca. 300 m testen und bei Bedarf Streuung erhöhen.
- **Sichtlinie** Stellung → Hofplatz und Landewiese ist noch nicht gerechnet.
- Geisshöfe: Strassennetz in 2 Teilen (Fluss ohne Brücke). Die Zufahrt muss im Teil nördlich der Reuss liegen.

## Offen (Christian)
- Akt 2 so übernehmen oder anders weiterführen?
- Rabe als Spotter mit ZFK 55, oder lieber mit Sturmgewehr?
- Verluste in die nächste Mission übernehmen («harte Kampagne») – ja oder später?
- Namen Imhof, Lüthi, «Nest» passend?
