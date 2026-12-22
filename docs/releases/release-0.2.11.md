# Release 0.2.11 – 2026-12-21

Status: server and homepage are live. The iPad build is on TestFlight. The release to the group "Freunde" is open (see "Open steps").

## Contents
### Added
- Added roles Spieler, Moderator and Admin for accounts. Staff log in to /admin/ with the account password.
- Added the in-game "Zentrale" for moderators and admins: kick, ban, mission change, restart and message to all.
- Added the server module on /admin/ (admins only): default mission, mode after the match, server name, maximum players, kick/ban from the web, and process restart.
- Added the admin log (table admin_log). All staff actions go into it.
- Added map markers, waypoints and films (planner v3, other sessions).
- Added the auto sight (VISIER AUTO) and a better hit rate (other session).
- Added new homepage photos, squad boards Alpha/Bravo and the "Vier Karten" section.

### Changed
- Changed the old ADMIN_API_KEY into an emergency key for /admin/.
- Changed the empty-server rule: the server goes back to the default mission when all players leave.

## Builds
| Part | Version | Result |
|---|---|---|
| Game server (VPS) | 0.2.11 | Online since 03:3x, 0 players at switch |
| iPad | 1.0 (build 58902052.0.71) | Uploaded to TestFlight, EXPORT SUCCEEDED |
| Homepage / API | 0.2.11 | Deployed, all pages HTTP 200 |

## Checks after the switch
- /api/status shows version 0.2.11, online.
- The server module shows SAKURA1 with 27 missions. The sync age was 4 s.
- Backup of the old game server: /opt/sakura/backups/gameserver_0.2.10.
- Backup of the old site: /opt/sakura/backups/site_vor_0.2.11_*.tgz.

## Open steps
1. Sign in to App Store Connect.
2. Open TestFlight > build .71.
3. Write the test note in "Was soll getestet werden?". Then click "Sichern".
4. Add the group "Freunde". Then click "Weiter" and "Zur Prüfung übermitteln".

NOTE: Testers with build .70 cannot join the 0.2.11 server. They must install build .71 after the approval.

## What of "markers, waypoints and films" is really in build .71 (added 2026-12-21, 04:20)

The iPad archive is from 03:24. These times are from the files on the Mac:

| Part | Time | In build .71? |
|---|---|---|
| Format, markers, waypoints, film player, rule actions | before 03:20 | **Yes** |
| Camera clearance of the film (minimum distance, push out of figures and of the line of sight) | 03:29 and 03:41 | **No** |
| Over-the-shoulder camera at 2.05 m with `abstand_m` | 03:41 | **No** |
| Film and markers in `dw1_willkommen_im_wald` | 03:24 | **Uncertain**, the file was written in the same minute as the archive |
| Film and markers in `dw2_stahl_bei_sengelen` | 03:51 | **No** |

Thus build .71 can play films, but a film in the moor of mission 2 can put the camera in the reeds (see `kampagne-dunkler-wald-filme`). The next build takes the corrections with it.

The web planner on the VPS is **not** affected: the deployed page (built 03:25) has no step "Marker". The new planner (`Server/planer/planer.js`, 03:53) is only on the Mac and waits for a browser test and the approval of Christian.

## Rollback
1. Stop the game server container.
2. Copy /opt/sakura/backups/gameserver_0.2.10 back to /opt/sakura/gameserver/build.
3. Start the game server container.
