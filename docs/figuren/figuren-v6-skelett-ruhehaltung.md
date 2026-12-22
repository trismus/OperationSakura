# Figures v6: skeleton refit and relaxed stance

Date: 2026-11-25. Status: in work. Not installed on the iPad.

## Cause of the defects

- The joints of the v3 skeleton were not at the anatomical positions. The head joint was at the collar. The neck joints were in the chest. The wrists were at the middle of the forearm.
- The rest pose was the aim clip (`MF_Rifle_Idle_ADS`) with the arms turned down. The head scan angle was ±48°.

## Changes

### Skeleton refit (all 12 figures)

- `Charaktere/Skripte/v4_refit.py` calculates the joints from the mesh: eye height gives the stature, then standard body ratios and the limb centre lines give the joints.
- Result: `Charaktere/v4/neu/<ID>/gelenke.json` (Blender space, cm).
- `Charaktere/Skripte/v4_rig.py` reads `gelenke.json` and sets each bone before the weight calculation. Each bone keeps the Mannequin axes, turned to the limb direction of the figure.
- Import: `Gelaende/scripts/160_figuren_v4.py` (not changed).

### Relaxed stance (C++)

- `SakuraCharacter`: when the figure stands and does not aim, the body uses `Unarmed/MM_Idle`. `AnimRelax`, `CarryTarget`.
- `SakuraAnim`: new state fields `Carry` and `RefAim`. The right hand goes to a carry position in front of the hip by two-bone IK. The rifle points down and to the left. The left hand follows the rifle.
- The carry pose is off with the pistol, with the mortar, and when the stance is not "Stehen".
- Head scan: ±30° when the figure stands, ±14° when it moves. Look-at limit: 50°.

## Incident: source files of the weapon system

- A second session installed the weapon system (`SakuraArmory`, `SakuraWeapons`) at the same time.
- This session wrote older copies of `SakuraCharacter.h` and `SakuraCharacter.cpp` to the Mac. The weapon changes in these two files were lost.
- Repair: the two files were made again with `_tools/waffen/patch_waffen.py` (Character sections), and the v6 changes were merged. The build is good.
- Risk: manual changes of the weapon session that are not in `patch_waffen.py` are not in the files. Compare with the copy of the weapon session.
- Copy of the merged files: `_sicherung/Source_2026-11-25_Figuren6_Merge`.
- Rule: before you write a source file to the Mac, get the current file from the Mac. Do not use `force` on source files.

## Open items

- Rabe, Kessel and Brand: the left hand does not touch the rifle in the carry pose.
- Faces and textures: no change. The quality limit is the 20k source model.
- iPad build: do it after the weapon session is complete.

## Photos

`Sakura/Saved/Fotos/s6_*` (stand, row), `e6_*` (stand, each figure), `z6_*` (aim).
