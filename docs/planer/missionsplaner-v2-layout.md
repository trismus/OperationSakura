# Mission planner v2: new layout and squad planner

Date: 2026-12-03, 20:40. Update: 22:50. Language: ASD-STE100 Simplified Technical English.
Status: Built on the Mac (build result 0, 20:38, no warnings). iPad build 2026-12-03, 22:32 with `ipad_build_nur.command` (BUILD SUCCESSFUL, app 1.1 GB, installed and started). Christian examined it on the iPad on 2026-12-03, 22:49: "läuft alles prima" (all operates correctly).
Design: Design artifact "Operation Sakura – Screens", page "Missionsplaners". Related: `briefing-quartett-karten`, `missionsplaner-gui-mockup`.

## Summary

- The planner has the layout of the design: top bar, tool rail on the left, map in the middle, properties on the right (paper panel).
- The squad planner is an overlay. It shows the selected squad as cards and lets you set the loadout of each figure. The loadout goes into the mission file (key `ausruestung`, one text per member).
- The briefing and the squad planner use the same cards (`SakuraSquadCards`).

## Screen (1180 × 820, scaled to the window)

| Area | Content |
|---|---|
| Top bar (64) | Back (‹), "PLANER", mission name (text box), check chip (green "Prüfung in Ordnung" or amber with the first problem), Laden, Speichern, Hochladen, TESTEN. |
| Tool rail (88) | SQUAD, ROUTE, ZIEL, REGELN, BRIEFING. The tab sets what a tap on the map does: Squad = set start, Route = add waypoint, Ziel = set zone, Regeln and Briefing = nothing. |
| Map | Hint line at the top (message or what a tap does; amber for errors). Zoom buttons (+, –, Alle) at the right. Squad chips at the bottom left (select a squad), "+ Regierung", "+ Rebellen". Markers can still be dragged. |
| Properties (340) | Changes with the tab. See below. |

### Tabs

| Tab | Content |
|---|---|
| Squad | "Squad ausrüsten" (opens the squad planner), name, side (AI only), behavior, appearance with delay, vehicle type, number, mounted or not, members with portrait (tap = next role, "–" = remove), "+ Mitglied", "Squad löschen" (AI only). |
| Route | Player squad: note only. AI squad: waypoints with wait time (–/+ 5 s), remove each, "Alle löschen". |
| Ziel | Mission type (4 options), zone name, radius (–/+ 5 m), capture time (–/+ 5 s), text that tells who wins. |
| Regeln | Planning time (–/+ 10 s), time limit (–/+ 1 min), time of day, weather, map (other map = new mission). |
| Briefing | "Lage" (240 characters). Auftrag, Zeit and Erwartet come from the mission data. |
| Laden (top bar) | "+ Neue Mission" and the list of all missions. |

### Squad planner (overlay)

- Header: "SQUAD-PLANER", squad name, side, player or AI, number of figures, "Alle auf Standard", "FERTIG".
- Left: cards, 4 per row (up to 12 members, scroll).
- Right: detail card with the 8 loadout rows (see `briefing-quartett-karten`), "Rolle ›", "–", "Standard".
- A change of role or side sets the loadout of that member back to the default.

## Code

| File | Change |
|---|---|
| `SakuraSquadCards.h/.cpp` (new) | `FModel` (team, fixed, max members, columns, access to roles, loadouts, selection, refresh), `Grid`, `Detail`, `PortraitBox`, `TruppDark`, `TruppLight`. |
| `SakuraScreens.cpp` | Briefing uses `SakuraSquadCards` (3 columns). |
| `SakuraPlanner.h/.cpp` | New tool `Keiner`, new enum `ESakuraPlannerTab`, new builders (`BuildTop`, `BuildRail`, `BuildChips`, `BuildTab*`, `BuildGear`), `GetHintText`, `NewMission`. `RebuildPanel` rebuilds all parts except the map. The map no longer paints its own hint line. `Loadouts` stays the same length as `Members`. |

The old controls (spin boxes, dark buttons) were replaced by steppers (–/value/+) and segment buttons (min. 44 pt).

## How to build

- Mac module: in the Finder, open `Sakura/Build_starten.command`. The script closes the editor without save. Make sure that the editor is closed first.
- iPad: in the Finder, open `Gelaende/scripts/ipad_build_nur.command` (see `ipad-build`).

## Backup

`_sicherung/Source_2026-12-03_vor_Planer_v2`.

## Not done (from the design)

- Order, speed, posture and fire rule per waypoint (needs AI work).
- Undo and redo.
- Triggers tab (stage 3).
- Briefing fields Auftrag, Zeit and Erwartet as free text.
