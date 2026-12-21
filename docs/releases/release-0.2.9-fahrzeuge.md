# Release 0.2.9: vehicle polish (2026-12-19)

## Status (18:20 local time)

Christian gave the order at 18:01: «haue das ganze auf allen kanälen raus». The build, the upload, the server switch and the site upload are done.

| Part | Status | Time |
|---|---|---|
| `ProjectVersion` 0.2.8 → 0.2.9 (`Config/DefaultGame.ini`) | Done. Backup: `_sicherung/DefaultGame_2026-12-19_vor_0.2.9.ini`. | 18:03 |
| iPad archive 1.0 (58902052.0.69), Shipping | Built. 2 430 packages cooked. Archive: `_archiv/IOS/OperationSakura 19.12.2026, 18.09.xcarchive` (1.2 GB). | 18:09 |
| Linux game server build 0.2.9 on the VPS | `SAKURA_SERVER_BUILD_RESULT: 0`. Build time 8 minutes. | 18:11 |
| TestFlight upload | Done at the first attempt. `EXPORT SUCCEEDED`, `UPLOAD_ENDE 0`. | 18:15 |
| Game server switch to 0.2.9 | Done. `/api/status`: `version: 0.2.9`, `online: true`, mission `ctf_reusstal`, 0 players. | 18:15 |
| Homepage and wiki | Done at the second attempt. `/wiki/entwicklung` and `/wiki/karten` give 200 and show the new text. | 18:17 |
| TestFlight release to the testers | See the section "TestFlight release". | |

Clients with a build older than .69 cannot join the 0.2.9 server.

## New in this release (compared with 0.2.8)

Changes of this session:

- Vehicle polish, round 1: real data for speed, acceleration and steering, track steering for the Leopard, body pitch and roll, gears, one sound for each vehicle, second sound (tracks, turbine, bow wave), models with more triangles, 4096 px textures, LOD levels, interior from the spec. See `fahrzeuge-feinschliff`.
- Vehicle polish, round 2: fine interiors for the Leopard and the Piranha, crew hidden in the view of the shooter, sitting pose on the benches of the Little Bird, Eagle wheel without the rods. See `fahrzeuge-feinschliff-runde-2`.

The build contains the full project folder at 18:03. If another session changed content or code after 13:40, these changes are also in the build.

Wiki texts (German):

- `10-entwicklung.md`: version 0.2.9, vehicle list with Leopard and Little Bird, one new line about sound, movement and interior view.
- `07-karten.md`: vehicle table with Leopard and Little Bird, one paragraph about sound, track steering, interiors and the benches of the Little Bird.

## Procedure used

- One job (`_dw_auftrag.sh`, start from the Blender session through `dw_lauf.command`) ran all steps. Log: `_log/dw_auftrag_out.txt` and `_log/release_0.2.9.txt`.
- Build: `Gelaende/scripts/_release_0.2.9.sh` (copy of `_release_0.2.8.sh` with the new version).
- The job stops before each publication if the iPad archive or the server build is not OK. The upload ran only after the two builds were OK. The server switch ran only after `UPLOAD_ENDE 0`.
- Publication: `009b_testflight_upload.sh 1`, then `_server_umschalten_ohne_frage.sh`, then rsync of `Server/site/` to `/opt/sakura/site/`.
- The first site upload failed. The rsync of macOS does not know `--chmod=D755,F644`. The second attempt used rsync without this option and then `chmod` on the VPS.
- The site was built in the Linux VM (`$HOME/sitetest`). Only `wiki/entwicklung.html` and `wiki/karten.html` changed. Backup of the wiki sources and of the old site: `_sicherung/Server_wiki_2026-12-19b/`.

## Not tested

- No test on the iPad. Memory and frame rate with the 4096 px textures and the new interiors are not known.
- The Shipping archive was not started on a device.
- No client joined the 0.2.9 server. Only the start and the status were examined.
- No multiplayer test of the vehicle code (sitting pose, hidden crew, track steering).
- Claude cannot hear. Christian must listen to the new sounds.

## TestFlight release

- 18:22: App Store Connect shows build 58902052.0.69 with the status "Verarbeitung läuft" (Apple processes the build). The build is not in the build list of version 1.0 yet.
- 18:35: the processing is complete. Build .69 has the status "Bereit zur Übermittlung". The internal group "Entwickler" has the build. The external group "Freunde" does not have it. Claude only read the page.
- The testers of the group "Freunde" do not have the build yet. For 0.2.8, Christian added the build to the groups "Entwickler" and "Freunde" himself and wrote the test note.
- Claude asked Christian if Claude must add build .69 to the two groups with the test note below. Until the answer, Claude changes nothing in App Store Connect.

Test note (German, proposal):

> Version 0.2.9: Feinschliff an allen Fahrzeugen. Jedes Fahrzeug hat einen eigenen Ton und fährt näher am Vorbild; der Leopard lenkt über die Ketten. Leopard und Piranha haben einen ausgebauten Innenraum. Auf den Bänken des Little Bird sitzt die Mannschaft. Bitte prüfen: Wie klingen die Fahrzeuge? Läuft das Spiel im Fahrzeug flüssig? Für den Mehrspieler braucht es diese Version.
