# Weapon System (Waffen-System) – Operation Sakura

Status: 2026-12-03, 08:35. Engine: UE 5.8 C++. Language: ASD-STE100 Simplified Technical English.

## 1. Purpose

The weapon system gives each figure a set of weapons (a loadout). You can assign the loadout per figure, per mission, in the briefing, or on the command line. The system includes ballistics, explosives, smoke, fire, visual effects (FX), sound, first-person view models and weapons on the body. Since 2026-12-03, weapons can also destroy the wheeled vehicles (Eagle, Piranha).

## 2. Arsenal (34 weapons)

| Class | ID | Name / role |
|---|---|---|
| Assault rifle | stgw90, ak74, akm, m4a1, g36 | StG 90 (government), AK-74, AKM, M4A1, G36 |
| Machine gun (MG) | lmg05, pkm | LMG 05 (government), PKM (rebels) |
| Sniper rifle | pg04, swd, m24 | PG 04 (government), SWD (rebels), M24 |
| Hunting rifle | k31, zfk55, jagd308, flinte | K31, ZFK 55, hunting rifle .308, shotgun |
| Pistol | p220, glock17, makarow | P220, Glock 17, Makarov |
| Launcher | rpg7, pzf3, m72 | RPG-7 (scope 2.7×), Panzerfaust 3, M72 LAW |
| Mortar | mw81, mw60 | Mortar 81 mm, mortar 60 mm |
| Fragmentation grenade | hg85, m67, f1, rgd5 | HG 85, M67, F1, RGD-5 |
| Smoke grenade | rauch_weiss, rauch_rot, rauch_gruen, rauch_violett, rauch_gelb | White, red, green, violet, yellow smoke |
| Incendiary | molotow | Molotov cocktail |

Vehicle weapons (not in loadouts): bk30 (30 mm cannon, Piranha turret), m134 (Blackhawk door guns).

Each weapon has one slot: Primaer (primary), Sekundaer (pistol), Werfer (launcher or mortar) or Wurf (thrown).

## 3. Default loadouts

The text format is `weapon:magazines,weapon:magazines,...`. For thrown weapons the number is the quantity.

| Figure | Team | Loadout |
|---|---|---|
| Rabe | Rebels | ak74:6, makarow:3, f1:2, rauch_weiss:2, rauch_violett:1 |
| Nadel | Rebels | akm:6, rgd5:2, molotow:1 |
| Kessel | Rebels | pkm:3, makarow:2, f1:1 |
| Geist | Rebels | swd:6, makarow:2, rauch_weiss:1 |
| Bonbon | Rebels | flinte:30, makarow:3, rauch_weiss:3 |
| Funke | Rebels | akm:4, rpg7:2, molotow:3 |
| Brand | Government | stgw90:6, p220:3, hg85:2, rauch_weiss:2, rauch_gruen:1 |
| Hug | Government | stgw90:6, hg85:2, rauch_weiss:1 |
| Moser | Government | lmg05:3, p220:2, hg85:1 |
| Keller | Government | pg04:6, p220:3, rauch_weiss:1 |
| Frei | Government | stgw90:4, p220:3, rauch_weiss:3 |
| Lang | Government | stgw90:5, pzf3:1, hg85:2 |

## 4. Assign weapons to a figure

The system uses the first loadout that it finds, in this sequence (highest priority first):

1. Command line: `?Ausruestung=<loadout 1>|<loadout 2>|...`. The sequence is the squad sequence.
2. Briefing screen: select "Waffe" or "Werfer" for each squad member. The summary line shows the total mass in kg.
3. Mission file: key `"ausruestung"` in the squad entry.
4. File `Content/Sakura/Daten/Ausruestung.json`: one loadout for each figure name.
5. Built-in defaults (table in section 3).

To change weapon values, edit `Content/Sakura/Daten/Waffen.json`. Use the German keys (for example `kadenz`, `schaden`, `magazin`). The key `"hinweis"` in the file lists all keys. You do not have to compile the code again.

