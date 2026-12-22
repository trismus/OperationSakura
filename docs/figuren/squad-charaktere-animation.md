# Squad-Charaktere: Animation über das Mannequin-Skelett (19.11.2026)

Ergänzt `squad-charaktere-ue-ready` und `demo-geisshof-figuren`. Die zwölf Figuren liegen jetzt direkt auf `SK_Mannequin` und spielen die Mannequin-Animationen ohne Retargeter.

## Stand
- Alle 12 `SKM_<ID>` unter `/Game/Sakura/Characters/<ID>/` neu importiert: Skeleton `SK_Mannequin`, 33 Bones, erster Bone `root`, Root-Skalierung 1,00, Material `MI_<ID>`, **nur LOD0** (siehe «Zwei Fehler nach dem Import»).
- Im Play gesehen: Rabe und Kameraden stehen in Gewehr-Haltung (Idle) mit Waffe in der Hand. Christian bestätigt, dass die Figuren laufen. Im Editor sechs Figuren (Rabe, Nadel, Bonbon, Funke, Hug, Frei) texturiert in Idle und Jog gesehen.
- Keine C++-Änderung nötig: `SetupFigure()` lädt weiter `SKM_<ID>` und die Mannequin-Clips.
- Nicht geprüft: Todes-Animation im Spiel, die übrigen sechs Figuren einzeln, iPad.

## Ursache des starren Stands
Die alten Skelette (`SKM_<ID>_Skeleton`) hatten drei Fehler aus dem Blender-Export:
1. Zusätzlicher Bone über `root`, benannt nach dem Armature-Objekt (`SK_R1_Rabe` usw.). Deshalb scheiterte auch das gemeinsame Skelett.
2. Skalierung 100 in der Bone-Kette (`FBX_SCALE_ALL`).
3. Bone-Achsen nach Blender-Art (Y entlang des Bones), beim Mannequin liegt X entlang des Bones.

## Lösung
Skript `Charaktere/Skripte/rerig_mannequin.py` (Blender), Aufruf `rerig(['R1_Rabe', ...])`:
- liest die bisherigen `SK_<ID>.fbx`, backt alle Transformationen, setzt `root` auf den Ursprung
- Szene auf Unit Scale 0,01, Geometrie ×100, Export mit `FBX_SCALE_NONE` → Skalierung 1 in Unreal
- Armature-Objekt heisst `Armature` → Unreal legt keinen Zusatz-Bone an
- jeder Bone bekommt die Achsen des Mannequins (aus `_log/ref_dump.json`, Manny), gedreht um die kleinste Drehung von der Mannequin-Gliedrichtung auf die Gliedrichtung der Figur. Dadurch zeigen Arme und Beine in der Animation wie beim Mannequin, die Proportionen der Figur bleiben
- IK-Bones nach Mannequin-Konvention: `ik_foot_*` am Fussgelenk, `ik_hand_gun` und `ik_hand_r` an `hand_r`, `ik_hand_l` an `hand_l`
- Ausgabe: `Charaktere/UE_Export_v3/<ID>/SK_<ID>.fbx`

Umrechnung Unreal → Blender in dieser Pipeline (Export `axis_forward='-Y', axis_up='Z'`): Position `(x, −y, z)`, Bone-Achsen `X = S·x`, `Y = −S·y`, `Z = S·z` mit `S = diag(1, −1, 1)`. Nach dem Import nachgemessen: Abweichung 0,000 an allen 33 Bones (Rabe).

Import: `Gelaende/scripts/154_figuren_mannequin.py`. Das Translation-Retargeting von `SK_Mannequin` steht bereits auf «Animation Scaled», darum behalten die Figuren ihre eigenen Bone-Längen.

## Zwei Fehler nach dem Import (behoben)
1. **Keine Farben:** Die Material-Zuweisung im Importskript griff nicht, die Meshes trugen `WorldGridMaterial`. In Python reicht es nicht, ein Element von `mesh.materials` zu ändern; man muss eine neue Liste aus `unreal.SkeletalMaterial` bauen und setzen. Korrektur: `156_material_fix.py`. Dabei auch `M_SakuraFigur` auf `used_with_skeletal_mesh = True` gestellt (war False; im gepackten Spiel wäre sonst das Standardmaterial erschienen).
2. **Helle Risse über den ganzen Körper:** Kamen von den automatisch erzeugten LODs 1–3. Die Meshes bestehen aus tausenden losen Teilen, die Reduktion reisst Lücken auf. Korrektur: `158_lod_weg.py`, nur noch LOD0. **Keine automatischen LODs für diese Meshes**, solange sie nicht per Meshy-Remesh zusammenhängend sind.

`154_figuren_mannequin.py` enthält beide Fehler noch (Materialzeile und `regenerate_lod(mesh, 4, …)`). Bei einem neuen Lauf danach `156` und `158` ausführen oder das Skript anpassen.

## Sicherung
Die alten Meshes liegen als `/Game/Sakura/_Alt_Figuren/SKM_<ID>_alt`. Die alten Skelette `SKM_<ID>_Skeleton` liegen unbenutzt neben den Meshes. Beides kann weg, wenn die neuen Figuren bestätigt sind.

## Wichtig auf dem Mac
- Der Editor läuft aus `~/Documents/Operation Sakura/Sakura`. Die Kopie `~/Operation Sakura/Sakura` ist der alte Windows-Stand ohne Mac-Build. Skripte, FBX und Logs liegen in `~/Operation Sakura` (Gelaende, Charaktere).
- Python im Editor: Befehl `py "<Pfad>"` ins Cmd-Feld unten. Eingaben im Hintergrund kommen bei Unreal nicht an, es braucht die Vollbild-Steuerung.
- `157_schau.py` stellt sechs Testfiguren vor die Editor-Kamera, mit Argument `weg` räumt es sie wieder ab.

## Offen
- Figuren wirken dunkel und bläulich. Das ist das Testlicht (Himmelslicht ×4, Gegenlicht), nicht das Material.
- LODs fürs iPad fehlen jetzt: 12 × 20'000 Dreiecke auf jede Distanz. Lösung über Meshy-Remesh oder von Hand gebaute LODs.
- Alle Mannequin-Clips sind nutzbar: Walk, Fire, Reload, HitReact, Jump, Aim-Offset. Für Überblenden und Zielen braucht es weiter ein Animation Blueprint.
- Finger und Twist-Bones fehlen den Figuren, die Hände bleiben starr.
- Frei und Moser haben die schwächsten Gewichte (siehe `squad-charaktere-ue-ready`), in Bewegung prüfen.
- Aufräumen: `_Alt_Figuren`, alte Skelette, `Charaktere/UE_Export_v3` als neue Quelle festlegen.
