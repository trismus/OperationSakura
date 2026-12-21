# Release 0.2.10: multiplayer accounts (2026-12-20)

## Status (2026-12-21 00:10 local time)

Christian approved the release at 2026-12-20 16:08.

| Part | Status | Time |
|---|---|---|
| `ProjectVersion` 0.2.9 → 0.2.10 (`Config/DefaultGame.ini`) | Done. Backup: `_sicherung/DefaultGame_2026-12-20_vor_0.2.10.ini`. | 12-20 16:08 |
| Linux game server build 0.2.10 on the VPS | `SAKURA_SERVER_BUILD_RESULT: 0`. Build time 8 minutes. 10 GB free on the VPS. | 12-20 16:17 |
| iPad archive 1.0 (58902052.0.70), Shipping | Built. Archive: `_archiv/IOS/OperationSakura 20.12.2026, 16.14.xcarchive` (1.2 GB). The binary contains the account code (examined). | 12-20 16:14 |
| TestFlight upload | Done at the first attempt. `EXPORT SUCCEEDED`. | 12-20 16:18 |
| Test note and group "Freunde" in App Store Connect | Done by Claude in Chrome (Browser 2, macOS) on request of Christian ("update testflite"). Test note set, group "Freunde" added, "Tester automatisch benachrichtigen" on, submitted. Build .70: status "Im Test", groups "Entwickler" and "Freunde". | 12-21 00:08 |
| Game server switch to 0.2.10 | Done. `/api/status`: `version: 0.2.10`, `online: true`, mission `ctf_reusstal`, 0 players. | 12-20 16:18 |
| Live test of the account check | Done. See below. | 12-20 16:20 |
| Wiki page Entwicklung (0.2.10, account line) | Uploaded. | 12-20 16:28 |

**After this release, a player needs app 0.2.10 (build .70) and an account.** Clients with an older build cannot join. A player without an account gets the message: "Für den Mehrspieler brauchst du ein Konto …".

Note: build .69 (0.2.9) was never given to the group "Freunde". Between 2026-12-20 16:18 and 2026-12-21 00:08, the friends had only build .68 (0.2.8) and could not join the server.

Test note (German, as set):

> Version 0.2.10: Für den Mehrspieler braucht es jetzt ein Konto. Unter Mehrspieler oben Name und Passwort wählen und «Neu registrieren» tippen (oder auf zentralesakura.systems/konto). Deine Spiele zählen dann für die Rangliste. Bitte prüfen: Klappt das Registrieren und Beitreten auf dem iPad? Enthält auch den Fahrzeug-Feinschliff aus 0.2.9. Ohne diese Version kommt man nicht mehr auf den Server.

## New in this release (compared with 0.2.9)

Only the account code changed. No other source file and no content file changed after 0.2.9 (examined: files newer than the 0.2.9 build). On 2026-12-21 00:03, no source or content file was newer than the 0.2.10 build.

- Account block in the multiplayer menu: sign-in, sign-up, statistics, sign-out, delete account.
- The game server lets only players with a valid join ticket in (`PreLoginAsync`).
- Player name and player ID (`k<id>`) come from the account.
- Mission upload and delete use the account.

Details: `mehrspieler-konten`.

## Live test (2026-12-20 16:19 to 16:22)

1. Test account "Probe Server" made with the API (without device ID, so no real data moved).
2. Mac client (0.2.10) connected to `zentralesakura.systems:7777` without ticket. Server: `PreLogin failure: Für den Mehrspieler brauchst du ein Konto …`.
3. Mac client connected with the ticket. Server: `SAKURA KONTO: Probe Server (k2) zugelassen`, `Beitritt Probe Server (Id k2)`, `Join succeeded`.
4. Test account deleted with the API.

Note: the output of the game server arrives in `docker compose logs` with a delay of up to 2 minutes. Wait before you conclude that a log line is missing.

## Procedure used

1. `Gelaende/scripts/_release_0.2.10.sh` (copy of `_release_0.2.9.sh`, new version number): version, rsync to `/opt/sakura-build/Sakura/`, `server_bauen.sh`, iPad archive without upload. Log: `_log/release_0.2.10.txt`.
2. `Gelaende/scripts/009b_testflight_upload.sh 1 0`.
3. `Gelaende/scripts/_server_umschalten_ohne_frage.sh` after `UPLOAD_ENDE 0`.
4. Site built in the Linux VM, copied to `Server/site/`, rsync to `/opt/sakura/site/`, `chmod` on the VPS.
5. App Store Connect in Chrome: TestFlight › build .70 › "Was soll getestet werden?" › Sichern › Gruppe (+) › Freunde › Weiter › "Zur Prüfung übermitteln".

## Not tested

- No test on the iPad: keyboard and password field, sign-up in the app, join with an account.
- Two players with accounts in one match.
- Statistics in the Rangliste after a real match.
- The pages `/konto/` and `/admin/` (Konten) in a browser.
