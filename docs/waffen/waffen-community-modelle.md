# Weapon models from the Meshy community

Date: 2026-12-01
Status: Imported into Unreal on the Mac. The iPad build of 19:07 contains the new models and is installed. The game on the iPad was not tested.

## Summary

- 21 of 22 weapon models are now textured models from the Meshy community.
- All 21 models have the CC0 licence. The licence was read on each model page before the download.
- The Glock 17 keeps the procedural model. The community model is an open shell, and the reduction to 8,000 triangles gave a bad result.
- Each model has a maximum of 8,000 triangles and three textures of 1024 x 1024 pixels.
- The weapon data (damage, muzzle position, sight height) did not change.

## Model list

| Weapon id | Community model (file name part) | Note |
|---|---|---|
| stgw90 | Olive Tactical Rifle (SIG 550) | 6,038 triangles in the source |
| ak74 | AK 47 rifle 20260417 | |
| akm | AK 47 20260827 | |
| m4a1 | Black Tactical Rifle | |
| g36 | Dark Sentinel Assault Rifle | 3,856 triangles in the source |
| lmg05 | M249 Saw | Bipod is down |
| pkm | Machine Gun on a Bipod | Bipod is down |
| pg04 | Stryker AS01 Scope | |
| swd | Scoped rifle with wooden stock (Dragunov) | |
| m24 | Realistic but retro sniper | Bipod is down |
| k31 | Mauser Rifle | Not an exact K31 |
| zfk55 | Scoped Wooden Rifle | Not an exact ZfK 55 |
| jagd308 | Vintage Sniper Rifle | |
| flinte | Shotgun Display | |
| p220 | Pistol gun | New mesh and new texture bake |
| makarow | Makarov PM Model | |
| rpg7 | rpg7 traditional 3d | |
| pzf3 | Rocket Launcher | Not an exact Panzerfaust 3 |
| m72 | MW2 AT4 | Not an exact M72 |
| mw81 | Mortar with bipod | Base plate is at the origin |
| mw60 | howitzer (the model is a mortar) | Base plate is at the origin |
| glock17 | none | Procedural model stays |

## Pipeline

1. Chrome downloads the GLB files from meshy.ai to `~/Downloads`.
2. Blender imports each GLB file and joins the meshes.
3. The Decimate modifier decreases each mesh to 8,000 triangles.
4. Blender changes each texture to 1024 x 1024 pixels.
5. Blender aligns each model with the procedural model: same length, same muzzle position, same top height.
6. Blender writes `Gelaende/export/waffen_community/SM_W_<id>.fbx` and `tex/T_W_<id>_{D,N,MR}.png`.
7. `Gelaende/scripts/246_waffen_community_import.py` imports the files into Unreal.
8. `Gelaende/scripts/002_waffen_community.command` starts the import, the weapon show and the iPad build.

The P220 used a different procedure. Blender made a new mesh with a voxel remesh. Then Blender baked the color and the normal map from the source model.

## Unreal assets

- Static meshes: `/Game/Sakura/Waffen/SM_W_<id>` (replaced).
- Textures: `/Game/Sakura/Waffen/Tex/T_W_<id>_D`, `_N`, `_MR`.
- Material: `/Game/Sakura/Materials/M_SakuraWaffeTex`. The green channel of MR is roughness. The blue channel of MR is metallic.
- Material instances: `/Game/Sakura/Materials/MI_WT_<id>`.
- The normal maps come from glTF. The import sets "flip green channel".

## Changed scripts

- Added `246_waffen_community_import.py`.
- Added `002_waffen_community.command`. The parameter `ohne_ipad` stops the script before the iPad build.
- Changed `241_waffen_import.py`. The script does not import a procedural FBX file if a community FBX file has the same name.

## Backups

- `_sicherung/Waffen_2026-12-01_prozedural/` contains the 22 procedural `SM_W_*.uasset` files.
- `Gelaende/export/waffen/` still contains the procedural FBX files.
- `Gelaende/export/waffen_community/waffen_community.blend` contains the prepared models.

## Test results

| Test | Result |
|---|---|
| Unreal import | 21 meshes, one material slot each, no error |
| Weapon show "reihe" on the Mac | Models and textures are correct after the textures load |
| Weapon show "ego" on the Mac | StGw 90 sight aligns with the aim point. No crash. |
| iPad build 19:07 | Build and installation were successful. The app size is 1.0 GB. The start failed because the iPad was locked. |
| Game on the iPad | Not tested |

## Known limits

- The first-person view was examined for StGw 90 and PG 04 only.
- The hand position was not examined for each weapon.
- Projectile models and grenade models (`SM_P_*`) are still procedural.
- Some models are not exact copies of the weapon type (see the table).
- The memory use on the iPad was not measured. The import added 63 textures. 60 of them have 1024 x 1024 pixels.
- `waffen_community.blend` and `waffen_community.blend1` have a size of 525 MB each. You can delete the `.blend1` file.
