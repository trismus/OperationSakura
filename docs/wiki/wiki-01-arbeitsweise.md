# Wiki 01 – Arbeitsweise

## Grundprinzip
Alles Reproduzierbare läuft als **Skript** im Ordner `Gelaende\scripts\`. Skripte lesen Daten aus `derived\` oder `export\` und schreiben Ergebnisse in UE oder in Dateien. So kann man jeden Schritt wiederholen, statt im Editor von Hand zu klicken.

Pipeline: swisstopo-Daten → Python (Maske, Heightmap, Luftbild, Strassen, Objekte) → Blender (Vorschau, Modelle) → Unreal (Level).

## Python-Skript in UE ausführen
1. UE-Editor offen, unten links Feld **Cmd** (neben «Output-Log»).
2. Ins Feld klicken, eintippen: `py "C:\Users\admin\Documents\OperationSakura\Gelaende\scripts\<SKRIPT>.py"`, Enter.
3. Ergebnis: Output-Log (Filter «Python») oder Logdatei in `export\unreal\_log\`. Fast alle neueren Skripte schreiben eine Datei, z. B. `objekte.txt`, `strassen.txt`, `haus.txt`.
4. Warnungen zu `EditorLevelLibrary` und `TraceTypeQuery` sind harmlos.
5. Dauert ein Skript, 10–20 Sekunden warten, bevor man das nächste startet.

## Kamera im Editor setzen
`export\unreal\_log\kamera.json` mit `{"x","y","z","pitch","yaw"}` (UE-cm, Grad) schreiben, dann `92_ue_kamera.py` ausführen. Beispiel Hof: x −157000, y −22500, z −9600, pitch −12, yaw −90.

## Spiel testen
Im Viewport einmal klicken, **Alt+P**. Maus wird gefangen (Umschalt+F1 gibt sie frei). WASD laufen, Maus schauen. Esc beendet.

## Blender ↔ Unreal (Häuser)
1. `Gelaende\export\assets\Bauernhaus.blend` in Blender öffnen und bearbeiten.
2. `scripts\blender_export_haus.py` in Blenders Scripting-Tab ausführen → schreibt `SM_Bauernhaus.fbx`.
3. In UE `100_haus_import.py` ausführen → importiert das Mesh neu und baut `Welt_Haeuser` mit den Positionen aus `objekte_geisshof.json` wieder auf.
FBX-Einstellungen: −Y vorwärts, Z hoch, Meter (1 m Blender = 100 UE-cm).

## Zusammenarbeit mit Claude
- Claude steuert Blender und UE über MCP und Computer-Use (UE-Fenster).
- Ein «Claude»-Fenster kann Teile des UE-Fensters verdecken (z. B. Menüs, Dialoge). Klicks gehen dann ins Leere.
- Tippt Claude in das Cmd-Feld, muss UE Fokus haben, sonst landen Tasten im Viewport und bewegen die Kamera.

## Bekannte Fallstricke
| Problem | Ursache / Lösung |
|---|---|
| Landscape am falschen Ort nach Import | UE nimmt «Ort» als Mittelpunkt. Danach Actor auf NW-Ecke setzen: −175000 / −75000 / 0 |
| Schwarzes Bild, «Video memory exhausted» | `DefaultEngine.ini` auf Mobile-Einstellungen (ist gesetzt), Editor neu starten |
| Landscape-Layer per Python nicht anlegbar | `layer_name` ist schreibgeschützt. Vorschau läuft über Textur-Material, echte Layer später per UI |
| Altes Asset `M_Geisshof` hängt | Lässt sich nicht löschen, wird nicht benutzt. Aktiv ist `M_GeisshofVorschau` |
| `register_component`/`add_component_by_class` fehlt | Python kann keine Komponenten direkt hinzufügen. Lösung: Blueprint `BP_InstanzTraeger` (2 HISM-Komponenten) |
| Blender-Szene ist nach einem Aufruf weg | Die Blender-Verbindung setzt Szenen zurück. Dateien immer sofort als .blend/.fbx auf Platte schreiben |
| Plugin aktivieren | In der `.uproject` eintragen, dann Editor neu starten (Datei → Beenden, Projekt neu öffnen) |
