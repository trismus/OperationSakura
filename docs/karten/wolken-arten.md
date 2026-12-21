# Cloud types (2026-12-06)

## Status

- Game code: built on the Mac (`SAKURA_BUILD_RESULT: 0`). Tested on the map Reusstal with four photos.
- Web planner: the cloud controls are in the local file `Server/planer/planer.js` and tested in a browser. They are NOT online yet (the upload needs approval).
- Not tested: iPad, multiplayer clients, cloud movement and wind direction (photos are still pictures), night.
- The iPad build and the Linux server build do not contain this code yet.

## What a mission can set

All fields are in `umgebung`. All fields are optional. A mission without these fields looks the same as before.

| Field | Values | Effect |
|---|---|---|
| `wolken` | `keine`, `kumulus`, `stratokumulus`, `stratus` (empty = as the weather) | Type of the low cloud layer. |
| `bedeckung` | 0 to 100 | Cover of the low layer in percent. Default: kumulus 35, stratokumulus 60, stratus 85. |
| `hochwolken` | `zirrus`, `schaefchen` (empty = none) | Type of the high cloud layer. It is behind the low layer. |
| `hochbedeckung` | 0 to 100 | Cover of the high layer in percent. Default 40. |
| `wind_aus` | 0 to 359 | Direction the wind comes from in degrees. 0 = north, 90 = east. Clouds move away from the wind. |
| `wind_staerke` | 0 to 4 | Cloud speed factor. 1 = normal, 0 = no movement. |

If only `bedeckung` is set, the game uses kumulus.

Example:

```json
"umgebung": { "zeit": "mittag", "wetter": "klar", "wolken": "kumulus", "bedeckung": 40,
              "hochwolken": "zirrus", "hochbedeckung": 40, "wind_aus": 270 }
```

## How it works

- The sky dome material is now `M_SakuraHimmelWolken`. It replaces `M_SakuraHimmel`. The old material stays in the project but the game does not use it.
- The material has two cloud layers. Each layer has a texture parameter, a threshold, an edge sharpness, a scale and a wind vector.
- Five new textures (1024 x 1024, tileable): `T_WolkenKumulus`, `T_WolkenStratokumulus`, `T_WolkenStratus`, `T_WolkenZirrus`, `T_WolkenSchaefchen`.
  - Alpha = cloud density with an equal distribution. Thus threshold = 1 - cover.
  - RGB = brightness (mix between the shadow colour and the light colour of the time of day).
- Cover above 60 % decreases the direct sunlight (to 40 % at full cover) and increases the sky light.
- Cover above 80 % closes the cloud layer fully.
- The weather (`klar`, `wolken`, `nebel`) still controls fog and the basic light. The cloud fields only change the sky dome and the sun strength.
- The high layer moves at 35 % of the speed of the low layer and 20 degrees to the side.
- The mission carries the cloud fields to the clients (same path as the fog fields).

## Code

| File | Change |
|---|---|
| `Gelaende/scripts/232_wolken_texturen.py` | Makes the five textures (numpy, scipy, Pillow). |
| `Gelaende/scripts/233_himmel_wolkenarten.py` | Imports the textures and builds `M_SakuraHimmelWolken`. If the material exists, the script only imports the textures. |
| `SakuraRules.h/.cpp` | `FSakuraClouds`, parse and write of the cloud fields. |
| `SakuraMission.h` | `Clouds`. |
| `SakuraSky.h/.cpp` | `SetClouds`, texture references, cloud values in `Apply`. |
| `SakuraGameMode.cpp`, `SakuraNotice.cpp` | Call `Sky->SetClouds` before `Sky->Apply`. |
| `Server/planer/planer.js` | Tab "Wolken & Nebel": cloud types, cover, wind, five presets. |

Backup before the change: `_sicherung/2026-12-05_vor_Wolken/` (includes `M_SakuraHimmel.uasset`).

To change `M_SakuraHimmelWolken`: delete the asset in the editor first, or use a new name. The class `ASakuraSky` holds the material, and the commandlet cannot delete or clear it.

## Tests

| Test | Result |
|---|---|
| Kumulus 40 %, zirrus 40 %, noon | White heap clouds with shading. Thin streaks behind them. |
| Stratus 90 %, noon | Closed grey layer with small lighter areas. Sunlight is weaker. |
| Stratokumulus 60 %, evening | Large orange cloud fields on a violet sky. |
| Schaefchen 50 %, no low clouds, morning | Fields of small round clouds. The sun disc is visible. |
| Planner: preset, wind, cover, reset | Mission file contains the correct values. No script errors. |

Test missions: `Saved/Missionen/_alt/rt_wolken_a.json` to `rt_wolken_d.json`.

## Known limits

- Clouds are a painted layer on the sky dome. They have no volume and make no shadows on the ground.
- No thunderstorm cloud (cumulonimbus), no rain, no snow.
- The zirrus streaks are thin and regular. They look combed at 40 % cover.
- A trigger cannot change the clouds during a mission. Only time of day, weather and valley fog can change.
- The stratokumulus photo is from the build before the last brightness change.
