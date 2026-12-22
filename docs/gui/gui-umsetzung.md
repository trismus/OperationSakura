# GUI: Mockups im Spiel (Stand 20.11.2026)

Die Mockups aus dem Design-Canvas «Operation Sakura – iPad Steuerung und GUI» (Beschreibung in `ipad-steuerung-und-gui.md`) werden schrittweise ins Spiel übernommen. Christian hat am 20.11. die Reihenfolge bestätigt: Stil überall, HUD Variante B, Taktikkarte als Tablet, dann Menü/Briefing/Ende. Die ersten drei sind gebaut.

## Stand je Board

| Board im Canvas | Im Spiel | Stand |
|---|---|---|
| Knöpfe, Farben, Schrift | `SakuraStyle` | übernommen: Farben, Barlow, Knopfarten Normal/Primär/Aktiv/Gesperrt. Runde «Zifferblatt»-Knöpfe noch nicht |
| HUD Variante B | `SSakuraHud` | Anzeige übernommen (Kompass, Squad-Reihe, Zustand, Funk-Untertitel). Touch-Knöpfe und Stick fehlen |
| Karte (Tablet) | `SSakuraTablet` | Layout übernommen, mit den Befehlen, die es gibt. Karte ist noch Luftbild statt Landeskartenstil |
| Missionsplaner | `SSakuraPlanner` | im selben Stil (kein eigenes Board im Canvas) |
| HUD Variante A | – | nicht vorgesehen (B ist gewählt) |
| HUD-Zustände, Befehlsrad, Icons, Ausrüstung | – | offen |
| Menü/Lobby, Briefing/Ende, Pause/Einstellungen | – | als Nächstes |

## Was jetzt zu sehen ist

**HUD (immer):**
- Kompassband oben Mitte mit Kurs alle 15°, Himmelsrichtungen deutsch (N, NO, O …).
- Squad-Reihe darunter: je Figur ein Chip mit Trupp-Farbe oben, Nummer und Name, Rolle, Gesundheitsbalken unten. Rahmen: Sakura = gewählt, hell = du selbst, blass und «gefallen» = tot.
- Unten Mitte: Zustand der eigenen Figur (STEHT/KNIET/LIEGT, SPRINT, IM WASSER) und die letzten zwei Funkzeilen als Untertitel.
- Oben links Stand und Zeit, unten links eigene Figur und Tastenhilfe.
- Planung: Missionsname und Countdown gross unter der Squad-Reihe. Ende: SIEG / NIEDERLAGE / UNENTSCHIEDEN in einer Tafel.
- Fadenkreuz bleibt auf dem Canvas, jetzt papierweiss mit dunklem Rand.

**Taktikkarte (Taste M):** Tablet-Rahmen über dem Spiel, das weiterläuft.
- Links Trupps: Rot (Feuer: MG, Scharfschütze), Blau (Stoss: Schütze, Spezialist), Grün (Führung: Teamleiter, Sanitäter). Ein Tipp wählt den Trupp. Darunter «Alle» und die sechs Figuren zum Einzelwählen, mit Auftrag (folgt/geht/hält).
- Mitte Karte: Figuren in Trupp-Farbe mit Blickrichtung und Namen, Befehle als Amber-Linien. Tipp auf eine Figur wählt sie, Tipp ins Gelände setzt den Zielpunkt.
- Rechts Befehl: 1 Wer, 2 Wohin, 3 Sofort (Halten, Zu mir). «4 Was dort» zeigt die Aufträge aus dem Mockup **gesperrt**, weil es sie im Spiel noch nicht gibt (MG-Stellung, Niederhalten, Sektor, Angreifen, Rückzug, Auf Zeichen).
- Unten: **LOS** schickt die Auswahl zum Zielpunkt, «Tablet wegstecken» schliesst.

**Geändert gegenüber vorher:** Ein Tipp auf die Karte schickt nicht mehr sofort los. Erst Zielpunkt, dann LOS (wie im Mockup).

## Trupp-Zuteilung

Die Trupps sind vorerst fest aus der Rolle abgeleitet (`SakuraStyle::TruppIndex`). Im Mockup sind sie «frei belegbar»; das kommt mit dem Taktik-Schritt «Trupps».

## Getestet (Play im Editor)

- HUD: Kompass, Chips, Auswahl mit Taste 3 (Rahmen wechselt), Halten-Befehl erscheint als Untertitel, Haltungswechsel in der Zustandszeile.
- Tablet: Trupp Rot wählt Kessel und Geist, Zielpunkt setzen, LOS → beide «geht», Linie auf der Karte.
- Planer öffnet im neuen Stil.

Nicht geprüft: Ergebnis-Tafel am Missionsende, Chips bei Verwundung/Tod, sehr schmale oder hohe Fenster, iPad.

## Technik

- **Slate im Code** statt UMG-Blueprints, alle Flächen über `GameViewport->AddViewportWidgetContent`.
- **Bezugsgrösse 1180 × 820** (iPad Air 5 quer): `SakuraStyle::ScaleToViewport` skaliert jede Fläche auf das Fenster. Masse im Code sind damit die Punkte aus den Mockups.
- **Schrift:** `Sakura/Content/Fonts/` mit Barlow (Regular, Medium, SemiBold) und Barlow Condensed (Medium, SemiBold, Bold) von Google Fonts, Lizenz OFL (`OFL.txt` liegt dabei). Geladen als TTF zur Laufzeit; fehlen die Dateien, nimmt das Spiel die Engine-Schrift. `DefaultGame.ini` nimmt den Ordner ins gepackte Spiel (nicht geprüft).
- **Dateien:** `SakuraStyle.h/.cpp`, `SakuraHudWidget.h/.cpp`, `SakuraTablet.h/.cpp`; `SakuraHUD` zeichnet nur noch das Fadenkreuz; `SakuraPlayerController` hat `GetSquad`, `SelectTrupp`, `OrderMoveTo`, `RadioLog`/`AddRadio`, `CloseMap`.
- **Falle:** `FSlateDrawElement::MakeBox` wendet die Farbe des Pinsels nicht selbst an. Wer in `OnPaint` zeichnet, muss sie multiplizieren (`FSakuraPainter::Box` tut das), sonst sind abgerundete Flächen weiss.
- **Editor-Meldung:** Nach neuen Dateien in `Content` (Schriften, Missionen) fragt der Editor beim Start «changes to source content files … import?». Antwort: **Don't Import**.
- Sicherung vor dem Umbau: `_sicherung/Source_2026-11-20_vor_GUI`.

## Nächste Schritte

1. **Menü, Briefing, Ende** nach den Boards «Menü/Lobby», «Briefing/Ende», «Pause/Einstellungen»: Hauptmenü mit Missionsliste, Briefing vor dem Start, Ergebnis-Bildschirm mit «Nochmal» und «Planer».
2. Touch-Bedienung: runde Knöpfe (Feuer, Anschlag, Haltung, Befehl), Stick, Blickfläche. Braucht das iPad zum Testen. Anschlag, Nachladen und Wurf gibt es im Spiel noch nicht.
3. Befehlsrad.
4. HUD blendet nach 4 s ohne Eingabe auf 30 % ab.
5. Karte im Landeskartenstil.
