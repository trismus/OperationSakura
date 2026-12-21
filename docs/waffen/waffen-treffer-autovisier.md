# Hit rate: automatic sight, less hip spread, larger hit zones

Date: 2026-12-21. Supplement to `waffen-system`. Language: ASD-STE100 Simplified Technical English.
Status: Built and measured on the Mac. Not in an iPad build, a TestFlight build or the multiplayer server.

## Problem

Players reported that it is difficult to hit the AI with rifles and pistols. The SWD was the worst example.

## Cause (measured)

A new test (`?WaffenSchau=treffer`) fires 8 aimed single shots at a dummy that does not move. Results before the change:

- Aim at the center of the body: 7 to 8 hits of 8, for all weapons, distances and stances. The hit detection was correct.
- Aim at the head: SWD 0 of 8 at 100 m and 1 of 8 at 200 m. AK-74: 2 of 8.
- No aim (hip), AK-74 at 40 m: 2 of 8. Pistol at 25 m: 4 of 8.

Causes:

1. The default sight setting of all rifles was 300 m. Between 50 m and 250 m, the bullet flew 10 cm to 16 cm above the crosshair. A shot at the head went above the head. Most players did not know the sight setting (Page Up / Page Down).
2. Without the aim mode, the added spread was large (assault rifle 2.2°, pistol 1.2°). On the iPad, many players fire without the aim mode.

## Changes

| Change | Before | Now |
|---|---|---|
| Sight setting (player) | Fixed, default 300 m | Automatic ("VISIER AUTO"): the elevation agrees with the distance of the point below the crosshair |
| Added spread without aim mode (player) | 100 % of `HipSpreadDeg` | 50 % |
| Spread increase in automatic fire (player) | 100 % of the bloom | 60 % |
| Spread factor when the player moves | 1.8 | 1.4 |
| Hit zone radius: head | 11 cm | 13.5 cm |
| Hit zone radius: torso | 19 cm to 20 cm | 23 cm to 24 cm |
| Hit zone radius: arms and legs | 7 cm to 11 cm | 9 cm to 13 cm |

- The AI spread did not change. The larger hit zones apply to all figures, thus the AI also hits the player a small quantity more.
- The weapon values in `Waffen.json` did not change.

### Automatic sight

- The game measures the distance of the point below the crosshair (figures and terrain, maximum 1,200 m, steps of 5 m). If there is no point (sky), the distance is 300 m.
- The result: the bullet hits the point below the crosshair if the target does not move.
- The HUD shows "VISIER AUTO <distance> M".
- Page Up (or the zero button up) changes to the manual sight at the minimum value. The HUD then shows "VISIER <value> M".
- Page Down at the minimum value changes back to AUTO.
- The automatic sight applies to all guns of the player, also to pistols, the shotgun and the vehicle guns. It does not apply to the mortar and the launchers.
- The calculation is on the client of the player. The server gets the final shot direction as before.

## Test results (8 shots each, dummy does not move)

| Case | Before | After |
|---|---|---|
| SWD, 100 m, head | 0 | 8 |
| SWD, 200 m, head | 1 | 8 |
| AK-74, 100 m, head | 2 | 8 |
| AK-74, 200 m, head | 2 | 8 |
| SWD and AK-74, body, standing / kneeling / prone, 100 m and 200 m | 7 to 8 | 8 |
| AK-74, 40 m, no aim | 2 | 4 |
| P220, 25 m, no aim | 4 | 7 |
| P220, 25 m and 50 m, aimed | 8 | 8 |

NOTE: A series of 8 shots is small. The hip results can change by 1 or 2 hits between runs.

## Code

| File | Change |
|---|---|
| SakuraArmory.h/.cpp | `bAutoZero`, `AutoZeroDistance`, `ShooterSpreadDeg` (one function for the shot and the crosshair), `ZeroUp` / `ZeroDown` with AUTO, HUD text. |
| SakuraBallistics.h/.cpp | Larger radii in `HitZone`. Test counters `TestCount`. |
| SakuraCharacter.h/.cpp | Moving factor 1.4 for the player. `bTestDummy` (test dummy takes no damage). |
| SakuraWaffenSchau.cpp | Test mode `treffer`. Log lines `SAKURA TREFFERTEST`. |

Patch scripts (already applied): `_tools/waffen/patch_treffer_test.py`, `_tools/waffen/patch_treffer.py`.
Backup of the source: `_sicherung/Source_2026-12-21_vor_Treffer`.

Test command:

```
UnrealEditor Sakura.uproject "/Game/Brueckenkopf?Mission=z1_uebungsplatz?Zeit=mittag?Wetter=klar?Foto=tt?WaffenSchau=treffer" -game -windowed -ResX=1180 -ResY=820
```

NOTE for new tests: set the view direction one frame before the shot. The camera gets the new direction only at the next tick. The first version of the test fired in the same frame and measured wrong values.

## Not examined

- Moving targets. A bullet needs approximately 0.12 s for 100 m. You must aim in front of a running figure (approximately 0.5 m at 100 m). This is unchanged.
- Automatic fire and fast pistol fire (bloom and recoil).
- Fire while the player moves.
- Kneeling and prone figures on a dedicated server. The hit zones use the bone positions. It was not examined if the server updates the bones of figures that it does not render.
- iPad and multiplayer.

## Possible next steps

- Aim help for touch (the crosshair slows down on a target).
- A hit marker (short mark in the crosshair when a shot hits).
