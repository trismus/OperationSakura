# Planner v3, Stage 3: films (2026-12-21)

Language: ASD-STE100 Simplified Technical English. Continues `konzept-planer-v3` (concept, German) and `planer-v3-etappe-1-marker`.
This is package 3 of release 0.3.0.

## 1. What is built

A film is a list of camera shots **in the mission file**, not a Sequencer asset. Thus an author can make it in the browser, the server can send it, and the game can play it without a new app.

| Part | Status |
|---|---|
| Format `filme` (shots, camera, speech lines, `danach`) | Done |
| Film player in the game (`SakuraFilm.h/.cpp`, 6 camera types, fades, subtitles with portrait, skip button) | Done, **examined in photos** |
| Rule action `film` | Done, examined |
| Block `danach` on the server after the run time of the film | Done, **examined** |
| HUD, touch controls and crosshair are hidden during a film | Done, examined |
| Film editor in the web planner | Not started (package 7) |
| Camera recording in the game, sound and music | Not started (stage 5) |

Mac build after each step: `Result: Succeeded`, no error and no warning.
Backup before the change: `_sicherung/Source_2026-12-21_vor_Marker/` (same session as stage 1).

## 2. Mission file

```json
"filme": [
  { "id": "ankunft", "titel": "Ankunft bei den Geisshöfen", "ueberspringbar": true,
    "einstellungen": [
      { "dauer_s": 5, "blende": "auf",
        "einblendung": { "text": "Geisshöfe, 12:00" },
        "kamera": { "art": "fahrt",
                    "von":  { "x": -137000, "y": -56000, "z": 0 },
                    "nach": { "x": -134900, "y": -52900, "z": 0 },
                    "blick": { "art": "figur", "squad": "Alpha", "platz": 0 },
                    "brennweite": 35 } },
      { "dauer_s": 7,
        "kamera": { "art": "schulter",
                    "figur": { "squad": "Alpha", "platz": 0 },
                    "blick": { "art": "figur", "squad": "Alpha", "platz": 3 } },
        "reden": [ { "wer": "Alpha:3", "text": "Sengelen, zwei Kilometer. Dort brennt es schon.", "dauer_s": 3.5 },
                   { "wer": "Alpha:0", "text": "Dann gehen wir dem Rauch nach.", "dauer_s": 3.5 } ] },
      { "dauer_s": 4, "blende": "zu",
        "kamera": { "art": "orbit", "blick": { "art": "figur", "squad": "Alpha", "platz": 0 },
                    "radius_m": 12, "bogen": 90, "hoehe_m": 3 } }
    ],
    "danach": [ { "art": "aufgabe", "aufgabe": "los", "zustand": "offen" },
                { "art": "marker", "marker": "sengelen", "zeigen": true },
                { "art": "funk", "seite": "rebellen", "text": "Nest: Meldet euch am Waldrand." } ] }
]
```

### Camera types (`kamera.art`)

| Type | What it does | Fields |
|---|---|---|
| `fest` | Stands at one point | `von`, `blick` |
| `fahrt` | Moves from `von` to `nach`, with a soft start and stop | `von`, `nach`, `blick` |
| `orbit` | Turns around the look point | `blick`, `radius_m`, `bogen` (degrees), `hoehe_m` |
| `schulter` | Behind the shoulder of `figur`, in the direction of `blick`. The usual shot for a dialogue | `figur`, `blick`, `abstand_m` (default 2 m) |
| `verfolgen` | Stays behind a figure or a vehicle that moves | `figur`, `abstand_m`, `hoehe_m` |
| `aus_figur` | The eyes of a figure | `figur` |

- `blick`: `{ "art": "punkt" | "figur" | "fahrzeug" | "richtung" }`. `figur` and `fahrzeug` take `squad` and `platz`; `punkt` takes `x`, `y`, `z`; `richtung` takes `grad` (compass course).
- `z: 0` means "1.6 m above the ground". The game finds the ground with a vertical trace. Thus an author does not need the height of the terrain.
- `brennweite` is in mm (35 mm is wide, 85 mm is narrow). `bildwinkel` gives the angle directly.
- `figur` with a `platz` that has no figure takes the first vehicle of that squad. Thus a helicopter is `{ "squad": "Milan" }`.

### Speech

- `reden` is a list of speaker, text and seconds. The speaker `"Alpha:3"` is the figure on place 3 of squad Alpha.
- The subtitle bar shows the comic portrait of the figure, its name and the text. Name and portrait come from the figure in the game, not from the mission file.
- There is no speech sound and no lip movement. Sound and music come in stage 5.

### Where a film runs

