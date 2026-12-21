# Mission Series with Unlock (2026-12-01)

Status (2026-12-01, 17:00): the Mac build is successful. Each mission was started one time on the Mac (60 s to 150 s). The iPad build is installed and started. **No mission was played to the end. The menu and the unlock were not operated by hand.**

Decision by Christian (2026-12-01): delete all old missions. Make one series of missions. A new player plays them in sequence. A won mission unlocks the next mission. This replaces the draft in `kampagne-nebel-ueber-der-reuss.md` (act 2 is different now).

## 0. Change 2026-12-03: progress is kept after an app update

- Problem (Christian): after the TestFlight update, the series was back at the start.
- Cause, found in the iPad app container (`Gelaende/scripts/ipad_container.command`, output `_log/ipad_container.txt`): the folder `Documents/Sakura/Saved/Config/IOS` is empty. iOS builds do not keep `GameUserSettings.ini`. The files in `Documents/Sakura/Saved/Missionen` stay after updates (oldest file 21.11.).
- Correction: new file `Saved/Spielstand.json` (iPad: `Documents/Sakura/Saved/Spielstand.json`), code `SakuraSpielstand.h/.cpp`. Each change is written immediately (first `Spielstand.json.neu`, then replace).
- Values in the file: `KampagneStand`, `LetzteMission`, `TouchSteuerung`, `SpielerId`, `SpielerName`, `LetzterLobbyCode`, `AlteMissionenVerschoben`. If a value is not in the file, the game reads it one time from `GameUserSettings.ini [Sakura]` (old location, Mac) and writes it to the file.
- Old missions: at the first display of the mission list, the game moves the old test missions (names from `_archiv/Missionen_2026-12-01_vor_Kampagne` plus the old iPad names, for example `bk_test_blackhawk_ki`, `heli`, `reuss`, `start`) from `Saved/Missionen` to `Saved/Missionen/_alt`. It does this one time per device (`AlteMissionenVerschoben`). The files are not deleted.
- Result on Christian's iPad (development build 2026-12-03, 15:29): `Spielstand.json` exists, 10 old missions are in `_alt`. `besuch.json` and `die_antwort.json` (saved by Christian on 01.12. and 03.12.) stay in the list.
- The progress from before the change is lost (the ini file did not exist). Not examined yet: a TestFlight update with the new code.
- Backup: `_sicherung/Source_2026-12-03_vor_Spielstand`.

## 1. Old missions

- All 45 old mission files are moved, not deleted: `_archiv/Missionen_2026-12-01_vor_Kampagne/Content` (10) and `/Saved` (35).
- Source backup: `_sicherung/Source_2026-12-01_vor_Kampagne`.
- Test scripts in `Gelaende/scripts` that use `bk_test_*` or `geisshof_halten` do not find their missions now. Copy the file back from the archive if you need a script.
- Missions that were saved on the iPad: since 2026-12-03 the game moves the old ones to `Saved/Missionen/_alt` (see section 0).

## 2. The series (`Content/Missionen/kampagne.json`)

| # | File | Map | Player | Enemy | Win |
|---|---|---|---|---|---|
| 1 | `k1_besuch` | Geisshöfe | 1 sniper | Eagle, 2 men dismount | Kill the 2 men |
| 2 | `k2_die_antwort` | Geisshöfe | 1 sniper, Eagle parked 70 m behind | Piranha, 12 men dismount and hunt | Reach "Fluchtpunkt Nord" in a vehicle |
| 3 | `k3_landung` | Geisshöfe | Squad of 6, flown in by Blackhawk (AI pilot) | 2 squads hold the farms | Eliminate both squads |
| 4 | `k4_die_bruecke` | Brückenkopf | Squad of 6, start at the ARA | 2 squads from the west bank (second after 3 min) | Hold the east end of the bridge |
| 5 | `k5_zange` | Brückenkopf | Squad of 6 plus squad Dohlen | Minute 5: Blackhawk lands 10 men on the west bank. Minute 10: 2 Eagles from Unterlunkhofen (east) | Hold the east end of the bridge |
| 6 | `k6_stahl_an_der_reuss` | Reusstal | Squad of 4 in an Eagle plus 2 Piranhas with 12 men each (AI) | 3 Piranhas with 12 men each from Zufikon, 2 Blackhawks with a crew of 4 | Last man standing |
| 7 | `k7_entsatz` | Reusstal | Squad of 6 in a Piranha at Oberwil, Dreispitz. 5 allied squads at the bridge | 6 squads in 3 waves from the west bank | Hold the east end of the bridge |
| + | `z1_uebungsplatz` | Brückenkopf | Squad of 6 with all weapons | Passive targets | No end (training) |

The training mission is always open (`"frei": true`).

Notes:
- The road from Zufikon to the bridge goes through Unterlunkhofen. Thus the Piranhas of mission 6 come to the **east** end of the bridge.
- Missions 1 and 2 use evening and clear or cloudy weather. The fog of the game is too dense for a shot at 290 m.
- Training ground: the field west of the Stilli Rüss lake (dry, no trees, no reeds). The moor east of the lake is not applicable. Firing line at x −68000 / y 130500, lane to the south. Targets at 50, 100, 200, 300 m. Target vehicles at 150 m and 250 m. Eagle, Piranha and Blackhawk are parked east of the firing line.
- Training weapons: each figure carries one weapon group. Bordkanone and Minigun are on the Piranha and the Blackhawk.

