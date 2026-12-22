# Quality run: performance, network, NavMesh, models (2026-12-07)

Scope (decision of Christian): network in multiplayer, 3D models, NavMesh of the AI. Platforms: iPad and game server. Method: measure, then make only safe corrections, then give a list of the larger measures.

## Status

| Step | Status |
|---|---|
| Server measurement (logs of 45 hours, container data) | Done. |
| Code review of network settings | Done. |
| Corrections in the code (5 files) | Done on the Mac. NOT built on the Mac (screen was locked). |
| Linux server build with the corrections | Done on the VPS: `SAKURA_SERVER_BUILD_RESULT: 0` (09:44 UTC). NOT installed: the installation on the production server needs the approval of Christian. |
| Model and texture inventory (`Gelaende/scripts/240_asset_bestand.py`) | Script is ready. NOT run (Mac screen locked). |
| Performance profile with 72 figures (`_tools/claude_lauf.sh`, mission `rt_perf` = copy of k6) | Script is ready. NOT run (Mac screen locked). |
| iPad measurement | Not possible from this session. |

## Measurements

### Game server (VPS, 2 cores, 8 GB)
- Tick rate: median 59.7 Hz in 15 285 samples of 10 s. 93 samples (0.6 %) were below 50 Hz, most of them directly after a mission load.
- Memory: 1.2 GB without a match, up to 2.97 GB during a match (9 figures, map Reusstal).
- CPU without players: 10.7 % of one core. The server makes 60 ticks each second although the mission clock stands still.
- Log: 15 374 of 33 993 lines (45 %) are `SAKURA SPEICHER` (one line each 10 s).
- 243 warnings `ServerMove: TimeStamp expired` (240 on the evening of 2026-12-06, during one player session). Cause not found.
- The server loads the grass and plant instances of the map (`SAKURA BESTAND: Instanzen SM_FL_Gras…`). A server does not need them.
- No data for a full match: the largest match on the server had 9 figures.

### Network settings in the code
- **Fault:** No class set `NetCullDistanceSquared`. The engine default is 150 m. Thus the server did not send figures and vehicles to a client when they were more than 150 m away. Snipers (sight 300 m), observers and approaching vehicles were not visible for clients at that distance.
- Figures used the engine default of 100 updates each second. Vehicles use 30 (helicopters 60).
- `NetServerMaxTickRate=60`. No bandwidth settings (engine defaults).
- RPC: 30 reliable server calls, 3 unreliable; multicasts are mostly unreliable. No finding.
- Clients do not build a NavMesh (engine default `bAllowClientSideNavigation` is off). No finding.

### NavMesh
- Dynamic generation only around invokers. Each figure is an invoker (40 m build radius, 60 m remove radius).
- The cost with many moving figures is not measured yet (needs the profile run).

### Package
- iPad app: 789 MB (cooked data 651 MB).
- `/Game/Sakura/_Alt_Figuren` (36 old figure versions, 273 MB source) is below an always-cook folder. No asset and no code refers to it.

## Corrections made (backup: `_sicherung/2026-12-07_vor_QualityRun/`)

| File | Change | Effect |
|---|---|---|
| `SakuraCharacter.cpp` | `SetNetCullDistanceSquared` 800 m, `SetNetUpdateFrequency(30)`, `SetMinNetUpdateFrequency(5)` | Clients see figures up to 800 m. Less than one third of the update checks for each figure. |
| `SakuraVehicle.cpp` | `SetNetCullDistanceSquared` 2 km | Clients see vehicles and helicopters up to 2 km. |
| `SakuraNet.cpp` | Dedicated server without a connection: 10 ticks each second. With the first connection: the value of the config again. Log line `SAKURA NETZ: Server-Tickrate …`. | Less CPU on the empty server. |
| `SakuraSpeicher.cpp` | Dedicated server: memory line each 5 minutes (before: each 10 s). | Smaller log. |
| `Config/DefaultGame.ini` | `+DirectoriesToNeverCook=(Path="/Game/Sakura/_Alt_Figuren")` | Smaller package. Measured on the server build: 0.2 MB less (the server has no render data). The effect on the iPad app is not measured. |

All changes are on the server side or in the package. The network protocol and `ProjectVersion` (0.2.5) did not change. Clients with the TestFlight build of 2026-12-06 can use a server with these changes.

## Not tested

- No client joined a server with the corrections. The effect of the 800 m distance on bandwidth and on the iPad frame rate is not measured.
- The Mac editor build with the corrections.
- The idle tick rate on the running server.

## Next steps

1. Christian: unlock the Mac. Then: Mac build, inventory of models and textures, profile run "before" with 72 figures.
2. Christian: approve the installation of the server build (the old build is kept as `gameserver/build_vorher`).
3. From the profile: find the largest costs (NavMesh, animation, movement, AI) and make safe corrections.
4. From the inventory: list of models without LOD steps and of textures larger than necessary.
5. iPad build after the Mac build is good.

## Candidates for larger measures (not started, need a decision)

| Measure | Benefit | Risk / effort |
|---|---|---|
| Server tick rate 30 Hz during matches | Half of the server CPU for each match | Vehicle physics was tuned at 60 Hz. Needs a play test. |
| Server without grass and plant instances | Less memory and faster map load on the server | Medium. Needs a server-only switch in the map streaming. |
| Device profile for the iPad (`DefaultDeviceProfiles.ini`): view distance, shadow distance, foliage density by model | Stable frame rate, less memory in missions 6 and 7 | Medium. Needs measurements on the iPad. |
| LOD steps and smaller textures for figures (each figure 8 to 14 MB) | Less memory and GPU time with 72 figures | Depends on the inventory. |
| Adaptive update frequency (`net.UseAdaptiveNetUpdateFrequency`) | Less bandwidth for figures that stand still | Low to medium. Needs a test with two clients. |
| NavMesh: fewer invokers (only squad leaders, larger radius) or larger tiles | Less CPU on iPad and server | Medium. AI can stop when a figure leaves the built area. |
| Stress test of the server (72 figures, bots as players) | Real data for CPU and bandwidth | Needs a test switch, because the mission clock stops without players. |
