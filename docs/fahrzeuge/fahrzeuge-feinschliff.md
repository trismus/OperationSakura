# Vehicles: polish of quality, interior view, movement and sound (2026-12-19)

Status: in the Mac game (editor module built, assets imported). Not in an iPad build, not in TestFlight, not on the game server.

Request of Christian (2026-12-19, 16:21): polish all vehicles (quality, resolution, interior view, movement, sound). Research the real vehicles on the internet and put the data into the game.

Decisions of Christian:
- Sound: made by calculation, one sound for each vehicle. No downloaded recordings.
- Models: increase the quality of the models that are in the game. No new Meshy models.
- Movement: real data gives the character. The vehicles stay easy to drive.

CAUTION: This work changes the vehicle code. The game server and the clients must have the same code. Before a release, increase `ProjectVersion` and build the server and the iPad app again.

## 1. Research: data of the real vehicles

| Vehicle in the game | Real vehicle | Data used |
|---|---|---|
| Eagle | Mowag Eagle IV | Cummins ISBe, 5.9 l, six cylinders in line, turbo diesel, 184 kW (250 hp). Allison automatic transmission, 5 gears. Maximum speed 110 km/h. |
| Piranha | Mowag Piranha 6×6 | Detroit Diesel 6V-53T, 5.2 l, two-stroke V6 diesel, 300 hp at 2 800 rpm. Automatic transmission. Maximum speed 100 km/h. Combat weight 10.5 t. |
| Pinzgauer | Steyr-Puch Pinzgauer 712 M | 2.5 l four-cylinder petrol engine, air-cooled, 65 kW. Manual transmission, 5 gears. Maximum speed 88 km/h (Swiss data for the 712). The engine is loud. |
| Leopard | Leopard 1 | MTU MB 838 CaM-500, V10, 37.4 l, 830 PS at 2 200 rpm. ZF 4 HP 250 with 4 forward gears. 65 km/h forward, 25 km/h rearward. 42.4 t. Torsion bars. |
| Blackhawk | Sikorsky UH-60 | Main rotor: 4 blades, 258 rpm. Tail rotor: 4 blades, diameter 11 ft, tip speed 699 ft/s (calculated: approximately 1 210 rpm). Two T700 turbines. Maximum speed 295 km/h. |
| Little Bird | MD 500 / MH-6 | Main rotor: 5 blades, diameter 8.05 m. Tail rotor: 2 blades. One Allison 250 turbine (420 shp). Maximum speed 245 km/h (500E). Rate of climb 8.4 to 9.3 m/s. |
| Boot | patrol boat (no specific real boat) | No research. Two marine diesel engines were assumed. |

Calculated sound frequencies:
- UH-60 main rotor: 4 blades × 258 rpm = 17.2 blade passes each second. Tail rotor: 4 × 1 210 rpm = 81 Hz.
- MD 500 main rotor: 5 blades × approximately 490 rpm = 41 Hz. Tail rotor: 2 × approximately 2 900 rpm = 96 Hz.

NOTE: The rotor speeds of the MD 500 (490 rpm and 2 900 rpm) are from the memory of Claude. The research did not confirm them.

Sources:
- Eagle IV: https://armyrecognition.com/military-products/army/armoured-personnel-carriers/wheeled-vehicles/eagle-iv-switzerland-uk and https://www.bundeswehr.de/de/5537910-5537910
- Piranha 6×6: https://issuu.com/dellvzla/docs/fighting_vehicles/s/13416650 and https://en.wikipedia.org/wiki/Mowag_Piranha
- Pinzgauer 712: https://tractors.fandom.com/wiki/Pinzgauer_High_Mobility_All-Terrain_Vehicle , https://silodrome.com/steyr-puch-pinzgauer-six-wheel-drive/ and https://6-wheel-drive.org/vehicles/pinzgauer-6x6.html
- Leopard 1: https://www.tanks-encyclopedia.com/coldwar/West_Germany/leopard-i.php , https://man.fas.org/dod-101/sys/land/row/leopard1.htm and https://wiki.warthunder.com/7264-leopard-i-when-speed-becomes-the-best-armour
- UH-60: https://sikorskyarchives.com/?p=6029
- MD 500: https://mdhelicopters.com/?p=21 , https://globalmilitary.net/aircrafts/md-500 and https://aerospaceweb.org/aircraft/helicopter-m/oh6

## 2. Movement

New fields in `FSakuraVehicleSpec` (`SakuraVehicle.h`): `Accel`, `Brake`, `Reverse`, `SteerDeg`, `Gears`, `bTracked`, `PivotRate`, `LeanPitch`, `LeanRoll`, `LeanStiff`, `LeanDamp`, `LayerSound`, `HeliPitchRate`, `HeliRollRate`, `HeliYawRate`, `HeliSpinUp`, `HeliLift`, `HeliDrag`, `RotorRadius`, `RotorSpin`, `TailSpin`, `InteriorMesh`, `InteriorOffset`, `InteriorScale`.
The values for each type are in `FSakuraTunedSpecs` (`SakuraVehicle.cpp`, before `SpecOf`).

