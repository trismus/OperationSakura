# Map 4 «Dunkler Wald» (status 12.12.2026, 17:00)

Request from Christian (12.12.): «ich möchte eine neue Map erstellen: Dunkler Wald». He drew the play area as a polygon (KML) in map.geo.admin.ch.

**Status:** The level is complete and playable in the Mac editor and in `-game` runs. The iOS build with the map is successful (16:54). The iPad test is not done, because the iPad was locked (see «iPad»).

## Decisions (12.12.)
- **Border:** Only the polygon is the play area. Outside the polygon there is only terrain (no objects). Invisible walls stop the player at the polygon edge.
- **Resolution:** 1 m for the full map.
- **Forest:** Forest of today (swissSURFACE3D nDSM, not historical maps).
- **Buildings:** Only farms and roads. No residential or industrial areas.

## Area
- Polygon (13 points) in world-m, `karte.POLY`. Area 7.47 km².
- Raster: E 2'671'500–2'676'000 / N 1'241'000–1'244'500 (4.5 × 3.5 km). Same world origin as the other maps (E 2'670'750 / N 1'242'250).
- `karte.py`, entry `dw` (`SAKURA_KARTE=dw`): `W, H = 4537, 3529`, `S = 0.9920635`, `X0, Y0 = 750, 2250`, `NC, NR = 9, 7`. New function `in_poly(x, y, rand)`. It returns true for all maps without a polygon.
- Heights 381–680 m.

## Terrain
- One landscape `Landscape_DunklerWald` (1 m, grid 8) in `/Game/DunklerWald`. Source: swissALTI3D 0.5 m mosaic.
- After the import, do these steps in this sequence:
  1. `722_dw_streaming.py` (World Partition streaming off).
  2. `dw_merge.sh` (`761`, real editor, not commandlet).
  If you do step 2 first, the merge finds 0 proxies and the visible ground stays flat (see `karte-reusstal.md`).
- Merge result: 63 flat proxies → 0. Saved.
- Masks: `layer_wasser`, `moor`, `nasswald`, `aue`, `spiel` (= polygon).
- Water: 18 blocks `Wasser_DW_*`.
- OSM ditches and drains (`ditch`, `drain`) get a bed (small depression) but no water and no reeds (GRABEN mask, since 12.12. 16:30). Before this change, the game put reeds in open fields.
- Ground material `M_DunklerWaldBoden` = calm aerial image 8192² + detail texture.

## Vegetation
- Canopy: nDSM on the 1-m grid (`742`, `kronendach.npy`). Canopy > 5 m covers 274 ha = 36.7 % of the play area.
- Trees: 36'314 (18'015 from nDSM tops + 18'299 fill trees in closed canopy). No thinning in the forest. Fir share 55 %.
- Bushes 36'260 (undergrowth), reeds 4'290 (density halved).
- Fern Lake: 41'300 instances (ferns 22'000, stones 4'300, herbs 9'000, grass 6'000), only in the play area. ⚠ License open.

