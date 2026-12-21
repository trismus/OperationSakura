# Release 0.2.8: Dunkler Wald with details, interiors and hedges (2026-12-19)

## Status (14:05 local time)

The release is complete. Christian approved the upload, the server switch and the site upload at 13:43.

| Part | Status | Time |
|---|---|---|
| `ProjectVersion` 0.2.7 → 0.2.8 (`Config/DefaultGame.ini`) | Done. Backup: `_sicherung/DefaultGame_2026-12-19_vor_0.2.8.ini`. | 13:34 |
| Linux game server build 0.2.8 on the VPS | `SAKURA_SERVER_BUILD_RESULT: 0`. Build time 6 minutes. 10 GB free on the VPS. | 13:40 |
| iPad archive 1.0 (58902052.0.68), Shipping | Built. Archive: `_archiv/IOS/OperationSakura 19.12.2026, 13.40.xcarchive` (1.2 GB). | 13:40 |
| TestFlight upload | Done at the first attempt. `EXPORT SUCCEEDED`, «Uploaded package is processing». | 13:46 |
| Game server switch to 0.2.8 | Done. `/api/status`: `version: 0.2.8`, `online: true`, mission `ctf_reusstal`, 0 players. | 13:46 |
| TestFlight release | Done by Christian. Build .68 has the status "Im Test" with the groups "Entwickler" and "Freunde" (3 testers). Test note by Christian: «hier die neuste version der Dunklen Wald Map». Examined in App Store Connect at 14:03. | 14:03 |
| Homepage and wiki | Done. `/`, `/wiki/karten`, `/wiki/entwicklung`, `/datenschutz` and `/planer/` give 200. `/wiki/karten` shows the new text. | 13:47 |
| Development build on the iPad of Christian | Installed at 13:19 with version 0.2.7. The start failed because the iPad was locked. This build cannot join the 0.2.8 server. | 13:19 |

Clients with a build older than .68 cannot join the 0.2.8 server.

## New in this release (compared with 0.2.7)

Only the map Dunkler Wald changed. No source code and no mission file changed after 0.2.7.

- Details from Street View: high-voltage line with 13 lattice towers, new and corrected farm buildings (Buechrüti, Erlihof, Hornstrasse, Stalder Hof), polytunnels, firewood stacks, silage bales, pasture fences, reeds in the moors. See `dunkler-wald-details-street-view-2`.
- Interiors of the 50 walkable houses: 258 interior walls in 44 houses, textures for floors, walls and ceilings, 1 221 windows with frame and glass, 50 house doors. See `dunkler-wald-innenausbau`.
- Landscape: 31 626 new bushes (hedges, garden shrubs, tree nursery, fruit plantation, forest clearings) and 313 small deciduous trees. See `dunkler-wald-landschaft-hecken`.

## Test notes for TestFlight (German, proposal, not used)

> Version 0.2.8: Die Karte «Dunkler Wald» ist ausgebaut. Die Wohnhäuser haben jetzt Zimmer, Fenster und Türen. Neu sind eine Hochspannungsleitung, Hecken, Obstgärten und eine Baumschule. Bitte prüfen: Läuft die Karte flüssig, besonders bei Litzibuch und in den Häusern? Bleibt man in Häusern irgendwo hängen? Für den Mehrspieler braucht es diese Version.

## Procedure used

- Preparation: `Gelaende/scripts/_release_0.2.8.sh` (new). It is a copy of `_release_0.2.7.sh` with two differences: it runs `Sakura/build_ios_testflight.sh` (build only, no upload), and it does not stop when the Unreal editor is open. Log: `_log/release_0.2.8.txt`.
- Publication: `009b_testflight_upload.sh 1`, then `_server_umschalten_ohne_frage.sh`, then rsync of `Server/site/` to `/opt/sakura/site/` and `chmod` on the VPS. The server switch ran only after `UPLOAD_ENDE 0`.
- Start of the two jobs from the Blender session through `dw_lauf.command`.
- The site was built in the Linux VM (`$HOME/sitetest`) and then copied to `Server/site/`. Backup of the wiki sources and of the old site: `_sicherung/Server_wiki_2026-12-19/`.
- The new site differs from the online site only in the new texts and in the date in the footer.

## Not tested

- No test on the iPad. The development build of 13:19 did not start because the iPad was locked. Memory and frame rate on the iPad with the new map are not known.
- The Shipping archive was not started on a device.
- No client joined the 0.2.8 server. Only the start and the status were examined.
- AI in the new rooms and near the towers.
