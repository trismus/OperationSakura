# Karte 2 «Brückenkopf» (Stand 21.11.2026, spät)

Zweite Karte für Operation Sakura, gleichzeitig Testkarte für den Missionsplaner. Liegt im bestehenden Raster (`gelaende-pipeline`), also ohne neuen Download. Gegenstück zum Geisshof: Karte 1 hat Fluss und Moor auf 1 km², Karte 2 hat Flussschleife, Brücke, Siedlung am Hang und einen Berg auf 9 km².

## Ausschnitt
- Kacheln: Spalten 1–9, Zeilen 0–3 des 13×7-Rasters, also 9×4 = 36 Kacheln à 500 m.
- LV95: NW E 2'668'000 / N 1'242'500, SO E 2'672'500 / N 1'240'500. Grösse 4,5 × 2 km (9 km²), Seitenverhältnis 2,25 : 1 (nicht quadratisch, wichtig für den Planer).
- Höhen 377–559 m. Der Berg links steigt von der Ebene (ca. 380 m) auf rund 497 m, der Gipfelbereich liegt in Spalte 1.
- Inhalt: Reuss-Schleife unten, Reuss-Brücke (ca. E 2'670'660 / N 1'241'337, UE ca. x −9000 / y 91300), Rottenschwiler Moos oben links (überlappt mit dem unteren Teil des Geisshof-Blocks), Siedlung und Waldhang rechts.
- Entscheide: Name «Brückenkopf» (fiktiv). Gelände, Wasser (mit Flussbett), Vegetation, Brücken, Strassen/Wege (ganze Karte) und die Gebäude an der Brücke stehen seit 21.11. Die übrigen Häuser kommen später.

