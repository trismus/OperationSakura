# Fahrzeuge: Eagle und Pinzgauer (Stand 22.11.2026, 2. Runde)

Auftrag von Christian (22.11.):
- Ein Fahrzeug für 4 Personen, bei dem die drei Mitfahrer hinausschiessen können (Mowag Eagle). Es soll im Missionsplaner auswählbar sein.
- Als zweites Fahrzeug den Steyr-Puch Pinzgauer 712 M 6×6:
  - Nur der Beifahrer schiesst, der Rest sitzt hinten.
  - Sitzt der Teamleiter drin, setzt er das Ziel über die Karte, und der Fahrer fährt hin.
- Gewünschtes Aussehen: Pinzgauer der Schweizer Armee, Nato-Oliv (Vorlage Autocult-Modell AC90284).

2. Runde (22.11. abends):
- Beim Aussteigen fiel Christian durch den Boden.
- Die Steuerung soll wie in PUBG sein, auf dem Mac und auf dem iPad.
- Beide Modelle sollen viel detailreicher werden, innen wie aussen. Kritik: «Pinzgauer sieht aus wie ein Lastwagen, der Eagle könnte von Lego kommen.»

## Die beiden Typen

| | Eagle (Mowag Eagle IV, frei nachgebaut) | Pinzgauer 712 M 6×6 |
|---|---|---|
| Plätze | 4 | 12 |
| Wer schiesst | Beifahrer (rechtes Fenster), hinten links (linkes Fenster), Dachluke (rundum) | nur Beifahrer (rechtes Fenster) |
| Schutz | gepanzert, nur der Mann in der Luke kann getroffen werden | Insassen unter der Plane sind (noch) geschützt, siehe offen |
| Masse (Kollision) | 5,44 × 2,12 m, 4 Räder Ø 1,06 m | 5,36 × 1,80 m, 6 Räder Ø 0,80 m |
| Höchsttempo | 90 km/h, rückwärts 23 km/h | 83 km/h |
| Watttiefe | 80 cm | 70 cm |

- Farbe:
  - Regierung: Armee-Oliv.
  - Rebellen: dasselbe Fahrzeug, erdbraun überstrichen (Materialparameter «Farbe», `SakuraVehicle.cpp`).
- Die Schussfelder sind ±75° um die Seite, die Höhe ist begrenzt. Die Dachluke deckt rundum −35° bis +75° ab.
  - Ausserhalb des Feldes schiesst die Figur nicht. Das HUD zeigt dann «KEIN SCHUSSFELD».
  - Aus dem fahrenden Fahrzeug (> 7 km/h) ist die Streuung 2,2-mal so gross.

## Modelle (2. Runde, Blender)

Beide mit der Bibliothek `fz_lib.py` gebaut: Fasen, glatte Schattierung mit harten Kanten über 32°, echte Fensteröffnungen mit Laibung.

- **Eagle IV** (`346_blender_eagle_detail.py`, 30 600 Dreiecke, Rad 2 800):
  - Aussen: V-Wanne, kantige Kotflügel, Motorhaube mit Lüftern, Kühlergitter, eckige Scheinwerfer mit Schutzgittern, Stossstange mit Seilwinde und Schäkeln.
  - Kabine: Wände 4,5 cm, versenkte Scheiben mit Gummirahmen, Wischer, Dach mit achteckigem Lukenring und offenem Deckel, Nebelwerfer, Antennen, Türfugen, Scharniere, Griffe, Spiegel.
  - Heck: Reserverad auf Schwenkträger, Kanister, Leuchtenschutz.
  - Innen: Armaturenbrett mit Instrumenten, Lenkrad, Pedale, 3 Sitze, Konsole mit Funk, Lukenpodest, Munitionskisten, Feuerlöscher, Haltegriffe.
- **Pinzgauer 712 M 6×6** (`347_blender_pinzgauer_detail.py`, 31 800 Dreiecke, Rad 2 400):
  - Aussen: Stahlwanne mit Sicken, Radausschnitte mit Gummirand (hinten ein langer über beiden Achsen), schräge Front mit Rundscheinwerfern, Lufteinlass und liegendem Reserverad, Rohrstossstange, Abschleppösen.
  - Aufrechte Frontscheibe im Rahmen, klappbar, mit Wischern und Spiegeln.
  - Durchgehende Plane über Kabine und Ladefläche: Seitenfenster, Durchhang zwischen den Spriegeln, hinten hochgerollt mit Riemen, Spannösen am Gürtel.
  - Pionierwerkzeug und Kanister an den Bordwänden. Heckklappe mit Ketten, Leuchten, Tritt, Anhängerkupplung.
  - Unten: Zentralrohrrahmen, Pendelachsen mit Portalgetrieben.
  - Innen: 2 Kabinensitze, Blech-Armaturenbrett, flaches Lenkrad, Motorabdeckung mit Schalthebeln, Funkgerät, Bügel. Hinten zwei Längsbänke mit Lattenlehnen, Bodenrippen, Spriegel, Ladung.
