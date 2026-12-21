# Dunkler Wald: farm buildings from Google Street View and the aerial image

Date: 2026-12-14 (01:20 to 01:55). This document adds to `karte-dunkler-wald.md` and `hof-litzibuch-nach-fotos.md`.

## Task

Christian sent six Google Maps links and six Street View links. The task was to make the buildings of the map «Dunkler Wald» agree better with these images.

The six sites are Litzibuch, Buechrüti, the farm near Sengelen, Stierenwald, Reutetal and Chüewald.

## Sources

- Google Street View is available at three sites: Litzibuch (October 2014), the farm near Sengelen (November 2013) and Chüewald (October 2014).
- Buechrüti, Stierenwald and Reutetal have no Street View image. The aerial image is the only source there.
- The aerial image of the map (`export/unreal/_dunkler_wald/luftbild_8192.jpg`) gives the positions. It has the same coordinates as the building plan.
- Check images with building outlines, OSM numbers and a 10 m grid: `Gelaende/derived/pruef/dw_s1_litzibuch.jpg` to `dw_s6_chuewald.jpg`.

## New script

`Gelaende/scripts/333_dw_plan_hand.py` changes the plan `derived/gebaeude_dw_plan.json`. It has the same function as `332_rt_plan_hand.py` for the map Reusstal.

| Table | Function |
|---|---|
| `HAND` | Sets fields of one OSM building. `dreh=True` turns the ridge 90 degrees. |
| `TEILE` | Replaces one OSM building with two to four rectangles (house, barn, annex). |
| `RUND` | Adds tanks and tower silos that are not in OSM (type `tank`). |

- The new plan entries have `hand: true` and numbers from 9900000001.
- You can run the script again. The result does not change.
- `330_bk_gebaeude_karte.py` calls the script at the end if `SAKURA_KARTE=dw`.

## Changes in the other scripts

- `322_blender_gebaeude.py`: eight new colors (`holz_grau`, `eternit_grau`, `eternit_braun`, `dach_weinrot`, `backstein`, `silo_gruen`, `tank_weiss`, `tank_petrol`).
- `322_blender_gebaeude.py`: new building type `bogen` (barn with an arch roof). The roof has six strips on each side.
- `331_blender_gebaeude_karte.py`: no change.
- Backup of the scripts and of the plan: `_sicherung/2026-12-14_dw_gebaeude_streetview/`.

## Changes at each site

### Litzibuch

- 390488985 (large barn, 39 × 24 m): arch roof, gray-brown fiber cement. The gable is gray wood. The ground floor is white. Eave 4.4 m, ridge 11.4 m.
- 1187340208, 390488981: gray fiber-cement roof.
- 390488988: brown tile roof.
- 1001862757 (annex along the barn): lower (3.0 m), brown fiber-cement roof.
- The three houses from the photos of Christian (390488992, 390488995, 390488984) did not change.

### Buechrüti

- 88631981 (L shape) is now three parts: house (wood on a white ground floor, orange tile roof, with interior), barn (gray fiber-cement roof, two gates) and a low annex.
- 88631954: brown fiber-cement roof. 718132722: orange tile roof.

### Farm near Sengelen

- 390488976 was a white house with two floors. It is a white tank with a dome (radius 9 m). The building is now a tank.
- 390488977 was a house. It is a gray-blue round tank (radius 6.7 m). The building is now a tank.
- 390488997 and 390488978 (two halls, 73 m long): white walls, low brown fiber-cement roofs.
- 390488990: small red house with an orange roof.
- Three new tower silos (rust brown, 9 m) at the west side of the south hall.

### Stierenwald

- 88631947 (farmhouse) and 88631985: the ridge now points west to east, as on the aerial image. Orange tile roofs.

### Reutetal

- 96385135 is now three parts: house (white, orange tile roof, with interior), barn wing and a low annex.
- 96385160: gray fiber-cement shed with one gate. It was a house.
- 718132714: orange roof.
- One new round slurry tank (radius 5 m) north of the shed.

### Chüewald

- 88631951 is now four parts: white house with three floors and green shutters (south), wood barn below the same ridge line (north), and two annexes.
- One new green tower silo (12 m) at the east side of the farmhouse.
- 88631967 (large cattle hall): dark red roof, wood walls on a concrete base.
- 718132726 (annex of the hall): dark red roof with a slope.
- Four new tower silos north of the hall: two green (14 m), two light gray (9 m).
- 88631944: long gray shed with two gates. It was a house.
- 88631968: orange roof. 88631975: gray roof that follows the outline.

## Procedure

1. Run `SAKURA_KARTE=dw python3 333_dw_plan_hand.py`.
2. Run `331_blender_gebaeude_karte.py` in Blender with `SAKURA_KARTE=dw` (no window: `Blender -b --factory-startup --python`).
3. Close the Unreal editor.
4. Run `rt_job.sh` with `323_bk_gebaeude_import.py` and `743_dw_veg_level.py` on `/Game/DunklerWald`.

Time for steps 2 to 4: approximately 1 minute.

## Result

- The plan had 125 buildings. It now has 141 entries: 97 gable roofs, 11 hip roofs, 21 flat roofs, 11 round tanks and silos, 1 arch roof.
- 55 houses have an interior (58 before). Blender showed no error. All materials are assigned.
- The missions `dw1`, `dw2` and `dw_demo_litzibuch` have no point nearer than 6 m to a new tank or silo.
- Photos in the game (Mac, noon): `Sakura/Saved/Fotos/sv_*.png` (15 photos, all six sites).

## Not done, not tested

- The iPad build, TestFlight and the game server do not have these buildings.
- No person walked through the changed houses. The door positions are in `derived/haeuser_begehbar_dw.json`.
- The solar panels on the hall roofs near Sengelen and Buechrüti are not made.
- The buildings have flat colors. There are no textures for wood, brick or tiles.
- The brick parts and the stable doors of the Litzibuch barn are not made. The ground floor is white only.
- The wall colors at Buechrüti, Stierenwald and Reutetal are an estimate, because there is no Street View image.
- The online mission planner shows the aerial image. It does not show the new tanks and silos as symbols.
