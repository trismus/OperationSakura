# Web mission planner, version 2 (2026-12-06)

This document replaces the user-interface part of `web-missionsplaner`. The file format and the server API did not change.

## Status

- The new planner is in `Server/planer/` on the Mac (`planer.js`, `planer.css`, `planer_body.html`). Backup of version 1: `_sicherung/2026-12-06_planer_v1/`.
- The wiki page `08-missionsplaner.md` has a new section "Web-Planer" with the ten steps and the trigger reference.
- NOT online: the upload of the planner and of the wiki page to the VPS needs the approval of Christian. The site on the VPS still shows version 1.
- Tested in a browser (Chrome, automatic test): all ten steps, seven templates, all goal types, squad equipment, route, vehicles, nine trigger blocks, all condition and action types, rename of areas and tasks, campaign mode, three window sizes. No script errors.
- Tested in the game on the Mac: a mission from the new planner (12 triggers, 4 areas, 3 tasks, own equipment, fog field, clouds) loads without errors, the equipment is applied, the start trigger fires.
- Not tested: upload and code download against the live API with the new page, touch operation on an iPad, the fields `absitzen` and `faehrt_mit` in the game (the planner writes them, the game reads them, no play test).

## Why a new version

Version 1 had all trigger functions, but the user could not find them: empty tabs showed one button and no explanation, the panel was narrow, and some mission fields were missing. Version 2 shows each function with an explanation and writes all fields that the game reads.

## Layout

- Left: ten steps. A step with open check points has a red number. In campaign mode there is one more step "Kampagne".
- Centre: the map with a legend, "Zur Auswahl" (zoom to the selected object) and a coloured hint when the next tap sets a point.
- Right: the panel of the step. Each panel starts with a short explanation. Empty lists show an example.
- Top: mission name, check result, "Neu / Vorlage", "Öffnen", "Speichern".

## Steps and mission fields

| Step | Fields in the mission file |
|---|---|
| 1 Übersicht | Read only: mission in sentences, check list with links to the steps, templates. |
| 2 Grundlagen | `name`, `karte`, `beschreibung`, `regeln.planung_s`, `regeln.zeitlimit_s`, `squad_fest`, `uebung` |
| 3 Ziel | `zonen[0]` (name, radius, position), `ziele` (`zone_einnehmen` with `dauer_s`, `zone_halten`, `entkommen` with `fahrzeug`), `ctf` (flags, `eroberungen`, `respawn_s`, `rueckkehr_s`), `ende_nur_durch_regel` |
| 4 Squads | `id`, `seite`, `spielbar`, `mitglieder`, `ausruestung`, `start` (x, y, `blick`), `fahrzeuge`, `fahrzeugtyp`, `aufgesessen`, `absitzen`, `faehrt_mit`, `verhalten`, `erscheint`, `nach_s`, `wegpunkte` (x, y, `warten_s`) |
| 5 Leere Fahrzeuge | `geparkt` (typ, seite, x, y, blick) |
| 6 Aufgaben | `aufgaben` (id, titel, text, seite, zustand) |
| 7 Gebiete | `gebiete` (id, x, y, radius_m) |
| 8 Auslöser | `ausloeser` (id, wenn, dann, oder, verzoegerung_s, wiederholen, pause_s, dauernd) |
| 9 Wetter & Himmel | `umgebung` (zeit, wetter, wolken, bedeckung, hochwolken, hochbedeckung, wind_aus, wind_staerke, sicht_m, nebel_bis_m), `nebelfelder` |
| 10 Prüfen & Teilen | Check, file download, upload with share code, load by code, view of the JSON file |

New fields compared with version 1: `ausruestung`, `absitzen`, `faehrt_mit`, `warten_s`, `squad_fest`, `uebung`, `fahrzeug` (escape with vehicle), `dauer_s` of the capture goal, zone radius limit, goal type Capture the Flag as a selection, flag positions by button.

## Equipment

- An empty text means: the figure has its standard equipment.
- With "Eigene Ausrüstung" the planner writes a text such as `pkm:5,makarow,rpg7,f1:2,rauch_weiss:2`.
- The game then uses only this text. A pistol, launcher, grenade or smoke that is not in the text is not carried.
- Main weapons by role are the same lists as in the game (`SakuraWeapons::PrimaryChoices`). Grenades and smoke: 1 to 4.

## Triggers

- Each trigger is shown as a sentence, for example: "Wenn mindestens 1 Spieler im Gebiet «dorf» → dann (20 Sekunden später, einmal) Squad «Panzer» erscheint; Funk an die Rebellen: …".
- "Wie oft": the planner writes `wiederholen` 1 for new triggers (one time). 0 means no limit. This agrees with the game: `Repeat` 0 = no limit.
- "Schleife" writes `dauernd`. The trigger then fires again while the condition is true, with the interval `pause_s`.
- Nine blocks ("Fertige Bausteine") make a trigger and the necessary area, task or squad: start text, reinforcement on approach, new task after time, task done by area, win at the rally point, win when a squad is down, waves (loop), fog comes, counter and threshold.
- Rename of a squad, area or task also changes all triggers that use it.
- The action "Squad erscheinen lassen" offers only AI squads with "Erscheint: durch einen Auslöser".

## Check

The check has the rules of version 1 and these new rules:
- A trigger without an action.
- An empty text in a text or radio action.
- A counter without a name.
- "Ende nur durch einen Auslöser" is on, but no trigger ends the mission.
- A squad that appears "at the goal zone" in a mission without a goal zone.
- `faehrt_mit` points to a squad without vehicles.

## Found during the test

- The shipped mission `k3_landung` has `faehrt_mit` on the player squad. Thus the planner keeps `faehrt_mit` for player squads too.
- The seven shipped missions that were tested load in the planner, pass the check and are written back without loss (one exception: the planner removes `verhalten` and `erscheint` from the player squad, because the game ignores them there).

## Code

`planer.js` is one file, not minified, with these parts: master data, mission (new, templates, clean-up), state, campaign, goal, equipment, check, map, panels, input, blocks, server. Test hooks: `window.sakuraPlaner.get()`, `.check()`, `.load(mission)`, `.kget()`, `.kcheck()`.
