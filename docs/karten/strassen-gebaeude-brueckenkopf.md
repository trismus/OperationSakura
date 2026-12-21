# Brückenkopf: Strassen, Brückenübergänge, Gebäude an der Brücke (Stand 21.11.2026, abends)

Stufe L1 (Strassen/Wege) für die ganze Karte und erster Teil von L3 (Gebäude) rund um die Reuss-Brücke. Dazu der Arbeitsweg ohne Editor-Oberfläche, mit dem das gebaut und geprüft wurde.

## Brückenübergänge (ersetzt die alten Widerlager)
- Problem: Das Flussbett-Skript senkt die Ufer ab; die 80 m langen Brücken (x −125…−45) endeten 4–6 m vor dem Land in der Luft, darunter 2 m Loch. Die echte Brücke ist ca. 90 m lang (TLM-Segment x −130,6…−41).
- Lösung: `SM_BK_Rampen` — je Brückenende ein massiver Betonkörper: Auflagerbank unter dem Deckende, Rampe vom Deck (383,2 / 383,0 m) bis zum Landpunkt (x −131,5 bzw. −40,5, Geländehöhe), 3 m eingegraben auslaufend, 9 m tief (bis 373,5 m), seitliche Brüstungen. Breite läuft von Deckbreite auf Strassenbreite. Kollision komplex, Profil BlockAll. Actor `Bruecken_Rampen` (Ordner `Objekte/Bruecken`). Die vier `Widerlager_*`-Actors sind gelöscht.
- Geprüft im Spiel (Entwicklerlauf `?FotoLauf`): Spielerfigur läuft 117 m von Ost nach West über die Fachwerkbrücke und über den Steg von West nach Ost, ohne hängen zu bleiben.
- Lektion: geschlossene Körper in Blender mit `bmesh.ops.recalc_face_normals` nach aussen drehen. Beim ersten Versuch waren die Rampen von innen nach aussen gekehrt (man sah in ein Loch).

