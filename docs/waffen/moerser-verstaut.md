# Mörser am Körper unsichtbar (04.12.2026)

Decision by Christian (04.12.2026, 17:11): A figure with a mortar (mw60, mw81) must not show the mortar on the body when it does not use it. A mortar tube and base plate on the back looks bad. The game shows the mortar as stowed in the backpack. This is a visual decision only.

## Change

- `SakuraArmory.cpp`, `UpdateVisuals`: the back slot "Werfer" (`BackLauncher`, bone `spine_04`) now takes only launchers that are not mortars (`!IsMortar()`).
- A figure with a rocket launcher (rpg7, pzf3, m72, spike) still shows it on the back.
- The mortar is visible only when it is the current weapon (in the hand or deployed).
- No change to mass, ammunition, carry speed or handling.
- Backup: `_sicherung/SakuraArmory_2026-12-04_vor_Moerser_verstaut.cpp`.

## Status

- Compiled on the Mac (game target), 04.12.2026, 17:13. No errors.
- Not on the iPad: the iPad was not connected (devicectl: "unavailable"). Not on TestFlight.
- Not examined in the game.
