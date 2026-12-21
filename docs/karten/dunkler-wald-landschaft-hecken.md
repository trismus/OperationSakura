# Map «Dunkler Wald»: hedges, shrubs and small trees in the open land

Date: 2026-12-19
Status: in the level `/Game/DunklerWald` on the Mac and in the iPad build of 2026-12-19, 13:19. Not in TestFlight, not on the server.

## iPad build 2026-12-19

- Script: `ipad_build_nur.sh`, started from the Blender session at 13:13. Result: «BUILD SUCCESSFUL», 2 404 packages cooked, app size 1.3 GB (before: 1.2 GB).
- The build contains all map work of 2026-12-19: details from Street View, interiors of the walkable houses, hedges and shrubs.
- The installation on the iPad was successful (`install 0`).
- The start failed because the iPad was locked. Thus there is no memory value and no frame rate value from the iPad for this build.

## Purpose

Before this work, the map had bushes only in the forest, at the forest edges and at the banks.
The open land between the farms had no hedges, no garden shrubs and no fruit trees.
This work adds them at the positions where they are in the real terrain.

## Result

| Item | Quantity |
|---|---|
| New bushes | 31 626 (10 822 round, 20 804 tall) |
| New bushes in the open land | 19 110 |
| New bushes in forest gaps and at forest edges | 12 516 |
| New small deciduous trees | 313 |
| Area with new vegetation | 11.5 ha |
| All bushes in the level | 67 886 (before: 36 260) |
| All trees in the level | 36 627 (before: 36 314) |

Places where you can see the change:

- Litzibuch: hedge on the east side of the farm, bushes along Litzibuchstrasse, garden with fruit trees behind the houses.
- Tree nursery at the east edge of the map (x 4450 to 4620, y 280 to 460): dense rows of shrubs around the pond.
- Fruit plantation (x 4170 to 4360, y 1130 to 1330): rows of bushes on the slope.
- Forest clearing (x 3650 to 3860, y 450 to 660): young growth along the forest track.
- Farms: garden hedges and single shrubs at the houses.

## Data source

The script uses the vegetation height model `export/unreal/_dunkler_wald/kronendach.npy`.
This model is the difference between swissSURFACE3D and swissALTI3D on a 1 m grid.
OpenStreetMap was not used. The Overpass servers did not answer on 2026-12-19.

## Rules of the script

Script: `Gelaende/scripts/339_dw_landschaft.py` (new). It runs in the Linux VM or on the Mac. It needs numpy, scipy and PIL.

1. Low vegetation is each cell with a height from 1.2 m to 5.5 m.
2. The script removes cells in the forest, in buildings, on roads, in water and less than 3 m from high trees.
3. The script removes areas with a core wider than 10 m. These areas are crops (maize).
4. The script removes areas that are grey and bright in the aerial image. These areas are polytunnels and greenhouses that are not in OpenStreetMap. This rule removed 100 areas (0.76 ha).
5. A round area of 6 m² to 60 m² with a height of 3.6 m or more becomes one small deciduous tree.
6. All other areas get bushes. The grid is 2 m in the open land and 4 m in forest gaps.
7. A bush higher than 2.6 m uses the tall model `SM_Busch2`. A lower bush uses the round model `SM_Busch`.

The script writes to `derived/vegetation_dw.json`. Each new entry has `woher: "landschaft"`. Each new tree also has `laub: true`.
You can run the script again. It first removes its old entries. The result is the same each time (fixed random seed).

## Changes in other files

- `743_dw_veg_level.py`: a tree with `laub: true` always gets a deciduous model (`SM_Laub3` or `SM_Laub1`) and can have a scale down to 0.45. Without this change, 55 % of the fruit trees would be firs.
- `_dw_auftrag.sh`: the job now contains only two photo commands.

No building, no mesh and no material changed.

## Procedure to build again

1. Run `python3 339_dw_landschaft.py` in `Gelaende/scripts`.
2. Run `743_dw_veg_level.py` with `rt_job.sh` on the level `/Game/DunklerWald`.

CAUTION: `740_dw_vegetation.py` writes `vegetation_dw.json` again and removes the hand entries. After each run of 740, run `337_dw_moor_hand.py` and `339_dw_landschaft.py`.

## Tests

- 743 log: «Buesche rund 37043, hoch 30843», «Baeume … zusammen 36627», level saved.
- Check images on the aerial image before the import: `derived/pruef/dw_hecke_*.jpg`, `dw_landschaft_dicht.jpg`, `dw_landschaft_dicht2.jpg`.
- Ten game photos (`Sakura/Saved/Fotos/l_*.png`, copies in `derived/pruef/dw_l_*.jpg`): Litzibuch hedge, Litzibuch from above, Litzibuch garden, tree nursery from the ground and from above, fruit plantation from above, from the top and from the bottom, forest clearing.
- No point of the missions `dw1` to `dw6`, `dw_demo_litzibuch`, `dw_erkundung` and `dw_waldgefecht` is nearer than 4 m to a new tree.

## Not tested

- Frame rate on the iPad with 31 626 more bush instances. The bushes disappear between 160 m and 260 m.
- Play by a person.
- Behaviour of the AI. Bushes have no collision. Thus the AI can possibly see through a hedge.

## Limits

- Hedges lower than 1.2 m are not in the data. Thus cut garden hedges are missing.
- The data shows the real terrain. Farms without hedges in the real terrain stay without hedges (examples: Reutetal, Chüewald).
- The fruit plantation shows bushes, not fruit trees on wires.
- The 313 new trees have collision. A vehicle that drives across a garden can hit them.
- Large single trees at the farms were not changed.

## Backups

`_sicherung/2026-12-19_dw_innenraeume/743_dw_veg_level_vor_landschaft.py` and `vegetation_dw_vor_landschaft.json` (condition before this work).
