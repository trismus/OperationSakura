# Reusstal: map details of 2026-12-14 (weir, hide, church, car parks, huts, restaurants)

Date: 2026-12-14 (01:00 to 01:45). This document adds to `reuss-bruecken-kloster-ara.md` and `karte-reusstal.md`.

## Request

Christian sent Google Maps links for eight places on the map Reusstal. Each place must become a detail of the map:

1. Flachsee car park (at the Rottenschwil bridge).
2. Hide at the Flachsee (hut for bird observation).
3. Restaurant Huserhof.
4. Forest hut Hermetschwil-Staffeln.
5. Restaurant Hecht at the Rottenschwil bridge.
6. Church of Oberwil.
7. Forsthaus Breithau.
8. Power station near Bremgarten (weir across the Reuss).

The photos were used only as a reference for the shape and the colors. All models are new. No image and no logo is in the game.

## Result

- All eight places are in the level `/Game/Reusstal`.
- The weir is a new crossing of the Reuss for figures. This is the fifth crossing on the map.
- A figure can go into the hide. The hide has slits to look at the lake and to shoot.
- The cars on the two car parks are static objects with collision. They give cover.
- The colors of the restaurant Hecht also changed on the map Brückenkopf (same mesh).
- The iPad build of 2026-12-14 01:37 contains all changes. It is installed on the iPad. The app did not start because the iPad was locked. There was no test on the iPad.

## Reference data

Folder: `Gelaende/raw/referenz_2026-12-14/`. It contains the photos from the links, eight swissIMAGE images (0.125 m for each pixel) and `orte.json` (coordinates of the places). Overlays with the OSM buildings and a 10 m grid: `Gelaende/derived/pruef/rt_ov2_*.jpg` and `rt_nah2_*.jpg`.

| Place | World m (x east / y north) | Reference |
|---|---|---|
| Flachsee car park | −19 / −874 | Photo of the bridge from the car park, aerial image |
| Hide | −101 / −180 | Aerial image (the photo shows a kingfisher) |
| Restaurant Huserhof | 450 / −137 | Photo of the dining room, aerial image |
| Forest hut Staffeln | −3040 / −67 | Aerial image only |
| Restaurant Hecht | −223 / −922 | Street View, aerial image |
| Church of Oberwil | 811 / 946 | Street View (2 views), aerial image |
| Forsthaus Breithau | −2525 / −861 | Street View, aerial image |
| Weir Bremgarten-Zufikon | −2197 / 1772 | Three panoramas, aerial image |

## Hand-made models

Script: `Gelaende/scripts/316_rt_details.py` (Blender, `SAKURA_KARTE=rt`). It uses the building parts of `322_blender_gebaeude.py`. It writes one FBX file for each place and `derived/rt_details.json` (mesh names, limits, areas without vegetation). Each mesh uses world coordinates. Each actor is at 0 / 0 / 0. The collision is the triangle mesh.

| Mesh | Actor | Triangles | Contents |
|---|---|---|---|
| `SM_RT_Det_Ewerk` | `Detail_Ewerk` | 1858 | Weir body, four piers, five steel gates, railings, crane rails, green gantry crane |
| `SM_RT_Det_Hide` | `Detail_Hide` | 622 | Hut on piles in the water, walls with a slit, reed roof, boardwalk to the bank |
| `SM_RT_Det_Kirche` | `Detail_Kirche` | 160 | Nave, choir, tower with a saddle roof, clock faces, sound openings |
| `SM_RT_Det_Parkplatz` | `Detail_Parkplatz` | 702 | Six cars, one camper, parking sign, information board, two benches |
| `SM_RT_Det_Hecht` | `Detail_Hecht` | 798 | Ten cars on the two car parks of the restaurant, two parking signs, flagpole |
| `SM_RT_Det_Forsthaus` | `Detail_Forsthaus` | 426 | Terrace with steps, stovepipe, fire pit, benches, open shelter with a table |
| `SM_RT_Det_Waldhuette` | `Detail_Waldhuette` | 334 | Fire pit, benches, table, wood pile, chimney |

### Weir of the power station Bremgarten-Zufikon

- The height model already contained the weir as a ridge of ground (381.3 m). The water level is 380.0 m upstream and 368.0 m downstream.
- The new concrete body covers this ridge. The top of the weir is at 381.5 m. It goes from x −2262 to x −2132 (130 m).
- The footpath is on the north side of the top (y 1772 to 1781). A railing divides the footpath from the crane track.
- A ramp of 6 m is at each end. The step to the ground is less than 0.5 m.
- Before, a generated concrete plate with parapets was on the weir (`310_bk_strassen.py`). The new entry `decks` in `derived/rt_bruecken_hand.json` prevents this plate. The road band is now on the top of the weir.
- The weir is for pedestrians only. The edge between the nodes 17212 and 23953 was removed from `Sakura/Content/Strassen/reusstal.json`.
- `SakuraMaps.cpp`: the list `Crossings` for Reusstal has a fifth entry, (−226600 / −177400) to (−212700 / −177400).
- The three buildings of the power station are flat buildings with a dark blue solar roof (OSM 180775160, 180775162, 180775163).

### Hide at the Flachsee

- The floor is 0.9 m above the water (380.9 m). The hut has six sides. The ground below the hut is at 378.0 m.
- Five walls have a slit from 1.15 m to 1.60 m above the floor. A narrow shelf is below each slit.
- The door (1.3 m wide) is on the land side. The boardwalk is 7.6 m long and 1.4 m wide. A short ramp connects it to the bank.
- The OSM building 1111164395 (a house with plaster walls) was removed from the plan.

### Church of Oberwil