### Positions were calculated from data

Terrain (swissALTI3D tiles), trees, buildings and the road network were used.
- The sniper position of the old draft (−165700 / −69800) has **no** line of sight to the farm. The terrain edge blocks it.
- New sniper position: −158400 / −65400, 289 m to the stop point −134320 / −49430 (west of the house).
- Landing zone mission 3: −157500 / −58000, no line of sight to the west farm.

## 3. Unlock rules (`SakuraKampagne.h/.cpp`)

- The list is `kampagne.json`: `{ "format": 1, "name": "...", "missionen": [ { "datei": "k1_besuch" }, ..., { "datei": "...", "frei": true } ] }`.
- Progress = number of won missions. Location since 2026-12-03: `Saved/Spielstand.json`, value `KampagneStand` (before: `GameUserSettings.ini`, `[Sakura] KampagneStand`, lost on the iPad at each update).
- A mission that is not in the list (own mission) is always open.
- Menu "Missionen": the series is first, with numbers. Locked missions are grey ("gesperrt"). Won missions show "erledigt".
- End screen: a win unlocks the next mission and shows the button "Nächste Mission".
- Test options: `?KampagneReset=1`, `?KampagneStand=<n>`. A start with `?Mission=` ignores the lock.

## 4. New fields in the mission file

| Field | Level | Function |
|---|---|---|
| `"ziele": [{ "art": "entkommen", "zone": "zone1", "fahrzeug": true }]` | root | Rebels win when a figure of the player squad is in the zone. With `fahrzeug`, the figure must sit in a vehicle. After the time limit the Government wins. The planner has a button for this goal. |
| `"uebung": true` | root | Training: no win, no time limit, AI does not fire. |
| `"squad_fest": true` | root | The briefing cannot change the squad (size and roles). Since 2026-12-03 the loadout can be changed (`waffen-ausruestung-wahl`). |
| `"geparkt": [{ "typ", "x", "y", "blick", "seite" }]` | root | Vehicles without a squad. |
| `"faehrt_mit": "<squad id>"` | squad | The squad starts in the first vehicle of the other squad (same side). |
| `"absitzen": false` | squad | The crew stays in the vehicle at the end of the route. |
| `"verhalten": "ziel"` | squad | Passive target: no movement, no fire. |

The planner keeps these fields when it saves. It cannot edit them yet, except the goal "entkommen".

## 5. Other changes

- Limits: 14 squads (was 8), 80 figures (was 40), 12 vehicles (was 8).
- New defeat: if all figures of the player squad are dead, the mission is lost, also when allied squads are alive.
- With the goal "entkommen", Government squads search at the player start, not at the zone.
- `kampagne.json` is not shown as a mission.
- Default mission of the game mode: `k1_besuch`.
- `SnapToGround` now starts the trace at Z 30000 or higher. Before, a start on the hill of Oberwil (ground above Z 5000) found no ground and the squad fell through the world. The NavMesh area goes up to Z 25000.

## 6. Tests on the Mac (2026-12-01)

Scripts: `Sakura/Kampagne_bauen.command` (build and all 8 missions), `Gelaende/scripts/001_kampagne_ipad.command` (build, mission 7, iPad build). Results: `Sakura/kampagne_test.txt`, `kampagne_test2.txt`, logs in `Saved/Logs/kampagne_*.log`, photos in `Saved/Fotos/kampagne_*.png`.

| Mission | Seen in the log or photo | Not tested |
|---|---|---|
| 1 | Eagle comes after 20 s and drives to the farm. The farm is visible from the sniper position (photo). | Dismount, shots, win |
| 2 | Piranha stops after 70 s, 12 men dismount. The Eagle is parked. | The hunt, the escape, the win in the zone |
| 3 | Squad sits in the Blackhawk. AI pilot lands at the landing zone after 45 s (0.9 m/s). | Dismount, fight |
| 4, 5 | Squads are at their positions. | Waves, helicopter, Eagles, zone |
| 6 | 72 figures spawn. Rebel Piranhas drive to the bridge and dismount. The 3 Government Piranhas drive in a column, about 1 km in 150 s. 9.6 GB memory on the Mac. | Arrival, Blackhawks, fight |
| 7 | After the ground fix: the Piranha stands on the ground at Dreispitz and drives. The fight at the bridge runs (11 dead in 90 s). | The drive to the bridge, the result |
| Training | Targets and vehicles are in position. No figure fires (photo, 0 dead). | Each weapon, each vehicle |

## 7. Risks and open items

- Missions 6 and 7 have 72 and 67 figures on the Reusstal map. Mission 6 used 9.6 GB on the Mac. The iPad Air 5 has much less memory. If the iPad stops the app, decrease the squad sizes in the JSON files.
- Balance of all missions is not tested.
- Manifest sections 5, 11, 22 and 25 are not updated yet (limits, new goal, campaign).
- Planner: no controls for `uebung`, `squad_fest`, `geparkt`, `faehrt_mit`, `absitzen`, `ziel`.
- The menu has no button to delete an own mission.
