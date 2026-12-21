# Planner v3, Stage 1: markers and waypoints (2026-12-21)

Language: ASD-STE100 Simplified Technical English. Continues `konzept-planer-v3` (concept, German).
This is package 1 and package 2 of release 0.3.0.

## 1. Decisions (Christian, 2026-12-21, 00:5x)

1. The web planner becomes the full editor (campaign, film, flow). The planner in the game stays the quick editor and plays all the rest.
2. Films are true 3D camera scenes in the engine. Not pictures with text.
3. Sequence: release 0.3.0 with markers, waypoints and films first. The campaign in the game follows as 0.3.1.
4. Maps from the server: the data-map format is the target (stage 6).

## 2. Status

| Part | Status |
|---|---|
| Mission format: `marker`, task with `marker` / `wegpunkt` / `art`, new limits | Done. Mac build `Result: Succeeded` (38 files, 2026-12-21 01:06). |
| Rule actions `marker` and `wegpunkt` | Done. Not tested in a play test. |
| Waypoint in the world (diamond with title and distance) | Done and **examined in a photo**. |
| Waypoint on the compass band | Done and **examined** (`marker_ui.png`, 2026-12-21 02:29). |
| Distance in the task list | Done and **examined**. A secondary task correctly has no direction. |
| Markers on the tactical map, line to the waypoint | Done. Not examined. |
| Web planner: step "Marker" | Not started. |
| Films | Not started (package 3). |

Backup of the source files before the change: `_sicherung/Source_2026-12-21_vor_Marker/`.

## 3. Mission file

### Markers

```json
"marker": [
  { "id": "sammelpunkt", "art": "punkt", "symbol": "sammelpunkt", "x": -125000, "y": -40000,
    "titel": "Sammelpunkt Nord", "seite": "rebellen", "sichtbar": true },
  { "id": "anmarsch", "art": "pfeil", "x": -134000, "y": -51900, "nach": { "x": -125000, "y": -40000 } },
  { "id": "senke", "art": "flaeche", "x": -120000, "y": -30000, "radius_m": 90, "sichtbar": false }
]
```

| Field | Function |
|---|---|
| `art` | `punkt`, `pfeil`, `linie`, `flaeche`, `text`. `pfeil` and `linie` need `nach`; without it they become `punkt`. `flaeche` needs `radius_m`. |
| `symbol` | `ziel`, `sammelpunkt`, `landezone`, `gefahr`, `fahrzeug`, `person`. The game keeps the value but draws the same sign for all. |
| `seite` | `rebellen`, `regierung`, `alle`. Only this side sees the marker. |
| `sichtbar` | `false` = hidden at the start. A trigger shows it. |

### Task

```json
"aufgaben": [
  { "id": "zum_sammelpunkt", "titel": "Zum Sammelpunkt Nord", "seite": "rebellen",
    "zustand": "offen", "marker": "sammelpunkt", "wegpunkt": true },
  { "id": "funde", "titel": "Munitionskisten finden", "art": "neben" }
]
```

- `marker`: the place of the task. The value is the id of a marker **or** of an area (`gebiete`).
- `wegpunkt`: `true` = this task leads the player.
- `art`: `neben` makes it a secondary task. A secondary task never leads the player.

The active waypoint is the first task that has `wegpunkt`, has the state `offen`, and belongs to the side of the player. When it becomes `erfuellt`, the waypoint goes to the next open task without an action in the mission file.

### New rule actions

| Action | Fields | Effect |
|---|---|---|
| `marker` | `marker` (id), `zeigen` (true/false) | Shows or hides a marker. |
| `wegpunkt` | `marker` (id of a marker, an area or a task) | Sets the waypoint by hand. An empty value removes the waypoint. The value `auto` gives the control back to the tasks. |

### New limits

| Limit | Before | Now |
|---|---|---|
| Areas (`gebiete`) | 24 | 48 |
| Triggers | 64 | 128 |
| Tasks | 16 | 32 |
| Markers | — | 48 |

Figures (80), squads (14) and vehicles (12) do not change. They are the limit of the iPad, not of the editor.

## 4. Display in the game

- **In the world** (`SakuraHUD.cpp`): a Sakura-coloured diamond at the place, with the title and the distance in metres. The game finds the height of the ground with a vertical trace. The diamond is not shown when the player is nearer than 25 m.
- **Compass band** (`SakuraHudWidget.cpp`): a diamond in the direction of the waypoint, with the distance below it.
- **Task list** (`SakuraNotice.cpp`): the leading task shows `›  <distance> m` after the title.
- **Tactical map** (`SakuraTablet.cpp`): all visible markers of the side of the player. A point is a diamond, an arrow and a line are a line with a square at the end, an area is a circle. The active waypoint has a ring and a line from the player to it.
- The colour of mission markers is Sakura. The orders of the player stay amber. Thus the player can see the difference between "what I commanded" and "what the mission wants".

## 5. Technology

- Markers are in the mission. A client has the mission (`ASakuraGameState::NetMissionJson`), thus markers are not replicated.
- Changes go to the clients in one packed text (`FSakuraRuleRunner::SendMarks` → `USakuraNoticeComponent::MarksToTeam` → `Client_Marks`). The text has the active waypoint of that side in line 1 (`<1|0>|<x>|<y>|<titel>`) and one line for each marker that a trigger changed (`<id>|<1 visible, 2 hidden>`).
- The server calculates the waypoint for each side. Thus the client has no rule logic.
- The server sends the text when a task changes, when an action `marker` or `wegpunkt` runs, and each 5 s (for players who join later).
- New functions: `SakuraRules::PlaceOf` (id → place and title; first marker, then area, then task), `USakuraNoticeComponent::GetWaypoint`, `USakuraNoticeComponent::MarkerOverride`.

## 6. Test (Mac, 2026-12-21, 01:08)

Test mission `Sakura/Saved/Missionen/mk_test_wegpunkt.json` (map Geisshöfe): 3 markers (point, arrow, hidden area), 2 areas, 3 tasks (one secondary), 3 triggers. The triggers show the hidden marker, open the second task, make a squad appear and end the mission.

| Test | Result |
|---|---|
| The mission loads | Yes. No error in the start. |
| Waypoint in the world | **Yes.** Photo `Sakura/Saved/Fotos/marker_test.png`: diamond with "Zum Sammelpunkt Nord · 147 m". The calculated distance from the start point is 149 m. |
| Mac build | `Result: Succeeded`, 38 files, no error and no warning. |

### Examined later the same night (02:29)

The option `?FotoUI=1` makes a photo **with** the user interface (`ASakuraGameMode`, the field was there already). Photo `Sakura/Saved/Fotos/marker_ui.png` of the same test mission shows all of it together: the Sakura diamond on the compass band with "147 m", the task list with "[ ] Zum Sammelpunkt Nord › 147 m" and the secondary task without a direction, the diamond in the terrain, and the start trigger with its big text and radio message.

The trigger `am_sammelpunkt` of the test mission was examined later in a different form: the film test (`planer-v3-etappe-3-filme`) shows a trigger that makes a marker visible and opens a task with a waypoint.

### Not tested

- The triggers of this test mission (`am_sammelpunkt`, `senke_frei`). The player must walk into the area for this. The photo run only waits at the start point.
- The tactical map with markers and the line to the waypoint.
- Multiplayer: the packed text to two clients, and a player who joins later.
- iPad: no build.

## 7. Next

1. Package 3: films (`konzept-planer-v3`, section 4).
2. Package 6: step "Marker" in the web planner, and the task with place and waypoint switch.
3. Then release 0.3.0 (Linux server build, iPad archive, TestFlight).
