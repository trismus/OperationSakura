# Release 0.2.6: 14 figures, map Dunkler Wald, brook sound (2026-12-13)

## Status (01:40 local time)

| Part | Status | Time |
|---|---|---|
| `ProjectVersion` 0.2.5 → 0.2.6 (`Config/DefaultGame.ini`) | Done. Backup: `_sicherung/DefaultGame_2026-12-13_vor_0.2.6.ini`. | 00:48 |
| iPad build 1.0 (58902052.0.57), TestFlight | Uploaded 01:01. Test notes set. Group "Freunde" added. Status "Im Test", 3 invitations. | 01:17 |
| Linux game server build 0.2.6 on the VPS | `SAKURA_SERVER_BUILD_RESULT: 0`. Build time 11 minutes. 11 GB free on the VPS. | 01:15 |
| Game server switch to 0.2.6 | Done. `/api/status`: `version: 0.2.6`, `online: true`, mission `ctf_reusstal`, 0 players. | 01:37 |
| Development build on the iPad of Christian (with the forest sound) | Installed and started. | 01:35 |

Clients with a build older than .57 cannot join the server.

## New in this release (compared with 0.2.5)

- 14 figures from setcards, Squad Alpha and Squad Bravo, squads with 7 members, new role Fahrzeugführer. See `figuren-v7-setcards-alpha-bravo`.
- Map Dunkler Wald with the missions `dw_waldgefecht`, `dw_erkundung`, `dw_demo_litzibuch`. See `karte-dunkler-wald` and `hof-litzibuch-nach-fotos`.
- Sound on the map Dunkler Wald: no river sound. A brook sound (`S_Amb_Bach`, 12 s loop, synthetic) plays only near water (at the water, then 3 m, 7 m, 14 m). Other maps did not change.
  - `SakuraPlayerController.cpp/.h`: `bAmbBrook`, radii and volumes for the brook. Backup: `_sicherung/Source_2026-12-13_vor_Flussrauschen/`.
  - Scripts: `612_audio_bach.py` (makes the WAV), `613_audio_bach_import.py` (import, commandlet).

## After the release: forest sound (not in build .57)

- Christian reported at 01:28 that the "waves" were still there. Cause: the sound was not the river sound. It was the wind in the field ambience `S_Amb_Feld`. The wind level changes with periods of 8 s and 12 s, and this sounds like surf. `S_Amb_Feld` plays on all maps at a constant volume.
- Change: the map Dunkler Wald uses the new sound `S_Amb_Wald` (30 s loop, constant quiet air, birds, woodpecker, no level changes). Script: `614_audio_wald.py`. Code: `bForestMap` in `SakuraPlayerController.cpp`. If `S_Amb_Wald` is missing, the game uses `S_Amb_Feld`.
- The other maps still use `S_Amb_Feld` with the wind that changes.
- This change is only in the development build on the iPad of Christian (01:35). It is not in TestFlight build .57. The server does not need it.

## Procedure used

1. TestFlight: `Gelaende/scripts/009_testflight.sh` (build 5 minutes, upload 5 minutes).
2. Server: the steps of `Sakura/Release_bauen.command` without questions (`Gelaende/scripts/_dw_auftrag_server.sh`): rsync with `--delete` to `/opt/sakura-build/Sakura/`, `server_bauen.sh`, `archiv_version.txt`.
3. App Store Connect in Chrome (Browser 1, macOS). Christian signed in again. Then: test notes, group "Freunde", "Zur Prüfung übermitteln".
4. Switch: the steps of `Sakura/Server_umschalten.command` without question, only with 0 players.

SSH to the VPS works only with the key and the `known_hosts` file in `~/Operation Sakura/.vps-zugang/`. A plain `ssh root@…` gives "Host key verification failed".

Claude cannot start scripts on the Mac while Christian uses a full-screen app (the Finder windows are on a different Space).

## Not tested

- No client joined the 0.2.6 server.
- The multiplayer lobby with 7 roles.
- Claude did not hear the brook sound and the forest sound. Christian has the WAV files.
- The web mission planner and the wiki do not know the role `fahrer`, the new names and the map Dunkler Wald.
- Fern Lake license: the map Dunkler Wald uses Fern Lake plants (as the map Reusstal). The license is not clarified.
