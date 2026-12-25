# Shooting ranges of the map Dunkler Wald

This document describes the two shooting houses (Schützenhäuser) of Oberwil-Lieli and Aesch. Each house has a 300 m range with electronic hit display.

Status: 2026-12-25.

## 1. What the player gets

| Item | Oberwil-Lieli | Aesch |
|---|---|---|
| Lanes | 11 | 6 |
| Distance | 300 m | 300 m, slightly uphill |
| Floors | 1 | 2 |
| Rooms | Firing hall, Schützenstube, office with ammunition, cleaning room | Firing hall, ammunition room, Schützenstube and board room on the upper floor |
| Mission | `z2_schiessstand` | `z3_schiessstand_aesch` |

The two missions are free in the campaign list. There are no opponents.

## 2. How to shoot

1. Go into a lane. The hit display comes into view.
2. Lie down, kneel or stand on the mat.
3. Aim at the target that has the number of your lane.
4. Fire. The display shows the points and the position of the shot.
5. Push F, or the button PROGRAMM, to change the program.

| Program | Shots | Time limit | Maximum |
|---|---|---|---|
| Probe | No limit. The last 10 shots count. | None | 100 |
| Präzision | 10 | None | 100 |
| Schnellfeuer | 5 | 30 s from the first shot | 50 |

The display shows the last shot, the row of shots, the points, the average, the hit rate, the group size (Streukreis) and the mean position. The game keeps the best result of Präzision and Schnellfeuer on the device.

## 3. Rules for the points

- The target is the 300 m target A. The 10 has a diameter of 10 cm. Each ring adds 5 cm to the radius.
- A shot gets the higher value when the bullet touches the ring.
- A shot on the target of a different lane gives 0 points. A ricochet gives 0 points.
- Only a figure that a player controls gets points.
- The server calculates the points and replicates them.

## 4. Files

The source files are on the Mac in `~/Operation Sakura`. They are not in this repository.

| File | Function |
|---|---|
| `Gelaende/scripts/334_blender_dw_schiessanlagen.py` | Makes the houses, the target stands and the target in Blender |
| `Gelaende/scripts/354_schiessanlagen_setzen.py` | Imports the target and puts 17 `ASakuraScheibe` actors into the level |
| `Gelaende/derived/schiessanlagen_dw.json` | Firing point and target centre of each lane |
| `Sakura/Source/OperationSakura/SakuraScheibe.h/.cpp` | Points, programs, replication and hit display |
| `SakuraBallistics.cpp` | Gives each shot to the lane of the shooter |

The plan entries 390488979 and 68706537 have the field `eigenbau`. Script 331 does not make these two houses.

Script 354 also imports the two meshes of the houses and the target stands. For a change to these meshes only, run 334 and then 354.

## 5. How to build the map again

1. Run 331 in Blender.
2. Run 334 in Blender. Script 331 writes `haeuser_begehbar_dw.json` again, and 334 adds the doors of the two houses.
3. Run 323, 243, 336, 353, 354 and 355 in Unreal, in this sequence.
4. Make sure that the level contains each `Gebaeude_` actor only one time. Script 323 can leave old actor files. Script 251 can remove them, but this function has no test yet.

CAUTION: Always run 243 after 323. If you do not, the house materials fall back to the default material of Unreal.

## 6. Bullet path

The step calculation of the bullet used only the new speed. The bullets hit 4 cm to 5 cm too low at 300 m, and the error changed with the frame rate. `StepBullet` and `DropAt` now use the mean of the old speed and the new speed.

## 7. Tests

| Start option | Function |
|---|---|
| `?WaffenSchau=scheibe` | Fires on the two ranges, writes the results to the log and makes photos |
| `?WaffenSchau=begehung` | Walks the paths from `Saved/Tests/begehung.json` and reports where the figure stops |

Results of 2026-12-25 on the Mac (editor build, development). The test program aims at the centre of the target.

| Test | Result |
|---|---|
| Oberwil, Stgw 90, prone, Präzision | 100 of 100 points, group size 7.9 cm |
| Oberwil, PG 04, kneeling, 4 shots | 40 of 40 points |
| Aesch, Stgw 90, prone, Schnellfeuer | 49 of 50 points, group size 7.9 cm |
| Aesch, K31, prone, 4 shots | 40 of 40 points |
| Shot on the target of a different lane | 0 points |
| Walk through the two houses, side door, stairs | 5 of 5 paths complete |

## 8. Open items

- There is no test in multiplayer and no test on the iPad.
- There is no test that shows if the AI uses the stairs in Aesch.
- The map shows the Unreal warning "Multiple directional lights" in development builds.
