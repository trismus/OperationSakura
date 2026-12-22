# Multiplayer accounts: name and password (2026-12-19)

Language: ASD-STE100 Simplified Technical English.

> **Live since release 0.2.10 (2026-12-20 16:18).** A player needs app 0.2.10 or later and an account. See `release-0.2.10-konten`.

## 1. Decisions (Christian, 2026-12-19)

- Sign-up with name and password. No e-mail. If a player forgets the password, Christian resets it in `/admin/`.
- The account gives: a fixed player name, statistics per player, missions that belong to the account, and access control (ban).
- Sign-up is possible in the game (menu Mehrspieler) and on the homepage (`/konto/`).
- The fix for "server offline during a map change" comes later (see section 8).
- 2026-12-19 18:24: Christian approved: API and homepage go live.
- 2026-12-20 16:08: Christian approved release 0.2.10 (game part).

## 2. Status (2026-12-20 16:30)

| Part | Status |
|---|---|
| API (`Server/api/app.py`, `Server/db/schema.sql`) | **Live since 2026-12-19 18:25.** Backups on the VPS: `api/app.py.vor_konten`, `db/schema.sql.vor_konten`, `backups/sakura_vor_konten_20261219_1725.sql.gz` (database). |
| Homepage (`/konto/`, `/rangliste/`, admin "Konten", privacy page, wiki Mehrspieler, navigation "Rangliste" and "Konto") | **Live since 2026-12-19 18:28.** Backup on the VPS: `backups/site_vor_konten_20261219_1725.tgz`. |
| Game code (client and server) | **Live with release 0.2.10** (iPad build .70 in TestFlight, game server 0.2.10). Live test with a test account OK. |
| iPad test | Not done. |

Backups on the Mac: `_sicherung/Server_konten_2026-12-19/` (API, schema, build_site.py, privacy page, wiki), `_sicherung/Source_2026-12-19_vor_Konten/` (Lobby, MultiplayerScreen, Net, GameMode).

Rollback of the API: on the VPS, copy `api/app.py.vor_konten` to `api/app.py` and `db/schema.sql.vor_konten` to `db/schema.sql`, then `docker compose up -d --build api`. The new tables stay. **CAUTION:** game server 0.2.10 needs the account API. Without it, nobody can join. To switch the account check off without a new build, set `SAKURA_KONTO_PFLICHT: "0"` for the service `gameserver` in `docker-compose.yml` and restart the game server.

## 3. Data model

New tables (`schema.sql`, all `IF NOT EXISTS`):

| Table | Content |
|---|---|
| `konten` | `id`, `name` (3 to 16 characters), `name_lc` (unique, lower case), `pw_hash` (scrypt N=16384 r=8 p=1, salt 16 bytes), `created_at`, `created_ip`, `last_login`, `gesperrt`, `sperr_grund`, `geraet_ids` (device IDs that the account took over) |
| `konto_tokens` | SHA-256 of the sign-in token, `konto_id`, `geraet`, `last_used`. Tokens without use for 365 days are deleted. |
| `konto_tickets` | SHA-256 of the join ticket, `konto_id`, `expires_at` (12 hours) |

The player ID of an account is `k<id>`. Statistics (`sessions`, `events`) and missions (`missions.author_id`) use this ID.

Device takeover: at sign-up and sign-in, the app sends its random device ID (`SpielerId`). The API moves sessions, events and missions of this device ID to the account. Each device ID goes to one account only.

## 4. API

Token in the header `Authorization: Bearer <token>`.

| Method | Path | Function |
|---|---|---|
| POST | `/api/konto/registrieren` | `{name, passwort, geraet_id?, geraet?}`. 201 with `token`. 409 = name exists. 5 per hour per IP address. |
| POST | `/api/konto/anmelden` | `{name, passwort, geraet_id?, geraet?}`. 200 with `token`. 401 = wrong. 403 = banned (with reason). 30 attempts per hour per IP address, 10 failures per hour per name. |
| GET | `/api/konto/ich` | Account, statistics, own missions. |
| POST | `/api/konto/ticket` | Join ticket for the game server (12 hours). |
| POST | `/api/konto/abmelden` | `{alle?: true}`. Deletes this token (or all tokens and tickets). |
| POST | `/api/konto/passwort` | `{alt, neu}`. Signs out all other devices. |
| POST | `/api/konto/loeschen` | `{passwort}`. Deletes the account and its tokens. Missions get status `deleted`. Sessions and events get the player ID `geloescht` and no name. |
| GET | `/api/rangliste` | Top 50: wins, matches, minutes. Banned accounts are not shown. |
| GET | `/api/spieler/<Name>` | Public profile. |
| POST | `/v1/konto/pruefen` | Internal (header `X-API-Key`). `{ticket}` gives `{id, name, spieler_id}`, or 401/403 with a German message. |
| GET | `/api/admin/konten` | Admin: all accounts. |
| POST | `/api/admin/konten/<id>` | Admin: `{aktion: sperren|entsperren|passwort|loeschen, grund?}`. "passwort" gives a new password with 10 characters. "sperren" deletes tokens and tickets. |

