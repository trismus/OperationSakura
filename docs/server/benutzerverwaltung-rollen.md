# User management: roles and staff sign-in (2026-12-21)

Language: ASD-STE100 Simplified Technical English. Continues `mehrspieler-konten`.

## 1. Decisions (Christian, 2026-12-21, 00:15)

- Roles: player (`spieler`), moderator (`moderator`), admin (`admin`).
- Staff sign in on `/admin/` with the account name and the password. No second factor (Claude recommended an authenticator app; Christian chose the password only).
- At the start, only Christian is admin. He gives other roles himself on `/admin/`.
- Admin rights in the game on the running server: kick and ban, change or restart the mission, message to all players. Status: not built (section 6).

## 2. Status (2026-12-21 00:35 local time)

| Part | Status |
|---|---|
| API (`Server/api/app.py`, `Server/db/schema.sql`) | **Live** since 2026-12-21 00:32. |
| Homepage (`/admin/`, `/admin/live/`, `/konto/`, wiki Mehrspieler, privacy page) | **Live** since 2026-12-21 00:34. |
| Role of Christian | **Open.** The database has no account yet. Christian makes an account, then he or Claude gives it the role admin (section 5). |
| Admin rights in the game | Built and tested on the Mac (section 6). Release 0.2.11 stopped. |

Backups on the VPS: `api/app.py.vor_rollen`, `db/schema.sql.vor_rollen`, `backups/sakura_vor_rollen_20261221_2331.sql.gz` (database), `backups/site_vor_rollen_20261221_2331.tgz` (site). The time in the file names is UTC of 2026-12-20 (the shell on the Mac VM uses UTC).

Backups on the Mac: `_sicherung/Server_rollen_2026-12-21/` (API, schema, build_site.py, wiki page, privacy page, old hero image).

Rollback of the API: on the VPS, copy `api/app.py.vor_rollen` to `api/app.py` and `db/schema.sql.vor_rollen` to `db/schema.sql`, then `docker compose up -d --build api`. The column `rolle` and the table `admin_log` stay. The old admin page needs the site backup.

## 3. Rights

| Action | Player | Moderator | Admin |
|---|---|---|---|
| Play, upload and report missions | yes | yes | yes |
| See all missions with reports, show or block a mission | – | yes | yes |
| See all accounts | – | yes | yes |
| Ban and unban a player account | – | yes (only role player) | yes |
| Reset a password | – | – | yes |
| Delete an account | – | – | yes |
| Give a role | – | – | yes |
| Protocol (`admin_log`) | – | – | yes |
| Live map of both sides | – | – | yes |

Rules in the API:

- Nobody can change the own role, ban or delete the own account through `/admin/`.
- The last admin cannot be demoted, banned or deleted, also not through `/konto/` (409).
- A moderator cannot act on a moderator or admin account (403).
- A new password of a moderator or admin has at least 12 characters. A reset password for staff has 12 characters, for players 10.
- The old key `ADMIN_API_KEY` (header `X-Admin-Key`) is an emergency key with admin rights. Its actions go into the protocol as "Notschlüssel". On `/admin/` it is in the closed field "Notschlüssel".

## 4. Changes

### Database (`schema.sql`, idempotent)

- `konten.rolle` text, default `spieler`, check constraint `konten_rolle_chk`.
- New table `admin_log` (`ts`, `akteur`, `akteur_id`, `rolle`, `aktion`, `ziel`, `details` jsonb, `ip`), index on `ts`.

### API (`app.py`)

- `Handler.staff(need)` replaces `is_admin()`. It accepts a bearer token of an account with the role or the emergency key.
- New: `GET /api/admin/ich` (moderator), `GET /api/admin/log` (admin, last 300 entries).
- `POST /api/admin/konten/<id>`: new action `{"aktion": "rolle", "rolle": ...}`. Rights as in section 3.
- `GET /api/admin/konten` gives `rolle` and lists staff first.
- `GET /api/konto/ich`, sign-in and sign-up give `rolle`.
- `POST /v1/konto/pruefen` gives `rolle`. The game server can use it for the admin rights in the game.
- `admin_log` gets: `konto_sperren`, `konto_entsperren`, `konto_passwort`, `konto_loeschen`, `konto_rolle`, `mission_<status>`.

### Homepage (`build_site.py`)

- `/admin/`: sign-in form with name and password (`STAFF_JS`, token in `localStorage` `sakuraKonto`, the same as `/konto/`). Sections: missions, accounts (role selection for admins), protocol (admins), link to the live map (admins).
- `/admin/live/`: same sign-in. Only admins see the map.
- `/konto/`: shows the role and a link to `/admin/` for staff.
- Wiki `02-mehrspieler`: table "Wer schaut auf den Server?". Privacy page: sentence about the protocol.

## 5. Give Christian the role admin

Option A (Christian alone):

1. Open `https://zentralesakura.systems/konto/`. Make an account. Use a password with at least 12 characters.
2. Open `https://zentralesakura.systems/admin/`. Open the field "Notschlüssel". Enter the admin key from `.vps-zugang/zugangsdaten.txt`.
3. In "Konten", select the role "Admin" for the account.
4. Sign out. Sign in again with the account.

Option B: Christian tells Claude the account name. Claude sets the role with SQL on the VPS:
`UPDATE konten SET rolle = 'admin' WHERE name_lc = lower('<Name>');`

## 6. Admin rights in the game ("Zentrale", built 2026-12-21, not released)

Decision of Christian (2026-12-21 00:43): build it and release it as 0.2.11.

Server (game code):