## Stand der Umsetzung
- Level `/Game/Brueckenkopf` (leeres Level ohne World Partition), Landscape `Landscape_Brueckenkopf`: 4537 × 2017 Samples, 72 × 32 Komponenten (2304), Sektion 63 Quads, 1×1 Subsection, Skala 99,20635 / 99,20635 / 78,125, Position = NW-Ecke (−275000 / −25000 / 0). Höhen per Line-Trace geprüft (unter 0,5 cm Abweichung).
- **Gewässermaske korrigiert (21.11.):** Die swisstopo-Gewässerdaten hatten unter der Reuss-Brücke und im grossen Becken daneben KEIN Wasser eingezeichnet (Brücke verdeckt es), obwohl das Höhenmodell dort flach auf Spiegelhöhe (380,0 m) liegt. `274_bk_wasser_fix.py` ergänzt die Maske: je Wasserfläche wird zusammenhängendes flaches Terrain (±0,3–0,45 m um den eigenen Spiegel, bis 120 m entfernt) als Wasser aufgenommen, ABER nur wo es NICHT als Aue/Nasswald/Moor klassifiziert ist UND im Luftbild dunkel (Helligkeit < 95). Zusätzlich werden kleine Löcher (< 500 px, z. B. Brückenpfeiler-Reste) gefüllt, echte Inseln (> 500 px) bleiben. Das Skript geht immer von `layer_wasser_orig.png` aus (idempotent).
- **Flussbett:** `heightmap_bett_4537x2017.png`, per Dialog neu importiert, `268_bk_landscape_bett.py` für Position + Luftbild-Material. Bett je Wasserfläche per smoothstep vom Ufer bis max. (Reuss 2,6 m, andere 1,2 m) bei 12 bzw. 6 m Abstand; Ufer bis 3 m zum Wasser hin abgesenkt. Reuss-Brücke: Bett durchgehend auf ~377,4 m (2,7 m Wassertiefe).
- **Buckel/Hubel unter der Brücke behoben (21.11.):** (1) Brückenlinie als dünne Nicht-Wasser-Linie → Uferdistanz in `270_bk_flussbett.py` auf einer `binary_closing(W, 14 Iterationen)`-Maske berechnen. (2) 5×5-px-Loch (Brückenpfeiler) → kleine Löcher in `274` füllen. Ergebnis: Flussmitte durchgehend tief, kein Schilf mit >10 m Uferabstand.
- Material `M_BrueckenkopfVorschau`: Luftbild 8192 × 4096 (nur Entwicklungsansicht, UV aus Weltposition), keine echten Layer. Die gemalten Brücken sind aus dem Luftbild retuschiert (`282_luftbild_reimport.py`).
- **Wasser:** Actor `Wasser_Brueckenkopf` mit Mesh `SM_BK_Wasser` (53'236 Dreiecke; das ältere `SM_Wasser_Brueckenkopf` wird nicht mehr benutzt), Material `M_Wasser`, Kollisionsprofil «Wasser». Reuss-Spiegel 380,02 m. **Die Dreiecke müssen nach oben zeigen** — bis 21.11. abends zeigten sie nach unten, das Wasser wurde im Spiel nie erkannt (siehe `strassen-gebaeude-brueckenkopf`).
- **Brücken:** Fachwerkbrücke und Fussgängersteg mit massiven Rampen ans Ufer, begehbar für Spieler und KI, siehe `bruecken-brueckenkopf`.
- **Strassen/Wege und Gebäude an der Brücke** (ARA, Hof Aufeld, Hof Nord, erste Häuser Rottenschwil): siehe `strassen-gebaeude-brueckenkopf`.
- **Himmel/Licht/Wetter — einheitlich mit Geisshof (21.11.):** Statische Hülle im Level wie im Geisshof (Wolkenkuppel `WolkenKuppel`, Radius 6 km; Höhennebel `Nebel`; Sonne; SkyLight) — `271_bk_himmel.py`. Zur Laufzeit spawnt der GameMode `ASakuraSky` und ruft `Apply(Zeit, Wetter)` aus dem `umgebung`-Feld der Mission auf — dieselbe Pipeline wie beim Geisshof. `brueckenkopf_halten` nutzt `morgen` + `nebel` wie `geisshof_halten`. Sonne auf Movable (`292_sonne_movable.py`). Die Nebelbänke folgen noch der Flusslinie `SakuraFlussGeisshof.inl`.
- **WICHTIG, Wolkenkuppel ohne Kollision (21.11.):** Die Kuppel stand auf Kollisionsprofil `BlockAll` — die ganze Karte lag in einer massiven Kugel. Folgen: Figuren steckten fest (nicht manövrierfähig), «Kein freier Platz gefunden», die Hälfte der Figuren wurde weit ausserhalb der Karte abgesetzt und fiel ins Leere. Behoben mit `295_kuppel_ohne_kollision.py` (Profil `NoCollision`); `271_bk_himmel.py` setzt jetzt das Profil.
- Assets in `/Game/Sakura/World/Brueckenkopf/`.
- **Vegetation:** ~7'620 Bäume, ~17'000 Büsche, ~24'600 Schilf, Actors `Welt_Baeume_A/B/C`, `Welt_Buesche`, `Welt_Schilf`. Stellschrauben oben in `260_bk_vegetation.py`. An den neuen Gebäuden freigestellt (`324`).

## Planungskarte
- Briefing, Planer und Tablet zeigen die swisstopo-Landeskarte 1:25'000 mit einem Ausschnitt um das Missionsgebiet; Level-Wechsel aus dem `karte`-Feld. Details in `karten-register-landeskarte`.

## Waten und Wassertiefe (Code, 21.11.)
- `SakuraCharacter`: `WaterDepth`, `WaterDeepCm` (130 cm), `WaterDeepSpeedFactor` (0,18). Tempo sinkt mit der Tiefe von `WaterSpeedFactor` (0,45) auf `WaterDeepSpeedFactor`. HUD: «ZU TIEF» ab `WaterDepth > WaterDeepCm`. Schwimmen gibt es nicht. Sicherung `_sicherung/Source_2026-11-21_vor_Wassertiefe`.
- Gemessen nach dem Wasser-Fix: am Ufer 37 cm Tiefe → Höchsttempo 189 cm/s; in der Flussmitte 265 cm → 81 cm/s. (Der frühere «Wassertest bestanden» stimmte nicht: «ZU TIEF» kam damals von der Kuppel-Kollision, das Einsinken vom geschnittenen Bett.)

## Mission «Brückenkopf halten» (21.11.)
- `Sakura/Saved/Missionen/brueckenkopf_halten.json`: Regierung stösst vom **Westufer** über die Reuss-Brücke vor, die spielbaren **Moorkrähen** halten den **Brückenkopf am Ostufer**. `umgebung: morgen + nebel`. Zone am Ostufer (UE −2500/91000, Radius 8000). Squads: Moorkrähen (6, Start −1500/91000), Falke (6, Start −16500/91500, Wegpunkte über die Brücke), Bussard (4, `erscheint: zeit`, `nach_s: 180`, Start −18500/89000). Feldnamen: Verstärkungs-Delay heisst `nach_s`; `erscheint` = `start`/`zeit`/`zone`.
- **NavMesh dynamisch (`SakuraGameMode.cpp`):** Baubereich aus Squad-Starts + Wegpunkten + Zone (250 m Puffer), Rückfall Geisshof-Block.
- **KI nimmt die Brücken** (`RouteViaBridge`, Übergänge in `SakuraMaps::Crossings`): im Test überquert die ganze Gruppe Falke in 30 s, je drei über Fachwerkbrücke und Steg.
- **Bekannte Schwäche:** Die Starts liegen nur ca. 150 m auseinander; steht der Spieler still, ist die Runde nach rund 20–45 s entschieden. Noch nicht ausbalanciert.
- KORREKTUR zu früheren Fassungen: «PIE-Test bestanden, Rebellen 6→4» war falsch gedeutet (Figuren fielen wegen der Kuppel aus der Welt).

## Testmissionen
- `brueckenkopf_wasser.json`: Moorkrähen am Westufer, Regierung (3 Mann, hält) in der SO-Ecke, Zone an der Brücke. (Dublette `brueckenkopf_wassertest.json` liegt noch im Ordner, harmlos.)
- `bk_test_ki_bruecke.json`: wie «halten», aber Planung 3 s, Spieler abseits, ohne Verstärkung — zum Zusehen, wie die KI übersetzt.
- PIE: Der Editor startet ins Hauptmenü; von dort Mission wählen (lädt das richtige Level).

## Dateien und Skripte (`Gelaende/`)
- Daten: `export/unreal/_brueckenkopf/` (Heightmaps mit/ohne Bett, `tiefe_…png`, `layer_wasser.png` + `layer_wasser_orig.png`, `luftbild_8192x4096.jpg`, Wassermesh, `strassen.npz`). Kartenbilder in `export/unreal/_karten/`.
- `250_bk_stitch.py` Kacheln. `251`–`255` Level/Landscape/Wasser. `260`/`261` Vegetation. `267` Landscape löschen, `268` Position/Material nach Dialog-Import. `270` Flussbett. `271` Himmel. `274` Wassermaske. `280`/`282` Brücken/Luftbild. `300` Landeskarte. `310`–`312` Strassen und Rampen. `320`–`324` Gebäude. `326` Wasser-Kollision.
- Ohne Editor-Oberfläche: `ue_job.py` (Commandlet-Stapel) und Entwicklerlauf `?Foto=` im Spiel, beschrieben in `strassen-gebaeude-brueckenkopf`.
- Im offenen Editor (nur mit Vollsteuerung): `269b_pie_go.py`, `272_pie_teleport.py`, `293_diag.py <tag>`, `294_kollision.py`.
- Volle Reparatur-Reihenfolge nach Maskenänderung: `274` → Blender-FBX (Normalen nach oben!) → `270` → `260` → im Editor: `267`, Landscape-Dialog-Import, `268`, `326`, `261`; danach `310`–`312` (Strassen liegen auf dem Gelände) und `324`.

## Gelernt
- **Erst messen, dann «bestanden» sagen:** Zähler im HUD und Aktorenzahl sind kein Beleg. Die Log-Zeilen `SAKURA POS` (Ort, Tempo, Wassertiefe) und `TREFFER`/`GEFALLEN` schon.
- **Einseitige Dreiecke bei Abfragen:** Ein Strahl trifft ein Dreiecksnetz nur von der Vorderseite. Ein Wassermesh mit Normalen nach unten sieht (zweiseitiges Material) richtig aus und wird trotzdem nie getroffen.
- **Riesige Hüllkugeln brauchen Profil `NoCollision`.** In UE-Python das Profil setzen, nicht nur `set_collision_enabled`.
- **NavMesh-Projektion auf Brücken:** mit kleiner Höhentoleranz zuerst, sonst landet das Zwischenziel im Flussbett darunter.
- **`time.sleep()` im py-Skript friert den Engine-Tick ein.**
- **Gewässermaske hat Lücken an Brücken;** Lückenschluss über flaches Terrain auf Spiegelhöhe, gefiltert gegen Feucht-Layer und helle Luftbildpixel; kleine Löcher füllen.
- **Brücke macht Untiefe im Bett:** Uferdistanz auf einer `binary_closing`-Maske berechnen.
- **NavMesh je Mission:** Baubereich aus den Missionsdaten bilden, nicht fest verdrahten.
- **Sonne auf Movable**, wenn `ASakuraSky` sie zur Laufzeit nachführt.
- **Landscape neu importieren:** `267`, Landscape-Modus → «Import from File», Location als Mitte (−50000/75000/0), Skala 99,20635/99,20635/78,125. Pfadfeld: Klick, cmd+a, delete, dann tippen. Autosave-Dialog wegklicken. Dann `268`.
- **Editor-Bedienung per Computer-Use:** Die Slate-Oberfläche hat keine Accessibility; Hintergrund-Klicks landen im Viewport. Nur mit Vollsteuerung zuverlässig (Konsole unten, `py "<Skript>"`). Besser: Commandlet und Entwicklerlauf.
- Frühere Lektionen (Tiled-Image-Dialog «No», Absturz bei Cmd+S auf leerem Level, Mesh nur per FBX, Neustart per `open -n -a … --args`, Waldstücke erst ab 10 m Aufweitung) gelten weiter.

## Offen
- Übrige Gebäude der Karte (ca. 390: Unterlunkhofen, Dorfkern Rottenschwil, Höfe).
- Mission ausbalancieren (grössere Abstände, Deckung, Gegner später). KI läuft nach dem Übersetzen teils noch ins Uferwasser.
- Echte Landscape-Layer + Mobile-Material statt Luftbild (8192 × 4096 zu gross fürs iPad). World-Partition-Entscheid (2304 Komponenten). Strassen-LODs.
- Wasser-Aussehen (Material/Wellen/Uferrand) wie im Geisshof. Eigene Nebel-/Flusslinie für Brückenkopf.
- Vegetation-Unterholz, Baum-LODs auf dem iPad.
