# Fog control and AI sight in fog (2026-12-05)

## Status

- Game code: built on the Mac (`SAKURA_BUILD_RESULT: 0`). Tested on the map Reusstal.
- Web planner: tab "Nebel" is online at `https://zentralesakura.systems/planer/`.
- AI sight in fog: built and tested on the Mac with two missions (with and without a fog field).
- Not tested: iPad, multiplayer clients, dedicated server, the `umgebung` action with fog values during a mission.
- The iPad build and the Linux server build do not contain this code yet.

## What a mission can set

| Field | Location in the mission file | Effect |
|---|---|---|
| `sicht_m` | `umgebung` | Sight distance at the valley floor in metres (30 to 5000). |
| `nebel_bis_m` | `umgebung` | Top of the fog layer in metres above the river (5 to 400). Hills above this height are clear. |
| `nebelfelder` | top level, maximum 12 | Local fog in a circle: `x`, `y` (cm), `radius_m` (20 to 600), `dichte` (0 to 1), `hoehe_m` (5 to 80). |

The action `umgebung` in a trigger can also set `sicht_m` and `nebel_bis_m`. Thus a trigger can make fog come or go during a mission.

Example:

```json
"umgebung": { "zeit": "morgen", "wetter": "klar", "sicht_m": 250, "nebel_bis_m": 15 },
"nebelfelder": [ { "x": 9000, "y": 90868, "radius_m": 60, "dichte": 0.8, "hoehe_m": 20 } ]
```

## How the picture works

### Valley fog
- The game uses the `ExponentialHeightFog` of the level.
- Density = 39 / `sicht_m`. Falloff = 30 / `nebel_bis_m`. The fog has 5 % of its density at the top.
- The fog reference height is 3 m above the river.
- A player on high ground sees farther than `sicht_m`. This is correct: the value applies at the valley floor.

### Fog fields
- Each field has 4 to 10 fog sheets (`AreaPuffs`). The sheets turn to the camera and move slowly in a circle.
- The game measures the ground height at the field centre. It measures again every 3 s until the terrain is loaded.
- From the outside, the sheets show a local fog bank.
- From the inside, sheets are not visible. Thus `ApplyAreaInside` makes the height fog dense while the camera is in the field.
  - Blend zone: 60 % to 100 % of the radius.
  - Sight in the core: 160 m (`dichte` 0) to 45 m (`dichte` 1).
  - The change takes approximately 1 s.
- This effect is local to each player. Each client calculates it for its own camera.

## AI sight in fog

The AI uses the same fog values as the picture of the player.

- `ASakuraSky::FogSightUse(A, B)` gives the part of the sight distance that the fog uses on the line from A to B.
  - 0 = clear. 1 = at the sight limit. More than 1 = B is not visible.
- Valley fog: line length / sight distance, multiplied by the mean density along the height of the line. A line above the fog layer uses almost nothing.
- Fog fields: length of the line through the circle (80 % of the radius) / sight distance of the field (160 m to 45 m). The line must be below the top of the field.
- Weather fog (`wetter: nebel`) also counts, because the function reads the density that `Apply` set.
- `ASakuraAIController::FindVisibleEnemy` rejects a target when the value is more than 1. Targets nearer than 3 m are always visible.
- `ASakuraGameMode::UpdatePlayerSpotting` uses the same check. Thus the automatic contact report of the player ("Du meldet …") does not go through fog.
- On a dedicated server, the action `umgebung` now also sets the sky of the server. The AI calculates with this sky.
- Log line: `SAKURA NEBEL: <figure> sieht <figure> nicht (<distance> m, Nebel <value>)`, at most one line each 2 s.

## Code

| File | Change |
|---|---|
| `SakuraSky.h/.cpp` | `SetExtras`, `BuildAreaPuffs`, `GroundAt`, `ApplyAreaInside`, fog values in `Apply`; `Get`, `AreaGround`, `FogSightUse`. |
| `SakuraAIController.cpp` | Fog check in `FindVisibleEnemy`. |
| `SakuraGameMode.cpp` | Calls `Sky->SetExtras` before `Sky->Apply`; fog check in `UpdatePlayerSpotting`. |
| `SakuraRules.h/.cpp` | `FSakuraFogArea`, parse and write of `nebelfelder`, `sicht_m`, `nebel_bis_m`; action `umgebung` with fog values; server sky on a dedicated server. |
| `SakuraNotice.h/.cpp` | `EnvToAll` and `Client_Env` send sight distance and fog top to the clients. |
| `SakuraMission.h` | `EnvSight`, `EnvFogTop`, `FogAreas`. |
| `Server/planer/planer.js` | Tab "Nebel": valley fog with presets, fog fields on the map, fog values in the action `umgebung`. |

Backups: `_sicherung/2026-12-05_vor_Nebel/`, `_sicherung/2026-12-05_vor_KI_Nebel/`.

## Tests

| Test | Result |
|---|---|
| Valley fog, morning, `sicht_m` 250, `nebel_bis_m` 15 | Fog lies in the valley. Hills and the village are above the fog. |
| Fog field, clear noon, seen from 70 m | A local fog bank is visible. The sky and the near area stay clear. |
| Same field, camera 5 m from the centre | Dense fog. A tree at approximately 30 m is visible, buildings are almost hidden. |
| Planner: preset, new field, radius, density, reset | Mission file contains the correct values. No script errors. |
| AI, two squads 75 m apart on open ground, fog field between them (radius 40 m, `dichte` 0.9) | 35 s: no contact report, no shot, no hit. 15 log lines `SAKURA NEBEL`. |
| Same mission without the fog field | Contact reports in the first second. 10 hits. Both figures of the player squad are out of action. |

Test missions: `Saved/Missionen/_alt/rt_nebel_a.json`, `rt_nebel_b.json`, `rt_kinebel_a.json`, `rt_kinebel_b.json`.

## Known limits

- The AI does not go around a fog field and does not use it as concealment. It only loses sight.
- A known contact (radio report) increases the sight distance of the AI up to 350 m. Fog still limits it.
- Hearing is not changed. The AI hears near enemies (`HearRadius`) and then needs a clear line. In dense fog the shortest sight distance is 45 m, which is more than the hearing radius.
- Shots: a figure that receives fire reports the direction ("Schüsse aus …"). This is correct in fog too.
- Night does not limit the AI sight yet.
- The fog bank looks wider than the set radius because the sheets are 0.9 to 1.5 times the radius wide. The AI uses 80 % of the radius.
- Fog fields do not change during a mission. Only the valley fog can change through a trigger.
- Not done yet from stage 1: continuous time of day, slow weather change.
