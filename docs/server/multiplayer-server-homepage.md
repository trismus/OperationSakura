# Multiplayer, Server and Homepage (2026-11-30, updated 2026-12-04)

Language: ASD-STE100 Simplified Technical English. Replaces the open points in `server-plattform` (v0.1) and continues `server-umsetzung`.

## 1. Decisions (Christian)

- Domain: `zentralesakura.systems`. Subdomain: `stats.` (Grafana).
- No Gitea (2026-11-30 02:40). This replaces the decision of 2026-11-21 (own Gitea on the VPS).
- Installation: a complete package and one deploy script.
- Command authority: the player with the team-leader slot leads the squad. If that slot is free or dead, the player with the next lowest slot leads.
- Mission uploads (2026-12-01): every player can upload. A mission becomes public only after Christian approves it.
- Next mission (2026-12-01): the players vote after each match.
- Linux server build (2026-12-01): later.

## 2. Locations on the Mac

| Folder | Content |
|---|---|
| `~/Operation Sakura/Server` | Docker Compose stack, deploy scripts, homepage, wiki (`README.md` = runbook) |
| `~/Operation Sakura/Multiplayer` | Multiplayer module v2: `neu/` (new files), `einbauen.py`, `testbau.sh`, `Bauen.command`. v1 in `_alt/v1`. |
| `~/Operation Sakura/.vps-zugang` | SSH key, SSH config, access data (Grafana password, admin key). Never put in git, never share. |

## 3. Server stack

caddy (HTTPS, homepage), api (telemetry, lobby code, server status, mission library; Python), PostgreSQL 17, grafana 13.0, backup (daily `pg_dumpall`), gameserver (profile `game`, UDP 7777, not running: no Linux build).

Public API:
- `GET /api/status`, `GET /api/lobby/<CODE>`. The game server sends `server_heartbeat` every 15 s.
- `POST /v1/events` (telemetry, header `X-API-Key`). From outside, `/v1/*` gives 404. Only the game server in the Docker network can send.
- `match_end` can set `mode` (solo, koop, pvp). View `v_balance` (winners per scenario and mode).

## 4. Mission library (2026-12-01)

Flow:
1. The player taps "Hochladen" in the planner. The game saves the mission and sends it to `POST /api/missions` (`{mission, author_id, author_name}`).
2. The API checks the file: format 1, name ≤ 60 characters, map in `geisshof_1km | brueckenkopf | reusstal`, 1 to 8 squads, 1 to 12 members per squad, ≤ 40 figures, side `rebellen | regierung`, description ≤ 4000 characters, size ≤ 256 KB.
3. Limits: same file once (SHA-256), 10 uploads per hour per IP address, 20 waiting missions per author.
4. The mission has the status `pending`. Christian approves or rejects it on `https://zentralesakura.systems/admin/` with the admin key (`.vps-zugang/zugangsdaten.txt`).
5. Approved missions show on `/missionen/` (download as JSON) and in the Grafana panel "Missions-Bibliothek".
6. The dedicated server loads the approved missions at each vote (`GET /api/missions?full=1`) into the user mission folder as `u_<id>.json`.

Admin API: `GET /api/admin/missions`, `POST /api/admin/missions/<id>` with `{status: approved|rejected|pending, note}`. Header `X-Admin-Key`. Without the key: 401.

Tested on 2026-12-01 (local and on the VPS): upload, duplicate, validation (422), approval, list, download, rate limit (429), admin without key (401). Approved missions on the VPS: 0.

Note: the planner allows 14 squads and 80 figures (since 2026-12-01). The upload API still allows only 8 squads and 40 figures. The wiki tells the players this limit.

## 5. Homepage and wiki

- Homepage: hero, setting, both squads, gallery, live server status, "Mitspielen" in 3 steps. Pages `/missionen/` and `/admin/` (noindex, blocked in `robots.txt`). No cookies, no tracking, fonts on own server (Barlow).
- Public player wiki (German): Erste Schritte, Mehrspieler (with vote), Steuerung (with Einstellungen), Squads, Befehle und Taktikkarte (with Aufsitzen), Waffen, Karten (with Reusstal and vehicles), Missionsplaner (with map choice, squad planner, upload and approval), Kampagne, Entwicklungsstand. The wiki pages have no pictures. All pictures are on the homepage.
- Single pages: `Server/seiten/*.md` → `/<name>.html`. Now only `datenschutz` (`https://zentralesakura.systems/datenschutz`). **This URL is the privacy URL in App Store Connect. It must always be online.** The footer of each page links to it.
- Source: `Server/wiki/*.md`, `Server/seiten/*.md`, pictures in `Server/site-src/img` (JPG and WebP of each picture). Generator: `Server/build_site.py`.
- Picture cache: caddy sends `cache-control: max-age=604800` (7 days). Thus `pic()` adds `?v=<IMG_VERSION>` to each picture address. **After a change of a picture, increase `IMG_VERSION` in `build_site.py`** (now `20261204`).

