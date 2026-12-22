# Planner v3, Package 6: the step "Marker" in the web planner (2026-12-21)

Language: ASD-STE100 Simplified Technical English. Continues `planer-v3-etappe-1-marker` (the game part) and `konzept-planer-v3`.

## 1. Status

| Part | Status |
|---|---|
| Step "Marker" (make, place, arrow end, hidden, side) | Written. Logic tested, **not operated in a browser**. |
| Task with place, "führt den Spieler" and secondary task | Written and tested. |
| Rule actions `marker` and `wegpunkt` | Written and tested. |
| Markers on the map of the planner (point, arrow, line, area) | Written. **Not seen**, because the test has no canvas. |
| New limits (48 areas, 128 triggers, 32 tasks, 48 markers) | Written. |
| **Not online.** The upload to the VPS waits for the approval of Christian, together with release 0.3.0. | |

Backup before the change: `_sicherung/2026-12-21_planer_vor_marker/`.
The file is `Server/planer/planer.js`. `build_site.py` puts it into `/planer/index.html`; `planer.css` and `planer_body.html` did not change.

## 2. What an author sees

The step list has one more step between "Gebiete" and "Auslöser": **Marker**.

- **Marker**: name, kind (Punkt, Pfeil, Linie, Fläche, nur Text), symbol, side, "am Anfang sichtbar oder versteckt", short name. Two buttons put the point and, for an arrow or a line, its end on the map. Each card shows which tasks use the marker and which triggers change it.
- **Aufgaben** has a new row **Ort**: a marker or an area. With a place, the switch "Führt den Spieler (Kompass, Raute im Gelände, Entfernung)" appears. A second switch makes it a secondary task, which never leads the player.
- **Auslöser** has two more actions: "Marker zeigen oder verbergen" and "Wegpunkt umstellen". The second one has the values "keinen Wegpunkt mehr" and "wieder nach den Aufgaben" in addition to the places.
- The overview writes them as sentences, for example "Marker «Senke» wird gezeigt" and "Wegpunkt folgt wieder den Aufgaben".

## 3. New checks

- Marker short names must be unique.
- An arrow or a line without an end.
- A marker without a name (the player reads it on the compass).
- A task with a place that does not exist.
- A task that leads the player but has no place.
- **No task leads the player**: a hint, not an error of the game, but almost always a fault in the mission.
- A trigger with a marker or a place that does not exist.

## 4. Test (2026-12-21, 05:30)

There is no browser in this environment, thus the planner was loaded in Node with a small substitute for the document and the canvas (`~/planertest/`, not in the project).

| Test | Result |
|---|---|
| A mission with 3 markers (point, arrow, hidden area), a task with a place and a waypoint, a secondary task, and the two new actions | Check: no error. |
| Write back (`save`) | All fields correct: the hidden marker keeps `sichtbar: false`, the arrow keeps `nach`, the point has no `radius_m`, the task keeps `marker` and `wegpunkt`, the secondary task keeps `art: neben`. |
| Faults | All three found with a clear sentence: arrow without an end, task with a place that does not exist, trigger with a marker that does not exist. |
| All 11 panels | Each one makes its HTML without an error, the new one with 5421 characters. |
| The rows in the HTML | "Ende setzen", the kind, "sichtbar/versteckt", "Ort", "Führt den Spieler", "Nebenaufgabe" are all there. |

### Not tested

- Operation in a browser: buttons, the map, placing by a tap, dragging a marker, the drawing of the four marker kinds on the map.
- Touch operation on an iPad.
- Upload and download against the live API with the new page.

## 5. Next

1. Package 7: the step "Filme" with the six templates and the storyboard view.
2. Then release 0.3.0 together with the upload of the planner page.