To show the full arsenal in the log, start the game with `?WaffenListe`.

## 5. Controls

| Action | Keyboard / mouse | Touch (iPad) |
|---|---|---|
| Fire | Left mouse button | Fire button |
| Throw (grenade) | Hold the left mouse button. A longer hold gives more distance (50 % to 100 % in 0.8 s). | Fire button |
| Next / previous weapon | Q or mouse wheel down / mouse wheel up | Weapon button ("Waffe") |
| Reload | R | Reload button |
| Fire mode (single, burst, automatic) | Y or Z | – |
| Zeroing up / down (mortar: distance) | Page Up or + / Page Down or − | Zero buttons |
| Quick throw | K | Grenade button |
| Mortar: aim with the crosshair | Hold the right mouse button | ANSCHLAG button |
| Mortar: target on the map | M, then click on the map | KARTE, then tap on the map |

After a quick throw, the figure selects the previous weapon again.

### 5.1 Use the mortar

1. Select the mortar (Werfer slot). Wait until the figure sets it up (4 s).
   Result: The figure kneels. The HUD shows the distance, the direction and the flight time.
2. Set the target. Use one of these procedures:
   - Crosshair: Turn the view to the target. Push ANSCHLAG (right mouse button). Put the crosshair on the target. The camera moves behind and above the mortar. The distance follows the crosshair (steps of 5 m).
   - Map: Open the map (KARTE or M). Tap the target on the map. The view turns to the target and the distance changes. Close the map.
   - Keys: Set the distance with Page Up / Page Down (25 m steps).
3. Make sure that the green arc ends in the orange ring at the target.
4. Push FIRE.
   Result: The arc goes off while the round flies. The HUD shows "GRANATE IM FLUG" and the time to impact.

NOTE: The orange column (35 m high) shows the impact point from far away. The dashed line on the ground shows the line of fire. On the map, the dashed circles show the minimum and the maximum range. The orange line and the ring show the impact point.

NOTE: While the mortar is set up, a tap on the map sets the mortar target, not a movement order. To give movement orders, select another weapon.

## 6. Architecture

### 6.1 Source files (Sakura/Source/OperationSakura/)

| File | Function |
|---|---|
| SakuraWeapons.h/.cpp | Weapon definitions (`FSakuraWeaponDef`), registry, loadout format, JSON override. |
| SakuraArmory.h/.cpp | Component `USakuraArmory` on each figure. Ammunition, actions, fire modes, AI fire, view model, weapons on the body, rocket aim, mortar aim aid, mortar target from the map. |
| SakuraBallistics.h/.cpp | Bullet simulation, hit zones, explosion damage (figures and vehicles), smoke volumes, mortar elevation. |
| SakuraExplosive.h/.cpp | Actor `ASakuraExplosive` for grenades, rockets, mortar rounds, smoke and fire. Flight look (streak, motor light, smoke trail). |
| SakuraFx.h/.cpp | Actor `ASakuraFxHost`. Pooled particles, tracers, casings, marks, lights, camera shake. |
| SakuraHeli.cpp | Vehicle damage: helicopter and (since 2026-12-03) wheeled vehicles. |
| SakuraTablet.cpp | Tactical map. Since 2026-12-03 also the mortar range, line of fire and impact point. |
| SakuraWaffenSchau.cpp | Test harness `?WaffenSchau=`. |

Changed files: SakuraCharacter, SakuraAIController, SakuraHUD, SakuraHudWidget, SakuraTouch, SakuraMission, SakuraGameMode, SakuraPlayerController, SakuraScreens, SakuraVehicle, Config/DefaultInput.ini, Config/DefaultGame.ini.

### 6.2 Network

- The server controls ammunition, actions and damage.
- The owning client predicts its own shots for fast feedback.
- Other clients get shots and handling through `Multicast_Shot` and `Multicast_Handling`.
- The network uses a stable weapon index, not the weapon name.
- Vehicle health and the destroyed state replicate. Each client makes the smoke and fire of a damaged vehicle itself.
- The mortar distance goes to the server with `Server_SetZero` (maximum 4 times each second while you aim).

