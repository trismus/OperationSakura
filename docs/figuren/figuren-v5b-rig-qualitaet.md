# Figures v5b: rig quality round (posture, shoulders, hands, head)

Date: 2026-12-04
Status: Imported into Unreal on the Mac at 23:41. Examined with the photo parade on the Mac. Not on the iPad.
This document adds to `figuren-v5-meshy-community`.

## Defects before this round

Photo set `q1_*` (stand, run, kneel, prone, four pictures for each figure):

- All figures leaned forward by 2 to 7 degrees. Many figures looked down.
- The shoulders were turned and pulled forward. Toni and Max had narrow, collapsed shoulders from behind.
- In the kneel stance, the head pointed to the ground.
- The fingers were almost flat.

## Causes and corrections

| Cause | Correction | File |
|---|---|---|
| The bones of trunk, neck, head and clavicles had the Mannequin axes, turned to the bone direction of the figure. Each error in a joint position turned the mesh by the same angle in the game (trunk 2 to 7 degrees, clavicles 12 to 47 degrees). | These bones now keep the Mannequin axes without a turn. Only arms, legs and feet are turned to the limb direction. | `Charaktere/Skripte/v5_rig.py` |
| The shoulder joint was at a fixed 11.5 % of the stature from the centre. This was too near the centre for wide figures. | New script. It finds the armpit with two procedures on each side (gap below the arm, depth change from chest to arm). It uses the second smallest of the four values, between 10.5 % and 17 % of the stature. Both sides get the same value. Elbow at 42 % and wrist at 75.5 % of the arm length. | `Charaktere/Skripte/v5_schulter.py` |
| The finger bend used the palm direction "to the body". This is wrong for a T-pose (palm down). | The palm direction is a mix of "down" and "to the body", weighted with the arm angle. Finger bend 55 degrees and 65 degrees (was 38 and 48). | `v5_rig.py` |
| With the weapon down, the head went only 48 % of the way to the upright position. | The head goes 90 % of the way when the weapon is fully down. | `SakuraAnim.cpp` |

A first test put the shoulder joint at the median armpit value plus 1.2 % of the stature. This was too far out for figures with thick jackets. Lang pulled the shoulders up to the ears. The second smallest value without an addition corrected this.

Shoulder joint from the centre, new values: Jonas 19.3 cm, Carmen 20.7, Max 32.3, Walter 23.6, Matzenmüller 26.0, Toni 25.6, Brand 23.7, Hug 19.0, Moser 29.5, Keller 19.4, Rebeka 17.7, Lang 21.9.

## Procedure

1. `python3 Charaktere/Skripte/v5_schulter.py` writes `v5/neu/<ID>/gelenke.json`. The first version stays as `gelenke_v5a.json`.
2. `v5_rig.py` writes the FBX files (approximately 2 seconds for each figure).
3. `Gelaende/scripts/007_figuren_v5b_alles.sh` does rig, Mac build, import (`162_figuren_v5.py`) and photos. The Unreal editor must be closed.
4. `Gelaende/scripts/005_figuren_fotos.sh "<modes>" <prefix>` makes the single-figure photos. It can run while the editor is open.

The FBX files of the first v5 version are in `Charaktere/UE_Export_v5a/`. Source backup: `_sicherung/Source_2026-12-04_vor_Figuren_v5b/`.

## Results

Photo set `q3_*`, comparison picture `Saved/Fotos/q3_vergleich.jpg`:

- Stand: all 12 figures stand upright. The shoulders have the width of the model. Toni and Max have wide shoulders from behind.
- Kneel: the heads look forward.
- Run: no change, no defect seen.
- Prone: no crash. The camera position of the photo parade does not show the figures fully, thus the stance was not examined.
- Mac build successful, import 12 times "ok", no crash in the four photo runs.

## Open items

- Left hand: Hug, Matzenmüller and Carmen do not hold the rifle with the left hand in the carry pose. The hand is below or adjacent to the weapon. The cause is the carry pose and the hand IK in `SakuraAnim.cpp`, not the rig.
- Walter bends forward with the long SWD rifle in the carry pose. The carry target does not change with the weapon length.
- Toni, Max and Keller stand with the knees turned out.
- Lang still looks down a small amount.
- The figures have no finger bones. The hand shape is fixed.
- iPad build and test.
- Close views of aim, fire and reload were not made in this round.
