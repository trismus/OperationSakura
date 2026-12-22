# Taktik: Umsetzung im Code (Stand 20.11.2026)

Setzt `taktik-befehle-und-karte` schrittweise um. **Schritt 1 ist fertig:** Bewegen, Halten und Folgen für einzelne Figuren oder alle, als Schnellbefehle ohne Karte.

Christian hat mit «lets go» gestartet, ohne die drei offenen Fragen zu beantworten. Bis auf Weiteres gelten meine Vorschläge: Karte als Tablet in der Welt, Farbtrupps kommen in Schritt 3, die KI wählt Deckung und Haltung selbst.

## Schritt 1: Schnellbefehle
| Taste | Aktion |
|---|---|
| 1–6 | Figur nach Platz im Squad an- oder abwählen (mehrere möglich) |
| 0 | Auswahl löschen = Befehl geht an alle |
| G | **Dorthin**: Punkt, auf den du schaust |
| H | **Halt**: an Ort bleiben |
| F | **Zu mir**: wieder folgen |

- Am Ziel hält die Figur von selbst und geht tief: MG-Schütze und Scharfschütze legen sich hin, die anderen knien.
- Mehrere Figuren am selben Ziel verteilen sich quer zur Anmarschrichtung mit 2,5 m Abstand.
- Befehle gelten schon in der Planungsphase, das Squad lässt sich also vor dem Start aufstellen.
- Unter Feindkontakt geht der Auftrag vor: Wer hält, rückt nicht nach und weicht nicht aus, schiesst aber weiter.
- HUD rechts oben: Squad-Liste mit Auswahl (gelb, «>»), Auftrag (folgt / geht mit Restdistanz / hält) und Haltung. Gelbe Markierung am Zielpunkt für 4 Sekunden.

### Im Play geprüft
- G an alle: Markierung erscheint, alle fünf laufen hin, stellen sich in einer Linie auf, drei knien, Kessel und Geist liegen.
- 3 und F: nur Kessel ist gewählt und folgt wieder, die anderen vier halten weiter.
- Nicht geprüft: H, Mehrfachauswahl, Verhalten unter Feindkontakt, Befehle nach einem Figurenwechsel (Tab), Mehrspieler.

### Code
- `SakuraTypes.h`: `ESakuraOrder { Folgen, Bewegen, Halten }`.
- `ASakuraCharacter`: `Order`, `OrderLocation` (repliziert), `SetOrder()` nur auf dem Server.
- `ASakuraAIController::RunOrder()`: führt Bewegen/Halten aus. Angekommen gilt ab 3 m, oder ab 8 m, wenn die Figur 1,5 s stillsteht (der Pfad endet vor dem Ziel, Kameraden stehen im Weg).
- `ASakuraPlayerController`: `SelectionMask`, `OrderMoveHere/Hold/Follow`, `Server_GiveOrder`.
- `SakuraHUD`: Squad-Liste, Befehlsmeldung.
- `Config/DefaultInput.ini`: `Select1`–`Select6`, `SelectAll`, `OrderMove`, `OrderHold`, `OrderFollow`.
- Sicherung davor: `_sicherung/Source_2026-11-20_vor_Befehlen`.

## Bekannte Grenzen
- Kein Tempo, keine Feuerregel, keine Formation, kein Sektor, kein «auf Zeichen».
- Die KI sucht am Ziel keine Deckung, sie hält genau am Punkt.
- Keine Funkmeldungen, nur Text im HUD.
- Tasten 1–6 gehen nach Platz im Squad. Platz 1 ist der Teamleiter; ist der Spieler in eine andere Figur gewechselt, ist deren Nummer wirkungslos.

## Nächste Schritte
2. Karte v1: Draufsicht, eigene Figuren, antippen → Punkt → Bewegen/Halten.
3. Trupps (Farben) und Feuerregel.
4. Sektor beobachten und Kontaktmeldungen.
5. Formationen.
6. Auf Zeichen.
7. Rollenaufträge.

## Build-Falle auf dem Mac
Wird bei offenem Editor gebaut, schreibt der Build `libUnrealEditor-OperationSakura-000N.dylib`, aber `Binaries/Mac/UnrealEditor.modules` zeigt unter Umständen weiter auf die alte Nummer. Der Editor lädt dann nach dem Neustart das alte Modul. Am 20.11. von Hand korrigiert (0001 → 0002). Sauberer: Editor schliessen, dann bauen.