- Vorschau-Renderings: `export/assets/fahrzeuge/vorschau/` (`eagle_bogen.jpg`, `pinz_bogen.jpg`) mit `fz_vorschau.py`.
- Sitz- und Augenpositionen im Code an die neuen Modelle angepasst (Eagle vorne x −5 cm, Pinzgauer Augen 186 cm).

## Bedienung (PUBG-artig, 2. Runde)

| Mac | iPad | Wirkung |
|---|---|---|
| F (oder B) | Knopf EINSTEIGEN / AUSSTEIGEN | ein- und aussteigen. Freier Fahrersitz zuerst. F ohne Fahrzeug in der Nähe bleibt der Befehl «Folgen». |
| W/S, A/D | LINKS/RECHTS unten links, GAS/BREMSE rechts | Gas/Bremse, Lenkung (nur Fahrer) |
| Leertaste | – | Handbremse (starkes Bremsen, Heck dreht ein = Driften) |
| Shift | BOOST | Boost: schneller beschleunigen, Höchsttempo +12 % |
| linke Maustaste (Fahrer) | HUPE | hupen (`S_Hupe`, für alle hörbar) |
| Strg+1 … Strg+9 | Sitzknöpfe oben | direkt auf Sitz n wechseln (KI-Kamerad dort wird getauscht) |
| N | AUSSTEIGEN halten | nächster Sitz |
| rechte Maustaste (Mitfahrer) | Zielen, dann Feuer | Mitfahrer schiessen nur beim Zielen aus dem Fenster |
| Karte M / G «Dorthin» / H «Halt» | Karte | Sitzt der Spieler nicht am Steuer, fährt der KI-Fahrer zum Punkt. |
| V | – | Ansicht umschalten |

- Beim Einsteigen schaltet die Kamera automatisch in die Aussenansicht hinter dem Fahrzeug (wie PUBG), beim Aussteigen zurück in die vorherige Ansicht.
- HUD: Typ, Sitz, Tempo, «BOOST», «HANDBREMSE», «RMT: AUS DEM FENSTER ZIELEN».
- Touch: Im Fahrzeug ist der Laufstick ausgeblendet.

## Aussteigen (Fehler «durch den Boden fallen», behoben)

- Ursache vermutlich: Die Kapsel wurde beim Aussteigen im Kollisionskasten des Fahrzeugs wieder aktiv und aus ihm nach unten herausgedrückt (besonders als Client/PIE).
- Lösung in `ApplySeatState`:
  1. Abhängen.
  2. Der Server berechnet den Ausstiegspunkt (`ExitLocation`, repliziert), alle setzen die Figur dorthin.
  3. Die Kapsel ignoriert das eigene Fahrzeug, erst danach wird die Kollision wieder eingeschaltet.
  4. Bewegung stoppen, Gehmodus.
- Schutz `UpdateExitGuard` (2,5 s): Fällt die Figur mehr als 2,5 m unter den Ausstiegspunkt, wird sie zurückgesetzt.

## KI

- **Teamleiter steigt ein:** Kameraden mit Auftrag «Folgen» im Umkreis von 60 m steigen zu.
  - Wer keinen Platz hat, nimmt ein anderes Fahrzeug des Teams im Umkreis von 80 m.
  - Der Erste dort setzt sich ans Steuer. Dieses Fahrzeug folgt dem Teamleiter 14 m dahinter und wartet, wenn er steht.
- **Teamleiter steigt aus:** Alle im selben Fahrzeug steigen aus. Kameraden in anderen Fahrzeugen sitzen neben ihm ab, sobald sie stehen (bis 35 m).
- **Fahrer fehlt** (Spieler wechselt nach hinten, Fahrer gefallen): Ein KI-Kamerad rutscht nach 2 s ans Steuer.
- **KI-Squad mit Fahrzeug:**
  - Fährt die Wegpunkte ab, die Kolonne mit 4 s Abstand.
  - Schiesst unterwegs aus den erlaubten Sitzen.
  - Sitzt am letzten Wegpunkt ab und macht dann wie gewohnt weiter (halten bzw. angreifen).
  - Ohne Wegpunkte: «hält» bleibt im Fahrzeug, «greift an» lässt die Fahrzeuge stehen und geht zu Fuss.