- `/v1/konto/pruefen` gives `rolle`. `USakuraNet::CheckTicket` keeps it (`FKontoOk::Staff`: 0 player, 1 moderator, 2 admin). On a listen server, the host is admin.
- `ASakuraPlayerState::StaffLevel` (replicated): all clients see the role.
- Server RPCs on `ASakuraPlayerState`: `Server_AdminKick(Target, bSperren, Grund)`, `Server_AdminMission(FileOrCode)` (empty = restart), `Server_AdminDurchsage(Text)`. `USakuraNet::AdminKick`, `AdminMission`, `AdminDurchsage` examine the role. A moderator or admin cannot act on a player with the same or a higher role.
- Kick: `GameSession->KickPlayer` with a German reason. The client shows the reason (`ASakuraPlayerController::ClientWasKicked` → `USakuraLobby::SetKickReason`).
- Ban: the server calls `POST /v1/admin/aktion` (internal, `X-API-Key`). The API examines the role of the actor in the database again, bans the account (with reason) and writes `admin_log`. Then the server kicks the player.
- Mission: a mission file that the server has (shipped or `u_...`) starts at once with `TravelTo`. A share code goes through `ProposeMission`; `AdminForce` skips the vote.
- Message: radio message "ZENTRALE (<name>): <text>" to all players.
- All actions go into `admin_log` as `spiel_kick`, `spiel_sperren`, `spiel_mission`, `spiel_neustart`, `spiel_durchsage` (details: text or reason, server code).

Client:

- Pause menu in multiplayer: button "Zentrale" for staff (`SSakuraZentrale`, file `SakuraZentrale.cpp`). Player list with "Rauswerfen" and "Sperren" (two clicks), reason field, "Mission neu starten", share code field, list of shipped and uploaded missions, message field.
- Console (tests): `Sakura.Zentrale zeigen | kick <Name> [Grund] | sperren <Name> [Grund] | mission <Datei|Code> | neustart | durchsage <Text>`, `Sakura.Spaeter <s> <Befehl>`, `Sakura.Foto <Name>`.

API: `POST /v1/admin/aktion` is live since 2026-12-21 00:59 (additive; from outside `/v1/*` gives 404). The admin page shows the new log entries.

Backup of the source: `Sakura/_sicherung/Source_2026-12-21_vor_Zentrale/`.

### Test on the Mac (2026-12-21 00:57 to 01:01, `Gelaende/scripts/zentrale_test.command`)

Test API on the VPS (copy of the database), dedicated server MACTEST, client "Opfer Eins" (player), client "Zentrale Chef" (admin).

| Step | Result |
|---|---|
| Server log at join | "Zentrale Chef (k3) zugelassen, Admin" |
| Zentrale window | Opens. Photo `Sakura/Saved/Fotos/zentrale_ui.png`. Layout correct. |
| Message | Server: "Durchsage von Zentrale Chef: Hallo vom Test" |
| Ban | Server kicks "Opfer Eins". Client log: "Verbindung abgebrochen: Dein Konto ist gesperrt. Grund: Testgrund". API: account banned with reason. |
| Restart | Server travels to the same mission. The admin joins again with role admin. |
| Protocol | `spiel_durchsage`, `spiel_sperren`, `spiel_neustart` with server code. |

After the test, the mission list was limited to missions that the server also has (shipped and `u_...`). This change was not compiled yet.

Not tested: kick without ban, mission change by share code, the window on the iPad (touch, keyboard).

### Release 0.2.11: stopped (2026-12-21 01:06)

- `_release_0.2.11.sh` started at 01:02. At 01:05:47 another work session changed `SakuraTablet.cpp`, `SakuraRules.cpp`, `SakuraHUD.cpp`, `SakuraHudWidget.cpp`, `SakuraNotice.cpp` and others. The iPad build compiled this unfinished state: 19 errors, all in files of the other session. No upload.
- The server build on the VPS used the copy of 01:02. It also contains unfinished changes of the other session. Do not switch the game server to this build.
- `ProjectVersion` is set back to 0.2.10.
- Restart the release when the other session is finished and the project compiles. Then: release script, TestFlight upload, build .71 to the group "Freunde". **Switch the game server only when the friends have build .71**, because a 0.2.10 client cannot join a 0.2.11 server.

## 7. Tests

- VPS test container `rollen-test` with a copy of the database (`Server/tests/rollen_test_vps.sh`, `rollen_test.py`): 40 checks OK.
- Old account test `konto_test.py` against the new API: all OK (run alone, because the sign-up limit of 5 per hour per address applies).
- Live after the go-live: `/`, `/admin/`, `/admin/live/`, `/konto/`, wiki, new images: HTTP 200. `/api/admin/ich` without sign-in: 401. Emergency key: role admin. Game server 0.2.10: online.
- Not tested: sign-in with a real staff account in a browser; role selection and protocol in the browser; `/admin/live/` with a staff account.

## 8. Homepage update (same release)

- New images (`site-src/img`, `IMG_VERSION` 20261221): hero (sunset at the bridge), boards `alpha` and `bravo` (14 portraits, script `hp/boards.py` in the cloud session), map cards `karte_*`, gallery `g_*`, campaign image `g_kampagne`.
- New photos from the game: `Gelaende/scripts/hp_fotos.command` (8 shots, third-person view, `Sakura/Saved/Fotos/hp_*.png`). The crosshair in the image centre was removed with inpainting.
- New text: squad of 7, Squad Alpha (rebels) and Squad Bravo (government) with the 14 names, section "Vier Karten", section "Kampagne Dunkler Wald", step "Konto" in "Mitspielen". Navigation item "Karten".
- The old images (`moorkraehen`, `falke`, `figuren`, `dorf`, `eagle`, `nebel`) stay in `site-src/img`, but the homepage does not use them.
