# Wiki 07 – Heruntergeladene Bäume (vertagt)

Status: **auf später vertagt** (18.11.2026). Pilot lief erfolgreich, dann in der Map rückgängig gemacht. Assets liegen bereit, im Level nichts geändert.

## Christians Downloads (in `C:\Users\admin\Downloads`)
TurboSquid-Baum-Pakete, je mit [BLEND]/[OBJ]/[FBX] + Texturen (bark.jpg, leaves/branches.tga mit Alpha, Normalmaps, teils Herbst/Winter):
| Paket | Polygone | LODs | Eignung iPad |
|---|---|---|---|
| lush-green-foliage-tree-medium-size | ~2 900 Tris (LOD0) | LOD1/2 + Billboard | **direkt nutzbar** |
| mature-oak-tree-with-full-foliage | ~397 000 Tris | keine | nur nach Decimate (~3–5k) |
| detailed-pine / detailed-birch / detailed-conifer / conical-conifer | 30–75 MB Zip (vermutlich hoch) | ? | vermutlich Decimate nötig |
| paired-conical-evergreen-trees | 8.6 MB | ? | wahrscheinlich ok |

Grundsatz: game-ready (mit LODs) direkt verwenden; Hero-Modelle in Blender mit **Decimate** runterrechnen + LODs backen. Lizenz (TurboSquid, Spielnutzung) vor Release prüfen.

## Pilot-Ergebnis (lush-Baum) – funktioniert
- Blender: `.blend` geöffnet, LOD0 (Stamm+Blätter, ~4600 Tris) Basis auf z=0, als `export/assets/SM_BaumLush.fbx` exportiert (Kontext-Override nötig: `with bpy.context.temp_override(window=…, selected_objects=…): export_scene.fbx`).
- UE: Mesh + Texturen (`T...bark`, `...branches`) importiert. Zwei Materialien: `M_BaumLush_Rinde` (opak) und `M_BaumLush_Blatt` (**BLEND_MASKED, two_sided, opacity_mask_clip 0.33, Opacity = Textur-Alpha**). Den Mesh-Slots nach Namen zugeordnet (Slot „…branches" → Blatt).
- Der Baum rendert korrekt (dichter, organischer als die facettierten). Stilbruch zu den flachen Häusern – später mit Haustexturen glätten.

## Assets, die (bereit) im Content liegen
`/Game/Sakura/World/Meshes/SM_BaumLush`, `.../Textures/medium_size_tree_bark|branches`, `.../Materials/M_BaumLush_Rinde|Blatt`. Sie sind **nicht** im Level platziert. Bei Bedarf löschbar; zum Wiederaufnehmen praktisch.

## Skripte
- `130_baumlush.py` (UE, idempotent): importiert SM_BaumLush + Texturen, baut die 2 Materialien (nur wenn fehlend), ordnet Slots zu, setzt 8 Testbäume (Ordner „Pilot").
- `131_shot.py` (UE): Kamera aus `_log/kamera.json` setzen **und** `HighResShot 1600x900` in einem Befehl (zuverlässiger als zwei Konsolenbefehle).
- `132_pilot_weg.py` (UE): entfernt alle `Pilotbaum_*` Actors (Rückgängig).

## Nächster Schritt (wenn wieder aufgenommen)
1. Entscheiden: texturierter Look ausrollen oder stilisiert bleiben.
2. Falls ausrollen: lush + paired-evergreen direkt; oak + detailed-* decimaten; ein Laub/Nadel-Set bauen; `126`-Logik auf die neuen Meshes umstellen; LODs/Collision/HISM für tausende Instanzen fürs iPad.

## Gelernt (UE-Konsole)
- Nach einem Import öffnet der Inhaltsbrowser und **klaut den Fokus** → Konsolenbefehle landen im Suchfeld. Vor dem Tippen Browser schliessen, Cmd-Feld anklicken, **Strg+A + Entf** zum Leeren, dann tippen; die Konsole hat auch Autovervollständigung aus der History.
- `line_trace_single`-Trefferobjekt hat kein `impact_point` in dieser API-Variante → Bodenhöhe lieber aus den Daten (`baeume`-z) nehmen.
