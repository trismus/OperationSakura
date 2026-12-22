# iPad-Steuerung und GUI (Entwurf v0.5, 20.11.2026)

Baut auf `konzept-operation-sakura` (Plattform iPad), `taktik-befehle-und-karte`, `haltungen-und-posen`, `missionsplaner` und `operation-1-stellung-halten` auf. Mockups: Design-Canvas «Operation Sakura – iPad Steuerung und GUI (Entwurf v0.1)» mit dreizehn Boards: 01 Steuerungskonzept, 02 HUD A, 03 HUD B, 04 Taktikkarte, 05 Befehlsrad, 06 Knöpfe und Zustände, 07 Icon-Satz und Tokens, 08 HUD B vier Zustände, 09 Hauptmenü und Lobby, 10 Briefing und Missionsende, 11 Pause, Einstellungen und HUD-Layout, 12 Ausrüstung und Waffe, 13 Sakura-Blüte (Markenzeichen).

## Entscheide von Christian (20.11.2026)
- **HUD Variante B (ruhig und taktisch) ist gewählt.** Variante A bleibt als Alternative im Canvas stehen.
- **Die Taktikkarte soll die swisstopo-Standard-Landeskarte sein**, also die normale Schweizer Karte (Look der Landeskarte 1:25 000). Das ist ihm sehr wichtig.
- Die Mockups werden vor der Freigabe zur Implementation noch verfeinert (Knöpfe, Screens). Er wünschte alle weiteren Screens: Hauptmenü und Lobby, Briefing und Missionsende, Pause und Einstellungen, Ausrüstung und Waffe (Boards 09 bis 12).
- **Die Sakura-Blüte als Markenzeichen ausdesignen** (Board 13) und **überall anpassen** (Menü, Briefing, Pause, Ausrüstung, Icon-Satz). Er fand den Entwurf gut («super»).

Alles andere in diesem Dokument ist Vorschlag, nichts ist im Code.

## Referenz und Leitlinien
- iPad Air 5 im Querformat, 1180 × 820 pt. Beide Daumen am Rand, Bildmitte frei.
- Ruhiges Tempo: wenige feste Tasten, Taktisches liegt im Befehlsrad und auf der Karte.
- HUD blendet nach ca. 4 s ohne Eingabe auf 30 % ab.
- Sprint nur stehend und mit gesenkter Waffe («wer rennt, kämpft nicht»).
- Touch, Controller und Maus/Tastatur steuern dasselbe, nur die Belegung unterscheidet sich.

## Daumenzonen
| Zone | Inhalt |
|---|---|
| Links unten | Stick (Gehen, Laufen, Sprint-Pfeil), Befehl-Knopf, Haltung |
| Rechts unten | Anschlag, Feuer (nur im Anschlag), Wurf, Nachladen |
| Bildmitte, rechts | Blickfläche: ziehen = umsehen, Doppeltipp = Springen |
| Oben | nur Anzeige: Kompass, Squad-Reihe |
| Unten Mitte | Funk als Untertitel |
| Oben rechts | Karte |

## HUD Variante B (gewählt)
Feuerknopf erscheint nur im Anschlag. Haltung als eine Taste (Tippen tiefer, Halten höher). Springen per Doppeltipp auf die Blickfläche. Befehl als fester Knopf links neben dem Stick. Squad-Reihe horizontal unter dem Kompass (Trupp-Farbe oben, Gesundheit unten), Funk als Untertitel unten.

Variante A (Alternative): Stick, Blickfläche, Feuerknopf, Anschlag, Haltung ▲ ▼, Wurf, Springen, Nachladen. Squad-Leiste vertikal links oben. Vertraut aus PUBG Mobile, mehr Tasten.

