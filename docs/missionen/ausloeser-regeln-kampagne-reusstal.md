# Triggers, Rules and the Reusstal Server Campaign (2026-12-05)

Language: ASD-STE100 Simplified Technical English.

## 1. Decisions (Christian, 2026-12-05)

- New campaign on the map Reusstal, in several missions. It is on the server from the start. More than one player can play it.
- Mode: co-op and PvP mixed (players can also take the Government side).
- Sequence: first the rule engine in the game, then a web mission planner.
- Story: Christian gives the idea.
- Progress: for each group with a campaign code. The server keeps the progress of the group.

## 2. Rule engine v1 (built and tested on the Mac)

Files: `SakuraRules.h`, `SakuraRules.cpp` (new). Small hooks in `SakuraMission.h/.cpp` (fields `Zones`, `Triggers`, `bRuleWin`; parse, save, check) and `SakuraGameMode.h/.cpp` (`RuleRunner`, tick, end condition). Backup: `_sicherung/2026-12-05_vor_Regeln/`. The server evaluates the rules 2 times per second. Clients do not evaluate rules.

### Mission file

```json
"ende_nur_durch_regel": true,
"zonen":     [ { "id": "bruecke", "x": -1000, "y": 2000, "radius_m": 80 } ],
"ausloeser": [ { "id": "panzer",
                 "wenn": [ { "art": "zone", "zone": "bruecke", "wer": "spieler", "min": 1 } ],
                 "verzoegerung_s": 5,
                 "dann": [ { "art": "erscheinen", "squad": "Panzer" },
                           { "art": "funk", "seite": "rebellen", "text": "Nest: Zwei Panzer von Süden!" } ] } ]
```

A squad that waits for a trigger has `"erscheint": "ausloeser"` (`ESakuraSpawn::Ausloeser`).

| Condition (`wenn`) | Fields | True when |
|---|---|---|
| `zone` | `zone`, `wer` (`spieler`, `rebellen`, `regierung`, `alle`, `squad:<Id>`), `min` | at least `min` fit figures are in the zone. `spieler` = figures that a human controls. |
| `zeit` | `nach_s` | seconds after the end of the planning phase |
| `squad_gefallen` | `squad` | the squad appeared and no member is fit |
| `squad_staerke` | `squad`, `max` | the squad appeared and at most `max` members are fit |
| `merker` | `name`, `ab` | the variable is ≥ `ab` (default 1) |

All conditions must be true. `"oder": true`: one is sufficient. `"nicht": true` inverts one condition.

| Action (`dann`) | Fields | Effect |
|---|---|---|
| `erscheinen` | `squad` | The squad appears. If all its members are down, it appears again (wave). |
| `funk` | `seite` (`rebellen`, `regierung`, `alle`), `text` | radio message |
| `merker` | `name`, `wert` or `plus` | set or add to a variable |
| `sieg` | `seite` (`rebellen`, `regierung`, `unentschieden`), `grund` | end of the mission |
| `zeit_plus` | `sekunden` | more time |

Loop: `"wiederholen": N` (default 1, 0 = no limit), `"pause_s"` (default 10). A rule fires again only after its condition was false one time (edge). `"dauernd": true` fires again while the condition stays true. `"verzoegerung_s"` delays the actions.

`"ende_nur_durch_regel": true`: to eliminate a side without a playable squad does not end the mission. A `sieg` action ends it.

Limits: 24 zones, 64 rules. The planner in the game keeps zones and rules when it saves a mission, but cannot edit them.

### Test (Mac, map Reusstal, 2026-12-05 16:30–16:34)

- Run 1: zone with `wer: spieler` → after 5 s the squad "Panzer" appears in 2 Leopard, radio message. The tanks defeated the test squad after 19 s.
- Run 2: loop (`dauernd`, `wiederholen: 3`, `pause_s: 10`) fired at 10, 20, 30 s; variable counter; inverted `squad_gefallen`; `sieg` ended the match (result Rebellen).
- Mac build `SAKURA_BUILD_RESULT: 0`. Test mission: `Saved/Missionen/_alt/rt_regeltest.json`.
- Not tested: dedicated server with clients, `squad:<Id>`, `squad_staerke`, `zeit_plus`, second wave.

## 3. Next steps

1. Story of the campaign (Christian).
2. More rule parts as the story needs them: new route for a squad, objective text, markers on the map for zones, target persons, else-branch.
3. Campaign on the server: campaign file with mission list, campaign code for each group, progress in the database, next mission after a win.
4. PvP: the Government side needs playable squads in each mission.
5. Web planner on `zentralesakura.systems`: map (the live-map pictures are there), squads, routes, zones, rules as "Wenn / Dann" blocks, save to the server.
6. Linux server build and iPad build with all changes of 2026-12-05.
