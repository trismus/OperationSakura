# Medic function: incapacitated state, treatment, medipack

Date: 2026-12-05
Status: In the source code. Tested on the Mac with the photo parade and with a fight test mission. The iPad build of 01:31 contains the function and is installed. The game on the iPad was not tested.

## Rules

| Health | State | Effect |
|---|---|---|
| 100 to 11 | Fit | No limit |
| 10 to 1 | Incapacitated ("kampfunfähig") | The figure lies on the ground. It cannot move, shoot or change stance. The player cannot change to this figure. |
| 0 | Dead | As before |

- A hit that decreases the health to 10 or less makes the figure incapacitated. The health stays between 1 and 10.
- A hit that decreases the health to -30 or less kills the figure immediately.
- A second hit on an incapacitated figure kills it.
- An incapacitated figure dies after 90 seconds. The time stops while a medic treats the figure.
- In a helicopter that flies, the figure dies. It does not become incapacitated.
- Training targets (behaviour "ziel") die as before.
- A side is out when no figure is fit.
- Both sides use the same rules.

### Medic (role Sanitäter)

- The medic treats one person. There is no area effect (decision of Christian).
- The medic has 6 bandage packs. Each treatment uses one pack at the start.
- Range: 3.2 m. The medic kneels and cannot shoot. Movement, fire or a larger distance stops the treatment.
- Incapacitated person: 8 seconds, then the person kneels with 40 health and the AI controls it again.
- Wounded person: 10 health for each second, up to 100.

### Medipack

- Each figure has 1 medipack.
- Use: 4 seconds, then +35 health, maximum 75. It is not possible with 75 health or more.
- An incapacitated figure cannot use it.

## AI

- The enemy AI does not shoot at incapacitated figures (`IsFit()` in the target search).
- `ASakuraAIController::RunMedic()`: the AI medic goes to a team member and treats it when no fit enemy is in view and bandage packs are available.
  - Incapacitated persons within 60 m come first. The team leader has priority.
  - Wounded persons (health below 60) only within 15 m and only when they do not move.
  - The treatment starts at a distance of less than 1.9 m.

## Controls

| Action | Keyboard | Touch |
|---|---|---|
| Medic treats the nearest person | F (before door and vehicle) | Button "VERSORGEN" |
| Medipack | U (new action "Medipack" in `DefaultInput.ini`) | Button "MEDIPACK" |

The touch button is at 385 px from the right edge and 300 px from the bottom edge. It shows only when an action is possible.

## Display

- Squad bar: an incapacitated member has a red frame that flashes, the remaining seconds ("+ 72 s") or the treatment progress ("+ 40 %"). The health bar flashes.
- Status line: "F: <NAME> VERSORGEN", "VERSORGT <NAME> 40 %", "WIRD VERSORGT 40 %", "U: MEDIPACK".
- Figure line at the bottom left: "Medipack 1", for the medic also "Verband 6".
- World: red cross with name and remaining seconds above incapacitated team members, up to 150 m.
- Map: red cross and remaining seconds on the figure. Squad list: "kampfunfähig, 72 s".
- Radio: "<Name> ist getroffen, kampfunfähig!", "<Name>: Bin bei <Name>.", "<Name> steht wieder.", "<Name> ist gefallen."
- End dialog: state "Kampfunfähig".

## Source code

- `SakuraCharacter.h/.cpp`: `bDowned`, `BleedSeconds`, `MediPacks`, `Bandages`, `TreatPercent` (replicated). `IsDowned()`, `IsFit()`, `GoDown()`, `Revive()`, `FindTreatable()`, `Treat()`, `StartTreat()`, `StopTreat()`, `UseMediPack()`, `UpdateMedic()`. `TakeDamage()` has the new rules. The values are constants at the start of the section "Sanitaet" (`GBleedTime` and others).
- `IsAlive()` still means "not dead". `IsFit()` means "not dead and not incapacitated". All calls of `IsAlive()` in `SakuraAIController.cpp`, `SakuraGameMode.cpp`, `SakuraPlayerController.cpp`, `SakuraVehicle.cpp`, `SakuraNet.cpp` and `SakuraHeli.cpp` are now `IsFit()`. Projectiles and explosions still hit incapacitated figures.
- `SakuraAIController`: `RunMedic()`.
- `SakuraPlayerController.cpp`: `InteractKey()`, end dialog.
- `SakuraHudWidget.cpp`, `SakuraHUD.cpp`, `SakuraTablet.cpp`, `SakuraTouch.h/.cpp`: display and button.
- `SakuraFotoParade.cpp`: test mode `?FotoParade=sani`.
- Backup: `_sicherung/Source_2026-12-05_vor_Sanitaet/`.

## Tests

- Test script: `Gelaende/scripts/008_sanitaet_test.sh [nurbuild|nurgefecht] [seconds]`. Log: `Gelaende/export/unreal/_log/sanitaet_lauf.txt`.
- Test mission: `Sakura/Saved/Missionen/bk_test_sanitaet.json` (Mac only). Two government riflemen attack from 90 m. A third rifleman stands far away, thus the mission continues. Planning time 2 seconds.

| Test | Result |
|---|---|
| Mac build | Successful |
| Parade: 95 damage on Carmen, 101 damage on Toni | Incapacitated with health 5 and 1. They lie on the ground. |
| Parade: medipack of Jonas at health 40 | Accepted |
| Parade: Rebeka treats Carmen | Carmen is up after 8.4 seconds with health 40. 5 bandage packs remain. |
| Fight, first version (6 against 6 on 90 m) | 6 figures became incapacitated or dead in 5 seconds. The rebel squad was out, thus the medic had no time. No crash. |
| Fight, second version: two enemies become incapacitated | Each of them died exactly 90.0 seconds later |
| Fight, second version: AI medic | Rebeka went to the wounded Max and started the treatment 25 seconds after the fight. She kneeled. |
| HUD | The figure line shows "Medipack 1" |
| iPad build 01:31 | Build, installation and start were successful. App size 1.1 GB. |

Not tested:

- An AI medic that raises an incapacitated person in a fight. The parade test uses the same function without the walk.
- Player controls (F, U, touch button).
- Squad bar, map and world marker with an incapacitated figure.
- Multiplayer.
- The game on the iPad.

## Differences from the first proposal

- The player does not hold a button. One push starts the treatment. Movement stops it.
- There is no dark red screen for an incapacitated player. The game changes to the next fit squad member after 1.5 seconds, as it does after a death.

## Open items

- The first fight test shows that a squad can be out in 5 seconds on open ground at 90 m. Then no medic can help. Examine the balance in the campaign missions.
- The incapacitated figure uses the prone pose with the weapon. A wounded pose is not available.
- The medic has no treatment animation. The figure kneels.
- The bandage packs and medipacks are not in the equipment file and not in the inventory screen.
- The values are a first proposal.
