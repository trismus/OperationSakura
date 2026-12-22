# Loadout selection before the mission (Ausrüstung wählen)

Date: 2026-12-03, 11:40. Update: 2026-12-03, 15:30. Supplement to `waffen-system`. Language: ASD-STE100 Simplified Technical English.
Status: Built on the Mac. iPad development build 2026-12-03, 15:29 (installed). Not in a TestFlight build yet (build .33 has the five buttons, but locked in k1, k2 and z1).

## Change 2026-12-03, 15:30: loadout is always selectable

- Christian could not change weapons in the briefing. Cause: the missions that a new player can play first (k1, k2, z1 Übungsplatz) have `"squad_fest": true`. That flag locked the loadout too.
- Now `"squad_fest": true` locks only the squad (size and roles). The five loadout buttons always operate. The start value is the loadout from the mission file.
- Multiplayer: the server applies the wished loadout also when the mission has a fixed squad (`SakuraNet.cpp`).
- Backup: `_sicherung/Source_2026-12-03_vor_Spielstand`.

## Summary

- The player can select five parts of the loadout before the mission: weapon, launcher, pistol, grenades, smoke.
- The selection is in the briefing (single player) and in the multiplayer lobby.
- One tap on a button selects the next option.

## Options

| Part | Options (sequence) |
|---|---|
| Waffe (primary) | The list for the role and the team (`SakuraWeapons::PrimaryChoices`). |
| Werfer (launcher) | none, RPG-7, Panzerfaust 3, M72, mortar 60 mm, mortar 81 mm |
| Pistole | none, P220, Glock 17, Makarov |
| Granaten | none, 2 HG 85, 4 HG 85, 2 M67, 2 F1, 3 RGD-5, 2 Molotov |
| Rauch | none, 2 white, 4 white, 2 red, 2 green, 2 violet, 2 yellow |

A new selection of grenades or smoke replaces all items of that type.

## Briefing (single player)

- Each squad member has five buttons below the role. The line below shows the full loadout and the mass in kg.
- The selection goes to the game as `?Ausruestung=<member 1>|<member 2>|...`.
- If a mission has `"squad_fest": true` (k1, k2, z1), the squad is fixed. The loadout can be changed (since 2026-12-03, 15:30).

## Multiplayer lobby

- The lobby screen has a section "AUSRÜSTUNG" below "PLATZ" with the same five buttons.
- The base is the default loadout of the selected side and seat. If the side is "Automatisch", the base is the rebel side. If the seat is "Automatisch", the base is the role Schütze.
- A change of side or seat sets the selection back to the default.
- The client sends the selection in the join URL: `?Ausruestung=ak74,makarow,rpg7,hg85:2` (maximum 160 characters).
- The server examines the selection (`SakuraWeapons::SanitizeLoadout`):
  - The primary weapon must be in the list for the role of the assigned figure. If not, the figure keeps its default weapon.
  - Pistol and launcher must be in the option lists. Vehicle weapons (bk30, m134) are not permitted.
  - Ammunition is always the default quantity of the weapon.
  - One grenade type and one smoke type, maximum 4 items each.

## Code

| File | Change |
|---|---|
| SakuraWeapons.h/.cpp | `ELoadoutPart`, `CycleLoadoutPart`, `LoadoutPartLabel`, `SanitizeLoadout`. |
| SakuraScreens.cpp | Briefing: five buttons from the shared functions. Buttons operate also with a fixed squad. |
| SakuraMultiplayerScreen.h/.cpp | Section "AUSRÜSTUNG", field `Loadout`. |
| SakuraLobby.h/.cpp | Field `WishLoadout`, URL option `Ausruestung`. |
| SakuraNet.h/.cpp | `FWish::Loadout`. The server applies the loadout in `TryAssign` before `Possess`. |
| SakuraGameMode.cpp | Log line `SAKURA WAFFEN: <figure> ... Ausruestung: ...` for each loadout from the briefing. Self-test with `?WaffenListe` (log lines `SAKURA WAHL`). |

Patch script (already applied): `_tools/waffen/patch_ausruestung_wahl.py`.

## Test results (Mac, 2026-12-03)

| Test | Result |
|---|---|
| Build | OK |
| Self-test `?WaffenListe`: each part, 8 steps | Each sequence goes through all options and starts again. |
| Mission k3 with `?Ausruestung=ak74,makarow,mw81,hg85:4,rauch_rot:2\|akm,rpg7,molotow:2\|` | Rabe: AK-74M, Makarov, mortar 81 mm, 4 HG 85, 2 red smoke. Nadel: AKM, RPG-7, 2 Molotov. |
| Server check with the wish `bk30:9,m134,pg04,mw81:99,hg85:50,f1:9,rauch_rot:20,glock17` for a rebel Schütze | Result: `akm,glock17,mw81,hg85:4,rauch_rot:4`. |

## Not examined

- The briefing screen with the change of 15:30 was not looked at (no screenshot). Christian tests on the iPad.
- No join to a real multiplayer server with a selected loadout.
- The five buttons can be too wide for one line on the briefing screen (they wrap).

## Known limits

- The player selects only one grenade type and one smoke type.
- The dedicated server must have the same build. An old server ignores the option `Ausruestung`.
