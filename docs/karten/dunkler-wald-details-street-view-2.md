# Dunkler Wald: power line, more farms and moors from Street View (round 2)

Date: 2026-12-19 (11:05 to 12:10). This document adds to `dunkler-wald-hoefe-street-view.md` (round 1, 2026-12-14).

## Task

Christian sent 14 Google Street View links and 3 satellite links. The task was to add more details to the map «Dunkler Wald» and to make the houses agree with Street View. No vehicles.

## Sources

- Street View images: October 2014 (most sites) and June 2021 (Erlihof, Alte Zürcherstrasse).
- Positions of the power line towers: OpenStreetMap (ODbL), file `Gelaende/raw/strom/osm_dw_power.json`.
- Positions of all other objects: aerial image of the map. Check images: `Gelaende/derived/pruef/dw_t1_stalder.jpg` to `dw_t8_buechrueti.jpg`.
- Buechrüti has Street View (Lielistrasse 1). The round 1 document said that it has none. That was an error.

## New and changed scripts

| Script | Where | Function |
|---|---|---|
| `333_dw_plan_hand.py` | VM or Mac | New tables `EXTRA` (OSM buildings outside the play area) and `TUNNEL` (polytunnels). New plan fields `riegel`, `laube`, `ohne_innen`. |
| `335_blender_dw_details.py` | Blender | New. Makes the towers, the wires, the firewood stacks, the silage bales and the fences. |
| `336_dw_details_nach.py` | rt_job | New. Sets the wire and fence mesh to no collision and no shadow. |
| `337_dw_moor_hand.py` | VM or Mac | New. Adds reed groups to `derived/vegetation_dw.json` (entries with `woher: moor_hand`). |
| `322_blender_gebaeude.py` | Blender | 12 new colors. New building type `tunnel`. Half-timber beams (`riegel`) and a wood gallery (`laube`) on houses with interior. New method `Bau.zwei` (face with two sides). |
| `331_blender_gebaeude_karte.py` | Blender | A building with `ohne_innen` gets no interior. |

Backup: `_sicherung/2026-12-19_dw_details_streetview/`.

## Procedure

1. Run `SAKURA_KARTE=dw python3 333_dw_plan_hand.py`.
2. Run `SAKURA_KARTE=dw python3 337_dw_moor_hand.py`.
3. Run `331_blender_gebaeude_karte.py` in Blender with `SAKURA_KARTE=dw`.
4. Run `335_blender_dw_details.py` in Blender with `SAKURA_KARTE=dw`.
5. Close the Unreal editor.
6. Run `rt_job.sh` with `323_bk_gebaeude_import.py`, `336_dw_details_nach.py` and `743_dw_veg_level.py` on `/Game/DunklerWald`.

CAUTION: Run `336` after each run of `323` for the map `dw`. `323` makes all building actors again. Without `336`, the wires and the fences stop persons, vehicles and helicopters.

Time for steps 3 to 6: approximately 2 minutes.

## Power line

- Line EWZ/Axpo 150/150/110 kV (OSM way 44001715): 9 lattice towers in the map, from (4049 / −933) to (4442 / 1941) in map metres. 5 of them are in the play area.
- Line Axpo 110 kV in the north-east corner (OSM way 187248301): 4 smaller towers. They are outside the play area.
- Tower shape from Street View (Reutetal): three cross-arms, insulators at the arm ends, earth wire on the top. Large tower: height 52 m, arms at 30.5 m, 37.5 m and 44.5 m.
- Each span has 6 conductors and 1 earth wire with sag. The wires continue to the first tower position outside the map.
- Mesh `SM_DW_Geb_X_Details` (towers and other solid objects): 18 222 triangles, with collision.
- Mesh `SM_DW_Geb_X_Ohne` (wires, fences): 12 584 triangles, no collision.

## Buildings

### Buechrüti (Street View, Lielistrasse 1)

- 718132722: half-timbered house. White ground floor, timber frame on the upper floor, green shutters, brown tile roof.
- Farmhouse: green shutters and a wood gallery on the south side.
- Link building and 718132721: white walls, orange tile roof, one wood gate.
- 88631954: shed with gray corrugated walls and a brown roof. It was a house with two floors.
- 718132718, 718132719: white annexes.

