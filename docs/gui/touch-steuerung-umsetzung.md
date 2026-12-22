# Touch-Steuerung fürs iPad: Umsetzung (21.11.2026, Layout neu 01.12.2026)

Erste Fassung der Steuerung nach `ipad-steuerung-und-gui` (HUD Variante B, Knopfsprache «Zifferblatt»). Reines Slate in C++, wie das übrige GUI. Auf dem Mac mit der Maus getestet, **auf dem iPad noch nicht**.

> **Stand 04.12.2026:** Icons statt Beschriftung, zwei Waffenfelder wie PUBG, Inventar (Rucksack, AUFNEHMEN), Stick-Fehler behoben und Dauersprint. Details in `hud-icons-inventar-stick`. Die Tabelle unten gilt weiter für die Orte der Knöpfe; das Waffenfeld ist jetzt zweigeteilt (Tipp = diese Waffe, nicht mehr «nächste Waffe»).

> **Stand 01.12.2026:** Christian will die Anordnung der Knöpfe wie bei PUBG Mobile. Das Layout zu Fuss ist darum neu (siehe nächster Abschnitt). Die Tabelle «Bedienung» unten beschreibt die erste Fassung und gilt nur noch für Blick, Karte, Pause und Ein-/Ausschalten.

## Layout zu Fuss ab 01.12.2026 (Aufbau nach PUBG Mobile)

Masse in Punkten bei 1180 × 820, an den Bildrändern verankert. Knopfsprache und Farben bleiben die von Sakura (keine PUBG-Grafiken; eigene Icons seit 04.12.2026).

| Element | Ort | Wirkung |
|---|---|---|
| FEUER links | links, halbe Höhe (118, S.Y−401), r 76 | Schiessen, auch aus der Hüfte |
| Stick | links unten, schwebend | Setzt sich unter den Finger (Feld x < 480, y > S.Y−360). Ruheplatz (267, S.Y−190), r 64. Weit nach vorn = Sprint, bis zum Schloss und loslassen = Dauersprint |
| Rucksack | unten links (126, S.Y−56) | Inventar |
| SICHT (EGO/AUSSEN) | unten links (334, S.Y−93) | Wie Taste V |
| Waffenfelder | unten Mitte, zwei nebeneinander, Pistolen klein darüber | Patronen und Silhouette. Tipp = diese Waffe |
| Feuerart (EINZEL/STOSS/SERIE) | über dem aktiven Waffenfeld | Nur wenn die Waffe mehrere Feuerarten hat |
| GRANATE | unten (S.X−381, S.Y−49) | Schnellwurf |
| FEUER rechts | rechts unten (S.X−191, S.Y−173), r 72 | **Immer da** (früher nur im Anschlag). Der Finger führt auch den Blick |
| ANSCHLAG | über dem Feuer rechts (S.X−80, S.Y−327) | Schalter |
| Visier + / − | über dem Anschlag | Nur bei Waffen mit Visier oder Distanz |
| LADEN | links vom Feuer (S.X−312, S.Y−255) | Nachladen |
| KLETTERN | rechts vom Feuer (S.X−60, S.Y−170) | Immer da, grün, wenn Klettern möglich ist (Platz von «Springen» bei PUBG) |
| KNIEN, LIEGEN | unten rechts | Schalter, nochmals tippen = stehen |
| TÜR, EINSTEIGEN, SQUAD AUF, AUFNEHMEN | rechts der Mitte, als Pillen | Nur bei Bedarf |
| BEFEHL, WECHSEL | oben, links der Waffenanzeige (S.X−296, 193 / 268) | Befehl: Tippen = Dorthin, Halten = Zu mir. Wechsel: nächste Figur |
| KARTE, PAUSE | oben rechts | wie bisher |

- Der Knopf HALTUNG (tiefer/höher) ist zu Fuss ersetzt durch KNIEN und LIEGEN.
- Im Fahrzeug gilt weiter das Layout Lenken links, Gas/Bremse rechts. Neu: GAS oder BREMSE halten und seitlich ziehen lenkt (60 pt = voller Einschlag), und der Finger kann von LINKS nach RECHTS gleiten. SICHT liegt im Fahrzeug unter KARTE.
- HUD: Die Funk-Untertitel stehen bei Touch höher (130 pt Abstand unten), damit sie das Waffenfeld nicht verdecken.
- Code: `FButton::HalfW` für breite Knöpfe (Pillen), `HitButton()`, `InStickZone()`, `StickOrigin` für den schwebenden Stick, Tasten `FireL`, `View`, `Crouch`, `Prone`, `FireMode`, `Bag`, `Loot`.
- Sicherungen: `_sicherung/Source_2026-12-01_vor_Touch_FeuerLinks_Fahren`, `…_vor_Touch_Sicht`, `…_vor_Touch_PUBG_Layout`, `Source_2026-12-04_vor_HUD_Icons_Inventar`.
- Kompiliert 04.12.2026 (Mac). Auf dem iPad noch nicht geprüft.

