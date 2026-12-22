# Taktik: Befehle, Formationen und Karte (Entwurf v0.1, 20.11.2026)

Baut auf `squad-design` (Befehlsliste v1, Karte in Echtzeit) und `haltungen-und-posen` auf. Alles hier ist Vorschlag, noch nichts ist von Christian entschieden oder im Code.

Leitbeispiel von Christian: «MG-Schütze zu Punkt A, Spezialist zusammen mit Bonbon zu Punkt B. Was machen sie dort?»

## 1. Ein Befehl hat vier Teile
| Teil | Frage | Auswahl |
|---|---|---|
| **Wer** | Empfänger | einzelne Figur, mehrere zusammen (Trupp), alle |
| **Wohin** | Ziel | Punkt auf der Karte, optional über Wegpunkte |
| **Wie** | Unterwegs | Tempo, Formation, Feuerregel, Haltung |
| **Was dort** | Auftrag am Ziel | Halten, Sektor beobachten, Deckung, Angreifen, Rollenaktion |

Dazu ein **Zeitpunkt**: sofort oder «auf mein Zeichen». Mit dem Zeichen starten mehrere Trupps gleichzeitig, z. B. MG eröffnet das Feuer, der Stosstrupp geht los.

Das Leitbeispiel als zwei Befehle:
- Kessel → Punkt A, vorsichtig, Feuer halten → **MG-Stellung, Sektor Nordost**
- Funke + Bonbon → Punkt B, normal, Kolonne, nur erwidern → **Deckung nehmen und halten**

## 2. Wer: Trupps
- Mehrere Figuren antippen = Trupp für diesen Befehl. Sie bewegen sich zusammen und bleiben beisammen, bis sie einen neuen Befehl bekommen.
- Drei feste Farbtrupps zum Schnellwählen (Rot, Blau, Grün), frei belegbar. Vorschlag für die Vorbelegung:
  - Rot «Feuer»: MG-Schütze + Scharfschütze
  - Blau «Stoss»: Schütze + Spezialist
  - Grün «Führung»: Teamleiter + Sanitäter
- Wer keinen Befehl hat, folgt dem Teamleiter in Formation.

## 3. Wie: unterwegs
**Tempo / Vorsicht**
| Stufe | Tempo | Haltung | Verhalten |
|---|---|---|---|
| Schnell | Sprint, wo möglich | stehend | kürzester Weg, Waffe gesenkt |
| Normal | Laufen | stehend | Standard |
| Vorsichtig | Gehen | geduckt, hält an Deckung | sucht Deckung von Punkt zu Punkt |
| Schleichen | langsam | kniend/liegend | meidet Sichtlinien, feuert nicht zuerst |

**Feuerregel**
- Feuer frei: schiesst auf alles Erkannte.
- Nur erwidern: schiesst erst, wenn beschossen. Standard.
- Feuer halten: schiesst nie von sich aus, meldet nur.

**Formation** (für Trupps und fürs Folgen)
| Formation | Wofür | Aufstellung |
|---|---|---|
| Kolonne | Wege, Wald, Marsch | hintereinander, Abstand 5 m |
| Linie | Vorrücken über offenes Feld, volle Feuerkraft nach vorn | nebeneinander |
| Keil | unbekanntes Gelände, Standard | Leiter vorn, Flanken zurückgestaffelt |
| Igel | Halt, Rundumsicherung | Kreis, jeder schaut nach aussen |

Abstand eng oder weit. Plätze nach Rolle: Teamleiter vorn Mitte, MG auf einer Flanke, Scharfschütze hinten, Sanitäter hinten Mitte.

## 4. Was dort: Auftrag am Ziel
**Für alle**
- **Halten:** bleibt, sucht die nächste Deckung im Umkreis von 10 m, wählt die Haltung selbst.
- **Sektor beobachten:** Blickrichtung und Winkel auf der Karte ziehen. Meldet Kontakte mit Richtung, Distanz und Anzahl.
- **Angreifen:** Ziel oder Gebiet. Rückt vor, feuert, nutzt Deckung.
- **Zu mir / Folgen:** zurück in die Formation.
- **Rückzug:** löst sich vom Feind, läuft zum Punkt, die anderen decken.

**Nach Rolle** (das beantwortet «was machen die Personen da»)
| Rolle | Standard am Ziel | Sonderauftrag |
|---|---|---|
| MG-Schütze (Kessel, Moser) | legt sich hin, MG aufgelegt, deckt den Sektor | **Niederhalten**: Dauerfeuer auf ein Gebiet |
| Scharfschütze (Geist, Keller) | liegt, beobachtet, meldet genau | **Ziel bekämpfen** auf Befehl, sonst nur melden |
| Sanitäter (Bonbon, Frei) | bleibt hinter dem Trupp in Deckung | **Versorgen**: läuft zum Verwundeten, wenn die Lage es zulässt |
| Spezialist (Funke, Lang) | hält wie ein Schütze | **Rauch legen**, Molotow / Granate auf Punkt, später Falle |
| Schütze (Nadel, Hug) | Deckung, sichert | **Sturm**: nimmt Punkt im Nahkampf |
| Teamleiter | der Spieler | – |

