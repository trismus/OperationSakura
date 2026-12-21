# Reusstal: Reuss bridges, monastery St. Martin, treatment plant (ARA)

Date: 2026-12-13 (23:15) to 2026-12-14 (01:10). This document adds to `karte-reusstal.md`, `bruecken-brueckenkopf.md` and `schwimmen.md`.

## Request

Christian gave these tasks:

1. Examine the three bridges across the Reuss on the map Reusstal. A figure must be able to cross each bridge. A boat must be able to go below each bridge.
2. Make the east bridge (Dominilochsteg) and the west bridge (Werd) agree with the photos.
3. Add the monastery St. Martin (Hermetschwil) as a detail of the map.
4. Add details to the treatment plant (ARA Kelleramt) near the Rottenschwil bridge.

The photos from Google Maps were used only as a reference for the shape and the colors. The models are new. No image is in the game.

## Result

- All three bridges are functional: figures, AI squads and the Piranha (Werd) cross them. The AI boat goes below all three bridges at 33 km/h and does not stop.
- Werd is now a flat concrete slab bridge. Dominilochsteg is now a covered wooden bridge. Before, both were generated concrete plates with a hump.
- AI figures now use Werd and Dominilochsteg. Before, they swam through the Reuss.
- The monastery and the ARA agree with the photos (flat colors, simple shapes).
- The iPad build of 2026-12-14 00:53 contains all changes. It is installed on the iPad. The start of the app was not possible (iPad locked). There was no test on the iPad.

## Test before the changes

Test script: `Gelaende/scripts/rt_bruecken_test.sh vorher`. Log: `_log/rt_bruecken_test_vorher.txt`.

| Test | Result |
|---|---|
| Boat, AI driver, 2300 m, below Werd and Rottenschwil | Good. 33 km/h, no stop. |
| Boat, AI driver, 799 m, below Dominilochsteg | Good. |
| Figure on foot across Werd | Good. The AI follower swam through the river. |
| Figure on foot across Dominilochsteg | Good. |
| Piranha across Werd | Good. |

Findings:

- Werd and Dominilochsteg were generated plates (`310_bk_strassen.py`) with an arch above the fairway. Werd: hump of 2.4 m, slope to 16 %. Dominilochsteg: hump of 3.7 m, slope to 13 %. The shape did not agree with the real bridges.
- `SakuraMaps::Crossings` contained only the two Rottenschwil bridges. Thus the AI did not use Werd and Dominilochsteg.
- The two Rottenschwil bridges are correct. The clearance is 2.73 m (truss bridge) and 2.63 m (footbridge). No change.

## New bridges

Data file: `Gelaende/derived/rt_bruecken_hand.json`. The axis of each bridge is the swissTLM3D line. `s` is the distance along the axis from point A.

| | Werd | Dominilochsteg |
|---|---|---|
| Type | Concrete slab, kerbs, tube railing | Covered timber bridge, truss, board parapet, roof with moss |
| swissTLM3D line | 47363327 | 47402232 |
| Point A (world m) | 43.4 / −2500.9 | −1966.6 / 655.3 |
| Point B (world m) | 133.3 / −2512.7 | −1903.2 / 728.6 |
| Deck | s −3.0 to 93.0 (96 m) | s −0.5 to 98.2 (98.7 m) |
| Deck height (m above sea level) | 383.62 to 383.72 | 384.17 |
| Width | Roadway 4.7 m, total 5.5 m | Clear width 3.2 m, roof 5.2 m |
| Lower edge above the fairway | 383.02 | 383.42 |
| Water level | 380.07 | 380.02 |
| Clearance for boats | 2.95 m | 3.40 m |
| Piers | 5 wall piers at s 12, 27, 51, 66, 80 | 2 concrete piers with base at s 30 and 68 |
| Fairway | s 38.9 (span 24 m) | s 49.7 (span 38 m) |
| Mesh | `SM_RT_Bruecke_Werd`, 1020 triangles | `SM_RT_Bruecke_Dominiloch`, 4708 triangles |
| Actor in `/Game/Reusstal` | `Bruecke_Werd` at 4340 / 250090 / 0 | `Bruecke_Dominilochsteg` at −196660 / −65530 / 0 |
| Vehicles | Yes | No (pedestrians only) |

Notes:

- The top of the boat collision box is 1.65 m above the water. The old arch had a clearance of 2.6 m.
- The deck ends are at the height of the ground. A ramp is not necessary.
- Dominilochsteg has guide fences at the two ends. They guide figures into the portal.
- The road band stays on the Werd deck. Dominilochsteg has no road band (timber floor).
- The assets are in `/Game/Sakura/World/Reusstal/Bruecken` (2 meshes, 9 materials `M_BR_*`). The collision is the triangle mesh.