### 6.3 Ballistics

- Bullets fly in a world subsystem with gravity (981 cm/s²) and air drag.
- Each step is a maximum of 40 m. The trace channel is "Weapon".
- Hit zones: head ×4, arms and legs ×0.6. The government vest gives ×0.8 on the torso.
- Bullets can ricochet and can go through leaves.
- A bullet near the listener makes a supersonic crack or a whizz sound. It also tells the AI that it is under fire.
- The system calculates the zeroing angle with a simulation and keeps the result in a cache.

### 6.4 Explosives, smoke and fire

- Each explosive has a fuse, an arming distance and, if applicable, a rocket motor.
- The launch velocity is in world space (`bInitialVelocityInLocalSpace = false`). See section 11.
- A rocket starts at the muzzle of the figure. It flies to the point under the crosshair (camera trace). See section 11.
- While the motor burns (1.3 s), a rocket flies straight. Then it sinks slowly (0.25 g).
- A mortar round has air drag (K = 0.00002 1/m). The game and the firing table use the same drag.
- The blast does damage only if the target is not behind cover (3-point check). A prone figure gets ×0.55 damage.
- Smoke volumes stop AI sight through more than 3.5 m of smoke.
- Fire (molotov) does damage over time.
- The mortar calculates a high-angle elevation (55° or more) from the charge list and adds dispersion.

### 6.5 Visual effects

- The effects do not use Niagara. `ASakuraFxHost` uses a pool of plane meshes that turn to the camera.
- Material instances are in `/Game/Sakura/FX`.
- The light values agree with the project light units (sun = 10 lux, street lamp = 260 cd).
- Rocket in flight: an orange streak (6.5 m) and a point light (350 cd) while the motor burns, then a grey streak. The smoke trail has one puff each 3 m.
- Mortar round in flight: a white streak (11 m) and a thin smoke trail.
- A streak becomes wider with the distance to the camera. Thus you can see it at 500 m.
- Explosions: the size increases with the distance to the camera (factor 1 at 120 m or less, maximum 2.4).

### 6.6 Weapons on the figure

- First person: a static mesh on the camera that only the owner sees. It has hip and aim positions, recoil, sway and reload movement.
- Third person: the active weapon is in the hand. The primary weapon and the launcher go on the back (bone spine_04). The pistol goes in a holster on the right thigh (bone thigh_r).
- The code calculates the back and holster rotation from the bone pose. Thus the pistol points down and the rifle goes diagonally across the back.
- A figure with a launcher always uses the aim pose (launcher on the shoulder). The lowered pose is not used for launchers.

### 6.7 AI

- The AI fires short bursts or single shots at a controlled rate.
- The AI uses a launcher against vehicles or groups at 40 m to 300 m.
- The AI throws grenades at 12 m to 30 m and at the last known enemy position.
- The AI throws smoke when it is hurt.
- A stationary AI with a mortar fires at team contacts farther than 150 m.
- The AI does not get into a destroyed vehicle.

### 6.8 Vehicle damage (Eagle, Piranha)

Each vehicle has 100 health points.

| Damage source | Calculation |
|---|---|
| Bullet | (damage − armor) × factor. Eagle: armor 60, factor 0.2. Piranha: armor 150, factor 0.15. |
| Explosion | damage × blast factor × anti-armor value. Blast factor: Eagle 0.6, Piranha 0.32. |
| Anti-armor value | RPG-7 1.0, Panzerfaust 3 1.35, M72 0.85, mortar 0.6, grenades and other blasts 0.35. |
| Distance | The code uses the distance to the hull (box), not to the center. A rocket (shaped charge) does full damage only up to 1.2 m from the hull. Other blasts decrease quickly (effective radius = 40 % of the blast radius, minimum 1.5 m). |

Hits until the vehicle is destroyed (calculated from the values above; tested in the game: RPG-7 against the Eagle and Panzerfaust 3 against the Piranha):