Mission upload and delete accept the token. With a token, the mission belongs to the account.

Names: letters (also ä, ö, ü, é), digits, space, `- _ .`. The first and the last character are a letter or a digit. Reserved names: admin, sakura, zentrale sakura, server, spieler, ki, host and others.

## 5. Game code

- `USakuraLobby` (client): `Register`, `Login`, `FetchKonto`, `Logout`, `DeleteKonto`, `IsLoggedIn`, `GetKontoName`, `Konto` (name and statistics). The token is in the save game (`KontoToken`, `KontoName`). `Join` needs an account: it gets a ticket and then calls `Travel` with `?Ticket=`. The app does not send the token to the game server, because Unreal writes the join URL into the server log. Upload and delete of missions send the token.
- `USakuraLobby` records the reason of a network or travel failure (`TakeNetError`). The multiplayer screen shows it ("Verbindung abgebrochen: …").
- Command line for tests: `-SakuraApi=http://127.0.0.1:18080` replaces the `LobbyUrl`.
- `SSakuraMultiplayer`: the field "Dein Name" is replaced by the block "KONTO". Signed out: name, password, "Anmelden", "Neu registrieren". Signed in: "Angemeldet als …", statistics, "Abmelden", "Konto löschen …" (password confirmation). Apple requires that a user can delete the account in the app.
- `ASakuraGameMode::PreLoginAsync` (server): on a dedicated server, the server sends the ticket to `SAKURA_API_URL/v1/konto/pruefen` with `TELEMETRY_API_KEY`. A connection without a valid ticket is refused with a German message. `SAKURA_KONTO_PFLICHT=0` in the environment switches the check off.
- `USakuraNet::OnPostLogin`: with a checked ticket, the player ID is `k<id>` and the name is the account name.
- Console: `Sakura.Konto registrieren|anmelden <Name> <Passwort>`, `Sakura.Konto ich|abmelden|loeschen <Passwort>`, `Sakura.Mehrspieler [foto <Name> [s]]`.

The Docker Compose file needs no change. The game server already has `SAKURA_API_URL` and `TELEMETRY_API_KEY`.

## 6. Tests

- API on the VPS before the go-live (`Server/tests/konto_test_vps.sh`, `konto_test.py`): test container `konto-test` with a copy of the database `sakura`, no external port. 46 checks OK. Device takeover with the real device ID of Christian: 17 matches, 4 wins and 1 mission moved to a test account. The test database was deleted after each test.
- Mac (`Gelaende/scripts/konto_test_mac.sh`): test API through an SSH tunnel, dedicated server `MACTEST` (Brückenkopf, port 7790), clients one after the other. Results:
  - Direct connection without ticket: server log `PreLogin failure`. The client shows the reason.
  - Join without account: the app stops with a message.
  - Sign-up: OK. Join with account: server log "Mac Testerin (k1) zugelassen", "Beitritt Mac Testerin (Id k1)".
  - Banned account: no new ticket. Sign-in shows "Dein Konto ist gesperrt. Grund: Test der Sperre".
- Photos (`Gelaende/scripts/konto_fotos_mac.sh`): `Sakura/Saved/Fotos/konto_abgemeldet.png`, `konto_angemeldet.png`. The layout is correct.
- The Mac save game is signed out again after the tests.
- Live after the API go-live (2026-12-19): sign-up, `ich`, ticket, internal check, delete. `/v1/*` from outside = 404. Test account "Probe Live" deleted.
- Live after release 0.2.10 (2026-12-20): see `release-0.2.10-konten`. Test account "Probe Server" deleted.

Not tested: iPad (keyboard, password field), the pages `/konto/` and `/admin/` (Konten) in a browser, two players with accounts in one match, statistics after a real match.

## 7. Releases

- API and homepage: 2026-12-19 18:25.
- Game part: release 0.2.10, 2026-12-20 16:18 (`release-0.2.10-konten`).

## 8. Cause of "server offline" (2026-12-19, 17:38 local time)

The server did not crash. An iPad joined with the mission code LNXTWF ("Angriff", Dunkler Wald). With one player, the server changes the map immediately. The map Dunkler Wald needs 51 s to load on the VPS (about 1 million plant instances since 0.2.8). During this time, the server refuses connections and sends no heartbeat, so the app shows "offline".

Proposed fix (later): no plant instances on the dedicated server; phase "laedt" in the status during a map change; the app waits up to 90 s after a map change.

Other findings:
- The iPad sent the player name "Zentrale_Sakura". The account replaces the free name field.
- The VPS disk is 90 % full (10 GB free). Remove old builds before more server builds.
