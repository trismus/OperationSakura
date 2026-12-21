# Dunkler Wald: farm Litzibuch from photos, demo mission

Date: 2026-12-12 (22:00 to 22:55). This document adds to `karte-dunkler-wald.md` and `figuren-v7-setcards-alpha-bravo.md`.

## Demo mission

- File: `Sakura/Content/Missionen/dw_demo_litzibuch.json`, name «Demo: Litzibuch gegen Buechrüti».
- Squad Alpha (player, 7 figures) starts at the farm Litzibuch: UE (290000 / −61500).
- Squad Bravo (AI, 7 figures, behavior `halten`) starts at the farm Buechrüti: UE (349600 / −63000). The distance is approximately 600 m.
- Noon, clear, planning 30 s, limit 30 min.
- Test on the Mac: the mission loads with 14 figures. No error. Christian started the mission at 22:16.

## Litzibuch from the photos of Christian

Christian sent two photos (view from the south-east): three houses with orange-red tile roofs, dark wood on the upper floor, light masonry on the ground floor, wide eaves, a gravel road, a large tree, a pond with reeds, forest behind.

The aerial image shows which OSM buildings are these houses (`derived/pruef/litzibuch_luftbild.jpg`).

| OSM id | Building | Wall | Ground floor | Roof | Floors | Shutters | Gates |
|---|---|---|---|---|---|---|---|
| 390488992 | Farmhouse east (24 × 12 m) | holz_dunkel | putz_weiss | ziegel_orange | 2 | green | 1 |
| 390488995 | Farmhouse middle (20 × 13 m) | holz_braun | putz_creme | ziegel_orange | 2 | none | 0 |
| 390488984 | Small wooden house south (11 × 8 m) | holz_dunkel | putz_weiss | ziegel_orange | 2 | none | 0 |
| 390488985 | Riding hall / stable (39 × 24 m) | holz_braun | – | dach_braun | 0 | none | 2 |
| 390488988 | Building at the hall | holz_dunkel | putz_grau | dach_dunkel | 2 | none | 0 |
| 1187340208 | Stable with metal roof | holz_braun | – | blech_grau | 0 | none | 1 |

### Changes in the scripts

- `330_bk_gebaeude_karte.py`: new table `DW_HAND` (only for `SAKURA_KARTE=dw`). New plan fields `wand_eg` (wall material of the ground floor) and `vordach` (eaves in metres). Backup: `_sicherung_330_vor_litzibuch.py`.
- `322_blender_gebaeude.py`: new color `ziegel_orange`. The gable-roof house and the house with interior use `wand_eg` for the ground floor and `vordach` for the eaves. Buildings without these fields do not change. Backup: `_sicherung_322_vor_litzibuch.py`.
- Procedure: `330` → `331` (Blender) → `rt_job.sh` with `323_bk_gebaeude_import.py` and `743_dw_veg_level.py` on `/Game/DunklerWald`. Time: 2 minutes.

### Result

- 125 buildings, 58 with interior, no error.
- Photos: `Sakura/Saved/Fotos/dw_litzibuch_so.png`, `dw_litzibuch_s.png`, `dw_litzibuch_nah.png`.
- The roofs, the wood and the light ground floor agree with the photos. The buildings have flat colors and simple shapes.

## Open items

- No textures on the buildings (wood boards, tiles, half-timber of the white house).
- The roof color is lighter in the game than on the photos. Make `ziegel_orange` darker if necessary.
- The large tree at the road, the orchard, the hedge and the pond with reeds are not made from the photos. The trees come from the height model.
- The ground at the farm shows the aerial image (sand of the riding arena).
- Reeds: the count of `SM_Schilf` in the level after the new run of `743` was not read. Examine it.