| Weapon | Eagle | Piranha |
|---|---|---|
| RPG-7 hit | 1 | 2 |
| Panzerfaust 3 hit | 1 | 1 |
| M72 hit | 1 | 2 |
| 30 mm cannon | 2 | 4 |
| Rifle, MG | Almost no damage | No damage |

Damage states:

- Below 60: smoke from the engine.
- Below 30: dark smoke, small flames, maximum speed 45 %.
- 0: explosion, all occupants die, splinter blast (12 m). The wreck becomes black. It burns for 60 s, then the fire decreases for 40 s. After that it gives smoke.
- A destroyed vehicle does not move. Nobody can get in.
- The HUD of an occupant shows "ZUSTAND n %" or "ZERSTÖRT".
- Bullets damage a vehicle of the other team or an empty vehicle.

## 7. Assets and scripts (Gelaende/scripts/)

| Script | Function |
|---|---|
| 240_waffen_modelle.py | Blender script. Makes 22 weapon models, projectiles, grenades and casings in `export/waffen/*.fbx`. |
| 241_waffen_import.py | UE Python script. Imports meshes, textures and sounds. Makes FX materials and weapon materials. |
| 242_waffen_audio.py | Makes 80 synthetic WAV sounds in `export/audio_waffen`. |
| 243_waffen_texturen.py | Makes 9 FX textures in `export/waffen_fx`. |
| 244_waffen_katalog.py | Blender script. Renders each weapon model (side view) to `export/waffen_katalog`. |
| 245_waffen_tafel.py | Python script. Makes the arsenal poster `Waffen_Arsenal.png`. |

Model frame: grip at the origin, muzzle at +Y, Z up. The Blender export mirrors Y because the UE FBX import mirrors Y again.

To make all assets again:

1. Run `242_waffen_audio.py` and `243_waffen_texturen.py` with Python 3.
2. Run `240_waffen_modelle.py` in Blender in background mode.
3. Run `Gelaende/scripts/ue_py.sh 241_waffen_import.py`.
   Result: The log is in /tmp/ue_py.log. The exit code is in /tmp/ue_py.exit.

Patch scripts of 2026-12-03 (already applied): `_tools/waffen/patch_werfer1.py`, `patch_werfer2.py`, `patch_werfer3.py`, `patch_fahrzeugschaden.py`, `patch_schau_werfer.py`, `patch_moerser_karte.py`.

## 8. Test

Start the game with `?WaffenSchau=<mode>`. The photos go to `Sakura/Saved/Fotos`.

| Mode | Test |
|---|---|
| ballistik | Ballistic tables in the log. |
| ego | First-person view for 10 weapons: hip, aim, shot, reload, throw. |
| fx | Grenade, mortar, tracers, impacts, muzzle flash, rocket, smoke, fire. |
| reihe | Line of all models. |
| werfer | Third-person view. RPG-7 against an Eagle (70 m), Panzerfaust 3 and M72 against a Piranha (105 m). Photos of aim, flight, impact, fire and wrecks. |
| moerser | Mortar set-up, aim with the crosshair, arc from the side, flight of the round, impact from the player view, target from the map. |
| (empty) | Modes ballistik, ego, fx and reihe. |

Example:

```
UnrealEditor Sakura.uproject "/Game/Geisshöfe?Mission=geisshof_halten?Zeit=mittag?Wetter=klar?Foto=wf1?WaffenSchau=werfer" -game -windowed -ResX=1180 -ResY=820
```

For weapons on the figures, use `?FotoParade=ziel?FotoSatz=reihe`.

Log lines for the analysis: `SAKURA RAKETE`, `SAKURA SPRENGKOERPER` (launch, impact with the hit actor, dud), `SAKURA SPRENG`, `SAKURA FAHRZEUGSCHADEN`, `SAKURA MOERSER` (also "Ziel von der Karte").

## 9. Test results

### 2026-11-25