Im Leitbeispiel: Kessel legt sich bei A hin und deckt seinen Sektor. Bei B geht Funke in Deckung nach vorn, Bonbon bleibt zwei bis drei Meter dahinter. Fällt jemand im Squad, fragt Bonbon über Funk, ob sie hin soll.

## 5. Die Karte
- **Echtzeit, keine Pause.** Die Karte ist ein Gerät in der Welt (Tablet): Die Figur des Spielers kniet ab und ist verwundbar.
- **Zeigt immer:** Gelände, Wege, Häuser, Wald, Wasser (aus den swisstopo-Daten des Projekts), eigene Figuren mit Blickrichtung und Haltung, laufende Befehle als Linien, eigene Markierungen.
- **Zeigt nur Gemeldetes:** Gegner erscheinen erst, wenn ein Squad-Mitglied sie sieht und meldet. Die Markierung bleibt als «zuletzt gesehen» stehen und verblasst.
- **Bedienung (auch Touch auf dem iPad):**
  1. Figur oder Farbtrupp antippen (mehrere = Trupp)
  2. Punkt auf der Karte antippen
  3. Ringmenü: Auftrag wählen. Tempo, Feuerregel und Formation haben Standardwerte und lassen sich im selben Menü umstellen
  4. bei «Sektor»: Richtung ziehen
  5. «Sofort» oder «Auf Zeichen»
- **Wegpunkte:** weitere Punkte antippen, bevor der Auftrag gewählt wird.
- **Zeichen:** grosser Knopf «Los». Alle wartenden Befehle starten.

## 6. Schnellbefehle ohne Karte
Im Gefecht bleibt keine Zeit für die Karte. Über ein kleines Rad am HUD, immer an die aktuelle Auswahl oder an alle:
- **Dorthin**: Punkt, auf den der Spieler schaut
- **Halt**, **Zu mir**, **Deckung**
- **Feuer frei / Nur erwidern / Feuer halten**
- **Haltung**: frei, stehen, knien, liegen
- **Los** (das Zeichen)

## 7. Rückmeldung per Funk
Kurz und im Charakter der Figur (siehe `squad-charaktere`):
- Bestätigung: «Kessel, verstanden, gehe auf A.»
- Angekommen: «MG in Stellung, Sektor Nordost.»
- Kontakt: «Kontakt, Nordost, zweihundert, zwei Mann.»
- Geht nicht: «Komme da nicht durch.» / «Liege unter Feuer.»
- Zustand: «Bin getroffen.» / «Munition knapp.»

Die KI darf einen Befehl aus eigenem Antrieb nur in einem Fall unterbrechen: unter Beschuss geht sie in Deckung und meldet. Sie führt den Befehl danach weiter. So bleibt das Verhalten nachvollziehbar.

## 8. Reihenfolge der Umsetzung (Vorschlag)
1. Befehl als Datenstruktur (Wer, Wohin, Wie, Was), repliziert. Erste Aufträge: **Bewegen, Halten, Folgen** für einzelne Figuren, über Schnellbefehl «Dorthin».
2. **Karte v1**: Draufsicht, eigene Figuren, antippen → Punkt → Bewegen/Halten.
3. **Trupps** (Mehrfachauswahl, Farben) und **Feuerregel**.
4. **Sektor beobachten** und **Kontaktmeldungen** auf der Karte.
5. **Formationen** fürs Folgen und für Trupps.
6. **Auf Zeichen**.
7. **Rollenaufträge**: MG-Stellung/Niederhalten, Scharfschütze, Sanitäter, Spezialist.

Voraussetzung im Code: Die Rebellen-KI folgt heute nur dem Teamleiter (`SakuraAIController`). Für Schritt 1 braucht jede Figur einen eigenen Auftrag statt des gemeinsamen Ziels. Das NavMesh zur Laufzeit ist vorhanden (siehe `demo-geisshof-navmesh`).

## 9. Offene Entscheide
1. Karte als Gerät in der Welt (Spieler verwundbar) oder als Vollbild-Overlay?
2. Sieht man eigene Figuren immer, oder nur mit Funkkontakt?
3. Feste Farbtrupps ja/nein, und wie vorbelegt?
4. Wie viel entscheidet die KI selbst (Deckung, Haltung, Feuereröffnung), wie viel muss befohlen werden?
5. Gleiche Befehle für die Regierungsseite, oder disziplinierter (mehr «auf Befehl») als die Rebellen?
6. Mehrspieler: Darf ein Spieler Figuren eines anderen Squads befehlen, oder nur Markierungen teilen?