### Update of 2026-12-04 (17:20): wiki text

- Wiki changed to the state of build .40 and later: new call names (Jonas, Carmen, Max, Walter, Rebeka, Toni; Matzenmüller), briefing with quartet cards and loadout, settings window, Reusstal map, vehicles table, Aufsitzen / Absitzen, Spike LR2, mortar stowed, playable campaign (7 missions and training), planner v2 (tabs, map choice, squad planner).
- Homepage: the roster names changed.
- The sentence "Alle Orts- und Flurnamen im Spiel sind fiktiv" was removed from the wiki page Karten, because the Reusstal and the campaign use real place names. The footer of the site still says "alle Namen und Orte im Spiel sind fiktiv". Christian must make a decision.
- Backup of the old source: `_sicherung/Server_wiki_2026-12-04/`.

### Update of 2026-12-04 (17:40): pictures with the new figures (v5)

| Picture | Before | Now | Source |
|---|---|---|---|
| `moorkraehen` (1400 × 700) | concept art of the old rebels | 6 comic portrait cards (3 × 2) with name, role, slot number, frame in the troop color, on a blurred field photo | `Content/Sakura/Portraits/P_R1…6.png`, background `Saved/Fotos/tausch_Reihe1_v.png` |
| `falke` (1400 × 700) | concept art of soldiers | same layout for Brand … Lang | `P_G1…6.png`, background `tausch_Reihe3_v.png` |
| `hero` (1180 × 720) | old figure from the back | Jonas, Carmen and Max run in the evening light | `Saved/Fotos/v5_lauf_Reihe1_v.png`, crop x 50–1230 |
| `figuren` (1280 × 720) | 3 old rebels in aim | Brand, Hug and Moser run, caption "Falke im Sturmlauf" | `Saved/Fotos/v5_lauf_Reihe3_v.png` |
| `taktikkarte` (1180 × 820) | tablet with the old names | new screenshot of the tablet in mission `k4_die_bruecke` (Brückenkopf, ARA), figure list Jonas … Toni | `Saved/Fotos/wiki_tablet.png` |

- Troop colors of the cards: green (team leader, medic) #2F7A3A, blue (rifleman, specialist) #2B63A8, red (MG, sniper) #B5382C.
- Generator script for the cards: in the Claude container only (`/home/claude/img/make.py`), not on the Mac. Layout: card 300 × 326, portrait 264, name in Barlow Condensed Bold 40 (smaller for long names), role in Barlow Medium 19.
- Tablet screenshot: game process from the Mac editor binaries, parallel to the open editor: `UnrealEditor Sakura.uproject "/Game/Brueckenkopf?Mission=k4_die_bruecke?FotoUI=1?FotoWarte=4?FotoKarte=1?Foto=wiki_tablet" -game -windowed -ResX=1180 -ResY=820 -unattended -nosplash`. Duration approximately 40 s.
- Not changed (no figures in the picture): `dorf`, `eagle`, `bruecke`, `nebel`.
- Old pictures: `_sicherung/Server_wiki_2026-12-04/img_alt/`.

### Incident of 2026-12-04: privacy page offline for approximately 2 minutes

- Cause: the `build_site.py` in `Server/` did not have the code for `seiten/*.md` (an older version; the newer version from 2026-12-01 was lost). The first upload used `rsync --delete` and removed `datenschutz.html` on the VPS.
- Correction: `build_site.py` has the function `build_static_pages()` and the footer link again. `datenschutz.html` is online again (HTTP 200, 16:22 UTC).
- Rule: before an upload with `--delete`, make sure that `site/` contains `datenschutz.html`.

### How to upload the site (procedure that works, 2026-12-04)

1. Build in a work folder, not in `Server/site` (the build deletes `site/`, the Claude shell cannot delete). Example in the device shell: copy `build_site.py`, `wiki`, `seiten`, `site-src` to `$HOME/sitetest`, run `python3 build_site.py`, then copy `site/.` to `Server/site/`. The Linux shell has the Python package `markdown`.
2. The Mac `python3` does not have `markdown`. Thus `hochladen.sh` on the Mac cannot build the site.
3. The Mac `rsync` is `openrsync` (protocol 29). It does not know `--chmod`. Thus `hochladen.sh --site` fails on the Mac. Use this from the Mac (Blender-MCP subprocess):
   `rsync -rltz --exclude .DS_Store -e 'ssh -i <.vps-zugang>/claude_vps -o IdentitiesOnly=yes -o UserKnownHostsFile=<.vps-zugang>/known_hosts' site/ root@187.7.75.102:/opt/sakura/site/`
   Then on the VPS: `find /opt/sakura/site -type d -exec chmod 755 {} +; find /opt/sakura/site -type f -exec chmod 644 {} +`.