- Build: OK.
- Verified with photos: view models, aim, scopes (PG 04, RPG-7), tracers, impacts, explosions, mortar smoke column, fire, smoke, smoke blocks AI sight.
- Verified with photos: hand weapons, launcher on the back, pistol holster.
- The muzzle flash is emitted (log shows particles). The screenshots do not clearly show it, because the flash lasts only 0.065 s.

### 2026-12-03 (Mac, Geisshöfe)

- Build: OK.
- RPG-7: hit on the Eagle at 68 m. The Eagle was destroyed.
- Panzerfaust 3: hit on the Piranha at 106 m. The Piranha was destroyed.
- The rocket streak, the impact flash, the burning wreck and the black smoke column are visible in the photos.
- Mortar: set distance 225 m, impact at 226 m to 231 m. The arc, the impact ring and the round in flight are visible. The impact at 228 m is visible from the player position.
- Mortar target from the map: tap at 431 m. The view turned to 148°. The HUD showed 430 m.
- Launchers in third person: the figure holds the launcher on the shoulder.

### 2026-12-03, iPad build

- `Gelaende/scripts/ipad_build_nur.sh` (maps Geisshöfe, Brueckenkopf, Reusstal), 08:28 to 08:32: BUILD SUCCESSFUL, app 1.0 GB, installation OK.
- The start failed because the iPad was locked. The game on the iPad was not tested.

## 10. Known limits

- The sounds are synthetic placeholders. Projectile and grenade models are still procedural.
- No test of the new weapon functions on the iPad. No performance measurement.
- No multiplayer test (the vehicle damage and the mortar aid are built for network play, but not examined).
- From a low position (prone, kneeling) the crosshair does not reach far ground. Then use the map or Page Up / Page Down.
- In the player view from behind, the mortar arc is almost a vertical line, because the arc is in the view plane.
- While the mortar is set up, a tap on the map does not give a movement order.
- No repair of vehicles. A wreck stays on the map.
- The occupants of a destroyed vehicle die. There is no escape with damage.
- No AI combat test with the full arsenal.
- The old character fields `Damage`, `DoFire` and `Multicast_FireFx` are not used now. You can remove them.
- Backups of the source: `_sicherung/Source_2026-11-25_vor_Waffen`, `_sicherung/Source_2026-12-03_vor_Werfer_Fahrzeugschaden`.

## 11. Change log

### 2026-12-03

#### Fixed

- Fixed the direction of all projectiles. `UProjectileMovementComponent` used the launch velocity in local space. The actor was already turned to the flight direction, so the direction turned two times. At 90° view direction a rocket flew backwards. A mortar round with 60° elevation flew with 120°. Thrown grenades had the same error.
- Fixed the start point of rockets. For the player, the rocket started at the camera. In third person, the camera is 3.8 m behind the figure, so the rocket came from behind the figure. Now the rocket starts at the muzzle and flies to the point under the crosshair.
- Fixed the mortar range. The round had no air drag in the game, but the firing table had drag. Now both use the same drag. Set 225 m gave an impact at 226 m.
- Fixed the launcher pose in third person. The lowered pose turned the tube up and back. Now a launcher stays on the shoulder.

#### Added

- Added a visible flight: streak, motor light and a closed smoke trail for rockets; a white streak for mortar rounds.
- Added the mortar aim aid: arc, impact ring, column at the impact, dashed ground line. Aim with the crosshair (ANSCHLAG), observer camera behind and above the mortar, HUD with flight time and "GRANATE IM FLUG".
- Added the mortar target on the tactical map: range circles, line of fire, impact ring. A tap sets direction and distance.
- Added damage to wheeled vehicles (section 6.8): armor, anti-armor value per weapon, smoke, fire, explosion, wreck.
- Added the weapon field `AntiArmor` (anti-armor value).
- Added the test modes `werfer` and `moerser`.

#### Changed

- Changed the hip spread of launchers from 3° to 0.6°. A launcher is always fired from the shoulder.
- Changed the explosion size: larger base size, and larger with the distance to the camera.
