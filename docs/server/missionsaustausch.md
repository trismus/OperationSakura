# Mission Exchange through the Server (2026-12-05)

Language: ASD-STE100 Simplified Technical English. Continues `multiplayer-server-homepage` section 4. This document replaces the approval rule in that section.

## 1. Decisions (Christian, 2026-12-05)

- No approval. An uploaded mission is public immediately.
- Upload limit = planner limit: 14 squads, 80 figures, 12 members per squad.

## 2. Server API (live on the VPS since 2026-12-05 03:44 UTC)

| Method | Path | Function |
|---|---|---|
| POST | `/api/missions` | Upload. Status `approved` immediately. Response has `code` (share code). |
| GET | `/api/missions` | Public list (without content). `?full=1` with content (dedicated server). |
| GET | `/api/code/<CODE>` | Mission by share code: `{mission, content}`. Counts downloads. |
| POST | `/api/code/<CODE>/report` | Report `{reporter_id, reason}`. 3 different reporters: status `hidden`. |
| POST | `/api/code/<CODE>/delete` | Delete by the author `{author_id}`. Status `deleted`. |
| GET/POST | `/api/admin/missions[/<id>]` | Admin (header `X-Admin-Key`). Status `approved` resets the reports. |

- Share code: 6 characters from `ABCDEFGHJKLMNPQRSTUVWXYZ23456789` (no I, O, 0, 1).
- Status values: `approved` (public), `hidden` (reported), `rejected` (admin), `deleted` (author), `pending` (old data).
- Limits: 10 uploads per hour per IP address, 30 uploads per day per author, 10 reports per hour per IP address.
- Same file again (SHA-256): same code. A `deleted` mission becomes public again. A `hidden` or `rejected` mission gives 422.
- Schema: `missions.code`, `missions.reports`, table `mission_reports`. `ALTER ... IF NOT EXISTS`, the API adds codes to old rows at start.
- Backup before the change: `/opt/sakura/backups/missions_vor_teilen_20261205_0344.sql.gz`, `api/app.py.vor_teilen`, `db/schema.sql.vor_teilen`.
- Tested locally (Postgres 16, migration from the old schema) and on the VPS: upload, code, list, report, hide at 3 reports, admin restore, delete, upload again.

## 3. Homepage

- `/missionen/`: code of each mission, download count, button "Melden".
- `/admin/`: title "Missionen und Meldungen". Shows code, number of reports and the reasons. Buttons "Sichtbar machen" and "Sperren".
- Wiki: `missionsplaner` (sections "Hochladen und teilen", "Missionen holen: die Bibliothek", "Gemeinsam spielen"), `mehrspieler` (vote), `entwicklung`.
- Uploaded on 2026-12-05. `/`, `/wiki/missionsplaner`, `/missionen/`, `/admin/`, `/datenschutz` give 200.

## 4. Game code (Mac build `SAKURA_BUILD_RESULT: 0`, 2026-12-05 04:56)

Backup: `_sicherung/Source_2026-12-05_vor_Missionsaustausch`.

- `SakuraLobby`: `FetchMissions`, `DownloadMission` (saves `Saved/Missionen/u_<id>.json`, the same name as on the dedicated server), `ReportMission`, `DeleteMission`, `GetMyUploads` (save-game key `MeineUploads`), `CleanShareCode`, `WishProposal` (join URL `?Vorschlag=<CODE>`). Upload message shows the share code.
- New `SakuraMissionLibrary` (`SSakuraMissionLibrary`, `SSakuraCodePrompt`): main menu › Missionen › **Bibliothek**. Left: code field and "Holen", "Meine hochgeladenen" with "Löschen" (2 taps). Right: public list with map filter, "Holen" / "Nochmals holen", "Melden" (2 taps).
- Multiplayer screen: field "Eigene Mission (Teilen-Code, optional)".
- Pause in multiplayer: "Mission vorschlagen". End screen in multiplayer: "Mission per Code".
- `ASakuraPlayerState::Server_Propose(Code)` → `USakuraNet::ProposeMission`: the dedicated server gets the mission from `SAKURA_API_URL/api/code/<CODE>` and saves it. One human on the server: `ServerTravel` immediately. More humans: one proposal per player, it goes into the next vote (up to `MaxVoteOptions` = 5). If the vote runs, the proposal replaces the last random option and the vote gets at least 15 s more.
- Clients do not need the mission file. The server replicates the content (`NetMissionJson`).
- Console: `Sakura.Holen <CODE>`, `Sakura.Vorschlag <CODE>`, `Sakura.Bibliothek`.

### Fault found and corrected: lobby URL

`DefaultGame.ini` had `LobbyUrl=https://zentralesakura.systems` without quotes. Unreal reads `//` as a comment, so the URL was `https:`. Server list, lobby code and upload in the game did not work before. Correction: value in quotes, and `GetLobbyUrl()` uses the default URL if the value has no `://`. Backup: `_sicherung/DefaultGame_2026-12-05_vor_LobbyUrl.ini`.

### Tested on the Mac (2026-12-05)

- `Sakura.Holen` with a test mission: file saved, download count on the server increased.
- Screenshot of the library screen: `Sakura/Saved/Fotos/bibliothek.png`. Start: `"/Game/Geisshöfe?FotoUI=1?FotoWarte=8?Foto=bibliothek"` with `-ExecCmds="Sakura.Bibliothek"`.
- Test mission deleted on the server. Local file moved to `Saved/Missionen/_alt/`.

## 5. Open points

1. **Linux server build with the new code.** The game server on the VPS (build of 2026-12-05 03:42) does not have `Server_Propose`. Until the next Linux build, proposals do not work. Clients with the new app and the old server: version check (`ProjectVersion`) must agree.
2. **iPad build / TestFlight** with the library and the corrected lobby URL.
3. Not tested: proposal with 2 clients (PIE or iPad), vote with proposal, join with `?Vorschlag=`.
4. App Store (user-generated content): report button and blocking are there. Apple also wants a way to block a user and contact data in the app. Examine before the TestFlight review.
5. Section 4 of `multiplayer-server-homepage` still describes the approval. This document is valid.
