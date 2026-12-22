# Haltungen: Animationen aus Mixamo (19.11.2026)

Ergänzt `haltungen-umsetzung`. Die Platzhalter für Knien und Liegen sind durch echte Animationen ersetzt.

## Stand
- 19 Mixamo-Clips importiert und aufs Mannequin-Skelett retargetet. Alle 19 liegen auf `SK_Mannequin` und laufen damit auf allen zwölf Figuren.
- Die vier Steckplätze aus `SetupFigure()` sind belegt, **ohne neuen C++-Build**:

| Steckplatz | Quelle (Mixamo) |
|---|---|
| `/Game/Sakura/Anims/A_Knien_Idle` | Rifle Kneel Idle |
| `/Game/Sakura/Anims/A_Knien_Gehen` | Walk Crouching Forward |
| `/Game/Sakura/Anims/A_Liegen_Idle` | Prone Idle |
| `/Game/Sakura/Anims/A_Liegen_Robben` | Prone Forward |

- Gesehen im Editor: Rabe kniet, Hug geht geduckt, Bonbon liegt, Frei robbt (Standbilder). Im Play: Rabe liegt und robbt mit Animation. Knien im Play nur verwischt gesehen.
- Nicht geprüft: Kniehöhe gegen Kapsel und Kamera, Füsse am Boden, Waffenlage in den neuen Posen, KI in den neuen Haltungen.

## Bekannte Schwächen
- Im Knien und Liegen spielt für jede Bewegungsrichtung derselbe Vorwärts-Clip (auch rückwärts und seitwärts).
- Kein Überblenden, kein Übergangs-Clip beim Haltungswechsel. Die Wechsel sind hart.
- «Walk Crouching» ist ein geducktes Gehen, höher als das Knie-Idle. Die Figur richtet sich beim Losgehen etwas auf.

## Vorhandene, noch ungenutzte Clips (`/Game/Sakura/Anims/A_MX_*`)
- Knien: Rifle Kneel To Aim, Walk Crouching Backward / Left / Right, Fire Rifle, Reload
- Liegen: Crawl Backwards In Prone, Prone Left Turn, Prone Right Turn, Prone Firing Rifle, Prone Reloading
- Übergänge: Rifle Stand To Kneel, Kneel To Stand, Kneel To Prone, Prone To Kneel

Sie brauchen ein Animation Blueprint (Richtungen, Übergänge, Schiessen und Nachladen als Oberkörper-Layer).

## Ablauf
1. Download auf mixamo.com mit Christians Adobe-Konto: Figur X Bot, FBX Binary, 30 Bilder pro Sekunde, alle «With Skin». «In Place» bei den sechs Bewegungs-Clips. Ablage: `~/Operation Sakura/Charaktere/Mixamo` (19 Dateien, 35 MB).
2. `180_mixamo_import.py`: erste Datei mit Mesh und Skelett, die übrigen nur als Animation → `/Game/Sakura/Mixamo/MX_*`. Die Bone-Namen kommen ohne Präfix an (`Hips`, `Spine`, `LeftArm` …).
3. `181_mixamo_retarget.py`: `IK_Mixamo` (Root `Hips`), `IK_Mannequin_Sakura` (Root `pelvis`) mit je neun gleich benannten Ketten (Spine, Neck, Head, Clavicle, Arm, Leg je Seite), dazu `RTG_Mixamo_Mannequin` mit Standard-Ops, Ketten automatisch zugeordnet, Zielpose automatisch an die Mixamo-T-Pose angeglichen. Alles in `/Game/Sakura/Mixamo/Rig`.
4. `182_mixamo_clips.py`: Batch-Retarget nach `/Game/Sakura/Anims/A_MX_*`, Kopien in die vier Steckplätze.

Weitere Mixamo-Clips: FBX in den Mixamo-Ordner legen, dann 180 und 182 laufen lassen (181 nur, wenn die Rigs fehlen).

## Gelernt
- `IKRetargetBatchOperation.duplicate_and_retarget` hat in UE 5.8 zusätzliche Parameter (`target_path`, `use_source_path`); mit Schlüsselwörtern aufrufen. Die Funktion ist als veraltet markiert, Nachfolger ist `run_batch_retarget`.
- Mixamo-Suchtreffer stehen je nach Anzahl an anderer Stelle im Raster. Vor dem Download den Titel über der Vorschau prüfen.
- Lizenz: Mixamo-Clips dürfen im Spiel verwendet werden, aber nicht als Rohdateien weitergegeben werden. Die FBX nicht ins öffentliche GitHub-Repo legen.
