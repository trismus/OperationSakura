# Planner v3, package 7: the film editor in the web planner

Date: 2026-12-22. File: `Server/planer/planer.js`.
Backup before the change: `_sicherung/2026-12-21_planer_vor_marker/`.

## 1. What this package adds

The web planner now has a step "Filme". In this step you make a film,
you add shots to it, and you write the speech lines. You do not type
coordinates. Each camera points at a squad member or at a vehicle.

A new film starts from one of six templates:

| Template | Shots | Use |
|---|---|---|
| `anfang` | orbit | Start of a mission |
| `besprechung` | orbit, schulter, orbit | Two figures speak |
| `ankunft` | verfolgen, orbit, schulter | The squad comes to a place |
| `abflug` | orbit, verfolgen | The squad leaves |
| `gegner` | orbit | Show the enemy |
| `sprung` | orbit, orbit | Two places, one after the other |

The template writes the squad names of the mission into the camera.
Therefore a film plays correctly immediately after you make it.

## 2. The rows of the editor

For each shot:

- Duration in seconds, fade (none, from black, to black), title text.
- Camera kind: fest, fahrt, orbit, schulter, verfolgen, aus_figur.
- Focal length: 28 mm (wide), 35 mm, 50 mm (normal), 85 mm (near).
- Look: figure, vehicle or point. The planner does not show this row
  for `verfolgen` and `aus_figur`, because the game sets the look
  itself for these two kinds.
- Speech lines: speaker, text, seconds. Maximum 8 lines per shot.

For the film: title, "the player can skip it", and the actions that
run after the film (`danach`). These actions are the same as the
actions of a rule. Thus a film can give a task, show a marker, set a
waypoint, or send a radio message.

To play a film, make a rule with the action `film`.

## 3. The checks

The planner gives a message in these conditions:

- A film has no shot.
- A shot has a camera that points at a squad that is not in the mission.
- A shot has a speech line with no text.
- A film is in the mission, but no rule plays it.
- A task has a waypoint but no place.
- No task leads the player.
- The mission has more than 16 films, or a film has more than 64 shots.

The check for "at least one government squad" now accepts a training
mission (`uebung: true`). This is the same condition as in
`FSakuraMission::Check`. Before this change the planner refused
`dw_erkundung.json`, which the game accepts.

## 4. Tests

Test harness: `$HOME/planertest/` (node, no browser).

| Test | Result |
|---|---|
| `node --check planer.js` after each change | OK |
| All 12 panels render, with a film and a shot selected | OK |
| The six templates, each one rendered and written | OK |
| Round trip of all 18 missions in `Sakura/Content/Missionen/` | No field is lost |
| Check of the 18 missions | Clean, except the messages in part 5 |

The round trip reads a mission, puts it through `load()` and `get()`,
and compares the result with the start. Only two differences stay, and
both are correct: the planner does not write `sichtbar: true` and
`ueberspringbar: true`, because the game uses these values as the
default.

## 5. Faults found and corrected

1. **`verfolgen` carried an empty look.** `norm()` added
   `blick: {art:'figur'}` with no squad. The game ignores the look for
   `verfolgen`, but the check of the planner reported an error on
   `dw1_willkommen_im_wald.json`. Correction: `save()` and
   `camDefaults()` remove the look for `verfolgen`, and the check does
   not examine it.
2. **The training mission was refused.** See part 3.
3. The focal length row did not go in at the first try. The anchor in
   the patch had the wrong indent (the line has seven spaces).

## 6. Open points

- Missions 3 to 6 of the campaign "Dunkler Wald" have no waypoint. The
  check reports this. The missions are correct, but the player gets no
  direction. Give the first task of each mission a place.
- The action `sieg` with `abspann: abflug` and a film both want the
  camera. Proposal: a field `abspann` that holds a film id.
- The planner page goes to the server together with release 0.3.0. The
  page on the server has no "Marker" step and no "Filme" step now.
