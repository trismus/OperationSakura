# Dunkler Wald: interiors of the houses (rooms, textures, windows, doors)

Date: 2026-12-19 (12:10 to 12:35). This document adds to `haeuser-begehbar-brueckenkopf.md` and `dunkler-wald-details-street-view-2.md`.

## Task

Christian: «lass uns die begehbaren häuser noch schön machen, innen drinn».

Decisions of Christian (2026-12-19):

- Content: rooms with interior walls, floors and walls with texture, windows and house doors.
- Furniture: not selected. There is no furniture.
- Scope: only the map «Dunkler Wald» (50 houses with interior).

## Result

| Part | Before | Now |
|---|---|---|
| Floor plan | One open room on each floor | 258 interior walls in 44 houses. Each wall has an opening 1.4 m wide and 2.1 m high. |
| Floor | Brown color | Wood boards (12.5 cm) |
| Walls and ceiling | Light color | Plaster houses: white plaster. Wood houses: wood panels and a wood ceiling with beams. |
| Stairs | Gray color | Dark wood |
| Windows | Open holes | White frame with a center post and glass that you can see through: 1 221 windows |
| House doors | No doors on this map | 50 doors that open and close (`ASakuraDoor`). 10 doors are open at the start. |

- The windows have no collision. Persons climb and shoot through the windows as before.
- The six houses without interior walls: five have a hip roof (no rectangular floor plan). One small house (88631985, 86 m²) had no free position for a wall.

## Rules for the interior walls (`_zimmer` in `322`)

- Each floor gets one wall across the house, near the center. A house with an inner length of more than 14 m gets two walls across (at one third and at two thirds).
- Each part between these walls gets one wall along the house, if the part is 5 m long or more and the house is 7.5 m deep or more.
- A large farmhouse (20 m × 16 m) gets a maximum of six rooms on each floor.
- A wall does not touch the stairs, the stair hole, the area behind the house door or a window.
- Each room has a minimum size of 2.4 m to 2.6 m.
- The opening width is 1.4 m. The AI navigation needs this width.
- The wall thickness is 12 cm.

## Textures

- `338_dw_innen_texturen.py` makes six textures (512 × 512, one texture = 2 m × 2 m): `boden`, `treppe`, `innen`, `innen_holz`, `decke`, `decke_holz`. No images from other sources.
- Folder: `Gelaende/export/assets/dunkler_wald/tex/`.
- `323` uses a texture for a material if the file `tex/T_G_<name>.png` is in the asset folder of the map. Only the map `dw` has this folder. The other maps do not change.
- The faces of a house with `ausbau` get UV coordinates in the frame of the house (box projection, 1 UV unit = 2 m).
- A house with wood walls (`wand` starts with `holz`) gets wood panels inside (`innen_holz`).

## Changes in the scripts

| Script | Change |
|---|---|
| `322_blender_gebaeude.py` | `Bau` keeps a UV frame for each face (`R`, `rahmen`). `objekt()` sets the UV coordinates before the triangulation. New functions `_zimmer` and `_fensterrahmen`. New global `FENSTER_BAU`. New colors `fensterglas`, `fensterrahmen`. New field `zimmerwaende` in the house data. |
| `331_blender_gebaeude_karte.py` | For `dw`: each house with interior gets `ausbau`. All windows go into the mesh `SM_DW_Geb_X_Fenster`. |
| `323_bk_gebaeude_import.py` | Texture materials (see above). The material `fensterglas` is translucent. |
| `336_dw_details_nach.py` | Also sets `Gebaeude_X_Fenster` to no collision and no shadow. |
| `338_dw_innen_texturen.py` | New. Makes the textures. |
| `353_tueren_setzen.py` | No change. It ran for the map `dw` for the first time. |

Backup: `_sicherung/2026-12-19_dw_innenraeume/`.

## Procedure

1. Run `python3 338_dw_innen_texturen.py` (only if the textures change).
2. Run `331_blender_gebaeude_karte.py` in Blender with `SAKURA_KARTE=dw`.
3. Close the Unreal editor.
4. Run `rt_job.sh` with `323`, `336`, `353` and `743` on `/Game/DunklerWald`, in this sequence.

CAUTION: Run `336` after each run of `323` for the map `dw`. Without `336`, the window glass stops persons and bullets.

## Numbers

- Building meshes: 36 845 triangles (30 137 before). Window mesh: 29 304 triangles.
- Materials: 70.
- Blender showed no error for the 50 houses.

## Not done, not tested

- The iPad build, TestFlight and the game server do not have these changes.
- No test on the iPad. The cost of 1 221 translucent windows on the iPad is not measured.
- No person walked through all rooms. Photos from the inside with the final floor plan exist for two houses (Buechrüti, Chüewald): `Sakura/Saved/Fotos/i_buech_*.png`, `i_chuewald_a.png`. The photos `i_riegel_*` and `i_litzi_*` show an earlier floor plan with fewer walls.
- The AI was not tested in the houses with the new walls. The navigation mesh is dynamic.
- No furniture, no lamps, no interior doors (only openings).
- The other maps (Brückenkopf, Geisshöfe, Reusstal) have no interior walls, no textures and no window frames.
- The exterior walls have flat colors.
