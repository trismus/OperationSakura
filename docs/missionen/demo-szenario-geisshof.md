# Demo-Szenario «Geisshof»: Last Man Standing (Entwurf v0.3, 17.11.2026)

Erstes spielbares Szenario, noch vor «Operation 1: Stellung halten». Zwei Squads treffen in der Region Geisshof aufeinander, wer zuletzt noch steht, gewinnt. Das Szenario ist bewusst klein: Es soll die Kernschleife des Spiels prüfen, nicht eine Geschichte erzählen.

## Zweck
- Kernschleife testen: Taktikkarte (Echtzeit), Befehle, Teamwechsel, Squad-KI, Gegner-KI, Treffer und Verwundung.
- Erster Test für Gelände und Nassgebiet.
- Erste Last auf Server und iPad: 12 Figuren, Ballistik, KI. Messen statt schätzen.
- Szenario wird als **Daten** gebaut (Missionseditor-Format), nicht im Code. Damit wird der Editor gleich mitgeprüft.

## Rahmen
- **Zwei Squads à 6** mit denselben Rollen (Teamleiter, Schütze, MG-Schütze, Scharfschütze, Sanitäter, Spezialist), siehe `squad-design`.
- **Seiten:** Rebellen (Spieler) gegen Regierungsmacht (KI). Gleiche Stärke und ähnliche Ausrüstung, die Asymmetrie kommt später. Rebellen bekommen vorerst keine Molotows als Bonus, damit das Gefecht fair messbar ist.
- **Spielvarianten:**
  1. **Solo gegen KI** (Start): ein Spieler führt sein Squad, das Gegner-Squad ist KI.
  2. **PvP 1:1** (danach): zwei Spieler, je ein Squad, Dedicated Server, gleiches Szenario.
  3. **Koop gegen KI** (später): zwei bis vier Spieler teilen sich ein Squad oder führen je eines.
- Kein Fahrzeug, keine Wellen, keine Zivilisten.

## Regeln: Last Man Standing
- **Kein Respawn.** Wer ausgeschaltet ist, bleibt draussen.
- **Verwundung statt HP-Balken:** Eine Figur kann kampfunfähig sein, aber noch leben. Der Sanitäter kann sie innert einer Frist (Vorschlag: 60 s) wieder auf die Beine bringen. Danach gilt sie als gefallen.
- **Sieg:** Das gegnerische Squad ist vollständig ausgeschaltet (gefallen oder kampfunfähig ohne Sanitäter-Chance).
- **Niederlage:** Das eigene Squad ist ausgeschaltet. Fällt der Teamleiter-Körper, wechselt die Steuerung automatisch zum nächsten lebenden Mitglied.
- **Teamwechsel:** nur zwischen lebenden, kampffähigen Squad-Mitgliedern.
- **Zeitlimit (Vorschlag):** 15 Minuten. Ab Minute 10 schrumpft das Spielgebiet (PUBG-Prinzip), damit niemand ewig campt. Bei Zeitablauf: Unentschieden.

## Ablauf
1. **Planung (2 bis 3 Min.):** Squads stehen an gegenüberliegenden Rändern des Gebiets, ohne Sichtkontakt. Spieler legt auf der Taktikkarte Position, Sektoren und Marschrichtung fest.
2. **Aufklärung:** Scharfschütze und Späher scannen, Kontaktmeldungen kommen per Funk.
3. **Kontakt:** Gefecht um den Schlüsselpunkt (Geisshof-Weiler).
4. **Entscheidung:** Flankieren, Rückzug, Hinterhalt, bis ein Squad ausgeschaltet ist.

## Kartenbefund Geisshof (17.11.2026, aus map.geo.admin.ch)
Angeschaut: Landeskarte, Luftbild (swissimage) und die Bundesinventare Auen, Flach- und Hochmoore. Entfernungen in diesem Abschnitt sind aus der Kartenansicht grob geschätzt, keine Messung. Die Messwerte aus den Kacheldaten stehen im nächsten Abschnitt.

**Lage:** Ort Geisshof (AG), Gemeinde Unterlunkhofen, Zentrum ca. E 2'669'410 / N 1'242'736 (LV95). Kleine Hofgruppe mit Weiher auf einer Wiesenterrasse, direkt nördlich der Reuss. Nordwestlich liegt Hermetschwil-Staffeln auf der anderen Reussseite, im Osten Oberwil und Unterlunkhofen.

**Nassgebiet laut Inventar:** Auengebiet von nationaler Bedeutung Nr. 91 «Rottenschwiler Moos», Typ Fliessgewässer, 77,0 ha, südöstlich vom Hof am und im Flachsee. Flachmoor-/Hochmoor-Inventar: bei Geisshof keine markierte Fläche in der Kartenansicht (Layer inzwischen geprüft, siehe `gelaende-pipeline`).