4. The file `.vps-zugang/ssh_config` has old paths of a Linux VM. Do not use it on the Mac.
5. Examine with `curl`: `/`, `/wiki/…`, `/datenschutz` must give 200.

## 6. Multiplayer module v2

New files (`Multiplayer/neu/`): `SakuraGameState` (with `ASakuraTeamIntel`, `FSakuraVoteOption`), `SakuraPlayerState` (`Server_Vote`), `SakuraNet`, `SakuraTelemetry`, `SakuraLobby` (with `UploadMission`), `SakuraMultiplayerScreen`, `OperationSakuraServer.Target.cs`.

Installer `einbauen.py`: 40 text replacements in existing files plus the new files.
- Each replacement has an anchor. If the new text is already there, the step is skipped. So a second run changes nothing.
- If one anchor is not found, the script stops and changes nothing.
- The script makes a backup in `_sicherung/Source_<date>_vor_Multiplayer`.

Changes to existing files: GameMode (GameState and PlayerState classes, player assignment in `RestartPlayer`, clock hold, telemetry for shot, hit and contact, `IsPlayerSquad` for all squads with a player, reinforcement radio to all players of a side), PlayerController (replicated `PlayerTeam`, `Client_AddRadio`, command check, switch check, pause and end screen for multiplayer, vote buttons, `ShowMultiplayer`), HudWidget and Tablet (read from GameState), Screens (button "Mehrspieler" active), AIController (follow the leader of the own squad), Planner (button "Hochladen"), Build.cs (modules HTTP, EngineSettings). `DefaultGame.ini`: `ProjectVersion=0.2.0`, `[Sakura] LobbyUrl=https://zentralesakura.systems`.

Rules:
- Join URL options: `?Seite=rebellen|regierung ?Platz=0..5 ?Name= ?Id=`. Without a wish, the server balances the sides.
- A player takes a free figure (AI) of a squad of the side. Playable squads first. When a player leaves, the AI takes the figure.
- Contacts replicate only to the own side (`ASakuraTeamIntel::IsNetRelevantFor`).
- Pause in multiplayer does not stop the game. A dedicated server without players stops the clock.
- Vote after the match: 3 options, 30 s, most votes win, tie at random, no votes = current mission. Then `ServerTravel` with `?Mission=<file>`. The end screen waits up to 6 s for the options.
- When all players leave: restart after 10 s (`ServerTravel ?Restart`).
- Listen server: the host plays as in single player.

Status (2026-12-01):
- Test build in a copy of the project: result 0, no warnings in Sakura files.
- Installed in the real project at 17:58. Backup: `_sicherung/Source_2026-12-01_1758_vor_Multiplayer`.
- Mac build of the real project: `SAKURA_BUILD_RESULT: 0` (18:59).
- Not tested: play in the editor (PIE) with a dedicated server and 2 clients; vote; upload from the game to the server.

## 7. Live on the VPS

- VPS: Hostinger KVM 2, ID 2053871, `srv2053871.hstgr.cloud`, IP 187.7.75.102, Ubuntu 26.04.1, Docker 29.10.
- Claude has SSH access as root with an own key (`claude-operation-sakura`). Remove the key in hPanel to stop the access.
- Hostinger connector is connected (DNS, snapshots, firewall, Docker Manager).
- DNS: `@`, `www`, `stats`. The record `git` was added and removed again.
- Stack in `/opt/sakura`, started with `deploy.sh --ja`. 5 services run (caddy, api, db, grafana, backup). Gitea was removed on 2026-11-30; archive in `/opt/sakura/backups/gitea-entfernt-*.tgz`. Let's Encrypt certificates are valid.
- ufw is active: 22, 80, 443 (TCP), 443 and 7777 (UDP). The Hostinger firewall is not active.
- Snapshot before the first installation: 2026-11-30 01:07 UTC.
- Fixed during installation: files from the Mac had mode 600, so Postgres could not read `init.sh`. `deploy.sh` now sets the read permissions, `hochladen.sh` uses `--chmod` (does not work with the Mac openrsync, see section 5).

## 8. Open points

1. PIE test: dedicated server and 2 clients (join, figure assignment, command authority, contacts per side, vote, upload).
2. Linux server build: needs an engine from source code (Windows PC) and the Linux cross-compile toolchain. After that: copy the build to `gameserver/build` and run `deploy.sh --game`.
3. `map_opened` / `map_closed` telemetry (needs a client-to-server call).
4. Map name `Geisshöfe` with umlaut on the Linux server: test.
5. CTF stage 1 (`multiplayer-ctf-stufe-1`) needs this module. It is now installed.
6. `hochladen.sh`: make it work with the Mac openrsync (no `--chmod`, chmod on the VPS after the upload) or install `rsync` and `markdown` on the Mac.
7. Upload limit (8 squads, 40 figures) is smaller than the planner limit (14, 80). Make a decision.
8. Footer sentence "alle Namen und Orte im Spiel sind fiktiv": keep, change or remove (decision of Christian).
