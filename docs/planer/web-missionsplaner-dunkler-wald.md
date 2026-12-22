# Web mission planner: map Dunkler Wald and role Fahrzeugführer (2026-12-13, 01:50)

This document replaces the line about the web mission planner in the section "Not tested" of `release-0.2.6-figuren-dunkler-wald`.

Christian reported that the online mission planner did not have the new map. The website and the API are now updated. The game server did not change.

| Part | Change |
|---|---|
| `Server/planer/planer.js` | Map `dunkler_wald` (origin 75000 / -225000, size 450000 x 350000). Role `fahrer` (Fahrzeugführer). A standard squad has 7 roles. The player squad can have 7 members. Default squad names are "Alpha" and "Bravo". |
| `Server/build_site.py` | Live map: entry for the level `DunklerWald`. |
| `Server/api/app.py` | Default of `MISSION_MAPS` includes `dunkler_wald`. Without this, the API refuses a mission on this map. |
| `Server/site-src/img/karten/live_dunkler_wald.jpg` | New map image, 2250 x 1750 pixels, from the LK25 map of Dunkler Wald. |

Backup of the three source files: `_sicherung/2026-12-13_planer_vor_dunkler_wald/`. Backups on the VPS: `/opt/sakura/site.vor_dunkler_wald/` and `/opt/sakura/api/app.py.vor_dunkler_wald`.

Checks after the upload:

- `https://zentralesakura.systems/planer/` gives HTTP 200. The page contains `dunkler_wald` and the role `fahrer`.
- The map image gives HTTP 200 with 1,058,187 bytes.
- The API container was built again and started. In the container, `MISSION_MAPS` contains `dunkler_wald`. There is no `MISSION_MAPS` entry in `docker-compose.yml` or `.env`.
- The start page, `/missionen/` and `/api/status` give HTTP 200.

Notes for the next website update:

- Build the site in the Claude shell and copy the result to `Server/site/`. The Python of the Mac does not have the package `markdown`, thus `build_site.py` fails there.
- The `rsync` of macOS does not know `--chmod`. Use `rsync -rltz --delete`, then set owner `root:root` and modes 755 / 644 on the VPS.
- Use relative paths for the SSH key (start in `~/Operation Sakura`). The folder name has a space.

Not tested: Claude did not open the planner in a browser, did not make a mission for Dunkler Wald in the planner and did not upload one through the API. The wiki pages do not describe Dunkler Wald, the role `fahrer` and the new names.
