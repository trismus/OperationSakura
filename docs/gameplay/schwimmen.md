# Swimming: figures cross deep water without a boat or a bridge

Date: 2026-12-06
Status: In the source code. The Mac build is successful. Tested on the Mac on the map Brückenkopf (Reuss). Not in an iPad build and not in TestFlight.

## Rules

| Water depth | State | Speed | Effect |
|---|---|---|---|
| 0 to 130 cm | Wade (as before) | 45 % at the ankle to 30 % at the chest (was 18 %) | Only the stance "stand", no sprint |
| More than 130 cm | Swim (new) | 150 cm/s, less with heavy equipment | The body lies at the surface. No shot, no aim, no stance change, no medipack, no treatment. |

- The speed with a full load was not measured. In the test, the squad crossed a channel in approximately 50 seconds.
- A figure that becomes incapacitated while it swims dies (drowns).
- The HUD status line shows "SCHWIMMT".
- The map Geisshöfe has a flat river bed with a simulated depth. Figures only wade there.

## How it works

- The capsule stays on the river bed. Thus the movement, the NavMesh and the AI path work as before.
- `UpdateSwim()` lifts the body mesh to the surface (water depth minus 30 cm, smoothed) and puts the camera above the water. First person: eyes 14 cm above the surface. Third person: camera stays above the water.
- Animation: the prone crawl clip (`A_Liegen_Robben`) is the swim stroke, the prone idle clip is the float. A real swim clip is not available.
- Hits: the capsule is below the water, thus a sphere `SwimHit` (radius 36 cm, weapon channel only) is at the surface while the figure swims.
- AI (`RouteViaBridge`): a figure that swims continues to the goal in the water. If the nearest bridge end is more than 300 m away, the figure swims. If a bridge is nearer, the figure uses the bridge as before, unless it follows a swimming leader through the water.

## Source code

- `SakuraCharacter.h/.cpp`: `IsSwimming()`, `SwimSpeed`, `SwimLift`, `UpdateSwim()`, `SwimHit`, changes in `UpdateSpeed()`, `UpdateCamera()`, `UpdateMeshPlacement()`, `UpdateAnimation()`, `Tick()`, `GoDown()`, `StartTreat()`, `UseMediPack()`. `WaterDeepSpeedFactor` is now 0.30.
- `SakuraAIController.cpp`: `RouteViaBridge()`.
- `SakuraHudWidget.cpp`: status text.
- Backup: `_sicherung/Source_2026-12-06_vor_Schwimmen/`.

## Tests

- Script: `Gelaende/scripts/010_schwimmen_test.sh` (Mac build, then game run). Start: double-click `_tools/Schwimmen_Test.command` in the Finder. Log: `Gelaende/export/unreal/_log/schwimmen_lauf.txt`.
- Missions (Mac only): `Saved/Missionen/bk_test_schwimmen.json` (squad at the east bank, 40 m south of the bridge line) and `bk_test_schwimmen_fern.json` (not run).
- The Blender connection was not available. The script was started through the Finder. The script waits while a game run or a build of a different session is in operation.

| Test | Result |
|---|---|
| Mac build | Successful |
| Run of 120 seconds, player walks into the river | Jonas started to swim at a depth of 136 cm. Carmen, Max, Walter, Rebeka and Toni (AI) followed and swam 4 to 6 seconds later. All six had ground again after 50 to 55 seconds. No crash. |
| Same run, later | Jonas and Rebeka swam a second time. Four AI figures went to the footbridge, could not continue there and selected the other crossing (log "kommt am Uebergang 1 nicht weiter"). |
| Run of 40 seconds, third-person photo | The head and the shoulders are above the water in the middle of the river (`Saved/Fotos/sw_schwimmen_40.png`). |

Not tested:

- First-person view while the figure swims. One photo at the end of the 120-second run showed only sky. The cause is not known.
- A hit on a swimming figure (`SwimHit`).
- Death of an incapacitated figure in deep water.
- AI that swims because no bridge is within 300 m (mission `bk_test_schwimmen_fern`).
- Enemy AI in the water, multiplayer, iPad.

## Open items

- Examine the first-person view in the water.
- Get a real swim animation (for example from Mixamo).
- No current, no exhaustion, no limit for heavy equipment. Decide if weapons with a high weight (machine gun, launcher) can cross.
- Vehicles and boats did not change.
- iPad build and TestFlight.