## Changes in the scripts

| File | Change |
|---|---|
| `314_rt_bruecken_hand.py` (new, Blender) | Builds the two bridge meshes from `rt_bruecken_hand.json`. Writes the FBX files and `derived/rt_bruecken_farben.json`. |
| `310_bk_strassen.py` | New list `BRS` (map rt). The road band uses the deck height on these bridges. No generated plate at these bridges. `band: false` removes the road band. |
| `576_rt_bruecken_import.py` (new, commandlet) | Imports the changed road tiles (6_7, 10_13) and `SM_RT_Bachplatten`, makes the materials, imports the bridges, puts the two actors into the level. |
| `578_rt_bruecken_mesh.py` (new, commandlet) | Imports only the two bridge meshes again. |
| `380_strassennetz.py` | A hand-made bridge with `fahrzeuge: false` is not in the vehicle road net. |
| `Sakura/Content/Strassen/reusstal.json` | The edge of Dominilochsteg (nodes 22748 and 22749) was removed. AI vehicles do not go across the covered bridge. |
| `rt_bruecken_job.sh` (new) | Starts a commandlet with its own job file (`tb_job.json`). It does not change `rt_job.json`. |
| `rt_bruecken_test.sh`, `rt_bruecken_fotos.sh` (new) | Tests and photos. Missions `rt_tb_*.json` and `rt_tf_*.json` in `Sakura/Saved/Missionen`. |
| `ue_foto_hg.sh` (new) | Same as `ue_foto.sh`, but the game window starts in the background (`open -g`). |

Backup: `_sicherung/Bruecken_2026-12-13/`.

## Changes in the C++ code

| File | Change |
|---|---|
| `SakuraMaps.cpp` | `Crossings` has a list for Reusstal: the two Rottenschwil bridges, Werd (3844 / 250025 to 13809 / 251333) and Dominilochsteg (−196824 / −65341 to −190085 / −73131). The list for Brückenkopf did not change. |
| `SakuraAIController.cpp`, `GetDeckZ` | Covered bridge: the first hit is the roof. If a part of the same bridge is 2 m to 5 m below, that part is the deck. |
| `SakuraAIController.cpp`, `RouteViaBridge` | A figure that is in front of the bridge head and more than 0.6 m off the axis goes to the axis first. Before, it walked parallel to the bridge and missed a narrow portal. |
| `SakuraAIController.cpp`, `RouteViaBridge` | A figure marks a crossing as "bad" only if a different crossing is nearer than 400 m. At Werd and Dominilochsteg the next crossing is kilometres away. |

## Monastery St. Martin (Hermetschwil)

Reference: photo from the river and swissIMAGE 0.1 m. Overlay of the OSM buildings: `derived/pruef/rt_ov_kloster.jpg`.

- New mesh `SM_RT_Kloster` (2396 triangles), actor `Gebaeude_Kloster` at 0 / 0 / 0. Script: `315_rt_kloster.py` (Blender). It uses the building parts of `322_blender_gebaeude.py`.
- Four wings around the cloister garden: white plaster, brown tile roofs, grey shutters. The wing on the river side has four rows of windows.
- Church in the north-east: high nave, steep roof, high windows, ridge turret with an onion dome (copper green) and a cross.
- Terrace with a stone wall on the river side. Lawn and a small fountain in the cloister garden. Octagonal fountain in the forecourt. Garden wall in the south and west.
- The OSM building 2801729 (the quadrangle) was removed from `derived/gebaeude_rt_plan.json`. It was a flat sheet-metal block.
- Eight adjacent buildings got white walls and brown tile roofs (table `RT_HAND` in `330_bk_gebaeude_karte.py`): 304246153, 304246221, 923779386, 304246182, 304246193, 304246174, 304246165, 304246187.
- The building tiles `SM_RT_Geb_K_6_6` and `SM_RT_Geb_K_6_7` were exported and imported again.

Limits:

- The cloister garden is closed. A figure cannot go into it. The wings have no interior.
- The dormers and the small annexes are not made.

## ARA Kelleramt

Reference: photo from the north-west and swissIMAGE 0.1 m. Overlay: `derived/pruef/rt_ov_ara.jpg`. The ARA is in the mesh `SM_BK_Geb_ARA`. The maps Brückenkopf and Reusstal use the same mesh.

| Part | Change |
|---|---|
| Building 16 | High blue building (10 m) with a green roof. Before: grey, 4.6 m. |
| Tanks 11 and 12 | Blue walls, 7.5 m high. |
| Building 17 | Fair-faced concrete, 5.4 m, blue sign panel (no text, no logo). |
| Buildings 14 and 292 | White containers at the mast. |
| Building 13 | Beige. |
| New | Mobile phone mast (33 m, 2 antenna rings) at 57 / −1055. Low blue annex. Open basin 8 m × 8 m. Scraper bridge with railing across each basin. |