| Type | Maximum speed before → now | Acceleration (cm/s²) | Rearward | Other |
|---|---|---|---|---|
| Eagle | 90 → 110 km/h | 300 | 25 km/h | 5 gears. 0 to 100 km/h in approximately 13 s (measured). |
| Piranha | 97 → 100 km/h | 260 | 22 km/h | 5 gears. |
| Pinzgauer | 83 → 88 km/h | 230 | 20 km/h | 5 gears. Soft body: much roll in a curve (5.5° measured at full lock). |
| Leopard | 65 km/h (no change) | 200 | 23 → 25 km/h | 4 gears. Track steering. |
| Boot | 54 km/h (no change) | 300 | 16 km/h | |

Changes for all ground vehicles:
- The body pitches when the vehicle accelerates or brakes. The body rolls in a curve. A spring and a damper for each type control this movement. The wheels stay on the ground.
- The AI drives at 72 % of the maximum speed, but not faster than 66 km/h. Thus the higher maximum speed of the Eagle does not change the AI speed much.

Leopard (track steering):
- The tank turns on the spot when it does not move: 34° each second.
- In motion, the turn rate decreases to 42 % at maximum speed.
- Steering decreases the speed. Measured: full lock holds 17 km/h, half lock holds 25 km/h.
- Rearward, the steering is mirrored, as with a car.

Helicopters:
- The flight values are now in the spec of each type. The Blackhawk values did not change.
- Little Bird: pitch rate 68°/s (Blackhawk 50), roll rate 100°/s (70), yaw rate 80°/s (55), rotor start time 6 s (8), lift 1.7 g (1.6), more drag.
- Measured rate of climb: Little Bird 10.7 m/s, Blackhawk 9.8 m/s.
- The rotor radius for blade strikes is now 4.0 m for the Little Bird (before: 7.4 m, the Blackhawk value).
- Rotor rotation in the image: Blackhawk 258 rpm, Little Bird 490 rpm.

## 3. Sound

Script: `Gelaende/scripts/650_fz_toene.py` (numpy; it runs in the Linux VM or on the Mac). It writes 11 loops to `Gelaende/export/audio/`. Import: `651_fz_toene_import.py`.
All loops have full periods and circular filters. Thus the loops have no click at the loop point.

| Sound | For | Content |
|---|---|---|
| `S_Motor_Eagle` (new version) | Eagle | six-cylinder turbo diesel, firing frequency 45 Hz, diesel knock, turbo whistle |
| `S_Motor_Piranha` | Piranha | two-stroke V6, firing frequency 75 Hz, brighter and smoother, blower howl |
| `S_Motor_Pinzgauer` | Pinzgauer | four-cylinder petrol engine, 30 Hz, rough exhaust, valve noise, fan noise |
| `S_Motor_Leopard` | Leopard | V10, 50 Hz with a strong 25 Hz part, deep, supercharger whistle |
| `S_Ketten` | Leopard (second sound) | track links, rumble, squeal. Volume and pitch follow the speed. |
| `S_Motor_Boot` | Boot | two marine diesel engines, 39 Hz and 39.5 Hz (one beat in each loop) |
| `S_Bugwelle` | Boot (second sound) | water noise. Volume follows the speed. |
| `S_Rotor_Blackhawk` (new version) | Blackhawk | blade pass 17.5 Hz, tail rotor 81 Hz |
| `S_Rotor_LittleBird` | Little Bird | blade pass 41 Hz, tail rotor 96 Hz, brighter |
| `S_Turbine_T700` | Blackhawk (second sound) | gear whine, compressor whistle, exhaust noise |
| `S_Turbine_A250` | Little Bird (second sound) | higher and sharper |

Code (`ASakuraVehicle::UpdateVisuals`, `UpdateHeliVisuals`):
- The engine pitch follows the engine speed, not the vehicle speed. The engine speed comes from the speed and the gear. At a gear change, the pitch decreases.
- The volume increases when the vehicle accelerates (load).
- A second audio component (`EngineLayer`) plays the second sound.
- Before this work, all ground vehicles and the boat used `S_Motor_Eagle` with a different pitch. The two helicopters used `S_Rotor_Blackhawk`.

## 4. Models

| Part | Before | Now |
|---|---|---|
| Eagle body / wheel | 60 000 / 5 000 triangles | 120 000 / 9 000 |
| Leopard hull / turret | 55 000 / 9 000 | 105 679 / 12 680 |
| Little Bird body / main rotor / tail rotor | 55 000 / 4 000 / 1 500 | 102 624 / 8 000 / 2 975 |
| Boot hull | 55 000 | 110 000 |
| Texture Eagle, Pinzgauer, Leopard | 2048 px | 4096 px (size of the Meshy original) |