## Strassen und Wege (ganze Karte)
- Quelle `derived/strassen_karte.json` (swissTLM3D): im Block 634 Linien, 56 km. Breiten nach Objektart: 20/21 = 7 m, 9 = 6 m, 10 = 4,2 m, 11 = 3,2 m, 15 = 2,2 m, 16 = 1,3 m. Belag 100 = Asphalt, 200 = Kiesweg.
- `310_bk_strassen.py` (läuft ausserhalb von UE, numpy): Bänder aufs Gelände (Heightmap mit Flussbett), Stationen alle ≤ 3 m, Querprofil links/Mitte/rechts, 6–13 cm über dem Boden (breitere Strassen höher, damit Kreuzungen nicht flimmern), seitliche Schürzen 45 cm nach unten gegen Spalten. Auf den Reuss-Brücken und Rampen folgt das Band dem Deck. Kleine Bachquerungen (< 30 m Wasser): Höhe wird zwischen den Ufern gerade gezogen und eine 50 cm dicke Betonplatte mit Kollision gelegt (`SM_BK_Bachplatten`, 5 Stück). Der Steg hat in TLM keine Linie → Anschlussweg von Hand.
- `311_blender_strassen.py` (in Blender): je 500-m-Kachel ein Mesh `SM_BK_Str_<Spalte>_<Zeile>` (35 Kacheln, zusammen ca. 116'000 Vertices), Materialien `M_BK_Asphalt`, `M_BK_Kiesweg`. FBX in `export/assets/brueckenkopf/`.
- `312_bk_strassen_import.py` (UE): Import nach `/Game/Sakura/World/Brueckenkopf/Strassen`, Actors `Strasse_<c>_<r>` in `Objekte/Strassen`. Strassen ohne Kollision und ohne Schatten (man läuft auf dem Gelände), Rampen und Platten mit Kollision.
- Offen: Mittellinien/Markierungen, Trottoirs, Plätze (Parkplätze sind nur im Luftbild), LOD fürs iPad.

## Gebäude an der Brücke (38 Stück)
- Umrisse: OpenStreetMap über Overpass (`raw/gebaeude/osm_bruecke.json`, © OpenStreetMap-Mitwirkende, ODbL) → `320_bk_gebaeude_daten.py` rechnet nach Welt-m (Näherungsformel swisstopo, im Luftbild geprüft: deckungsgleich). Übersicht mit Nummern: `derived/gebaeude_bruecke.jpg`.
- Aussehen von Hand nach Luftbild und Google Street View (Aufnahmen Mai 2023, Hauptstrasse Rottenschwil / Rottenschwilerstrasse Unterlunkhofen): `321_bk_gebaeude_spec.py` enthält die Tabelle Art / Wand / Dach / Traufhöhe / Firsthöhe / Stockwerke / Läden / Tore je Gebäude.
- `322_blender_gebaeude.py` baut daraus vier Meshes (flache Farben, Kollision komplex):
  - `SM_BK_Geb_ARA`: Betriebsgebäude und Nebenbauten (weiss, Flachdach), zwei Rundbecken/Faultürme, sechs offene Klärbecken mit Wasserfläche.
  - `SM_BK_Geb_Hof` (Hof Aufeld, südlich der Strasse): grosse dunkle Holzhalle 72 × 30 m, drei Ställe/Scheunen, Wohnhaus mit grünen Läden, zwei Fahrsilos mit grüner Plane, blaues Hochsilo.
  - `SM_BK_Geb_HofNord`: zweiter Hof nordöstlich (5 Bauten).
  - `SM_BK_Geb_Rottenschwil`: Haus Hauptstrasse 2 (creme, grüne Läden), Nachbarbau mit grauem Schindel-Dach, Restaurant Hecht (dreistöckig, creme, grüne Läden), Garagen, Chalet Hauptstrasse 4, Einfamilienhäuser, drei Flachdach-Mehrfamilienhäuser mit Attika, zwei Gewerbehallen, Hofgruppe im Norden.
- Bauarten: `flach` (Wände aus dem OSM-Umriss, Brüstung, ab 3 Stockwerken zurückversetzte Attika), `sattel` (Hauptrechteck des Umrisses, Dach mit Überstand), `walm` (Umriss mit eingerücktem Dach, für verwinkelte Grundrisse), `tank`. Fenster, Läden, Türen und Tore sind aufgesetzte Tafeln.
- `323_bk_gebaeude_import.py` (UE): 23 Farbmaterialien `M_G_*` in `/Game/Sakura/World/Brueckenkopf/Gebaeude`, Actors `Gebaeude_ARA / _Hof / _HofNord / _Rottenschwil` in `Objekte/Gebaeude`.
- `324_bk_veg_freistellen.py`: entfernt Bäume/Büsche in und an den neuen Bauten (29 Instanzen).
- Vereinfacht / offen: Hecht ohne Holzveranda und Kastanien, keine Gauben und Kamine, keine Zäune, ARA ohne Geländer und Rechenhaus-Details, Hallen ohne Vordächer. Von der ARA und der Hofrückseite gibt es kein Street View — dort nur nach Luftbild. Die übrigen ca. 390 Gebäude im Block (Unterlunkhofen, Rottenschwil Dorf, Höfe) fehlen noch; der Weg ist derselbe (Overpass-Abruf erweitern, Tabelle ergänzen oder Standardwerte nach Grösse).

## Zwei Fehler, die dabei aufgefallen sind (behoben)
- **Wasser auf Brückenkopf wurde nie erkannt.** Die Wasserfläche hatte nach unten zeigende Dreiecke (OBJ aus `274`), sichtbar war sie nur, weil das Wassermaterial zweiseitig ist. Der Strahl auf dem Kanal «Wasser» kommt von oben und traf nichts → kein Waten, keine Bremse, keine Wasserwarnung im Planer, kein Flussgeräusch. Fix: Flächen in Blender gedreht, FBX neu, als `SM_BK_Wasser` importiert (`326_bk_wasser_kollision.py`). Gemessen: Spieler im Fluss 265 cm tief, Tempo 81 cm/s (vorher 450). Merke: Wassermesh muss in Blender `normal.z > 0` haben.
- **KI ging durchs Flussbett statt über die Brücke.** Zwei Ursachen: (1) Das Zwischenziel wurde mit 30 m Höhentoleranz aufs NavMesh gelegt — auf der Brücke lag das Flussbett darunter «näher». Jetzt zuerst ±2,6 m um die eigene Höhe. (2) Neu `SakuraMaps::Crossings` (Brücke und Steg mit je zwei Landpunkten) und `ASakuraAIController::RouteViaBridge`: führt der gerade Weg durch Wasser tiefer als 1,1 m, geht die Figur zum nahen Ende des günstigsten Übergangs und hinüber. Test (`bk_test_ki_bruecke`): alle sechs der Gruppe Falke überqueren in 30 s, drei über die Fachwerkbrücke, drei über den Steg, keiner im Wasser. Einer lief nach der Ankunft am Ostufer noch ins Wasser (Formation), das ist offen.

## Arbeiten ohne Editor-Oberfläche
Nötig, weil Klicks in die Slate-Oberfläche unzuverlässig sind und der Bildschirm gesperrt sein kann.
- **Editor-Skripte als Commandlet:** `scripts/ue_job.py` liest `export/unreal/_log/job.json` (`{"level": "/Game/Brueckenkopf", "scripts": [...]}`), lädt das Level, führt die Skripte aus, speichert alles Geänderte, schreibt `job_log.txt` / `job_done.txt`. Start: `UnrealEditor-Cmd Sakura.uproject -run=pythonscript -script=/tmp/ue_job.py -unattended` (Editor muss zu sein). In diesem Modus liefern `EditorStaticMeshLibrary`-Abfragen Unsinn und `StaticMeshEditorSubsystem` fehlt; Import, Actors setzen, Materialien, Instanzen entfernen und Speichern gehen.
- `-ExecutePythonScript` am normalen Editor taugt nicht für Mehrschritt-Abläufe: der Editor beendet sich nach dem Skript sofort.
- **Prüfen im echten Spiel:** `UnrealEditor Sakura.uproject "/Game/Brueckenkopf?Foto=<Name>?Mission=<Mission>?..." -game -windowed -ResX=1600 -ResY=900`. Optionen der Entwicklerhilfe im GameMode: `FotoOrt=x,y,z` (Figur hinstellen), `FotoBlick=yaw,pitch`, `FotoLauf=<s>` (geradeaus laufen, Ort vorher/nachher im Log), `FotoWarte=<s>` (nur warten, z. B. der KI zusehen), dazu `Zeit=`/`Wetter=`. Bild landet in `Sakura/Saved/Fotos/<Name>.png`, danach beendet sich das Spiel. Mit `Foto` läuft die Diagnose `SAKURA POS` (Ort, Tempo, Wassertiefe, Höchsttempo je Figur) alle 5 s bis zum Ende. Luftbilder: Figur 150 m hoch hinstellen, sie fällt während der Aufnahme.
- Eine Fernsteuerung des laufenden Editors (Python Remote Execution) wurde bewusst nicht eingerichtet.

## Dateien
- Skripte `Gelaende/scripts/`: `310`–`312` Strassen, `320`–`324` Gebäude, `325`–`327` Wasser-Diagnose/-Fix, `ue_job.py`. Zwischenstände: `export/unreal/_brueckenkopf/strassen.npz`, `derived/gebaeude_bruecke.json`, `derived/gebaeude_bruecke_plan.json`.
- Blender-Szene: Sammlungen `bk_strassen`, `bk_gebaeude`.
- Code: `SakuraMaps.h/.cpp` (Crossings), `SakuraAIController.h/.cpp` (RouteViaBridge, CrossesDeepWater), `SakuraGameMode.cpp` (FotoLauf/FotoWarte, POS-Diagnose).
- Testmission `Saved/Missionen/bk_test_ki_bruecke.json` (Planung 3 s, Spieler abseits).