- **Fahren:**
  - Etwa 65 km/h, langsamer in Kurven und vor dem Ziel.
  - Hindernisse umfährt die KI seitlich. Hinter einem anderen Fahrzeug oder einer Figur wartet sie.
  - Steckt sie fest, setzt sie zurück. Nach 5 Mal sitzt die Besatzung ab.
  - Kommt die KI nicht näher ans Ziel (8 s, < 30 m), gilt es als erreicht.
- **Gegner** sehen nur den Mann in der Dachluke. Verdeckte Insassen werden nicht anvisiert.
- **Gefallene** liegen neben dem Fahrzeug.

## Missionsplaner und Missionsdatei

- **Im Planer** wählt man je Squad unter «Fahrzeug»:
  - den Typ (Eagle · 4 Plätze / Pinzgauer · 12 Plätze),
  - die Anzahl (keins, 1–3; beim Spieler-Squad 1–2),
  - ob die Leute drin sitzen oder die Fahrzeuge daneben stehen.
- Höchstens 8 Fahrzeuge pro Mission.
- Auf der Planerkarte hängt am Squad «· 1 Pinzgauer» mit kleinen Fahrzeugsymbolen. Die Taktikkarte zeigt die Fahrzeuge der eigenen Seite mit Fahrtziel.
- JSON pro Squad: `"fahrzeuge": 1, "aufgesessen": true, "fahrzeugtyp": "eagle" | "pinzgauer"`.
- Die Mitglieder werden in Reihenfolge verteilt: Mitglied 1 ist Fahrer von Fahrzeug 1 usw. Wer keinen Platz hat, geht zu Fuss.

## Getestet (im Spiel, Brückenkopf, Log und Fotos)

1. Runde:
- **Eagle, Spieler fährt:** auf der Rottenschwilerstrasse bis 66 km/h. Prall gegen einen Baum, das Fahrzeug bleibt stehen.
- **Eagle, KI-Squad:** 3 Wegpunkte auf 300 m mit bis 59 km/h abgefahren, dabei mit den Fenstersitzen auf den Spieler geschossen und getroffen. Am Ende abgesessen, 4 Mann halten.
- **Eagle, stehend gegen 6 Gegner:** Der Scharfschütze in der Luke trifft. Er wird selbst getroffen, fällt und liegt neben dem Fahrzeug. Die verdeckten Insassen bleiben unverletzt.
- **Einsteigen:** Der Teamleiter steigt in Eagle 2, drei Kameraden steigen zu, zwei nehmen Eagle 1 und warten neben ihm.
- **Pinzgauer:** 6 Mann aufgesessen. Der Spieler wechselt nach hinten, Nadel übernimmt das Steuer. Mit dem Kartenbefehl auf 136 m fährt er bis 54 km/h und hält am Ziel.

2. Runde (Option `?FotoAussteigen=s`, Höhe 0,2/1/3/6 s danach im Log):
- Eagle stehend, Eagle aus voller Fahrt, Pinzgauer Fahrer, Pinzgauer Ladefläche: Die Figur steht jedes Mal auf dem Boden im Gehmodus, die Höhe bleibt über 6 s gleich.
- Neue Modelle im Spiel fotografiert (aussen, Fahrt, Aussenkamera im Fahrzeug).
- Nicht per Foto geprüft: Handbremse, Boost, Hupe, Strg+Zahl (gebaut, aber nur im Code).

## Technik

- **`ASakuraVehicle`:** eigenes Fahrmodell ohne Chaos-Vehicle.
  - Fahrrad-Lenkung, Räder tasten den Boden ab (Höhe, Neigung).
  - Der Kollisionskasten stösst an Häuser, Bäume und Figuren. Ab 16 km/h wird überfahren.
  - Tiefes Wasser wirkt wie eine Wand.
  - Server-autoritativ, Bewegung repliziert.
  - `SetDriveInput(Vor, Rechts, Flags)`: Bit 1 Handbremse (Verzögerung 950, Gieren ×1,6), Bit 2 Boost (Beschleunigung ×1,7). `ChangeSeat(C, Sitz)`.
- **Typdaten:** `FSakuraVehicleSpec` (`SpecOf(Typ)`): Masse, Räder, Sitze, Meshes, Motor-Tonhöhe.
- **`ASakuraCharacter`:**
  - `SitIn` / `LeaveVehicle(ExitLoc)` / `UseVehicle` / `NextSeat` / `SwitchToSeat` / `DriveInput` / `SetBoost` / `Horn` / `CanFireFrom`.
  - Sitzend hängt die Figur am Fahrzeug, Bewegung aus, Kapsel ohne Kollision. Ausnahme Luke: nur der Kanal Weapon trifft sie.