The rule action `{ "art": "film", "film": "ankunft", "seite": "rebellen" }`. A film before the mission is a trigger with the condition `zeit` and `nach_s` 1. The planner will make this trigger for the author (package 7).

## 3. How it runs

- The server sends only the id of the film to the players of that side (`USakuraFilmComponent::FilmToTeam` → `Client_Film`). Each client finds the film in its own copy of the mission and plays it with its own camera. No camera data is replicated.
- The **server** runs the block `danach` after the run time of the film, not the client. Thus a player who skips the film gets the tasks and markers too.
- The world does not stop, also in a single-player game. A film at a bad moment takes the control from the player, thus the planner must give a warning when a film has no quiet condition (package 7).
- During a film the game hides the HUD, the touch controls and the crosshair, and it refuses move and look input. The button ÜBERSPRINGEN ends the film for that player only.
- Code: `SakuraFilm.h/.cpp` (new), component "Film" on `ASakuraPlayerController`. The action parser and the action writer of `SakuraRules.cpp` are now in `ParseActs` and `WriteActs`, because the rules and the block `danach` use the same actions.

### New limits

16 films for each mission, 64 shots in all, 8 speech lines for each shot.

## 4. Test (Mac, 2026-12-21, 02:30 to 02:50)

Test mission `Sakura/Saved/Missionen/mk_test_film.json` (map Geisshöfe): 3 shots (fahrt, schulter, orbit), 2 speech lines, `danach` with task, marker and radio. Photos in `Sakura/Saved/Fotos/`.

| Test | Photo | Result |
|---|---|---|
| Shot 2 `schulter` with speech | `film_schulter3.png` | Cinema bars, subtitle bar with portrait, name "MARCO" and text, button ÜBERSPRINGEN. HUD and touch controls are away. |
| Shot 3 `orbit` with fade `zu` | `film_orbit.png` | The camera turns around the squad from above. The picture becomes dark to the end of the shot. |
| `danach` after the film | `film_danach.png` | The player has the control again. New task "Dem Rauch nachgehen" with the notice, the marker is visible, waypoint in the world and on the compass with 147 m, radio message. |

### Faults found and corrected during the test

1. A mission without a Government squad does not load (`FSakuraMission::Check`). The game then starts the default mission. The first test film did not run for this reason.
2. The parameter of the client RPC had the same name as a field of the class. UHT stops with `-Wshadow`.
3. The touch controls stayed on the screen during a film (`SSakuraTouch` has no visibility rule). Now `OnPaint`, `Down`, `Move` and `Up` stop when a film runs.
4. The name of the speaker was removed at each frame, because `Apply` made it empty and only a change of speaker wrote it again.

### Not tested

- Camera types `fest`, `verfolgen` and `aus_figur`, and the look types `punkt`, `fahrzeug` and `richtung`.
- The button ÜBERSPRINGEN (no touch test; the photo runs do not press it).
- Multiplayer: a film for one side, a player who joins during a film, a player who skips.
- iPad: no build.
- The shot `schulter` does not always put the speaker in the picture. The camera looks correctly in the direction of the second figure, but a figure that stands very near is at the lower edge. The camera recording in the game (stage 5) is the better answer to this; until then an author must examine the shot in a test.

### Added 2026-12-21, 04:50: the camera and the plants

The first films in the campaign (`kampagne-dunkler-wald-filme`) showed a fully green picture in the moor: the camera was inside the reeds. Reeds, bushes and trees are instances without collision, thus no trace finds them.

`SakuraFilm.cpp` now keeps the camera free in three ways, before it makes the rotation: a minimum distance of 1.8 m to the look point; a push away from each figure nearer than 1.1 m to the camera; a push out of the line of sight for a figure that stands in it; and a trace against walls (`ECC_WorldStatic`), where the hit counts only if it is more than 1.8 m from the look point. The over-the-shoulder camera is now at 2.05 m and its distance comes from `abstand_m`.

**None of this sees vegetation.** A camera below about 3 m in reeds or in a dense forest gives a green picture. Thus the planner must warn about it (package 7), and the camera recording in the game (stage 5) stays the correct answer.
- A mission with films is larger than one without. The mission that the server sends to the clients has a limit of 60'000 characters (`ASakuraGameState`). A very large campaign mission can go over it; then a client does not know the film. Examine this before release 0.3.0.

## 5. Next

1. Package 6 and 7: the steps "Marker" and "Filme" in the web planner, with the six templates and the storyboard view.
2. Then release 0.3.0 (Linux server build, iPad archive, TestFlight), with a memory measurement on the iPad before it.
