# Campaign "Dunkler Wald": mission 2 completed, new game functions (2026-12-13, 21:15)

This document continues `kampagne-dunkler-wald`.

## Decisions of Christian (2026-12-13, afternoon)

- Mission 1 works on the iPad. He got into the helicopter manually and saw the outro.
- End of mission 2: when the Leopard are destroyed, two Blackhawk come and clear the battlefield. A small helicopter collects the squad. Then the small helicopter disappears to the south. This is the transition to the next mission.
- The decision to replace the campaign "Nebel über der Reuss" comes later.

## New game functions (backup `_sicherung/Source_2026-12-13_vor_Route_Abholung/`)

| Function | Description |
|---|---|
| Rule action `route` | Fields `squad` and `punkte` (list of x, y). The vehicles of the squad get new waypoints. The crew stays in the vehicle at the end. |
| `sieg` with `abspann`: `abflug` | New field `richtung` (compass course in degrees, 180 = south). Without the field, the helicopter flies to the map centre. |
| Outro | The HUD does not show the crosshair and the other canvas items during the outro. |
| Player gets out of a vehicle | Only the AI members of the squad of the player get out. Before, all AI occupants got out, also the pilots of a different squad. |
| Turret gunner against vehicles | An AI gunner in a turret now engages enemy vehicles when no infantry target is visible. Before, AI tanks did not shoot at tanks. Conditions: the vehicle has occupants, is not a wreck, is not in the air, is in range (60 % of the weapon range, maximum 600 m), has a free line of sight. First shot after 4 s. Aim error 1.2 % of the distance, new each 3 s. |
| Wrecks | A wreck is a fixed obstacle for AI drivers and for the off-road route search. Before, a driver stopped behind a wreck as behind a vehicle in a column. |

Files: `SakuraRules.h/.cpp`, `SakuraGameMode.h/.cpp`, `SakuraHUD.cpp`, `SakuraCharacter.cpp`, `SakuraVehicle.h/.cpp`, `SakuraAIController.h/.cpp`, `SakuraOffroad.cpp`.

## Finding: members and vehicles of one squad

A squad with `fahrzeuge` 2 or more puts all members into the first vehicle while it has free seats. The other vehicles stay empty. Thus mission 2 uses one squad for each vehicle (2 members: `fahrer`, `schuetze`).

## Mission 2 `dw2_stahl_bei_sengelen.json` (13 squads)

1. `Alpha` (4, three Spike with 2 missiles each) flies with `Kolibri` (Little Bird) to the moor near Fronwald.
2. Trigger `abgesetzt`: 12 s after the player is out of the helicopter in the landing zone, `Kolibri` flies back to its start point.
3. Trigger `schlacht` (player in the area `waldrand`, or 480 s): `Hammer1` to `Hammer4` (Piranha, Rebels), `Stahl1` and `Stahl2` (Leopard), `Bravo` (7 infantry).
4. Trigger `welle2` (100 s later): `Stahl3` and `Stahl4` (Leopard) from the north.
5. Trigger `gewonnen` (all four Leopard squads down): `Geier1` and `Geier2` (Blackhawk, Rebels) fly across the battlefield and land. `Kolibri` gets a route to the pick-up point 262000 / -50000. The task `abholung` opens.
6. Trigger `abgeholt` (a player sits in `Kolibri`): Rebel win with outro, direction 180 (south).

## Tests on the Mac (20:45 to 21:13)

| Test | Result |
|---|---|
| Drop | The four members of `Alpha` get out. The two pilots stay. 12 s later `Kolibri` takes off and flies back. |
| Pick-up (test mission with a timer in place of the battle) | `Geier1` and `Geier2` appear, fly three waypoints each and land near Sengelen. `Kolibri` flies to the pick-up point and lands at 261991 / -50056. |
| Battle without action of the player, 330 s | First wave: 2 Piranha and 2 Leopard destroyed in 30 s. Second wave after 101 s: it destroys the last 2 Piranha in 27 s. Then 2 Leopard stay on the field. The player must destroy these 2 Leopard. |

## Not tested

- Pick-up with a player who gets into the Little Bird, and the outro to the south.
- If the Blackhawk door gunners engage the infantry `Bravo`.
- The effect of the Spike of the player on the Leopard in this mission.
- The new turret behaviour in the other missions (k2, k6, k7 and mission 1 of this campaign have Piranha or Leopard).
- iPad: build and installation only.