- **`ASakuraPlayerController::InteractKey`:** F = Fahrzeug, sonst Befehl «Folgen».
- **`ASakuraAIController`:** `TickSeated` (Ziel im Schussfeld, schiessen) und `RunBoarding` (zur Tür gehen, einsteigen).
- **Tasten in `DefaultInput.ini`:** `UseVehicle = B`, `NextSeat = N`, `Handbrake = Leertaste`, `Seat1..Seat9 = Strg+1..9`.
- **Klänge:** `S_Motor_Eagle` (2-s-Schleife, Tonhöhe nach Tempo), `S_Hupe` (`345_hupe_erzeugen.py`), beide selbst erzeugt.

### Skripte

| Skript | Inhalt |
|---|---|
| `fz_lib.py` | Bausteine (Klotz, Kiste, Rohr, Torus, Wand mit Fenstern …), Rad, Zusammenfügen, FBX-Export |
| `fz_vorschau.py` | Workbench-Vorschau mit Rädern |
| `346_blender_eagle_detail.py`, `347_blender_pinzgauer_detail.py` | detaillierte Modelle (ersetzen `340`/`344`) |
| `341_motor_erzeugen.py`, `345_hupe_erzeugen.py` | Klänge |
| `342_eagle_import.py` | Import beider Fahrzeuge und der Klänge, Materialien `M_FZ_*` / `M_PZ_*` (Metall metallisch, Anzeigen und Licht leuchtend, Glas durchsichtig) |
| `fz_runde.sh` | Editor schliessen, bauen, importieren |

Testmissionen in `Saved/Missionen`: `bk_test_eagle_fahren`, `bk_test_eagle_ki`, `bk_test_eagle_schiessen`, `bk_test_eagle_einsteigen`, `bk_test_pinz`, `bk_test_pinz_schiessen`.

Foto-Optionen:
- `?FotoAussen=1` Aussenansicht
- `?FotoEinsteigen=1` ein-/aussteigen
- `?FotoAussteigen=s` nach s Sekunden aussteigen, Höhe protokollieren
- `?FotoSitz=n` n-mal Sitz wechseln
- `?FotoZiel=x,y` Kartenbefehl
- `?FotoLenk=` Lenkung bei `FotoLauf`
- `?FotoOhneFahrzeug=1` Fahrzeug-Meshes ausblenden

Sicherung vor dem Umbau: `_sicherung/Source_2026-11-22_vor_Eagle`.

## Lehren

- **Re-Import scheitert:** Hält eine C++-Klasse ein Asset per `ConstructorHelpers` fest, bricht der Re-Import im Commandlet ab (`Assertion !IsRooted`). Die Meshes werden darum erst zur Laufzeit geladen.
- **Ausgabe ohne Wartezeit übertragen:** Datei in den Ausgabeordner schreiben und sofort auf den Mac übertragen kann die alte Fassung übertragen. Darum kurz warten und die md5-Summen vergleichen.
- **Editor offen während des Baus:** UBT baut dann `…-0001.dylib`, und die Testläufe laden weiter die alte Bibliothek.
- **Blender-Skripte** in einem frischen Namensraum ausführen (`exec(..., {'__name__':'__main__'})`), sonst stören Variablen aus früheren Läufen.
- **Offene Flächen** (Kabine, Plane) ohne Normalen-Neuberechnung bauen (`recalc=False`), sonst entstehen Schattierungsstreifen.
- **Foto-Hooks im GameMode laufen zweimal:** Ein zeitversetzter Test-Befehl kann deshalb doppelt auslösen (im Test stieg die Figur nach dem Aussteigen wieder ein). Kein Spielfehler.

## Offen

- Keine Sitz-Animation: Verdeckte Insassen sind unsichtbar, der Mann in der Luke steht in der Idle-Pose.
- Fahrzeuge sind unzerstörbar. Panzerabwehr gibt es noch nicht.
- Die Pinzgauer-Plane hält Kugeln ab. Realistisch wäre, dass man die Leute hinten treffen kann.
- Die KI folgt keinen Strassen, sie fährt gerade auf die Wegpunkte zu. Wegpunkte deshalb auf Strassen setzen.
- Mehrspieler und iPad sind nicht geprüft.
- Eagle: leichte Schattierungsstreifen am hinteren oberen Seitenblech.
