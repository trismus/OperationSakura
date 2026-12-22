# Web Mission Planner v1 (2026-12-05)

Language: ASD-STE100 Simplified Technical English. Continues `ausloeser-regeln-kampagne-reusstal`.

## 1. Correction to the rule engine document

The key for trigger areas in the mission file is **`gebiete`**, not `zonen`:

```json
"gebiete": [ { "id": "bruecke", "x": -1000, "y": 2000, "radius_m": 80 } ]
```

Reason: the key `zonen` is the objective zone of the mission (`zone1`, radius in cm) and stays as before. In the conditions of a rule the field name is still `zone` (`{ "art": "zone", "zone": "bruecke", ... }`).

## 2. Planner

- Status: built and tested. **Not online.** The upload to `zentralesakura.systems` waits for the approval of Christian (together with the new privacy page and wiki).
- Source: `Server/planer/` (`planer_body.html`, `planer.css`, `planer.js`; vanilla JavaScript, no library). `build_site.py`: function `build_planner()`, page `/planer/`, navigation entry "Planer". Backup of the old `build_site.py`: `_sicherung/2026-12-05_vor_Regeln/`.
- Map: the pictures `/assets/img/karten/live_*.jpg` with origin and size from `SakuraMaps`. Pan, zoom (wheel, pinch, buttons). Drag moves start points, waypoints and area centres.

| Tab | Content |
|---|---|
| Mission | name, map, briefing, planning time, time limit, day time, weather, objective with zone, "Ende nur durch einen Auslöser" |
| Squads | side, player squad, members, start, direction, vehicles, behaviour, route, appearance (start, time, zone, trigger) |
| Gebiete | circles for the rules: name, radius, position |
| Auslöser | "Wenn" conditions (and / or, not), "Dann" actions, delay, repeat, pause |
| Prüfen & Speichern | check, upload, share code, load with code, JSON file |

- Check in the browser: same limits as the game and the API (14 squads, 80 figures, 12 members, exactly one player squad, one Government squad, references of the rules).
- Save: browser storage (automatic), JSON file (download, open), upload to `POST /api/missions` (gives the share code), load with `GET /api/code/<CODE>`. A changed mission gets a new code at each upload.
- Unknown fields of a loaded mission stay in the file (for example `geparkt`, `ctf`, `ausruestung`).
- A new name of a squad or an area changes the references in the rules.

## 3. Test (2026-12-05 16:43)

1. Headless browser (Chrome, Playwright) made a mission in the planner: new squad "Panzer" with 2 Leopard and a route, appearance by trigger; one area; one rule (player in area → after 5 s the squad appears, radio message). No JavaScript errors, check result empty.
2. The game on the Mac loaded this file (map Reusstal): `1 Zonen, 1 Auslöser`; the rule fired after 6 s; the squad appeared; the radio message arrived.
3. Mac build `SAKURA_BUILD_RESULT: 0`. Test file: `Saved/Missionen/_alt/rt_planertest.json`.

Not tested: touch on the iPad browser, upload and load with code against the live API (the page is not online).

## 4. Not in v1

Parked vehicles, loadout per member, CTF fields, waypoint wait time, campaign editor (mission list, edit a mission on the server in place), login or owner check, zones visible in the game.
