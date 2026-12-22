# Campaign Editor, Stage 2: Campaigns (2026-12-05, part 1)

Language: ASD-STE100 Simplified Technical English. Continues `editor-etappe-1` and `konzept-kampagnen-editor`.

## 1. Status

| Part | Status |
|---|---|
| Stage 1 planner (vehicles, tasks, texts, weather, templates) | online since 2026-12-05 22:59 |
| Campaign API (server) | written, tested locally. **Not on the VPS.** |
| Campaign mode in the web planner | written, tested in a headless browser against the local API. **Not online.** |
| Campaign in the game (play, ends, texts, progress for each group) | not started |

The deploy of the API to the VPS (new tables, restart of the `api` container) was stopped. It waits for the approval of Christian. The planner page must go online together with the API, because "Kampagne speichern" needs it.

## 2. Campaign file

```json
{ "format": 1, "name": "Stahl im Reusstal", "beschreibung": "…",
  "optionen": { "verluste_uebernehmen": true },
  "start": "m1",
  "missionen": [
    { "id": "m1", "vorher": "Text before the mission",
      "mission": { …complete mission file… },
      "enden": [ { "id": "sieg", "titel": "Sieg", "text": "Text after the mission", "weiter": "m2" },
                 { "id": "niederlage", "titel": "Niederlage", "weiter": "m1" },
                 { "id": "rueckzug", "titel": "Rückzug gelungen", "weiter": "m3" } ] } ] }
```

- `weiter`: id of the next mission. Empty = end of the campaign. The id of the same mission = play again.
- A straight sequence and a sequence with branches use the same file (decision 2).
- `optionen.verluste_uebernehmen`: selectable for each campaign (decision 3). The game does not read it yet.
- In a mission of a campaign the rule action `sieg` can have `"ende": "<id>"`. Without it the end is automatic (planned: win → `sieg`, loss → `niederlage`). The game does not read it yet.

## 3. API (in `Server/api/app.py`, `Server/db/schema.sql`)

| Method | Path | Function |
|---|---|---|
| POST | `/api/campaigns` | New campaign. Response: `code`, `edit_key`, `version`, `status`. |
| POST | `/api/campaigns/<CODE>` | Save with `edit_key`. The code stays the same. `status`: `draft` or `published`. Version + 1. |
| GET | `/api/campaigns` | List of the published campaigns (no content). |
| GET | `/api/campaigns/<CODE>` | Campaign with content. A draft is available with its code, but not in the list. |
| POST | `/api/campaigns/<CODE>/delete` | Delete with `edit_key`. |

- The edit key is a random text (24 characters). The server keeps only its SHA-256.
- Check: format, name, 1 to 30 missions, each mission passes `check_mission` and is ≤ 256 KB, ids `a-z 0-9 _`, 1 to 8 ends for each mission, `weiter` points to a mission, total ≤ 2 MB.
- Limits: 10 new campaigns and 240 saves per hour per IP address.
- Tables: `campaigns`, `campaign_progress` (for the game, not used yet).
- Local test (Postgres 16): create, read a draft, list, save without key (401), wrong key (403), save and publish, bad reference, bad mission, double id (all 422), delete. The mission endpoints still work.
- Backup of the files before the change: `_sicherung/2026-12-05_vor_Kampagne/`.

## 4. Web planner: campaign mode

- Start: "Neue Mission oder Kampagne aus Vorlage …" → "Kampagne: Folge von Missionen". Or load a campaign with its code, or open a campaign file.
- Tab **Kampagne**: name, description, first mission, option for losses; for each mission: short name, order, copy, delete, text before the mission, ends (title, short name, next mission, text after the mission); add a mission from a template; list "Ablauf"; check; save as draft or publish; campaign code and edit key; save as a file; close the campaign.
- A selector above the tabs changes the mission. All mission tabs then edit that mission.
- The check finds: missions that no end leads to, ends that point to a missing mission, double short names, and all faults of each mission.
- The edit keys are in the browser storage (`sakuraPlanerKeys`). The planner shows the key so that Christian can keep it. Without the key a save makes a new campaign.
- Test (headless browser, local API): new campaign from the template, third mission added, third end with branch, text, option, `ende` at a `sieg` action, save as draft, rename, publish (same code, version 2), reload of the page (state stays), close, load with the code. No JavaScript errors.

## 5. Next

1. Approval: deploy the API and the planner to the VPS.
2. Game part: load a campaign from the server, show the texts before and after a mission, named ends, next mission by end, losses carried over, progress for each group with a group code.
3. Campaign view as a graph (now a text list).
4. Linux server build and iPad build.