### Reutetal (Street View from Hornstrasse)

- 718132714: white half-timbered house with green shutters.

### Stalder Hof, Chüewald 136 (Street View)

- 88631978: old wood barn at the road, 8 × 7 m (OSM shows only 23 m²).
- 88631982: large hall with red-brown metal walls and a gray roof.
- 88631962: long shed with red-brown metal walls. It was a house.
- Three firewood stacks below corrugated roofs, east of the road.

### Biogarten Lieli, Hofstrasse (Street View and aerial image)

- Seven polytunnels (40 m to 47 m long). They are not in OSM.
- 390312389: hall with a solar roof. 390312417: hall with wood walls. Both were houses.
- 390312511: large glasshouse.

### Farm at the Alte Zürcherstrasse (Street View from 140 m)

- 391090672: dark wood house on a white ground floor. 391090678, 391090657: orange tile roofs.

### Farms outside the play area

Christian showed these farms in Street View. They are outside the polygon. They have no interior, no roads and no trees.

- Erlihof (Unterlunkhofen), 6 buildings: house with a yellow ground floor, wood upper floor, gray shingle roof and green shutters; barn with a large orange tile roof; shed; hall; two small houses.
- Hornstrasse 8 (Aesch), 10 plan entries and one green tower silo: two white houses with green shutters (each with a wood barn part), a white house in the south, a large stable, three small sheds.

## Small objects

- Litzibuchstrasse: pasture fences on the two sides of the road (wood posts, white tape), 220 m. White fence around the riding arena.
- Silage bales: Litzibuchstrasse, farm at the Alte Zürcherstrasse, Stalder Hof.
- The fences have no collision. Persons and vehicles go through them.

## Moors

- The aerial image of the map already shows the two moors as on the satellite images (clearing shape, paths, tree row).
- Moor north (clearing at 2160 / 130): it had no moor plants, because it is not in the BAFU inventory. New: 70 reed groups and reed belts at two wet positions.
- Moor south (2600 / −70): reed belts at two pond positions.
- Reeds in the level: 4 290 before, 4 748 now.
- The ponds are not made. A flat water surface was below the ground for the most part, because the terrain is not level. `335` has the function `tuempel`, but the call is off. A pond needs a depression in the height map (`710_dw_gelaende.py`).

## Result

- Building plan: 141 entries before, 165 now (115 gable roofs, 11 hip roofs, 19 flat roofs, 12 tanks and silos, 7 polytunnels, 1 arch roof).
- 50 houses have an interior (55 before). Five buildings changed from houses to sheds or halls.
- Blender showed no error. All materials are assigned (68 materials).
- No mission of the map has a point nearer than 3 m to a new object. One point of mission `dw1` is 55 m from a tower.
- Photos in the game (Mac, noon): `Sakura/Saved/Fotos/d_*.png` (mast, Buechrüti, Litzibuch, Reutetal, Stalder Hof, Biogarten, Hornstrasse, Erlihof, moors).
- Photos from the air: put the figure 220 m above the ground with `FotoOrt` and use a pitch of −78 in `FotoBlick`. The photo shows the area from approximately 140 m.

## Not done, not tested

- The iPad build, TestFlight and the game server do not have these changes.
- No test on the iPad. The effect of the two new meshes on the frame rate is not measured.
- No person walked through the changed houses.
- The village Lieli (216 OSM buildings in the play area) is not built. Christian sent one Street View link there (Mythenweg / Spechtstrasse). The decision of 12 December was «only farms and roads».
- No trees were added (birches and the lime tree at Litzibuch, fruit trees at Hornstrasse).
- The wood power poles along Hornstrasse are not made.
- The chain-link fence and the garden fence at Buechrüti are not made.
- The paths in the moors are only in the ground texture.
- The buildings have flat colors. There are no textures for corrugated sheets, timber or tiles.
- The AI drivers were not tested near the towers. The towers have collision.
- The online mission planner does not show the new objects.
