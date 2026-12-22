# Tasks at the target: Stellung, Beobachten, Hinterhalt (04.12.2026)

Request from Christian (04.12.2026, 23:53):
1. A figure that the player placed away from the squad (e.g. the sniper) runs back to the team leader after the player switches back.
2. It must be possible to tell a figure: go there, observe the area and warn the others when you see somebody.
3. A group of e.g. three figures builds an MG position at the Brückenkopf and holds it, while the rest of the squad prepares an ambush.

Status: compiled on the Mac (editor module and game). Tested on the Mac with `?FotoAuftrag` (see below). iPad build started 05.12.2026, 00:05. Not yet played on the iPad. Implements steps 3, 4 and 6 of `taktik-befehle-und-karte` in part (fire rule, sector, "on my signal").

## 1. Switch keeps the position

- When the player leaves a figure that he moved more than 8 m, the figure holds at that position. The sector is the direction in which the player looked last. Radio: "<Name>: Bleibe hier."
- When the player only switched through a figure (moved less than 8 m), the old order stays. A figure that followed continues to follow. Thus cycling through the squad does not stop everybody.
- Task and fire rule of the figure stay.
- "Zu mir" brings the figure back into the formation.
- Code: `ASakuraPlayerController::OnPossess` (stores `ControlledFrom`), `SwitchTo`.

## 2. Tasks at the target (tablet, section "4 Was dort")

| Task | Figure at the target | Fire rule | Colour on the map |
|---|---|---|---|
| Stellung | Holds, looks into the sector. MG and sniper lie, others kneel. May move to a fire position within 18 m. | Feuer frei | Amber |
| Beobachten | Lies, looks into the sector with binoculars (sight min. 220 m). Reports every contact by radio. Does not move. | Feuer halten | Blue |
| Hinterhalt (auf mein Feuer) | Lies hidden, faces the sector, aims at enemies but does not fire. Does not move. | Auf Zeichen | Sakura |

Operation on the tablet:
1. Select figures (left list, troop, or tap on the map). Several figures = one group.
2. Tap a task button (tap again = off).
3. Tap the target point on the map.
4. Tap a second time: view direction (sector). Without a second tap the figures look in the direction of the approach.
5. LOS.

- On arrival each figure reports, e.g. "Moser: MG in Stellung, Sektor Nordost." or "Carmen: Beobachte, Sektor Ost."
- The map shows the sector of each holding figure as a fan (60°). The planned order shows a larger fan at the target point.
- The left list shows "Stellung", "beobachtet", "Hinterhalt", "· Feuer halten", "· wartet".
- A simple order (Dorthin, Halt, BEFEHL button) clears task, sector and fire rule. "Zu mir" too.

## 3. Fire rules

| Rule | Behaviour |
|---|---|
| Feuer frei | Fires at every detected enemy (as before, standard). |
| Feuer halten | Never fires on its own initiative, reports only. Fires back when under fire (12 s) or when an enemy is closer than 15 m. |
| Auf Zeichen | Holds fire until the signal. Signal = the player fires (any shot, also a grenade). Then all figures of the squad with "Auf Zeichen" change to "Feuer frei". Radio: "Hinterhalt: Feuer frei!" |

- The ambush also opens fire when one member is under fire ("Wir sind entdeckt, Feuer!") or an enemy comes closer than 15 m ("Feind ganz nah, Feuer!").
- Hold-fire figures do not throw grenades and do not use launchers.
- Tablet section "5 Feuer (sofort)": "Feuer frei" and "Feuer halten" for the selection, e.g. to release the ambush by hand or to stop a position.

## Example (Christian's scenario at the Brückenkopf)

1. Select Walter (sniper). Beobachten. Tap a point on the hill, tap the direction of the expected enemy. LOS.
2. Select Max (MG), Carmen and Toni. Stellung. Tap the bridge head, tap the direction of the bridge. LOS.
3. Select the rest. Hinterhalt. Tap the ambush position, tap the road. LOS.
4. Walter reports contacts by radio. When the enemy is in the kill zone, the player fires: the ambush opens fire.

## Code

- `SakuraTypes.h`: `ESakuraTask { Keine, Stellung, Beobachten, Hinterhalt }`, `ESakuraFireRule { Frei, AufZeichen, Halten }`.
- `ASakuraCharacter`: `Task`, `FireRule`, `bHasSector`, `SectorYaw` (replicated), `SetTask()`, `SetFireRule()`, `UnderFireAt` (server). `SetOrder(Folgen)` clears the task.
- `ASakuraAIController`: fire gate `bMayFire` in `Tick`, sight for Beobachten (`BaseSightRadius`), `RunOrder` (stance, no relocation for Beobachten/Hinterhalt, face the sector, arrival radio `bTaskAnnounced`), `RunOverwatch` uses the sector.
- `ASakuraGameMode`: `ReleaseAmbush()`, signal in `NotifyShot` (player shot), `UnderFireAt` and discovered ambush in `ReportUnderFire`. `RadioToTeam` is now public and writes `SAKURA FUNK` into the log.
- `ASakuraPlayerController`: `OrderTaskTo`, `OrderFireRule`, `Server_GiveTask`, `Server_SetFireRule`. `Server_GiveOrder` clears the task for simple orders.
- `SSakuraTablet`: `PendingTask`, sector by second tap, `SendOrder()`, `SectorText()`, fans on the map.
- Developer help: `?FotoAuftrag=<1 Stellung|2 Beobachten|3 Hinterhalt>,<mask>,<dx>,<dy>,<yaw>` (offset in cm from the player, mask 0 = all).
- Backup: `_sicherung/Source_2026-12-04_vor_Auftraegen`.

## Tested on the Mac (Übungsplatz)

- Beobachten for Carmen and Max (mask 6), sector east: both walk to the target, report "Beobachte, Sektor Ost." Tablet shows "beobachtet" and the fans.
- Hinterhalt for all, sector south: all five report "Im Hinterhalt, warte auf dein Feuer, Sektor Süd." Player fires after 22 s: "Hinterhalt: Feuer frei!", five figures change to Feuer frei.
- Not tested: switch rule (8 m), behaviour against a real enemy squad, multiplayer.

## Open

- Groups are the current selection. Named groups that stay (e.g. "MG-Trupp") are not built.
- No quick button for tasks in the touch HUD (only the tablet).
- Formations, tempo and "Angreifen", "Rückzug", "Niederhalten" are not built.
