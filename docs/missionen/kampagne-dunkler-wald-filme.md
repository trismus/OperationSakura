# Campaign "Dunkler Wald": films and waypoints in missions 1 and 2 (2026-12-21)

Language: ASD-STE100 Simplified Technical English. Continues `planer-v3-etappe-3-filme` and `kampagne-dunkler-wald`.
These are the first films in real campaign missions.

## 1. What changed

| Mission | Change |
|---|---|
| `dw1_willkommen_im_wald` | Intro film "ankunft" (3 shots, 2 speech lines). Markers and waypoints for all three tasks. |
| `dw2_stahl_bei_sengelen` | Film "absetzen" at the landing in the moor (3 shots, 3 speech lines). Markers and waypoints for three tasks; "Halte die Piranha am Leben" is now a secondary task. |

The outro of mission 1 (`abspann: abflug`, the helicopter flies away) is **unchanged**. It operates and Christian is satisfied with it. To make a true multi-shot scene from it, the film and the outro must share the camera; that is open (section 5).

Backup of both missions before the change: `_sicherung/Missionen_2026-12-21_vor_Filmen/`.

## 2. Mission 1: markers

Before this change the player read "Schlage dich bis nach Litzibuch vor" and had no way to know where Litzibuch is. Now each task has a place:

| Task | Marker | Position |
|---|---|---|
| `schlage_dich_bis_nach_li` | `m_litzibuch` | 286918 / −58379 |
| `auf_nach_stierenwald` | `m_stierenwald` | 375286 / −97840 |
| `einsteigen` | `m_heli` (hidden) | 375258 / −95398, the landing point |

The waypoint moves by itself: it shows the first open task that leads. When the trigger `erfuellt_schlage_dich_b` makes the first task done, the arrow goes to Stierenwald. No new trigger was necessary for this. The trigger `panzer`, which calls the helicopter, now also makes `m_heli` visible.

## 3. Mission 2: markers

| Task | Marker | Note |
|---|---|---|
| `marsch` | `m_waldrand` | visible from the start |
| `leopard` | `m_sengelen` (area, 100 m) | the trigger `schlacht` makes it visible |
| `abholung` | `m_abholpunkt` | the trigger `gewonnen` makes it visible |
| `piranha` | — | now `art: neben`. A secondary task does not lead the player. |

## 4. The films

### `ankunft` (mission 1, 17 s)

Starts 1 s after the planning phase. Orbit around the team leader with the title "Dunkler Wald, 06:20"; then an over-the-shoulder shot with two lines; then the camera follows the team leader, with a fade to black. After it, a radio message.

### `absetzen` (mission 2, 17 s)

Starts when a player is in the area `landezone` and nobody is in a vehicle any more — the same condition as the trigger `abgesetzt`, thus exactly after the squad gets out. The helicopter is followed, then the squad is seen from above, then a low orbit. Three lines: the team leader gives the order to Sengelen.

## 5. Tests on the Mac (03:30 to 04:50)

| Test | Photo | Result |
|---|---|---|
| Mission 1, shot 2 (over the shoulder) | `dw1_film.png` | **Good.** Morning mist in the forest, cinema bars, subtitle bar with the portrait of Ignazio and the line. |
| Mission 2, shots 2 and 3 | `dw2_film6.png` | Usable after three corrections (see below): the camera is above the clearing, moor, reeds and two figures of the squad are in the picture. |

### Fault found: vegetation has no collision

The first three attempts in mission 2 gave a picture that was fully green: the camera was **inside the reeds** of the moor. A diagnosis (the camera values written into the picture) showed the camera at a correct distance of 4.3 m from the target — thus not in a figure. Reeds, bushes and trees are instances without collision, so the camera cannot find them with a trace.

What was done in the game code (`SakuraFilm.cpp`): a minimum distance of 1.8 m to the look point; a push away from each figure nearer than 1.1 m; a push out of the line of sight for a figure that stands in it; a trace against walls. All of this is correct and stays, but **none of it sees vegetation**.

What follows for an author: a camera near the ground in reeds or in a dense forest gives a green picture. In the moor of mission 2 the shots are now at 11 m and 17 m above the ground. In the open forest of mission 1 the over-the-shoulder shot at 2 m operates well.

The better answer is the camera recording in the game (stage 5 of `konzept-planer-v3`): the author flies the camera, sees the picture, and writes the shot from it. Until then the planner must give the warning "a camera below 3 m in a forest or in reeds can be in a plant" (package 7).

### Not tested

- Mission 2 in its real form: the film was examined with a test copy (`Saved/Missionen/dw2_filmtest.json`, planning 0 s, the squad starts on the ground at the landing zone). In the real mission the squad comes with the Little Bird. Shot 1 (`verfolgen` of the helicopter) was never in a photo.
- Mission 1, shots 1 and 3.
- The block `danach` of both films (radio message).
- Both missions to the end, and on the iPad.

## 6. Open

1. Make a film of the outro of mission 1. The action `sieg` with `abspann: abflug` and a film both want the camera. A clean way: a new field `abspann` with a film id at the action `sieg`, which plays the film and ends the mission after it.
2. Missions 3 to 6 of the campaign have no films and no markers yet.
3. The campaign is still a list in `kampagne.json`. With release 0.3.1 it becomes a campaign file (`konzept-planer-v3`, section 6).
