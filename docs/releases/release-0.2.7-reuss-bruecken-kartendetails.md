# Release 0.2.7: Reuss bridges, map details, button layout (2026-12-14)

## Status (08:35 local time)

The release is complete.

| Part | Status | Time |
|---|---|---|
| `ProjectVersion` 0.2.6 → 0.2.7 (`Config/DefaultGame.ini`) | Done. Backup: `_sicherung/DefaultGame_2026-12-14_vor_0.2.7.ini`. | 02:11 |
| Linux game server build 0.2.7 on the VPS | `SAKURA_SERVER_BUILD_RESULT: 0`. Build time 7 minutes. 11 GB free on the VPS. | 02:18 |
| iPad archive 1.0 (58902052.0.66) | Built. Archive: `_archiv/IOS/OperationSakura 14.12.2026, 02.16.xcarchive`. | 02:16 |
| TestFlight upload | Done. `EXPORT SUCCEEDED`. Christian signed out and signed in again in Xcode. Before that, 40 attempts failed with `Failed to Use Accounts`. | 07:58 |
| Group "Freunde" in App Store Connect | Done by Christian. | 08:30 |
| Game server switch to 0.2.7 | Done. `/api/status`: `version: 0.2.7`, `online: true`, mission `ctf_reusstal`, 0 players. | 08:33 |
| Homepage and wiki | Done. `/wiki/karten` and `/wiki/entwicklung` show the new content. | 02:25 |
| Development build on the iPad of Christian | Installed at 01:37. The start failed because the iPad was locked. | 01:37 |

Clients with a build older than .66 cannot join the 0.2.7 server.

## New in this release (compared with 0.2.6)

- Reuss crossings on the map Reusstal. See `reuss-bruecken-kloster-ara`.
  - Bridge Werd (vehicles and persons) and Dominilochsteg (covered, persons only) are new models. Boats can go below the three bridges.
  - The weir of the power station near Bremgarten is a crossing for persons.
  - The AI uses five crossings (`SakuraMaps.cpp`, list `Crossings`).
- Map details on the map Reusstal: Kloster St. Martin, ARA, power station with weir, hide at the Flachsee, church Oberwil, car parks at the Flachsee, Restaurant Hecht, Forsthaus Breithau, Waldhütte Hermetschwil-Staffeln, Restaurant Huserhof. See `reusstal-kartendetails-2026-12-14`.
- HUD layout editor: position and size of the buttons and of the joystick (game options). See `hud-layout-editor`.
- Campaign Dunkler Wald, missions 3 to 6, and farms on the map Dunkler Wald from Street View. The other session made these parts. See `kampagne-dunkler-wald-missionen-3-6` and `dunkler-wald-hoefe-street-view`.

## Procedure used

1. `Gelaende/scripts/_release_0.2.7.sh`: version, rsync with `--delete` to `/opt/sakura-build/Sakura/`, `server_bauen.sh`, and `009_testflight.sh` at the same time. Log: `Gelaende/export/unreal/_log/release_0.2.7.txt`.
2. Upload only (no build): `Gelaende/scripts/009b_testflight_upload.sh [attempts] [pause in seconds]`. The script sends the newest archive in `_archiv/IOS`. Log: `_log/testflight_upload_nur.txt`. The last line is `UPLOAD_ENDE <code>`. Code 0 = upload OK.
3. Server switch without a prompt: `Gelaende/scripts/_server_umschalten_ohne_frage.sh`. The script stops if players are connected or if the last server build is not OK. Log: `_log/server_umschalten.txt`. `Sakura/Server_umschalten.command` does the same steps with a prompt.
4. Website: `Server/wiki/07-karten.md` and `Server/wiki/10-entwicklung.md` changed. `build_site.py` ran in the Linux VM because the Mac python3 has no package `markdown`. Upload with rsync to `/opt/sakura/site/`. Backup: `_sicherung/Server_wiki_2026-12-14/`.

## Problems

- `Failed to Use Accounts`: the Xcode sign-in for App Store Connect expired. Xcode still showed the team. Only "Sign Out" and then "Sign In" in Xcode → Settings → Apple Accounts repaired the access. Claude cannot type passwords. Christian must sign in.
- App Store Connect in Chrome also needed a new sign-in.
- Blender stopped during the release. Claude starts Mac commands through Blender. Claude started Blender again with computer use.
- A shell command that contains the `pgrep` pattern text matches itself. Start such scripts with a short command.
- The upload gives the warning "Upload Symbols Failed" for `MarketplaceKitWrapper.framework`. This warning does not stop the upload.

## Not tested

- No test on the iPad. All tests of the bridges, of the weir and of the map details ran in the Mac game.
- No client joined the 0.2.7 server.
- Claude did not set test notes ("Was soll getestet werden?") for build .66.
- The web mission planner does not show the new crossings.
