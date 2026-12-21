# Vehicles: polish, round 2 (2026-12-19, 17:14 to 17:57)

Christian examined round 1 (`fahrzeuge-feinschliff.md`) and gave four corrections:

1. The interiors of the Leopard and the Piranha look like Minecraft. They must be much finer.
2. The shooter sees the crew in his view.
3. The crew on the benches of the Little Bird must sit, not stand.
4. The Eagle has rods at the rear chassis that turn with the wheel.

Status: all four points are done in the Mac game. There is no iPad build and no server build with these changes.

## 1. Fine interiors for Leopard and Piranha

The two interiors are new. They have textures, round parts, bevelled edges and many small parts.

| Item | Round 1 | Round 2 |
|---|---|---|
| `SM_Leopard_Innen` | boxes, no texture | 37 948 triangles, 6 materials |
| `SM_Piranha_Innen` | old Meshy part (`Meshy/SM_Piranha_Innen`) | 36 816 triangles, 6 materials, path `Innen/SM_Piranha_Innen` |

Leopard:

- Driver position: three periscopes in an arc with frame, shaft, glass and head pad. Eight gauges with scale, pointer and text. Warning lamps, switch panel, steering yoke, seat, pedals, gear selector, hand brake, intercom box, fire extinguisher, cables with clamps, rivets, driver hatch, lamp.
- Ammunition rack at the left of the driver: 14 rounds in a tube frame.
- Turret: round wall, turret ring with bolts, basket floor of chequer plate. Gun cradle with rings and bolts, breech block, recoil brakes, recoil guard of tubes, case bag. Coaxial machine gun with ammunition box. Stations of the gunner and the commander with seats, sight, hand wheels and dials. Six ready rounds, two radios `SEM 25`, fan, lamps, hatches.
- The loader has three periscopes to the front left. Thus the loader sees the terrain.

Piranha:

- Hull with sloped side walls, as the real vehicle.
- Driver position: three periscopes, eight gauges, warning lamps, steering wheel, seat, pedals, gear selector, hatch.
- Engine wall with service cover, handles, warning sign, switch panel, fire extinguisher.
- Fighting compartment: two benches with five cushions each, back cushions, belts, tube frame, stowage boxes. Four vision blocks with glass on each side. Below each vision block there is a firing port with cover and lever.
- Turret basket: ring with bolts, six tubes, floor plate, gunner seat, ammunition box with feed chute, sight, hand wheel.
- Roof: two crew hatches with frame, ribs, handle and latch. Grab rail, lamps, cables.
- Rear wall: two doors with windows, seals, lock bars, handles and hinges.

Textures (`656_fz_innen_texturen.py`, numpy and PIL):

- Five 512 px textures that repeat: light paint, green paint, steel, chequer plate, canvas.
- One 1024 px atlas with 16 cells: six gauges, warning lamps, switches, radio, warning sign, turret dial and plain colours.

Scripts:

- `fzi_lib.py`: library of parts for Blender (plate with openings, bevelled box, cylinder, torus, tube, rivet, lever, hand wheel, lamp, extinguisher, round, seat, periscope, visor arc, hatch, cable). All parts get UV coordinates.
- `655_fz_innen_fein.py`: builds the two interiors and exports the FBX files.
- `657_fz_innen_fein_import.py`: imports the textures, makes the materials `M_FZI_*` (two-sided, texture as base colour and as weak emissive light, glass is translucent) and imports the meshes with the normals from Blender.
- `652_fz_innenraeume.py` now makes only the simple interiors of the Pinzgauer and the Little Bird.

Corrections after the first photos:

- The paint and the steel looked stained. The noise in the textures is now weaker.
- The teeth of the turret rings looked like blocks. A second ring and a row of bolts replace them.
- The periscope frames were too thick. They are now thinner.
- The loader looked at a wall. The openings are now at the front left. The machine gun and its box are lower.
- The Piranha had a hole between the driver arc and the left wall. A plate closes it.
- The wheels of the Piranha came through the sloped floor into the compartment. The game now hides the wheels when the interior shows.

## 2. Crew in the view of the shooter

Cause: figures in open seats (benches of the Little Bird, hatches) are visible. A neighbour at 70 cm filled the view of the player.

- `ASakuraVehicle::UpdateExtras` hides each occupant that is nearer than 1.4 m to the eye of the local player. This applies only in the first-person view and only on the machine of that player.
- `ASakuraCharacter::SetCrewHiddenLocal` sets the flag and calls `UpdateBodyVisibility` when the flag changes. The first version did not call it. Thus the figures stayed visible.
- Other players and the third-person view see all figures as before.
- Measured on the bench of the Little Bird (seat 2): the neighbour at 94 cm and the copilot at 95 cm are hidden. The crew of the other side (201 cm and 212 cm) stays visible.

## 3. Sitting pose on the benches of the Little Bird

- `ASakuraVehicle::IsSeatSitting`: true for the seats 2 to 5 of the Little Bird.
- `FSakuraAnimState` has the new values `Sit` and `SitYaw`. The animation turns the pelvis to the side of the seat. A two-bone solution puts the thighs forward and lets the lower legs hang. The spine turns the upper body back to the target.
- The player looks out to the side when the player sits down on a bench.
- Photo from outside: the figures sit on the bench with bent knees. They aim to the front of the helicopter because the enemy squad is there.

## 4. Eagle: rods at the wheel

Cause: the wheel mesh is a cut of the front left wheel. The cut was 24 cm too far inside. Thus a piece of the axle, the steering rod and the suspension belonged to the wheel. All four wheels use this mesh, and the piece turned with each wheel.

- `602_meshy_eagle_b.py` now cuts 12 mm inside the tyre flank. A disc closes the inner side of the wheel.
- New wheel: 9 047 triangles. The body did not change (119 999 triangles).
- Photo of the parked Eagle: the rear wheels are clean. The axle parts that stay belong to the body and do not turn.

## 5. Tests (Mac game, map Brückenkopf)

- Build of the editor module: succeeded.
- Photos in `Saved/Fotos`: `k_leo_lader*`, `j_leo_fahrer*`, `j_pir_*`, `k_pir_*` (interiors), `i_bird_bank` (bench view without crew), `i_bank_nah` (crew sits), `h_rad` (Eagle wheels). Small copies are in `Saved/Fotos/_klein/`.
- New test mission: `fz_test_bank` (player on foot, a Little Bird with an allied squad of six on the ground). `fz_test_park` now has a parked Eagle.

## 6. Not tested, limits

- No iPad test. The two interiors have 38 000 and 37 000 triangles. Only the local player draws one of them.
- No multiplayer test. The code changes need a new version, a server build and a client build that agree.
- The Eagle was examined only when parked, not in motion.
- The interiors of the Pinzgauer and the Little Bird are the simple ones from round 1.
- The pointers of the gauges do not move. They are part of the texture.
- The driver views of the Leopard and the Piranha are almost the same. Only the colour and the steering are different.
- A crew member who aims 90° away from the seat direction has a strong twist in the body.
- The old asset `/Game/Sakura/Fahrzeuge/Meshy/SM_Piranha_Innen` is no longer in use. It was not deleted.

## Backups

- Code before round 1 and round 2: `_sicherung/Source_2026-12-19_vor_Fahrzeug_Feinschliff/` (also `SakuraAnim.*` and `SakuraCharacter.*`).
- Script 602 before the change: `_sicherung/2026-12-19_fahrzeuge_feinschliff/`.
