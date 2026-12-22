# Feindkontakte: erspähen, funken, auf der Karte zeigen, angreifen (Stand 2026-11-23)

## Ablauf im Spiel
1. **Erspähen**
   - KI: sieht wie bisher (Sichtfeld 70°, 80 m, Sichtlinie). Sieht sie einen Gegner 0,6 s lang, meldet sie ihn.
   - Spieler: ein Gegner, der ungefähr im Blick liegt (nah 25°, auf 300 m nur noch 8° ums Fadenkreuz), bis 350 m, mit freier Sichtlinie, 0,6 s lang → automatisch gemeldet.
2. **Funk** (Untertitel + Funkton, nur ans eigene Team): «Nadel: Feind gesichtet! 3 Mann, Westen, 210 m.» bzw. «Du: Feind gesichtet, …». Gleichzeitig erkannte Gegner in derselben Meldung (0,4 s Sammelzeit, höchstens alle 4 s je Gruppe). Meldet der Spieler, quittiert ein Kamerad: «Verstanden, greifen an.» (Folgen) / «Verstanden, sehe ihn.».
3. **Lagebild je Team** (`ASakuraGameMode::Contacts`): Gegner, zuletzt gesehener Ort, Zeit, Melder. Wird nachgeführt, solange jemand den Gegner sieht; nach 25 s ohne Sicht gilt er bei neuer Sichtung wieder als neu. Tote und über 120 s alte Kontakte fallen weg.
4. **Anzeige**
   - Taktikkarte (M): rote Raute am zuletzt gesehenen Ort, gefüllt solange gesehen, sonst «Feind · vor 12 s», verblasst ab 30 s.
   - Kompass: rote Marke in Richtung jedes Kontakts der letzten 30 s.
5. **Reaktion der KI** (`ASakuraAIController::EngageContact`)
   - Folgen (Spieler-Squad) bzw. KI-Squads auf Route: Kontakt bis 300 m um den Teamleiter (bzw. die Figur), höchstens 40 s alt → gestaffelt vorrücken (seitlich versetzt je Platz) bis Kampfdistanz (Schützen 130 m, MG/Scharfschütze 160 m), dann knien/liegen, Blick zum Feind.
   - Halten: Stellung halten, zum Feind schauen. Bewegen: Befehl geht vor.
   - Halte-Squads am Ende ihrer Route: bleiben in Stellung, schauen zum Feind.
   - Gemeldete Gegner (≤ 15 s alt) erkennt und beschiesst die KI bis 200 m (`KnownSightFactor` 2,5 × 80 m) – man weiss, wohin man schauen muss.
   - Die Gegenseite macht dasselbe (eigene Meldungen, eigenes Lagebild).

## Test (`gh_test_kontakt.json`, Geisshöfe)
- Moorkrähen (6) auf offenem Feld NO, Falke (3, halten) 204 m westlich.
- Erste Fassung (Sicht nur 80 m): Squad lief bis 70 m über offenes Feld und verlor 5:1. Nach dem Ausbau (Sicht 200 m bei gemeldeten Gegnern, Kampfdistanz 130/160 m): Spieler meldet nach ~2 s, alle fünf Kameraden greifen an, Gegner nach 13 s ausgeschaltet, keine Verluste.
- Log-Zeilen: `SAKURA KONTAKT`, `SAKURA ANGRIFF`.
- Fotos `kontakt_bogen4.jpg` (Karte mit Feindmarke, Funk-Untertitel, Kompassmarke).

## Code
- `SakuraGameMode.h/.cpp`: `FContact`, `ReportSighting`, `AnnounceContact`, `FindContact`, `IsKnownContact`, `UpdatePlayerSpotting`, `UpdateContacts`, `RadioToTeam`, Funk-Warteschlange.
- `SakuraAIController.h/.cpp`: Meldung im Kampfzweig (auch im Fahrzeug), `EngageContact`, Halten schaut zum Kontakt, erweiterte Sicht für bekannte Kontakte.
- `SakuraTablet.cpp` (Feindmarken), `SakuraHudWidget.cpp` (Kompass).
- Sicherung: `_sicherung/Source_2026-11-23_vor_Kontakte`.

## Offen
- Mehrspieler: Lagebild liegt nur auf dem Host (Clients sehen keine Marken).
- Feindliche Fahrzeuge werden nicht gemeldet (nur Figuren; verdeckte Insassen gar nicht).
- Keine Sprachausgabe, nur Funkton + Untertitel. Keine manuelle «Spot»-Taste.
- Feindmarke zeigt nur den Ort, keine Laufrichtung; Kartenausschnitt folgt Kontakten nicht automatisch.
- Balance: unvorbereitete Gegner werden schnell ausgeschaltet; Deckungssuche beim Vorrücken fehlt noch.
