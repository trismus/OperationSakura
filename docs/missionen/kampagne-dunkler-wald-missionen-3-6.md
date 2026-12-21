# Campaign "Dunkler Wald": missions 3 to 6 (2026-12-13, 23:20)

This document continues `kampagne-dunkler-wald` and `kampagne-dunkler-wald-mission2`.

## Decision of Christian (2026-12-13, 22:51)

Christian accepted the proposal of Claude for missions 3 to 6 ("ok, setzt das so um"). The campaign has six missions. The vehicles and enemy types that missions 1 and 2 do not show come in missions 3 to 6: boat, Eagle, enemy helicopter.

## Missions (`Sakura/Content/Missionen/`)

| File | Map | Content |
|---|---|---|
| `dw3_nachtfahrt_auf_der_reuss` | Reusstal, evening, fog | Little Bird drops `Alpha` (4) on the east bank (25500 / 237000). A Rebel boat is at the bank (10568 / 236256). Go 1900 m down the river to the north, below the bridge, to the landing place (-7839 / 47704). Government: patrol boat `Hecht`, second boat `Zander` after the bridge, guards on the two bridge ends. |
| `dw4_die_kolonne` | Reusstal, morning | Two Eagle at the landing place. Go to the ambush area (-27000 / 91500). 30 s later a convoy comes from the south-west (950 m of road): Eagle, Pinzgauer, Piranha. No vehicle must cross the bridge. Then two Government Eagle come from the bridge. Escape in a vehicle to -74960 / -9350. |
| `dw5_jaeger_am_himmel` | Reusstal, noon | `Alpha` in an Eagle goes 2 km on the road to the hiding place (-204900 / -71350). A Government Blackhawk appears at the first area, lands near the road and moves forward two times (rule action `route`). A Government post of 4 is near the end. Optional task: destroy the Blackhawk (one Panzerfaust 3, one Spike). |
| `dw6_die_bruecke` | Brückenkopf, evening | Finale. `Alpha` (7) starts 370 m east of the bridge. Rebels: 2 Piranha, 1 Blackhawk that drops `Dohlen` (6). Government: 7 at the east end, 6 at the west end, 1 Eagle. When the east end is free of Government soldiers and a player is there, 2 Leopard come on the west bank. When they are destroyed, the Little Bird collects the squad. Outro to the north. |

Rules of all four missions: `ende_nur_durch_regel` true, tasks, areas and triggers as in missions 1 and 2. Mission 4 has a defeat rule: a member of the Pinzgauer squad in the area east of the bridge.

## New game function

At the end of a route with `absitzen` false, the crew stays in the vehicle. AI squads that ride with the vehicle (`faehrt_mit`) now get out and follow their own waypoints. The squad of the player does not get out automatically. Code: `ASakuraVehicle::ArriveAtRouteEnd`. Backup: `_sicherung/Source_2026-12-13_vor_Missionen_3_bis_6/`.

## Tests on the Mac (22:57 to 23:17), without action of a player

| Mission | Result |
|---|---|
| 3 | The Little Bird lands at the landing zone and flies back after the drop. The parked boat is at the planned position. `Hecht` goes on the water route. The player figure got into the boat. With the player put at the bridge, `Zander` appears and goes up the river. |
| 4 | With the player put into the ambush area: the convoy appears after 31 s and goes 950 m to the west end of the bridge in 75 s. The first Eagle was destroyed at the bridge entrance. The Pinzgauer crew got out behind the wreck and crossed the bridge on foot. The defeat rule ended the mission after 193 s. |
| 5 | The Blackhawk appears, flies 1.5 km and lands near the second area. |
| 6 | The Piranha go to their positions and destroy the Government Eagle. The Blackhawk lands and 4 riders get out, the crew stays. With the first start position (120 m from the east end) the squad of the player was down in 9 s. The start position was moved to 370 m east of the bridge. |

## Not tested

- No mission was played to its end by a person.
- The boat ride of mission 3 to the landing place.
- The escape of mission 4 and the two Government Eagle.
- The route changes of the Blackhawk in mission 5 and its attack on the Eagle of the player.
- The Leopard, the pick-up and the outro of mission 6 with a player.
- The transitions between the missions. The six missions are not in `kampagne.json`.
- iPad: the map Reusstal uses about 4.3 GB there. Missions 3 to 5 with boats and a helicopter were not measured.
