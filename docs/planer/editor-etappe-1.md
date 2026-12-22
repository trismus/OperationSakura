# Campaign Editor, Stage 1 (2026-12-05)

Language: ASD-STE100 Simplified Technical English. Continues `konzept-kampagnen-editor` (concept, German), `ausloeser-regeln-kampagne-reusstal` and `web-missionsplaner`.

## 1. Decisions (Christian, 2026-12-05, 22:41)

1. Sequence: stage 1 first (the four wishes), then the campaign.
2. Campaign: the two types are possible. A straight sequence and a sequence with branches.
3. Losses go into the next mission: selectable for each campaign.
4. Editor open for all or with a key: open.
5. Music and sound: later.
6. New: a template system. The author selects the type of mission first, for example CTF (multiplayer) or a sequence of single missions.

## 2. Game: new parts (Mac build `0`, tested on the Mac)

New files: `SakuraNotice.h/.cpp` (`USakuraNoticeComponent` on `ASakuraPlayerController`). Changed: `SakuraRules.h/.cpp`, `SakuraMission.h` (field `Tasks`), `SakuraPlayerController.h/.cpp` (component "Einblendungen"). Backup: `_sicherung/2026-12-05_vor_Etappe1/`.

### Mission file

```json
"aufgaben": [ { "id": "halten", "titel": "Brücke halten", "seite": "rebellen", "zustand": "offen" },
              { "id": "rueckzug", "titel": "Rückzug nach Rottenschwil", "seite": "rebellen", "zustand": "versteckt" } ]
```

| New action (`dann`) | Fields | Effect |
|---|---|---|
| `text` | `form` (`gross`, `untertitel`, `hinweis`), `seite`, `text`, `dauer_s` | Text on the screen. `gross`: centre, fade in and out. `untertitel`: bottom. `hinweis`: left, amber. |
| `aufgabe` | `aufgabe` (id), `zustand` (`offen`, `erfuellt`, `gescheitert`, `versteckt`) | Changes a task. The players get a notice ("Neue Aufgabe: …", "Aufgabe erfüllt: …") and the radio sound. |
| `umgebung` | `zeit` (`morgen`, `mittag`, `abend`, `nacht`), `wetter` (`klar`, `wolken`, `nebel`) | Changes day time and weather during the mission. An empty field keeps the value. |

New condition: `aufgabe` with `aufgabe` (id) and `zustand`.

- Task list in the HUD: top left, below the status lines. `[  ]` open, `[OK]` done, `[X]` failed. Each side sees only its tasks. Limit: 16 tasks.
- The server sends tasks and environment to all players when they change and again each 5 s (for players who join later).
- Empty vehicles: the game had the field `geparkt` already (`typ`, `x`, `y`, `blick`, `seite`). No change in the game.

### Fault found and corrected: sky on clients

Only the game mode (server) made the sky actor (`ASakuraSky`). In multiplayer the clients did not get the day time and weather of the mission. Now `Client_Env` makes or sets the sky on each client.

### Test (Mac, single player, map Reusstal, 22:51)

Mission `Saved/Missionen/_alt/rt_etappe1.json`: big text and subtitle at 2 s; at 12 s task 1 done, task 2 shown, environment evening and fog; empty Leopard at the start; `sieg` at 30 s with the condition `aufgabe`. All fired. Screenshot `Saved/Fotos/etappe1.png` shows the task list, the fog and the tank.

Not tested: multiplayer (RPC to clients, sky on clients, tasks for a side), the look of the big text and the subtitle (the screenshot was after them), iPad.

Not done from stage 1 of the concept: continuous time of day, fog as a visual range in metres, slow weather change. The sky has 4 day times and 3 weathers; a change is immediate.

## 3. Web planner: new parts (tested in a headless browser, not online)

- Tab **Fahrzeuge**: empty vehicles (type, side, direction, position, copy). Limit 12 vehicles with those of the squads.
- Tab **Aufgaben**: title, short name, side, visible or hidden at the start.
- Tab **Auslöser**: actions "Text einblenden", "Aufgabe setzen", "Tageszeit / Wetter"; condition "Aufgabe ist".
- **Templates** ("Neue Mission aus Vorlage"): Einzelmission, Stellung halten, Angriff, Mission mit Wendung (tasks, texts, area, trigger, tanks, weather change), Koop (3 Rebel squads, empty vehicles), Capture the Flag (3 squads for each side, flags, vehicles). "Kampagne: Folge von Missionen" is shown as "später".
- CTF: number of captures, respawn time, flag return time; drag the flags on the map.
- All 6 templates pass the check of the planner. Not tested: the templates in the game.

Status: the new `planer.js` is in `Server/planer/` and built in `Server/site/planer/`. The upload to `zentralesakura.systems` was stopped; it waits for the approval of Christian.

## 4. Next

1. Upload of the planner (approval).
2. Linux server build and iPad build: without them the server and the iPad ignore tasks, texts, triggers and voice.
3. Stage 2: campaign (file, ends and branches, texts between missions, progress for each group, draft and edit key, campaign view in the editor).
4. Rest of stage 1: continuous time of day, visual range of the fog, slow change.
