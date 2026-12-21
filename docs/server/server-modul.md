# Server module of the administration (2026-12-21)

Language: ASD-STE100 Simplified Technical English. Continues `benutzerverwaltung-rollen`.

## 1. Decisions (Christian, 2026-12-21, 01:5x)

- An admin must manage the game server on the homepage: set the default mission, change the map, and more.
- After the match: the mode is set in the module (vote, default mission, same mission).
- Empty server: back to the default mission.
- Only admins use the module.
- Extras: kick and ban from the web, restart of the game server process, server name, maximum players.

## 2. Status (2026-12-21 02:15 local time)

| Part | Status |
|---|---|
| API (`Server/api/app.py`, `Server/db/schema.sql`) | **Live** since 02:10. Tests on the VPS (`Server/tests/server_test.py`): all OK. |
| Page `/admin/`, section "Server" | **Live** since 02:10. |
| Watcher `/opt/sakura/server_wache.sh` (cron each minute) | **Live** since 02:10. |
| Game server code (`SakuraNet.cpp`, `SakuraTelemetry.cpp`) | Built and tested on the Mac. **Not on the VPS yet.** It comes with release 0.2.11. |

**Until release 0.2.11:** the live game server 0.2.10 does not read settings and commands. The module saves the settings, and commands stay "wartet" (they expire after 10 minutes). Only "Spielserver neu starten" works now: the watcher restarts the container. The mission list of SAKURA1 was filled one time from `/opt/sakura-build/Sakura/Content/Missionen` (16 missions). The game server 0.2.11 replaces this list with its own list.

Backups on the VPS: `api/app.py.vor_servermodul`, `db/schema.sql.vor_servermodul`, `backups/sakura_vor_servermodul_20261221_0110.sql.gz` (UTC). On the Mac: `_sicherung/Server_servermodul_2026-12-21/`, `Sakura/_sicherung/Source_2026-12-21_vor_Servermodul/`.

## 3. Data

| Table | Content |
|---|---|
| `server_einstellungen` | `code`, `standard_mission`, `nach_match` (`abstimmung`, `standard`, `gleich`), `servername` (max. 32), `max_spieler` (1 to 16), `updated_at`, `updated_by` |
| `server_befehle` | `id`, `code`, `befehl`, `args`, `akteur`, `created_at`, `abgeholt_at`, `erledigt_at`, `ok`, `meldung` |
| `servers` (new columns) | `missionen` (list from the game server), `spieler` (last sync), `sync_at` |

## 4. API

| Method | Path | Function |
|---|---|---|
| GET | `/api/admin/server` | Admin. All game servers: status, settings, missions, players, last 15 commands. |
| POST | `/api/admin/server/<CODE>/einstellungen` | Admin. `{standard_mission?, nach_match?, servername?, max_spieler?}`. Empty value = default of the server configuration. |
| POST | `/api/admin/server/<CODE>/befehl` | Admin. `{befehl: mission (datei) \| neustart \| durchsage (text) \| kick (spieler_id, name, grund) \| sperren (spieler_id, name, grund) \| prozess_neustart}`. `sperren` bans the account at once and queues a `kick` with `gesperrt`. |
| POST | `/v1/server/sync` | Internal (`X-API-Key`). The game server sends `server`, `missionen` (each minute), `spieler`, `erledigt`. The answer has `einstellungen` and the open `befehle`. The API marks them as taken. |

All admin actions go into `admin_log` (`server_einstellungen`, `server_<befehl>`).

## 5. Game server (`USakuraNet`)

- `ServerSync()` each 5 s on a dedicated server with `SAKURA_API_URL`.
- Settings stay in `GServerCfg` (also after a map change). `ConfiguredServerName()` goes into the heartbeat. `max_spieler` sets `GameSession->MaxPlayers`; `TravelTo` keeps it.
- Process start: if a default mission is set and another mission runs and nobody is connected, the server travels to the default mission (one time).
- Empty server (10 s, also in the lobby phase): with a default mission, travel to it; without, restart the current mission.
- After the match: `FixedNextMission()`. With mode `standard` or `gleich`, the vote has only this option, and a radio message tells the players.
- Commands: `ApplyServerCommand()`. The results go back with the next sync (`GErledigt`, also after a map change). `prozess_neustart` sends the result, then the process exits after 5 s. Docker (`restart: unless-stopped`) starts it again.
- Watcher (`Server/vps/server_wache.sh`): a `prozess_neustart` that the server does not take within 20 s → `docker compose restart gameserver`. Log: `/opt/sakura/backups/server_wache.log`.

## 6. Tests

- API on the VPS (test container with a copy of the database): `rollen_test.py` and `server_test.py` all OK. Note: the copy has a real admin now. The test script sets all roles of the copy to `spieler` first.
- Mac (`Gelaende/scripts/servermodul_test.command`, 2026-12-21 02:04 to 02:09), test API, dedicated server MACTEST, one client:

| Step | Result |
|---|---|
| Settings before the start (default `k3_landung`, mode `standard`, name "Mac Modul", 6 players) | Server log: settings taken, "Start mit der Standard-Mission k3_landung", travel to Geisshöfe. Status: name "Mac Modul", max. 6. |
| Mission list | 94 missions sent (the Mac has many test missions; the VPS has fewer). |
| Message | OK, "Durchsage an 1 Spieler". |
| Load mission `k4_die_bruecke` | OK, travel to Brückenkopf, the client joins again. |
| Kick | OK. Client: "Die Zentrale hat dich vom Server genommen. Grund: Test Rauswurf". |
| Empty server | 10 s later: "alle Spieler weg, zurueck zur Standard-Mission k3_landung". |
| Process restart | Result "Der Spielserver startet neu." arrives in the API, then the process exits. |

- Homepage: section "Server" with test data in Chrome (no JavaScript error).
- Not tested: mode after the match (needs a finished match), ban from the web with the game server, the watcher with a real hung server, the empty lobby case.

## 7. Next

- Release 0.2.11 (Zentrale + server module) when the other work sessions are finished and the project compiles. Switch the game server only when the friends have the new iPad build.