## Roads and buildings
- swissTLM3D, cut to the polygon: 42 road actors, 68 km, 3 creek plates. AI road net `Content/Strassen/dunkler_wald.json` (4'869 nodes, 67.6 km).
- Buildings: OSM inside the polygon and not in residential/commercial/industrial land use (buffer 10 m) → 138 IDs (`derived/dw_gebaeude_ids.json`). In the level: 125 buildings (90 gable roof, 13 hip roof, 22 flat), 59 with interiors.
- `330` override for dw: maximum 2 storeys; a flat roof becomes a gable roof (not for greenhouses and garages). Before this change, a farm showed as a 5-storey block.

## Game integration
- `SakuraMaps::All()` entry 4: key `dunkler_wald`, title «Dunkler Wald», level `/Game/DunklerWald`, texture `T_DunklerWald_Karte`, NW (75000 / −225000) cm, size 450000 × 350000 cm. Start A (160000 / −30000), start B at the farm (283100 / −59900). `Find` and `ForLevel` know the map. Backup: `_sicherung/Source_2026-12-12_vor_DunklerWald/`.
- Map texture: LK25, 4500 × 3500, darker outside the polygon, red border (`750`, `751`).
- Border walls: 13 invisible BlockAll walls `Grenze_XX` along the polygon (`721`), hidden in game.
- Mission `Content/Missionen/dw_waldgefecht.json` «Im dunklen Wald»: evening, clouds, planning 20 s, limit 30 min. Rebels «Moorkrähen» (6) attack. Government «Falke» (6) holds the farm, «Bussard» (4) attacks from the east.
- iPad build scripts (`ipad_build_nur.sh`, `ipad_build.sh`, `ipad_build_rt.sh`, `build_ios_testflight.sh`): `-map=…+DunklerWald`.

## iPad
- 12.12. 16:54: iOS build successful (app 1.2 GB). Install and launch failed: «device … could not be unlocked» (iPad locked).
- Next step: unlock the iPad, then run `_dw_auftrag.sh` (install + `ipad_start.sh "/Game/DunklerWald?Mission=dw_waldgefecht" dw`). Read `_log/ipad_start_dw.txt` (memory, Jetsam).

## Photos (Saved/Fotos, `dw_foto.sh`)
- `dw_hof`: farm buildings correct.
- `dw_abend`: evening with clouds, field with reeds at the forest edge (after the ditch fix: 395 reeds remain near this point, no water mask there; acceptable but check again).
- `dw_tannen`, `dw_tannen_mobil`: camera spawns inside a fir. Only the photo position is wrong. Move the position before you use these photos.

## Scripts (Gelaende/scripts)
| Script | Where | Content |
|---|---|---|
| `700_dw_daten.py` | Mac (_tools/py) | Downloads: swissALTI3D 0.5 m, swissIMAGE 0.5 m, LK25 1 m, OSM, TLM, BAFU |
| `710_dw_gelaende.py` | Mac | Heightmap 1 m, masks, bed, water OBJ, aerial image, overview |
| `711_dw_blender_wasser.py` | Blender -b | Water OBJ → FBX |
| `720_dw_level.py`, `721_dw_grenze.py`, `722_dw_streaming.py` | rt_job | Level, landscape, water, sky / border walls / streaming off |
| `730_dw_strassen_daten.py` | Mac | TLM → `strassen_dw.json` (cut to polygon) |
| `740_dw_vegetation.py`, `741_dw_objekte.py`, `742_dw_kronendach.py`, `743_dw_veg_level.py` | Mac / rt_job | Vegetation, trees, farm filter, canopy |
| `744_dw_tannen_lod_diag.py`, `745_tannen_alpha.py` | rt_job | Diagnosis fir LOD / needle material |
| `750_dw_karte.py`, `751_dw_karte_import.py` | Mac / rt_job | Map texture |
| `761_dw_landscape_merge.py`, `dw_merge.sh` | Editor | Merge edit layers and save |
| `dw_lauf.command`, `_dw_auftrag.sh` | Mac (Finder double-click) | Generic launcher (nohup), log `_log/dw_auftrag_out.txt` |
| `dw_foto.sh` | Mac | 4 photos in game |
- Shared scripts changed for dw (backups `_sicherung_<name>_vor_dw.py`): `karte.py`, `310`, `330`, `368`, `369`, `380`, `402`, `403`.

## Learned
- Blender-MCP was not available (addon outdated). Mac commands run through `dw_lauf.command`: Finder double-click starts `_dw_auftrag.sh` in the background.
- A canopy mask from the nDSM gives a much denser forest than OSM/BAFU forest polygons (WALD 125 ha → canopy 274 ha).
- OSM `ditch`/`drain` lines are not water bodies. Do not use them for the water mask.

## Open
- iPad test (unlock iPad first), memory and Jetsam.
- Black «spikes» above firs at distance: the trunk stays visible when the needle cards disappear. The needle material has no texture (procedural), so `745` changed nothing. This problem is on all maps.
- Web mission planner and multiplayer server do not know the map `dunkler_wald` yet.
- Fern Lake license before a TestFlight upload with this map.
- Correct the fir photo positions in `dw_foto.sh`.
- Brückenkopf surroundings (fences, gardens, doors `353`) are not calculated for dw.
