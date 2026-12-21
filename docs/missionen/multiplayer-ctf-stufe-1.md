# Multiplayer Step 1: Capture the Flag (2026-12-01)

Language: ASD-STE100 Simplified Technical English. Continues `multiplayer-server-homepage` and `server-umsetzung`. Obey `gameplay-manifest` section 27.

Status: design only. No code is written. Claude did not read the game code for this document, because the project folder on the Mac was not connected.

## 1. Decisions (Christian, 2026-12-01)

- The first multiplayer mode is Capture the Flag (CTF), player against player.
- Solo: each player leads an own squad of six. The AI controls the other five figures.
- Squad: more than one player plays in the same squad.
- Flag rule: two flags. Each side has one flag at its base.
- Loss of a figure: reinforcement in waves. Dead figures come back together at the base.
- Map: Brückenkopf. Base East: the sewage plant (ARA). Base West: Rottenschwil.

## 2. Rules (proposal, values are not final)

| Item | Value |
|---|---|
| Sides | Rebels (East, ARA) against Government (West, Rottenschwil) |
| Squads | One squad of six for each side |
| Players | 1 against 1 (solo) or 2 against 2 (squad). AI fills the free slots. |
| Win | The first side with 3 captures wins. |
| Time limit | 20 minutes. Then the side with more captures wins. Equal score is a draw. |
| Wave interval | 90 seconds, the same clock for the two sides |
| Flag return | A dropped flag goes back to its base after 30 seconds. |
| Vehicles | None in step 1 |

Flag logic:
1. A figure touches the flag of the other side and becomes the flag carrier.
2. The flag carrier brings the flag to the own base.
3. The capture counts only if the own flag is at the own base.
4. If the flag carrier dies, the flag falls to the ground at that position.
5. If a figure of the own side touches its dropped flag, the flag goes back to the base immediately.
6. A player and an AI figure can be flag carrier.
7. If a player changes to a different figure, the flag stays with the first figure.

Waves:
- A dead player looks through the eyes of a live figure of the own squad until the next wave.
- The player can also take a live AI figure of the own squad (existing switch rule).
- A wounded figure stays wounded. The medic can help. Only dead figures come back with the wave.
- The figures of a wave start at the base with full ammunition.

Situation picture:
- The own side always sees its flag status and its flag carrier on the tactical map.
- The other side sees the flag carrier only as a contact (`ASakuraTeamIntel`).
- A radio message goes to each side when a flag is taken, dropped, returned or captured.

## 3. Work packages

### 3.1 Prerequisite: install the multiplayer module
These are open points 1 of `multiplayer-server-homepage`:
1. Run `testbau.sh` (compile test).
2. Run `einbauen.sh`.
3. Do a play-in-editor test with a dedicated server and 2 clients.

CTF cannot start before this test is good.

### 3.2 Game code (server-authoritative)
- `ASakuraFlag`: replicated actor. States: at base, carried, dropped. Overlap check only on the server.
- `ASakuraFlagBase`: capture zone and wave start points for one side.
- `ASakuraGameState`: add score for each side, flag states, wave clock, match clock.
- GameMode: add the mode `ctf`. Add the win check, the wave logic and the match restart.
- AI: add the roles attack (get the flag), defend (stay near the own flag) and escort (follow the flag carrier). The team leader gives these roles as commands on the tactical map.
- PlayerController: add the spectator view for a dead player and the wave countdown.

### 3.3 Mission data
- New mission file `ctf_brueckenkopf`. Two playable squads (`spielbar` on the two sides).
- New fields: `modus: ctf`, base position and flag position for each side, `siegpunkte`, `zeitlimit`, `wellenabstand`.
- The mission planner must show and edit the base and the flag. This can come after the first test.

### 3.4 GUI
- HUD (variant B): score of the two sides, match clock, flag status, wave countdown.
- Tablet: flag and base symbols on the national map.
- Lobby: select side and slot. The mode shows as "Capture the Flag".
- End screen: winner, score, captures for each player.

### 3.5 Server and telemetry
- New events: `flag_taken`, `flag_dropped`, `flag_returned`, `flag_captured`, `wave_spawn`.
- `match_start` sends `mode: pvp` and `scenario: ctf_brueckenkopf`.
- Grafana: add captures and match length to the balance view.

### 3.6 Content gap
The Government side must be playable: figures, weapons and animations of Gruppe Falke. Examine the status in the code before the work starts.

## 4. Sequence

1. Install and test the multiplayer module (3.1).
2. Flag, base, score and win check with two players, without AI roles and without waves.
3. Waves and spectator view.
4. HUD, tablet and end screen.
5. AI roles for the flag.
6. Telemetry, then a test on the iPad through the VPS.

## 5. Open points

- Fairness: the distance from each base to the bridge is not equal. Measure the travel time and move the bases if necessary.
- The bridge is the only crossing. Examine if the river is fordable at a second position.
- Maximum number of players: is 3 against 3 or two squads for each side necessary later?
- Linux server build (open point 2 of `multiplayer-server-homepage`) is necessary for tests through the VPS.
