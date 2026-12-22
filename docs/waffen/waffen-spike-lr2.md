# Spike LR2 (guided anti-tank missile)

Date: 2026-12-03, 12:10. Supplement to `waffen-system`. Language: ASD-STE100 Simplified Technical English.
Status: Built and examined on the Mac. Included in TestFlight build .33 (uploaded 11:52, assigned to the group "Freunde" at 12:07). Not examined on the iPad.

## Summary

- New weapon `spike` ("Spike LR2"), class Raketenwerfer, slot Werfer. The arsenal now has 35 weapons.
- It is the first guided weapon. The missile follows a vehicle and hits it from above.
- The weapon is in the loadout selection (briefing and multiplayer lobby) between M72 and the mortars.
- The Übungsplatz mission (`z1_uebungsplatz.json`) gives 4 missiles to the figure with the launchers.
- The weapon has its own models for the launcher and the missile.

## How to use it

1. Select the Spike LR2. The set-up time is 4 s.
2. Aim at a vehicle (crosshair on the vehicle, or within 1.5° with a free line of sight).
   Result: The HUD shows "ZIEL ERFASST: <type> · <distance> M".
3. Push FIRE.
   Result: The missile climbs, follows the vehicle and dives on it.
4. If the HUD shows "KEIN ZIEL · FAHRZEUG ANVISIEREN", the missile flies straight to the aim point (no guidance).

NOTE: The lock is made at the moment of the shot. After the shot, you can move or change the weapon ("fire and forget").

## Values

| Value | Game | Real weapon (for comparison) |
|---|---|---|
| Range | Maximum 5,500 m, effective 2,500 m | 5.5 km from the ground |
| Missile mass | 12.7 kg each | 12.7 kg |
| Carried mass | 37.9 kg (2 missiles and the launcher) | – |
| Speed | 45 m/s at launch, 140 m/s in flight | Subsonic |
| Warhead | Blast damage 320, anti-armor value 1.7 | Tandem shaped charge |
| Ammunition | 1 loaded, 1 in reserve (default) | – |
| Reload time | 9 s | – |
| Sight | 8× | 10× optical sight |
| Arming distance | 40 m | – |

Result against vehicles: one hit destroys the Eagle and the Piranha (damage to the Piranha: 320 × 0.32 × 1.7 = 174 of 100 health points).

## Guidance (`ASakuraExplosive::TickHoming`, server only)

- The lock target is a vehicle (`USakuraArmory::FindGuidedTarget`). Wrecks are not targets.
- The aim point is above the vehicle. Its height decreases as the missile comes nearer: (flat distance − 60 m) × 0.3, maximum 60 m.
- From 60 m, the missile flies directly at the vehicle.
- The turn rate is limited: 45°/s at more than 100 m, 150°/s nearer.
- A proximity fuse detonates the missile at less than 1.5 m from the hull.
- The missile has no gravity while it flies (sustainer motor). It destroys itself after 5,500 m.
- The movement replicates to the clients. The clients do not calculate guidance.

## Models

| Asset | Content |
|---|---|
| `/Game/Sakura/Waffen/SM_W_spike` | Launch tube (olive, rubber bumpers at the two ends), sight unit on the left side (day optic, thermal sight, eyepiece), two grips, shoulder rest. 744 triangles. Muzzle at +68.6 cm, top at 19.7 cm. |
| `/Game/Sakura/Waffen/SM_P_spike` | Missile: grey body, glass seeker, four wings, four tail fins, nozzle. 516 triangles, length 114 cm. |

- `Gelaende/scripts/247_waffen_spike.py` (Blender, background mode) makes the two FBX files in `export/waffen`. It uses the helper class of `240_waffen_modelle.py`.
- `Gelaende/scripts/248_waffen_spike_import.py` (UE Python, `ue_py.sh`) imports the two meshes and sets the part materials `MI_W_<part>`.
- Fit values in the code: `MuzzleForward` 68, `SightHeight` 20.5.

## Code

| File | Change |
|---|---|
| SakuraWeapons.h/.cpp | Field `bGuided`, weapon `spike`, launcher option list, fit values. |
| SakuraArmory.h/.cpp | `FindGuidedTarget`, lock at the shot, HUD text for guided weapons. |
| SakuraExplosive.h/.cpp | `SetHomingTarget`, `TickHoming`. |
| SakuraWaffenSchau.cpp | Test: `?WaffenSchau=werfer?Spike`. |
| Content/Missionen/z1_uebungsplatz.json | `spike:4` added. Backup: `_sicherung/z1_uebungsplatz_2026-12-03_vor_Spike.json`. |

Patch script (already applied): `_tools/waffen/patch_spike.py`.

## Test results (Mac, Brückenkopf, 2026-12-03)

- Build: OK.
- Shot at a Piranha at 291 m, two times (placeholder model and new model): lock OK, detonation at 0.8 m and 0.1 m from the hull, damage 174, Piranha destroyed.
- The photos (`Saved/Fotos/sp2_*`, `sp3_*`) show the HUD lock text, the smoke trail with the climb and the dive, the burning wreck and the new launcher on the shoulder.
- The first two versions of the guidance missed the target (the missile flew over the target). The values above are the corrected version.

## Not examined

- First-person view and the 8× sight with the new model.
- Moving targets.
- Short distances (less than 100 m) and long distances (more than 300 m).
- Targets behind houses or trees.
- AI use of the Spike (the AI uses it as a normal launcher at 40 m to 300 m and gets a lock only if its aim line hits the vehicle).
- Multiplayer and iPad.

## Known limits

- The models are simple procedural models without textures.
- The figure fires the Spike from the shoulder. The real weapon uses a tripod.
- No lock tone and no lock symbol in the sight. Only the HUD text shows the lock.
- No warning for the crew of the target vehicle.
- The sounds are the normal launcher sounds.