## Bedienung (erste Fassung, 21.11.)

| Element | Wo | Wirkung |
|---|---|---|
| Stick | links unten | Gehen und Laufen, stufenlos. Weit nach vorn drücken = Sprint (Marke über dem Stick) |
| Blickfläche | überall sonst | Ziehen = umsehen. Im Anschlag und im Zielfernrohr feiner |
| Haltung | rechts neben dem Stick, oben | Tippen = tiefer, Halten (0.4 s) = höher. Zeigt STEHEN, KNIEN, LIEGEN |
| Befehl | rechts neben dem Stick, unten | Tippen = Dorthin (wohin man schaut), Halten = Zu mir. Übergang, bis das Befehlsrad gebaut ist |
| Anschlag | rechts unten | Schalter |
| Feuer | rechts unten, gross | Erscheint nur im Anschlag (wie im Mockup). Der Finger auf dem Knopf führt auch den Blick |
| Wechsel | rechts, Mitte | Nächste Figur des Squads |
| Karte | oben rechts | Tablet öffnen. Schliessen mit «Tablet wegstecken» |
| Pause | oben rechts | Pausenmenü |

- Mehrere Finger gleichzeitig (z. B. Stick und Blick).
- Nach 4 s ohne Eingabe blenden die Knöpfe auf 45 % ab (Mockup: 30 %, das war auf hellem Himmel zu schwach), der Stick nie unter 60 %.
- Ist Karte, Planer, Menü oder Pause offen, ist die Steuerung ausgeblendet. Beim Inventar bleibt sie sichtbar (linke Bildhälfte bedienbar).
- Gehaltene Finger werden erst nach 1,5 s ohne Bild verworfen (früher 0,25 s, das liess auf dem iPad bei Rucklern den Stick los).

## Ein- und Ausschalten

- iPad (iOS, Android): immer an.
- Mac: Taste **T** schaltet um. Dann bleibt der Mauszeiger sichtbar und Stick und Knöpfe lassen sich mit der Maus bedienen. Die Tastatur geht weiter. Die Wahl wird gespeichert (`[Sakura] TouchSteuerung` in GameUserSettings.ini).
- Mit der Maus geht nur ein «Finger» aufs Mal, Stick und Blick gleichzeitig lässt sich so nicht prüfen.

## Code

- `SakuraTouch.h/.cpp`: `SSakuraTouch` (ein Blatt-Widget, zeichnet selbst, verarbeitet Touch und Maus, je Finger ein Eintrag). Masse in Mockup-Punkten, an den Bildrändern verankert. Positionen in `Layout()`, Stick in `StickCenter()`.
- `SakuraPlayerController`: `bTouchUI`, `ToggleTouchUI()`, `ApplyGameInput()` (ersetzt die verstreuten `SetInputMode(GameOnly)`), Fläche wird in `BeginPlay` auf Ebene 6 eingehängt (über dem HUD, unter Inventar 30, Tablet 40, Planer 50, Menü 60).
- `SakuraCharacter` und Controller: `friend class SSakuraTouch`, die Steuerung ruft dieselben Funktionen wie Tastatur und Maus. Der Blick wird direkt als Drehung gesetzt (0.22° je Punkt Fingerweg).
- `DefaultInput.ini`: `ToggleTouch` = T, `Inventory` = I; `DefaultTouchInterface=None`, damit Unreals Standard-Sticks nicht zusätzlich erscheinen.
- Die Tastenhilfe unten links im HUD ist ausgeblendet, solange die Touch-Steuerung an ist.
- Sicherung vorher: `_sicherung/Source_2026-11-21_vor_Touch`.

## Getestet (Mac, Maus)

Stick bewegt die Figur, Sprint schaltet, Blick in alle Richtungen richtig herum, Anschlag schaltet und zeigt den Feuerknopf, Haltung tiefer, Karte auf und zu, Pause und Weiter, T aus und ein. 04.12.2026: Icons, Waffenfelder und Inventar auf Bildschirmfotos geprüft.

## Nicht getestet oder offen

- iPad selbst: Mehrfinger-Bedienung, Knopfgrössen, Blickempfindlichkeit, Stick nach den Korrekturen vom 04.12., Dauersprint.
- Fehlt gegenüber dem Mockup: Befehlsrad, Teamwechsel per Doppeltipp auf den Squad-Chip, Squad-Chips antippen, Gyro-Zielen, Linkshänder-Spiegelung, HUD-Layout-Editor, Haptik.
- Der Missionsplaner ist auf dem iPad nur über Menü und Pause erreichbar, im Spiel gibt es dafür keinen Knopf.
