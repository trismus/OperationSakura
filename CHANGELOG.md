# Change log – Operation Sakura

This document lists the releases of the game. Each release contains the iPad build, the Linux game server and the homepage.

Format: one line for each change. The release documents in `docs/releases/` give the full details and the test results.

NOTE: The releases before 0.2.4 have no release document. Their changes are in the topic documents in `docs/`.

## [Unreleased]

### Added
- Added two 300 m shooting ranges to the map Dunkler Wald, in the shooting houses of Oberwil-Lieli (11 lanes) and Aesch (6 lanes). You can walk through all rooms.
- Added a hit display with points, average, hit rate, group size and mean position, and the programs Probe, Präzision and Schnellfeuer.
- Added the missions "Schiessstand Oberwil-Lieli" and "Schiessstand Aesch".

### Fixed
- Corrected the bullet path. The drop of the bullet does not change with the frame rate at 300 m.

## [0.2.11] – 2026-12-21

### Added
- Added the roles Spieler, Moderator and Admin for accounts. Staff sign in to `/admin/` with the account password.
- Added the in-game administration "Zentrale" for moderators and admins. It gives kick, ban, mission change, restart and message to all players.
- Added the server module on `/admin/` for admins. It sets the default mission, the mode after the match, the server name and the maximum number of players.
- Added the table `admin_log`. Each staff action goes into this table.
- Added map markers, waypoints and films to the mission planner.
- Added the automatic sight (VISIER AUTO) and a better hit rate.
- Added new photos, the squad boards Alpha and Bravo, and the section "Vier Karten" to the homepage.

### Changed
- Changed the old key `ADMIN_API_KEY` into an emergency key for `/admin/`.
- Changed the rule for an empty server. The server goes back to the default mission when all players leave.

## [0.2.10] – 2026-12-20

### Added
- Added accounts for the multiplayer. A player signs up with a name and a password. The game does not use e-mail addresses.
- Added the account block to the multiplayer menu. It gives sign-in, sign-up, statistics, sign-out and account deletion.

### Changed
- Changed the join rule of the game server. The server lets only players with a valid join ticket in.
- Changed the source of the player name and the player ID. Both come from the account.
- Changed the mission upload and the mission deletion. Both use the account.

## [0.2.9] – 2026-12-19

### Added
- Added a sound for each vehicle. The Leopard, the Piranha and the Little Bird also have a second sound.
- Added fine interiors to the Leopard and the Piranha.
- Added a sitting pose on the benches of the Little Bird.

### Changed
- Changed the speed, the acceleration and the steering of all vehicles to real data. The Leopard steers with its tracks.
- Changed the vehicle models. They have more triangles, textures of 4096 px and LOD levels.
- Changed the view of the shooter. The crew is now hidden in this view.
- Changed the wheel of the Eagle. The rods are no longer in the model.

## [0.2.8] – 2026-12-19

### Added
- Added details from Street View to the map Dunkler Wald. These are a high-voltage line with 13 towers, farm buildings, polytunnels, firewood stacks and pasture fences.
- Added interiors to the 50 walkable houses. These are 258 interior walls, floor and wall textures, 1221 windows and 50 doors.
- Added 31626 bushes and 313 small deciduous trees to the map Dunkler Wald.

## [0.2.7] – 2026-12-14

### Added
- Added the bridge Werd and the covered footbridge Dominilochsteg to the map Reusstal. Boats can go below the three bridges.
- Added the weir of the power station near Bremgarten as a crossing for persons.
- Added five crossings to the AI navigation.
- Added map details to the map Reusstal. These are the monastery St. Martin, the ARA, the power station, the church Oberwil and six other places.
- Added the HUD layout editor. The player moves the buttons and the joystick in the game options.
- Added the missions 3 to 6 of the campaign on the map Dunkler Wald.

## [0.2.6] – 2026-12-13

### Added
- Added 14 figures from setcards. These are Squad Alpha and Squad Bravo with 7 members each.
- Added the role Fahrzeugführer.
- Added the map Dunkler Wald with the missions `dw_waldgefecht`, `dw_erkundung` and `dw_demo_litzibuch`.
- Added the brook sound `S_Amb_Bach` to the map Dunkler Wald. It plays only near water.

### Changed
- Changed the squad size from 6 to 7 members.

### Removed
- Removed the river sound from the map Dunkler Wald.

## [0.2.4] – 2026-12-06

### Added
- Added texts on the screen, the task list and environment changes by triggers (`SakuraNotice`).
- Added the fog control and the AI sight in fog.
- Added cloud types.
- Added the tab "Wolken & Nebel" to the web mission planner.
