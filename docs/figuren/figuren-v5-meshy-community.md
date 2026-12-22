# Figures v5: models from the Meshy community and new call names

Date: 2026-12-03
Status: Imported into Unreal on the Mac at 15:31. Frei and Paul changed teams at 18:35. The photo parade on the Mac shows all 12 figures. No iPad build contains these changes. A new iPad build is necessary.

## Summary

- Christian selected 12 character models from the Meshy community. They replace the 12 figures of v4/v6.
- All 12 models have the CC0 licence. The licence was read on each model page before the download.
- The asset names do not change (`R1_Rabe` to `G6_Lang`). Only the call names of the rebels change.
- The government group keeps the surnames (decision of Christian).
- Frei and Paul changed teams (decision of Christian, 18:33). Each figure keeps its model and its name. Each figure gets the equipment of the new team.

## Models and names

| Team | Role | Call name | Asset id | Meshy model | Source triangles | Height |
|---|---|---|---|---|---|---|
| Rebels | Team leader | Jonas (was Rabe) | R1_Rabe | Wasteland Armory Vendor | 1,547,888 | 184 cm |
| Rebels | Rifleman | Carmen (was Nadel) | R2_Nadel | Ava Cross T-Pose | 3,704,304 | 172 cm |
| Rebels | Machine gunner | Max (was Kessel) | R3_Kessel | Ironbound Berserker | 2,608,118 | 190 cm |
| Rebels | Sniper | Walter (was Geist) | R4_Geist | Weathered Wanderer | 1,716,998 | 178 cm |
| Rebels | Medic | Frei | G5_Frei | modern explore urban | 1,638,462 | 170 cm |
| Rebels | Specialist | Toni (was Funke) | R6_Funke | Wasteland Reaper | 114,324 | 178 cm |
| Government | Team leader | Brand | G1_Brand | Warbound Veteran | 460,750 | 182 cm |
| Government | Rifleman | Hug | G2_Hug | Camouflaged Soldier in T-Pose | 363,796 | 178 cm |
| Government | Machine gunner | Moser | G3_Moser | Ironclad Enforcer | 2,284,334 | 185 cm |
| Government | Sniper | Keller | G4_Keller | Soldier | 36,079 | 180 cm |
| Government | Medic | Paul | R5_Bonbon | Mudworn Stout | 1,648,874 | 180 cm |
| Government | Engineer | Lang | G6_Lang | Warrior Spirit | 29,926 | 168 cm |

Women: Carmen, Frei, Lang. `IsFemaleFigure()` agrees with this list.

The asset id of the two medics does not agree with the team. The code exchanges the two assets for role index 4 (`FigureAssetName()` and `bTausch` in `SetupFigure()`).

## Pipeline

1. Chrome downloads the GLB files from meshy.ai to `~/Downloads` (`Meshy_AI_*.glb`).
2. `Charaktere/Skripte/v5_prep.py` (Blender, background) does these steps for each figure:
   - It imports the GLB file. All models look in the -Y direction after the import.
   - It makes the game mesh with 30,000 triangles (Decimate) and new UV coordinates (Smart UV Project). Models with less than 40,000 triangles keep the mesh and the UV coordinates.
   - It bakes color (2048), normal map (2048, green channel for Unreal) and ORM (1024) from the source model. The metallic channel is 0.
   - It sets the height and calculates the joints from the body shape. The shoulder height gives the stature. No face detection is necessary.
   - Output: `Charaktere/v5/neu/<ID>/` (OBJ, `T_<ID>_BC/N/ORM.png`, `gelenke.json`, `vorschau_*.png`).
3. `Charaktere/Skripte/v5_rig.py` is a copy of `v4_rig.py` with the v5 paths. Output: `Charaktere/UE_Export_v5/<ID>/SK_<ID>.fbx`.
4. `Charaktere/Skripte/v5_posetest.py` makes a pose test picture for each figure (`posetest.png`).
5. `Gelaende/scripts/162_figuren_v5.py` is a copy of `160_figuren_v4.py` with the v5 paths. It keeps a copy of each v4 mesh as `/Game/Sakura/_Alt_Figuren/SKM_<ID>_v4`.
6. `Gelaende/scripts/003_figuren_v5.command` builds the Mac module, starts the import and makes the photo parade. Log: `Gelaende/export/unreal/_log/figuren_v5_lauf.txt`.
7. `Gelaende/scripts/003_figuren_v5_warten.sh` waits until no Unreal process and no iPad build is in operation. Then it starts step 6.
8. `Gelaende/scripts/004_figuren_tausch.sh` builds the Mac module and makes the photo parade for the team change. Log: `_log/figuren_tausch_lauf.txt`.

The full procedure (preparation, rig, pose test) takes approximately 10 minutes for 12 figures.

## Results

| Test | Result |
|---|---|
| Game mesh | One connected part for each figure, except Carmen (9 parts) and Walter (3 parts) |
| Weights | 25 vertex groups for each figure. Carmen had 18 points without weight. They got the weight of the nearest point. |
| Pose test in Blender | Arms, legs and head follow the bones on all 12 figures. No holes are visible. |
| Mac build | Successful (12 seconds), two times |
| Unreal import | 12 figures "ok", skeleton `SK_Mannequin`, 4 LOD levels each |
| Photo parade "stehen" | All 12 figures stand with the weapon in the carry pose. Textures are correct. No crash. |
| Photo parade "lauf" | All 12 figures run with the weapon. No holes are visible. No crash. |
| Photo parade after the team change | Frei stands in the rebel row. Paul stands in the government row. No crash. |
| iPad | Not tested |

Photos: `Sakura/Saved/Fotos/v5_stehen_*`, `v5_lauf_*`, `tausch_*`.

Moser has an A-pose with an arm angle of 39 degrees in the source model. All other models have a T-pose. Moser stands and runs correctly in the game.

## Source code and data

- `SakuraCharacter.cpp`: `GetFigureName()` gives the call names. The new function `FigureAssetName()` gives the asset names. `SetupFigure()` uses `FigureAssetName()`.
- `SakuraWeapons.cpp`: `FigureName()` gives the call names.
- `Content/Sakura/Daten/Ausruestung.json`: the keys have the call names. "Frei" has the rebel medic equipment. "Paul" has the government medic equipment.
- `Content/Missionen/z1_uebungsplatz.json`: the description has the call names.
- Backups: `_sicherung/Source_2026-12-03_vor_Figuren_v5/` and `_sicherung/Source_2026-12-03_vor_Tausch_Frei_Paul/`.

## Open items

- Make a new iPad build and examine the figures on the iPad.
- The names in the HUD and in the radio messages were not examined in the game.
- The rebels have first names, but Frei is a surname. The government group has surnames, but Paul is a first name. Christian must make a decision if this stays.
- `Server/wiki/04-squads.md`, `Server/wiki/06-waffen.md` and the built site still use the old names.
- The older project documents use the old names.
- The left hand position on the rifle was examined only in the overview photos, not close up.
- The memory use on the iPad was not measured. The texture sizes are the same as in v4.
- The photo option `FotoNur=<name>` needs the call name.