- Nave: 24 m × 12 m, walls 8.0 m, ridge 13.5 m above the floor. Choir: 5.5 m × 7.0 m.
- Tower: 5.2 m × 6.2 m on the south side, walls 22.0 m, saddle roof, top at 585.6 m above sea level.
- White plaster, brown tiles. The church has no interior.
- The OSM building 293576572 was removed from the plan.

### Cars

The function `auto()` makes a simple car: body, cabin with glass, four wheels (approximately 70 triangles). The cars have five colors. They do not move.

## Changes to buildings in the plan

Script: `Gelaende/scripts/332_rt_plan_hand.py` (new). It changes entries in `derived/gebaeude_rt_plan.json` and writes the changed tiles to `_reusstal/details_gebaeude_kacheln.json`. It does not make the plan again. `330_bk_gebaeude_karte.py` calls the same function at its end.

| OSM id | Building | Before | Now |
|---|---|---|---|
| 569100844 | Forsthaus Breithau | Grey plaster, tiles, 2 floors | Dark timber, grey roof with a low pitch, 1 floor, interior |
| 1306183349 | Forest hut Staffeln | Flat block with 5 floors | Dark timber hut, 1 floor |
| 391090649 | Restaurant Huserhof | Saddle roof, 3 floors | Hip roof, white, green shutters, 2 floors, interior with timber walls |
| 391090644, 391090656, 391090661, 391090662 | Houses at the Huserhof | Flat roofs or red tiles, 3 floors | Brown tile roofs, 2 floors |
| 391090645, 391090659 | Barns at the Huserhof | Grey flat building, house | Timber barns with solar roofs |
| 180775160, 180775162, 180775163 | Power station | Timber shed, house with hip roof | Flat buildings, solar roofs |

Changed building tiles: 5_4, 6_4, 12_6, 4_8, 10_8, 11_8, 5_10.

Restaurant Hecht (hand plan of the Brückenkopf buildings, `321_bk_gebaeude_spec.py`):

- Building 0 (middle part): cream plaster, brown tiles, green shutters. Before: grey plaster, grey shingles.
- Building 3 (west part): brown roof. Before: dark roof.
- The shape did not change. Thus the doors of the map Brückenkopf stay correct.

Other script changes:

| File | Change |
|---|---|
| `322_blender_gebaeude.py` | 14 new colors (solar roof, timber interior, five car colors, tire, sign blue, steel green, rust, reed roof). |
| `331_blender_gebaeude_karte.py` | A building with `innen_holz` gets timber walls and a timber ceiling in the interior. |
| `310_bk_strassen.py` | `BRS` also reads the list `decks` from `rt_bruecken_hand.json`. |
| `380_strassennetz.py` | A deck with `fahrzeuge: false` is not in the vehicle road net. |
| `579_rt_details_import.py` (new, commandlet) | Makes the missing materials, imports the tiles and the detail meshes, puts the actors into the level, removes vegetation. |
| `rt_details_fotos.sh` (new) | Photos of the details. Missions `rt_td_*.json`. |

The import removed 108 vegetation instances (83 reeds, 22 bushes, 3 trees) at the new objects.

Backup: `_sicherung/Details_2026-12-14/`.

## Tests

All tests used the Mac game with the game window in the background (`ue_foto_hg.sh`).

| Test | Result |
|---|---|
| Player on foot across the weir, with one AI follower (`fuss_wehr`) | Good. The player crossed the weir (153 m in 34 s). The follower walked on the top of the weir. |
| AI squad (3 figures) across the weir (`ki_wehr`) | Good. 3 of 3 figures arrived on the east bank in 40 s. No figure went into the water. |
| Player in the hide, then through the door and along the boardwalk to the bank | Good. Christian moved the figure by hand during the photo run. |
| Photos of all places (`Sakura/Saved/Fotos/td_*.png`) | All objects are at the correct position. No material is missing. |
| Restaurant Huserhof, photo in the dining room | Good. Walls and ceiling have timber colors. |
| Mac editor module build | Successful. |

Notes on the tests:

- Christian used the Mac during the tests and moved the player figure in some test windows. This did not change the automatic run and the AI figures of the two weir tests.
- A start point adjacent to a building can put the figure into the closed building (the game searches for a free place 3 m away). Use `?FotoOrt=<x>,<y>,<z>` to put the figure at an accurate position.

## Procedure: change a detail

1. Change `316_rt_details.py` (hand-made models) or the table `HAND` in `332_rt_plan_hand.py` (plan buildings).
2. If you changed `332_rt_plan_hand.py`, run `python3 332_rt_plan_hand.py`.
3. Run `316_rt_details.py` in Blender (`SAKURA_KARTE=rt`).

CAUTION: Use a tile filter in the subsequent step. Without the filter, the script writes all building tiles and the full list of houses with an interior.

4. Run `331_blender_gebaeude_karte.py` in Blender for the changed tiles only.
5. Close the Unreal editor.
6. Run `rt_bruecken_job.sh 579_rt_details_import.py`.
7. Read `_log/rt_details_import.txt`.
8. Run `rt_details_fotos.sh`.

## Limits and open items

- No test on the iPad. Examine the frame rate at the weir and at the car parks.
- The iPad build contains the code of the other work session at the time of the build (01:33).
- The forest around the two huts is thin in the game. The huts are easy to see from a distance.
- The timber walls look light brown in sunlight. The real huts are darker.
- Restaurant Huserhof: the interior has timber colors on the walls and the ceiling. It has no furniture and no panel pattern.
- The church has no interior and no churchyard wall.
- The cars have no detail (no lights, no number plates). The map Brückenkopf does not have the cars.
- The photo of the car park shows the Rottenschwil truss bridge with two arches and boat signs. The bridge model was not compared with this photo.
- AI vehicles do not use the weir.
- The tablet map and the mission planner on the web do not show the new objects.