## Gelände und Startpunkte (aus den Kacheldaten, 17.11.2026)
- **Ausschnitt:** 1 × 1 km um Geisshof, vier Kacheln `E2669000_N1242000`, `E2669500_N1242000`, `E2669000_N1242500`, `E2669500_N1242500`. In Unreal als Level `Geisshöfe`, Landscape 1009 × 1009 (NW-Ecke bei UE −175000 / −75000).
- **Lage im Block (Meter ab NW-Ecke, Ost/Süd):** Geisshof-Punkt bei 410 / 264, Weiher bei etwa 460–540 / 250–310, Hofgebäude bei 430–640 / 150–260. Die Reuss quert den Block von West nach Ost (im Westen bei y 250–450, im Osten bei y 400–600) und ist 100 bis 250 m breit.
- **Landkomponente des Hofs** (Land ohne Wasser, nördlich der Reuss): nur **rund 33 ha**. Das ist der Spielraum, wenn die Reuss die Grenze ist. Alles südlich der Reuss (Felder, Wege, Auen/Moor im Südosten) liegt auf der anderen Seite.
- **Startpunkte, aus den Daten berechnet** (`scripts/80_startpunkte.py`): Waldrand beziehungsweise Auenwald-Rand, trocken (Nassmaske 0), Hangneigung unter 8°, mindestens 25 m vom Wasser, **gleich weit vom Hof (381 m)** und **720 m auseinander**:
  - **Rebellen (Spieler): Waldrand Nordwest** (Brügglihau). Meter 93 / 52, LV95 E 2'669'093 / N 1'242'948, UE X −165700 / Y −69800, Blick zum Hof (Yaw 33,8°).
  - **Regierung (KI): Nordrand Auenwald im Osten.** Meter 790 / 234, LV95 E 2'669'790 / N 1'242'766, UE X −96000 / Y −51600, Blick zum Hof (Yaw 175,5°). Der Punkt liegt auf einem Feldstreifen unmittelbar nördlich des Auenwalds, das Moor beginnt wenige Meter südlich.
- **In Unreal gesetzt:** zwei `PlayerStart` im Level, `Start_Rebellen` und `Start_Regierung`, 1 m über dem Boden. Szenario-Datei: `Gelaende/scenarios/demo_geisshof.json`.
- **Fairness-Problem aus v0.2** (Hof näher bei A als bei B) ist damit gelöst: beide Start 381 m vom Hof.
- **Wege und Deckung:** Offene Felder und Äcker zwischen den Waldrändern, lange Sichtlinien. Das gibt dem Scharfschützen viel Gewicht und zwingt zu Deckungsnutzung an Hecken, Gräben, Wald- und Auenrändern und Hofgebäuden. Die Reuss trennt den Block in zwei Teile.
- **Noch zu prüfen:** Sichtlinie zwischen den Startpunkten (laut Luftbild Wald und Gebäude dazwischen, aber nicht mit dem Höhenmodell gerechnet), Gelände rund um den Hof (Terrasse, Steilufer), und ob 33 ha für 12 Figuren und 15 Minuten gross genug sind.

## Gegner-KI (Regierungsmacht)
- Sieht und hört nur, was sie auch wahrnehmen kann (kein Wallhack).
- Verhalten: aufklären, Deckung nutzen, flankieren, bei Verlusten zurückfallen, Verwundete versorgen.
- Zwei Schwierigkeitsgrade zum Testen: ruhig/vorsichtig und aggressiv.

## Szenario als Daten
Datei: `Gelaende/scenarios/demo_geisshof.json` (Kacheln, Startpunkte in UE und LV95, Blickrichtung, Regeln). Das Format ist ein Entwurf und wird mit dem Missionseditor abgeglichen.

## Baureihenfolge
Folgt `squad-design` (Aufbau-Reihenfolge in der Engine). Das Demo ist spielbar, wenn Schritt 1 bis 4 stehen:
1. Spielfigur mit Bewegung und Waffe, dazu Treffer und Verwundung
2. KI-Figur folgt Befehl
3. Befehlssystem als Daten
4. Taktikkarte (Echtzeit)
Dazu kommen: Gegner-KI mit einfachem Verhalten, Siegbedingung, Szenario-Datei. Teamwechsel (5) und Kontaktmeldungen/Sanität (6) machen es rund.

## Messen im Demo
- Bilder pro Sekunde auf dem iPad Air 5 (Referenz) mit 12 Figuren und 1 km² Gelände.
- CPU- und RAM-Last auf dem Hostinger-Server mit 12 KI-Figuren und Ballistik (reichen 2 vCPU?).
- Latenz im PvP-Fall von der Schweiz aus (WLAN und Mobilfunk).

## Offen
- Spielgrenze: Reuss als natürliche Grenze (33 ha Land) oder zusätzlich Zonenschrumpfen?
- Zonenschrumpfen: passt das zum ruhigen Tempo, oder reicht ein hartes Zeitlimit?
- Verwundung: Frist für den Sanitäter, oder Sterben ohne Rückkehr?
- Soll das Gegner-Squad dieselbe Waffenverteilung haben, oder schon früh etwas anders (russisch gegen westlich)?
- Wann kommt PvP 1:1: gleich mit dem ersten Demo oder erst nach dem Solo-Test?
- Sechs Squad-Plätze pro Seite um den Startpunkt (Formation) noch nicht gesetzt.
