# Briefing with squad cards (Quartett-Karten), comic portraits, new names

Date: 2026-12-03, 19:45. Update: 22:50. Language: ASD-STE100 Simplified Technical English.
Status: Built on the Mac (build result 0, 19:39). iPad build 22:32 (installed). Christian examined it on the iPad on 2026-12-03, 22:49: "läuft alles prima" (all operates correctly).

## Decisions of Christian (2026-12-03)

| Item | Decision |
|---|---|
| Medics | Frei and Paul changed teams. Frei is now **Rebeka** (rebels). Paul is now **Matzenmüller** (government). |
| Loadout in the briefing | The player can change the loadout from the mission. |
| Magazines | The player can select the number of magazines. |
| Weapons | Each figure starts with its assigned weapons. The player can change them. |

## Design

The design is in the Design artifact "Operation Sakura – Screens" (pages "Briefing" and "Missionsplaners"):

- Briefing: squad as cards, detail card with the loadout, map as a full-screen overlay.
- Portraits: 12 comic portraits, made from the Meshy models (Blender render, then a comic filter: ink lines, flat colors, halftone dots).
- Mission planner: new layout and a squad planner overlay with the loadout of each figure. In the game since 20:38, see `missionsplaner-v2-layout`.

## Changes in the game

### Names

- `SakuraCharacter.cpp` (`GetFigureName`) and `SakuraWeapons.cpp` (`FigureName`): Rebeka (rebels, role 4) and Matzenmüller (government, role 4).
- The model swap (rebel medic uses the model `G5_Frei`, government medic uses `R5_Bonbon`) was done before by another session (17:34). No change.
- `Content/Sakura/Daten/Ausruestung.json`: keys "Rebeka" and "Matzenmüller".
- `Content/Missionen/z1_uebungsplatz.json`: description uses "Rebeka".

### Portraits

- Files: `Content/Sakura/Portraits/P_R1.png` to `P_R6.png` and `P_G1.png` to `P_G6.png` (512 × 512 px). The file name is team and role, not the name. `P_R5` shows Rebeka, `P_G5` shows Matzenmüller.
- `SakuraStyle::Portrait(Team, Role)` loads the PNG at run time (`FImageUtils::ImportFileAsTexture2D`). There is no editor import.
- `Config/DefaultGame.ini`: `+DirectoriesToAlwaysStageAsUFS=(Path="Sakura/Portraits")`.
- Source of the renders: `Charaktere/v5/portrait/*_front.png`.

### Loadout rows

New functions in `SakuraWeapons`:

| Function | Purpose |
|---|---|
| `ELoadoutRow` | Rows: Waffe, Munition, Werfer, Pistole, Granate, Granaten-Anzahl, Rauch, Rauch-Anzahl. |
| `StepLoadoutRow` | One step back or forward. A new primary weapon sets the ammunition back to the default. |
| `LoadoutRowTitle`, `LoadoutRowValue` | Text for the row. |
| `LoadoutRowIsCount`, `LoadoutRowEnabled` | Plus and minus buttons. A count row without the item is locked. |
| `AmmoRange` | Spare magazines 1 to 10 (or more if the default is higher). Shotgun: 5 to 60 rounds, steps of 5. |
| `LoadoutLines` | Two lines for the card: primary weapon, then the rest. |

- Grenade type and count are now separate. Count is 1 to 4.
- `SanitizeLoadout` (server): the ammunition of the primary weapon is now accepted in the `AmmoRange`. Before, the server always used the default.
- The multiplayer lobby still uses the five buttons (`CycleLoadoutPart`). No change.

### Briefing (`SakuraScreens.cpp`, `BuildBriefing`)

- Header: "BRIEFING", mission name, chips (side, minutes, mission type).
- Left: Lage, Auftrag, Zeit, Erwartet (scroll), map 300 × 300 with "Karte öffnen".
- Middle: squad as cards (144 × 268): portrait, P-number, tag (DU, FEUER, STOSS, FÜHRUNG), name, role, primary weapon, rest of the loadout. Tile "+ Mitglied" if the squad is not fixed.
- Right: detail card (336 × 640): portrait, 8 loadout rows, mass, "Standard". If the squad is not fixed: "Rolle ›" and "–" (remove).
- Map overlay: full screen, map 700 × 700, close button "×".
- New fields in `SSakuraMenu`: `SelectedMember`, `bMapOpen`.
- Since 20:38 the cards and the detail card come from `SakuraSquadCards` (shared with the mission planner).

## Backup

`_sicherung/Source_2026-12-03_vor_Briefing_v2` (all source files, `Ausruestung.json`, `z1_uebungsplatz.json`).

## Not examined

- The key lookup in `Ausruestung.json` for "Matzenmüller" (umlaut). If the lookup fails, the built-in loadout is used. It has the same values.
- Server wiki and homepage still use the old names.
- The multiplayer lobby with the new magazine range on a real server.
