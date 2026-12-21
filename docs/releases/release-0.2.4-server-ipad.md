# Release 0.2.4: site, wiki, game server, iPad build .51 (2026-12-06)

## Status

| Part | Status | Time (local) |
|---|---|---|
| Web planner with the tab "Wolken & Nebel" | Online. `/planer/` gives 200. | 00:34 |
| Wiki: `karten` (clouds, fog, AI sight), `missionsplaner` (new section "Web-Planer"), `entwicklung` | Online. | 00:34, 00:50 |
| Linux game server, version 0.2.4 | Runs on the VPS. `/api/status`: `online: true`, `version: 0.2.4`, mission `ctf_reusstal`. | 00:42 |
| iPad build 1.0 (58902052.0.51) | Uploaded to App Store Connect. Group "Freunde" (3 testers) added, testers get a notification. | 00:43, 00:52 |

`ProjectVersion` changed from 0.2.3 to 0.2.4 (`Config/DefaultGame.ini`). Backup: `_sicherung/DefaultGame_2026-12-06_vor_0.2.4.ini`. Clients with an older build cannot join the server.

## New in this release (compared with build .50 and the server build of 2026-12-05 19:31 UTC)

- Texts on the screen, task list, environment changes by triggers (`SakuraNotice`), see `editor-etappe-1`.
- Fog control and AI sight in fog, see `nebel-steuerung`.
- Cloud types, see `wolken-arten`.

## Not tested

- No function of this release was tested on an iPad.
- No client joined the new game server. Only the start of the server and the heartbeat were examined.
- The status of build .51 in TestFlight ("Im Test") was not examined after the group was added.

## Procedure: Linux server build on the VPS

The build runs on the VPS in a chroot with the Epic image `dev-slim-5.8.4` (`/opt/ue-root`). The procedure is also in `Server/gameserver/vps/LIESMICH.md`.

1. Sync from the Mac project (no `--delete`): `Sakura/Source/`, `Sakura/Config/`, `Sakura/Content/` to `/opt/sakura-build/Sakura/`. Then `chown -R 1000:1000`. Do not copy `Sakura.uproject` and `Plugins`.
2. Start: `cd /opt/sakura-build && (nohup ./server_bauen.sh > bauen_nohup.log 2>&1 &)`. Result line in `build.log`: `SAKURA_SERVER_BUILD_RESULT: 0`. This build took 6 minutes.
3. Install: stop the service `gameserver`, `rsync -a /opt/sakura-build/Sakura/Archive/LinuxServer/ /opt/sakura/gameserver/build/`, `chown -R 1000:1000`, start the service (`docker compose --profile game up -d gameserver`).
4. Examine: `/api/status` shows the new version.

Notes:
- Do not use `pgrep -f` through SSH to find a running build. It finds its own command line.
- The source of the last server build is in `/opt/sakura-build/sicherung_2026-12-06/` (Source and Config before the sync).
- The disk of the VPS is 89 % full (12 GB free). The engine uses 58 GB.

## Procedure: iPad build

`_tools/claude_lauf_testflight.sh` (started through `Claude_Lauf.command`) runs `Gelaende/scripts/009_testflight.sh`: build 5 minutes, upload 3 minutes. After approximately 8 minutes of processing: App Store Connect in Chrome (Browser 2, macOS), open the build, set "Was soll getestet werden?", add the group "Freunde".