Changes: `321_bk_gebaeude_spec.py` (table and `extra`), `322_blender_gebaeude.py` (7 new colors, functions `raeumer`, `mast`, `kasten`, `schild`), `577_rt_kloster_ara_import.py` (new, commandlet: materials `M_G_*`, meshes, actor).

## Tests after the changes

Test script: `rt_bruecken_test.sh <tag> [filter]`. Logs: `_log/rt_bruecken_test_<tag>.txt`. All runs used the Mac game (`-game`), the final code and the game window in the background.

| Test | Tag | Result |
|---|---|---|
| Boat, AI driver, 2300 m, below Werd and Rottenschwil | nachher | Good. 117 path points, arrived, 30 to 33 km/h, 0 block messages. |
| Boat, AI driver, 799 m, below Dominilochsteg | nachher, n6 | Good. Arrived, 0 block messages. 24 km/h in the river bend after the bridge. |
| Player on foot across Werd, with one AI follower | n4 | Good. The follower crossed on the deck. |
| Player on foot across Dominilochsteg, with one AI follower | n4 | Good. The follower crossed on the deck. |
| Piranha across Werd (player drives straight on) | n3 | Good. Same end point as before the changes. |
| AI squad (3 figures, waypoint on the other bank) across Werd | n5 | Good. 3 of 3 arrived in 45 s. |
| AI squad (3 figures) across Dominilochsteg | n5 | Good. 3 of 3 arrived in 35 s. |

Results before the last corrections (for the record):

- Dominilochsteg without guide fences and without the axis rule: only the squad leader crossed. One figure stopped adjacent to the portal. One figure went down the bank.
- Without the 400 m rule: the follower marked the bridge as "bad" while it waited for the leader. Then it started to run to Rottenschwil (3 km).

The Mac editor module build was successful after each code change.

Photos: `Sakura/Saved/Fotos/tf_*.png` (Werd, Dominilochsteg, monastery, ARA) and `tb_*.png`.

## Findings during the work

- **Input from the user changed test runs.** Christian used the Mac during the tests. Each game window got the focus and received his keyboard and mouse input. The player figure moved, changed seats and changed figures. Results of these runs were wrong. `ue_foto_hg.sh` starts the game window in the background. Then the results were the same as before the changes. Use `ue_foto_hg.sh` for tests when a person uses the Mac.
- **Do not run `330_bk_gebaeude_karte.py` for the map rt without a check.** A full run changed 261 other buildings (the plan file is older than later changes of the script). In this session, only the 9 monastery entries were changed in the plan file. The result of the full run is in `derived/pruef/gebaeude_rt_plan_330_voll_2026-12-13.json`.
- The mission start puts the first figure 3 m east of the start point ("Freier Platz"). Test missions for a narrow bridge must include this offset.
- `GetDeckZ` first read the water level as the deck height (the water surface is `WorldStatic`). The check "same actor" corrected this.
- A follower that waits for its leader can be "stuck" for the bridge logic. Refer to the change in `RouteViaBridge`.

## Procedure: build the bridges, the monastery and the ARA again

1. Change `derived/rt_bruecken_hand.json`, `315_rt_kloster.py` or `321_bk_gebaeude_spec.py`.
2. Bridges: run `314_rt_bruecken_hand.py` in Blender. If the axis or the deck height changed, run `310_bk_strassen.py` (`SAKURA_KARTE=rt`) and `311_blender_strassen.py` for the changed tiles.
3. ARA: run `321_bk_gebaeude_spec.py`, then `322_blender_gebaeude.py` in Blender.
4. Monastery: run `315_rt_kloster.py` in Blender (`SAKURA_KARTE=rt`).
5. Close the Unreal editor. Run `rt_bruecken_job.sh 576_rt_bruecken_import.py 577_rt_kloster_ara_import.py`. For bridge meshes only: `rt_bruecken_job.sh 578_rt_bruecken_mesh.py`. Read `_log/tb_job_log.txt`.
6. Run `rt_bruecken_test.sh nachher` and `rt_bruecken_fotos.sh`.

## Open items

- iPad: no test in this session. Examine the frame rate at the monastery and on Dominilochsteg (4708 triangles, many thin beams).
- The iPad build contains the code state of the other work session at 00:48 (campaign missions, vehicle AI).
- The buildings and bridges have flat colors (no textures for timber, tiles, stone).
- AI vehicles: no test of a route that needs Werd. The Piranha test was a straight drive by the player.
- The tablet map and the mission planner on the web do not show the new bridge shapes.
- The fairway work of 2026-12-06 (scripts 570 to 574) has no project document.
