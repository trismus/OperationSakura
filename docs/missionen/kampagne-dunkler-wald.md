# Campaign "Dunkler Wald" (start 2026-12-13, 04:10)

## Decisions of Christian (2026-12-13)

- The campaign builds on his mission with the share code 64X3UC ("Willkommen im Wald", map Dunkler Wald).
- The campaign must show the player all vehicles and all enemy types.
- Mission 1 ends when a helicopter collects the team at Stierenwald. Then an outro shows the helicopter that takes off and disappears in the sky.
- Mission 2 starts with a landing in a small helicopter in the moor near Fronwald. A squad of four gets out. Then the squad goes to Sengelen. There, a large tank battle is in progress: Piranha of the Rebels against Leopard of the Government.
- Missions 3 to 6 are a proposal of Claude. Christian did not confirm them.

## Places (UE cm, from the swisstopo names)

| Place | X | Y | Note |
|---|---|---|---|
| Litzibuch | 287000 | -58400 | farm, parked Pinzgauer in mission 1 |
| Stierenwald | 375286 | -97840 | open field, landing zone of mission 1 |
| Sengelen | 250250 | -58100 | west part of the large clearing (X 225000 to 315000, Y -110000 to -40000) |
| Fronwald | 277600 | 4500 | forest |
| Moor near Fronwald | 257500 | 7500 | small clearing, landing zone of mission 2 |

## New game functions (Mac build 03:58, backup `_sicherung/Source_2026-12-13_vor_Abspann/`)

- Rule condition `im_fahrzeug`: fields `squad` (optional) and `min`. True when at least `min` players sit in a vehicle. With `squad`, only vehicles of this squad count.
- Rule action `sieg` has the new field `"abspann": "abflug"`:
  1. The other fit members of the playable squads get into the helicopter of the player.
  2. The helicopter flies 4 km in the direction of the map centre.
  3. Each player gets a fixed camera on the ground, 55 m from the helicopter. The camera follows the helicopter.
  4. After 20 s the mission ends with the result of the `sieg` action.
  5. If no player sits in a helicopter, the mission ends immediately.
- Code: `SakuraRules.cpp`, `ASakuraGameMode::StartOutroFlyAway`, `ASakuraPlayerController::Client_Outro` and `PlayerTick`.

## Mission files (`Sakura/Content/Missionen/`)

### `dw1_willkommen_im_wald.json`

The mission of Christian without changes to his squads, areas, tasks and triggers. Added:

- `ende_nur_durch_regel`: true.
- Squad `Milan` (Rebels, Blackhawk, 2 crew, `erscheint`: `ausloeser`, start 420000 / -140000, waypoint Stierenwald, `absitzen`: false).
- The trigger `panzer` also makes `Milan` appear, sends a radio message and opens the task `einsteigen`.
- Trigger `abgeholt`: `im_fahrzeug` with squad `Milan` gives the task `einsteigen` = done, a radio message and `sieg` for the Rebels with `abspann`: `abflug`.

### `dw2_stahl_bei_sengelen.json`

- `Alpha` (4: team leader, specialist with Spike, sniper with Spike, medic) flies with `Kolibri` (Little Bird, start 310000 / 32000) to the moor.
- Area `waldrand` (262000 / -45000, radius 250 m). When a player enters it, or after 480 s, the battle starts: `Hammer` (3 Piranha, Rebels), `Stahl` (2 Leopard), `Bravo` (7 infantry). After 100 s more: `Stahl2` (2 Leopard).
- Tasks: go to the edge of the forest, destroy the Leopard, keep the Piranha alive.
- End: the Rebels win when `Stahl` and `Stahl2` are down.

## Tests on the Mac (04:00 to 04:10)

| Test | Result |
|---|---|
| Mission 1, player put into the trigger area | `panzer` fires after 21 s. `Milan` appears, flies 640 m and lands at 375258 / -95398 (Stierenwald). |
| Outro (test mission `Saved/Missionen/dw1_test_abspann`, player starts in the helicopter) | `abgeholt` fires, the helicopter takes off and flies away at 165 km/h, the camera on the ground follows it, the mission ends after 20 s with a Rebel win. Photo `Saved/Fotos/k_abspann.png`. |
| Mission 2, start | `Alpha` sits in the Little Bird. It flies 580 m and lands in the moor at 258057 / 8504. |
| Mission 2, player put into the area `waldrand` | The battle trigger fires, all squads appear, the second wave comes after 101 s. |

## Not tested, open items

- A player did not get into the helicopter by hand in mission 1. The test put the player into the helicopter at the start.
- The result of the tank battle in mission 2 (who wins without the player, how long the Piranha live).
- The crosshair is visible during the outro.
- The Little Bird stays in the moor after the landing. There is no function "fly away after the drop".
- The missions are not in `kampagne.json`. Christian must decide if this campaign replaces "Nebel über der Reuss".
- iPad build, TestFlight and game server do not contain these missions and functions.
- The web mission planner does not know `im_fahrzeug` and `abspann`.
- The AI drivers still get stuck on forest tracks of this map (see the work on off-road driving of the same night). This has an effect on the Leopard in mission 1 and mission 2.