- Piranha and Pinzgauer meshes did not change. Their scripts have later corrections (turret cut, round wheels). A new run has a risk.
- The textures of Piranha, Little Bird and Boot stay at 2048 px. Their originals are not larger.
- All vehicle meshes now have 4 LOD levels (100 %, 50 %, 25 %, 12.5 %) from the LOD group `LargeProp`. Thus the iPad draws fewer triangles at a distance.
- Scripts: `fz_modelle.sh` (Blender: `602_meshy_eagle_b.py` and `633_meshy_teile.py`, now with the environment variables `MESHY_ZIEL_RUMPF`, `MESHY_ZIEL_RAD`, `MESHY_FAKTOR`, `MESHY_TEX`), `653_fz_modelle_import.py`, `654_fz_lod.py`.
- `StaticMeshEditorSubsystem.set_lods` does not work in a commandlet (the subsystem is not there). `set_editor_property('lod_group', 'LargeProp')` works.

## 5. Interior view

The game shows an interior mesh to the player when the player sits in a closed vehicle in the first-person view. The mesh now comes from the spec (`InteriorMesh`).

| Vehicle | Interior | Status |
|---|---|---|
| Eagle | old Eagle model with dashboard | no change |
| Piranha | fighting compartment with vision slits | no change |
| Pinzgauer | NEW `SM_Pinz712_Innen`: cab with split windscreen, doors with windows, sheet-metal dashboard, flat steering wheel, engine cover with levers, canvas roof with bows, two benches | driver seat and bench seat examined |
| Leopard | NEW `SM_Leopard_Innen`: driver position with three periscopes, steering bar, instruments; turret interior for the loader with gun breech and ammunition | driver seat and loader seat examined |
| Little Bird | NEW `SM_LittleBird_Innen`: canopy frame, instrument column with gauges, cyclic sticks, pedals, seats | pilot seat examined |
| Blackhawk | interior is part of the model | no change |
| Boot | open boat | no interior necessary |

- Script: `652_fz_innenraeume.py` (Blender). Assets: `/Game/Sakura/Fahrzeuge/Innen/`. Materials: `M_FZ_innen`, `M_FZ_armatur`, `M_FZ_polster`, `M_FZ_metall`.
- Leopard: turret and gun are hidden for the player when the interior shows. Without this, parts of the turret mesh came into the interior.
- The interiors are simple (boxes and frames, no textures).
- Round 2 replaced the interiors of the Leopard and the Piranha with fine models. See `fahrzeuge-feinschliff-runde-2.md`.

## 6. Tests (Mac game, map Brückenkopf)

Test missions in `Saved/Missionen`: `fz_test_eagle`, `fz_test_piranha`, `fz_test_pinz`, `fz_test_leo`, `fz_test_bird`, `fz_test_hawk`, `fz_test_boot`. Photos and logs: `Saved/Fotos/fz_*.png` and `fz_*.txt`.
New log line each 3 s: `SAKURA FAHRWERK: … Gier, Nick, Wank, Gang, Drehzahl, Last, Ton, Schicht`.

- All 7 types: the engine or rotor sound plays (`Ton=1`). Leopard and Boot: the second sound plays in motion (`Schicht=1`).
- Eagle 101 km/h after 13 s. Piranha 100 km/h. Pinzgauer 88 km/h. Leopard 65 km/h. Boot 54 km/h.
- Gears change from 1 to 5 (Leopard: 1 to 4).
- Body pitch at start: 0.7° to 0.8°. Body roll of the Pinzgauer in a curve: 5.5°.
- Little Bird and Blackhawk: start, climb, forward flight and right turn with the test steps of `FotoHeli`.
- AI drivers (`dw_test_gelaendefahrt`, map Dunkler Wald, 96 s, across country): Leopard 591 m (maximum 40 km/h), Piranha 524 m, Pinzgauer 538 m, Eagle 483 m. One collision between Piranha and Leopard. Two vehicles planned their path again one time. No vehicle fell through the ground.
- AI pilot (start of mission `dw2`): the Little Bird started, flew at 105 km/h and descended to land.
- Exterior photos of all types after the model import: materials and wheels are correct.
- Interior photos: Pinzgauer (2 seats), Leopard (2 seats), Little Bird, Eagle, Piranha.

## 7. Not tested, limits

- Claude cannot hear. The sounds were examined only by their spectrum and in the log. Christian must listen to them.
- No test on the iPad. Memory with the 4096 px textures and frame rate are not known.
- No multiplayer test. The server needs a new build.
- The tracks of the Leopard do not move in the image.
- The gauges in the simple interiors (Pinzgauer, Little Bird) have no pointers and no text.
- The Pinzgauer driver sees no dashboard when the view is level. The dashboard is below the view, as in the real vehicle.
- The LOD levels were not examined in the game (no photo from a distance).
- AI tanks in a fight (mission `dw2`, Leopards against Piranhas) were not tested. The tanks come into the mission after a trigger.
- There is no comparison of the AI test with the condition before this work.

## Backups

- Code: `_sicherung/Source_2026-12-19_vor_Fahrzeug_Feinschliff/` (`SakuraVehicle*.*`, `SakuraHeli.cpp`, `SakuraAudio.*`).
- Models, textures, scripts 602 and 633: `_sicherung/2026-12-19_fahrzeuge_feinschliff/`.
- The old sound files `S_Motor_Eagle.wav` and `S_Rotor_Blackhawk.wav` were replaced. The scripts `341_motor_erzeugen.py` and `392_rotor_erzeugen.py` make them again.