### Vier Bildschirm-Zustände (Board 08)
- **Ruhe:** HUD nach 4 s auf 30 %, Stick nie unter 60 %, Funk voll sichtbar, Berührung = sofort 100 %.
- **Im Anschlag:** Bildrand dunkelt ab, Visier, Feuerknopf und Munition erscheinen, Anschlag in Sakura.
- **Verwundet, am Boden:** roter Rand pulsiert, Bild entsättigt, Feuer/Anschlag/Wurf/Nachladen gesperrt, Befehl und Karte bleiben, Haltung zeigt Liegen.
- **Teamwechsel:** Doppeltipp auf Chip, Bild blendet kurz ab, Meldung nennt die neue Figur, alte Figur wird KI-gesteuert.

## Knopfsprache «Zifferblatt» (Boards 06 und 07)
- Kreis mit dünnem Ring und vier Teilstrichen wie ein Kompass. Grössen: XL 124 pt (Feuer), L 96 pt (Anschlag), M 68 pt (Befehl, Haltung), S 60 pt (Wurf, Nachladen). Karte als abgerundetes Quadrat 64 pt.
- Füllung **80 % Anthrazit** (#101411). Bei 62 % fällt der Kontrast auf hellem Himmel unter 4,5:1, bei 80 % liegt Papierweiss über 8:1. Ring 1,5 pt, aktiv und gedrückt 2,5 pt. Teilstriche 2 × 6 pt, Abstand 2 pt.
- Sechs Zustände: Normal, Gedrückt (Skalierung 94 %, Füllung in Zustandsfarbe, leichte Haptik), Aktiv (Füllung 25 % in Zustandsfarbe), Gesperrt (gestrichelt, 45 % Schrift), Cooldown (Fortschrittsring statt Zahl), Abgeblendet (30 %).
- Zustandsfarben: Sakura für Auswahl und Schalter (Anschlag, Wurf, Nachladen), Amber für Befehl und Ziel, Rot für Feuer.
- Trefffläche = Knopf + 8 pt ringsum, Abstand zwischen Knöpfen mindestens 12 pt.
- Beschriftung Barlow 600, 12 bis 13 pt. Zahlen und Titel Barlow Condensed 700.
- Squad-Chip 64 × 48 bis 78 × 48 pt: Trupp-Farbe oben, Name und Rolle, Gesundheit unten. Zustände: Normal, Gewählt (Sakura), Du selbst (heller Rand), Verwundet (Amber), Gefallen (50 %, durchgestrichen).
- Icon-Satz: 26 Icons (24 Funktions-Icons plus Blüte als Linie und voll), 24-pt-Raster, Linie 1,8 pt, runde Enden. Farbe wechselt nur mit dem Zustand.

### Farben (Kontrast auf 80-%-Anthrazit, dunkler Boden / heller Himmel / hellster Grund)
| Farbe | Hex | Verwendung | Kontrast |
|---|---|---|---|
| Papier | #ECE8DB | Text, Icons | 14,7 / 10,7 / 8,8 |
| Gedämpft | #B7B3A4 | Nebentext | 8,6 / 6,3 / 5,1 |
| Sakura | #F0A6B8 | Auswahl, Aktiv | 9,3 / 6,8 / 5,6 |
| Amber | #E9B949 | Befehl, Ziel | 9,9 / 7,2 / 5,9 |
| Rot | #F07468 | Trupp Rot, Feuer | 6,4 / 4,6 / 3,8 |
| Blau | #7DB3F0 | Trupp Blau | 8,2 / 6,0 / 4,9 |
| Grün | #86CF8A | Trupp Grün | 9,7 / 7,1 / 5,8 |

Rot auf dem hellsten Grund liegt unter 4,5:1: nur als Fläche oder Rand, nie als kleine Schrift. Werte berechnet, nicht auf dem Gerät gemessen.

## Sakura-Blüte (Board 13)
Markenzeichen für Logo, App-Symbol, Ladebildschirm und Spielelemente.
- **Form:** fünf Blütenblätter im Winkel von 72°, jedes oben eingekerbt, Radius 42 im 96er-Raster. Fünf Staubfäden in der Mitte, Mitte in Anthrazit mit Sakura-Ring. Blattfarbe läuft von dunklerem Rosa (#D9627F) in der Mitte über Sakura (#F0A6B8) zu hellem Rand (#F8D2DB), Staubfäden #8E2C48.
- **Fassungen:** Vollfarbe (Menü, Ladebild, Plakat), Papier einfarbig (auf Foto und Karte), Anthrazit auf Sakura-Fläche (Stempel), Linie (Icon im 24-pt-Raster), Zifferblatt (Blüte im Knopfring, passend zu den Tasten).
- **Grössen:** Vollfarbe ab 40 pt, darunter Linie oder flach, weil Staubfäden und Kerbe sonst verschwimmen.
- **Wortmarke:** Blüte links neben «OPERATION SAKURA» (Barlow Condensed 700, Zeichen nie über dem Text), Freiraum mindestens eine Blattlänge. Unterzeile «Taktischer Shooter · 2030».
- **App-Symbol:** Blüte auf dem Dämmerungshimmel mit abgedunkeltem Verlauf.
- **Einsatz im Spiel:** Startpunkt der Spieler-Squad auf der Karte und im Briefing (statt Raute mit S), Ladeanzeige (Blüte im Fortschrittsring), wenige fallende Blüten im Hauptmenü (nie vor Text), Auswahlmarke bei gewähltem Menüeintrag, Squad-Eintrag und Reiter.
- Angewendet in Board 09 (Logo, Missionen-Eintrag, fallende Blüten), 10 (Startpunkt auf der Karte, Zeichen bei Missionsende), 11 (Zeichen bei Pause, Marke am gewählten Reiter), 12 (Marke am gewählten Squad-Mitglied) und 07 (zwei Icons).
- Noch nicht angewendet: HUD-Boards, Taktikkarte, Knöpfe-Board (Squad-Chip «Gewählt»), Ladebildschirm als eigener Screen.
- Die Form ist eine saubere gezeichnete Näherung, keine endgültige Illustration. Rechtlich nichts geprüft (eigene Zeichnung, keine Vorlage).

## Squad
Sechs Figuren: Teamleiter (Du), Bonbon (Sanitäter), Kessel (MG), Geist (Scharfschütze), Nadel (Schütze), Funke (Spezialist). Trupp-Farbe (Rot Feuer, Blau Stoss, Grün Führung). Tipp = wählen, Doppeltipp = Teamwechsel.

## Taktikkarte als Tablet
Echtzeit, die Figur kniet ab und ist verwundbar. Layout: Trupps links, Karte in der Mitte, Befehlspanel rechts (Wer, Wohin, Wie, Was dort, Zeitpunkt), unten Los und «Tablet wegstecken». Gegner nur als «zuletzt gesehen» (Sechseck mit Kreuz, verblasst). Rollenaufträge passend zur Figur (MG: MG-Stellung, Niederhalten).

### Kartenstil: swisstopo-Landeskarte
- Hintergrund hell (Papier), Wald hellgrün mit Rand, Gewässer hellblau, Höhenkurven braun (Zählkurven kräftiger, mit Höhenzahlen), Strassen mit schwarzer Einfassung (Hauptstrasse gelborange, Nebenstrasse weiss), Wege gestrichelt, Bahn schwarz-weiss, Gebäude dunkelgrau, blaues km-Gitter mit LV95-Koordinaten am Rand, Massstabsbalken, Nordpfeil.
- Das Mockup ist eine gezeichnete Annäherung an den Look, keine echten Daten. Die Farben stammen aus der Erinnerung an die Landeskarte, nicht aus der offiziellen Zeichenerklärung. Vor der Umsetzung gegen die swisstopo-Zeichenerklärung prüfen.
- Umsetzung offen: (a) fertige swisstopo-Kacheln (Pixelkarte farbe) als Texture, (b) selbst gerendert aus swissTLM3D im swisstopo-Stil, (c) Mischung. Nutzungsbedingungen und Quellenangabe «© swisstopo» vor Verwendung prüfen (steht schon in `konzept-operation-sakura`).
- Spannung zum Setting: Das Konzept sagt, die Schweiz wird nie namentlich genannt und Ortsnamen sind fiktiv. Eine echte Landeskarte mit LV95-Gitter und echten Namen widerspricht dem. Klären: fiktive Namen auf der Karte, Gitterbeschriftung neutral, oder bewusst realer Look.
- Trupp-Farben auf der Karte sind dunkler als im HUD (Rot, Blau, Grün auf hellem Grund), Befehle in dunklem Orange mit weisser Einfassung, Auswahl in Magenta.

## Befehlsrad
Befehl-Knopf halten, ziehen, loslassen löst aus. Acht Segmente: Dorthin, Los, Zu mir, Deckung, Halt, Formation ▸, Haltung ▸, Feuerregel ▸. Oben Wer: Alle, Rot, Blau, Grün. Rad öffnet sich in der Bildmitte.

## Menüs und Screens (Boards 09 bis 12)
Gleiche Knopfsprache und Farben wie im HUD, Menüknöpfe mindestens 64 pt hoch, Zeilen in Einstellungen 60 pt, Schieber-Griff 30 pt.

- **Hauptmenü (09):** Missionen, Mehrspieler, Missionsplaner, Einstellungen. Rechts die zuletzt gespielte Mission (Stellung halten) als direkter Einstieg mit Spielen und «Mit Freunden». Serverstatus unten rechts.
- **Lobby (09):** Lobby-Code (Format im Mockup SAKU-7K2M) mit Teilen und Kopieren, kein Matchmaking. Sechs Squad-Plätze, Mitspieler übernehmen Plätze, Rest bleibt KI. Regeln der Mission (Dauer, Vorbereitung, Tageszeit, KI-Stärke) und Verbindung pro Mitspieler. Bereit und Starten (Host, erst wenn alle bereit sind).
- **Briefing (10):** Lage, Auftrag, Zeit, Erwartet links, rechts dieselbe Landeskarte wie im Tablet mit Anflugrichtungen der Wellen. Buttons: Ausrüstung, Planung starten, Vorbereitungszeit 5:00. Das Briefing gehört zur Missionsdatei und wird im Missionsplaner geschrieben.
- **Missionsende (10):** Ergebnis in Worten (Stellung gehalten, Mit Verlusten), Kennzahlen (Zeit, Wellen, Verluste), Ziele als Pflicht und Zusatz, Squad mit Zustand jeder Figur. Nachbesprechung (Verlauf auf der Karte), Nochmals, Hauptmenü. Bei Niederlage Titel «Stellung verloren», gleiche Struktur.
- **Pause (11):** Weiter, Einstellungen, Briefing ansehen, Neustart, Mission beenden (amber, fragt nach). Im Mehrspieler hält nur der Host die Zeit an, für die anderen läuft das Spiel mit Hinweis weiter.
- **Einstellungen (11):** Reiter Steuerung, Anzeige, Ton, Hilfen, Spiel. Steuerung: Blickempfindlichkeit, Zielfernrohr-Empfindlichkeit, Gyro-Zielen im Anschlag, Stick-Totzone, Y umkehren, Linkshänder (Layout spiegeln), HUD-Layout anpassen.
- **HUD-Layout-Editor (11):** Alle Knöpfe verschiebbar (gestrichelt), Raster, Mindestabstand 12 pt erzwungen, globale Grösse und Deckkraft, Zurücksetzen auf Standard.
- **Ausrüstung (12):** Squad-Liste links, Waffe mit Teilen (Aufsatz, Magazin, Mündung, Griff) in der Mitte, Munition und Wurfmittel mit Plus/Minus rechts, Gewichtsbalken. Rolle bestimmt die Vorgabe, «Standard» stellt sie wieder her.
- **Waffenwechsel im Spiel (12):** Overlay wie das Befehlsrad, Welt läuft weiter, Wurfmittel als eigene Einträge mit Stückzahl, aktive Waffe rosa umrandet, leere ausgegraut, schliesst nach 4 s.

Die Zahlen und Teile in den Mockups (Gewichte, Magazingrössen, Zeiten, Lobby-Code-Format) sind Platzhalter.

## Controller und Maus (Vorschlag)
- Controller: L-Stick Bewegen, R-Stick Blick, RT Feuer, LT Anschlag, A Springen, B Haltung runter (halten = Rad), X Nachladen, Y Karte, LB Befehlsrad.
- Maus/Tastatur: WASD, Maus, LMT Feuer, RMT Anschlag, C Knien, Z Liegen, R Nachladen, M Karte, Q Befehlsrad, Leertaste Springen.

## Offen
1. Zielhilfe für Touch: Gyro-Feinzielen oder Aim Assist, wie stark? Entscheid nach dem iPad-Technik-Test. Im Einstellungs-Mockup als Gyro-Schieber vorgesehen, im HUD (Board 03) noch nicht eingezeichnet.
2. Befehlsrad im Gefecht: genügt es, oder braucht es feste Tasten für Halt und Zu mir?
3. Kartenstil: Quelle (Kacheln oder selbst gerendert), Lizenz, Umgang mit echten Ortsnamen und LV95-Gitter.
4. Linkshänder: Spiegelung als Schalter und im HUD-Layout-Editor vorgesehen, genaue Regeln (Karte, Squad-Reihe) offen.
5. Squad-Reihe: immer sichtbar oder nur bei Berührung/Funkmeldung?
6. Schriftgrössen und Tastengrössen auf dem echten Gerät prüfen (Mockup 44 pt Minimum).
7. Mehrspieler: Plätze in einem gemeinsamen Squad oder jeder sein eigenes Squad? Im Lobby-Mockup als Plätze in einem Squad gezeichnet, im Konzept offen.
8. Ausrüstung: welche Waffenteile, Gewichtsgrenzen und Wurfmittel es gibt, ist inhaltlich nicht entschieden.
9. Pause im Mehrspieler: Verhalten (Host hält an, andere laufen weiter) ist ein Vorschlag.
10. Noch nicht entworfen: Missionsplaner-Oberfläche als eigener Screen, Ladebildschirm, Spielersuche/Serverliste, Tutorial.
11. Blüte: Form nach dem Eindruck am Bildschirm nachschärfen (handgezeichneter?), Blüte noch in HUD, Taktikkarte und Squad-Chips einsetzen.

## Umsetzung (Vorschlag, UMG in UE5)
1. HUD-Widget Variante B mit Stick, Blickfläche und Tasten über Enhanced Input (Touch Interface).
2. Wiederverwendbares Knopf-Widget (Grösse, Icon, Zustand) nach Board 06, Icons als Textur-Atlas oder Font.
3. Squad-Reihe und Kompass als eigene Widgets.
4. Karte als eigenes Widget (Draufsicht im swisstopo-Stil), Befehlspanel dazu. Briefing und Missionsende nutzen dieselbe Karte.
5. Befehlsrad als Radial-Widget, Waffenwechsel darauf aufbauen.
6. Menü-Widgets (Hauptmenü, Lobby, Pause, Einstellungen, Ausrüstung) aus gemeinsamen Bausteinen: Menüknopf, Panel, Schieber, Schalter, Zeile.
7. HUD-Layout-Editor: Positionen pro Knopf als Nutzerdaten speichern (SaveGame), Standardlayout als Vorgabe.
8. Blüte als Vektor exportieren (SVG) und als Textur in 512 und 1024 px sowie als Linien-Icon im Atlas; Logo im Hauptmenü, App-Symbol für iOS.
