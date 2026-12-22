# Einstellungen-Fenster (04.12.2026)

Status: compiled on the Mac (game target, no new warnings). iPad development build installed and started 04.12.2026, 00:58 (build 3 min 35 s, app 1.1 GB). Not yet examined on the iPad. Not on TestFlight (build .40 does not have it).

## What changed

- The main menu button "Einstellungen" is now active (before: locked, note "folgt"). It opens the settings as a menu page.
- The pause menu has a new button "Einstellungen". It opens the settings over the game. "Zurück" goes back to the pause menu.
- All values are in `Saved/Spielstand.json` (`SakuraSpielstand`). Thus they stay after an app update on the iPad.
- Each change has an immediate effect.

## Tabs and values

| Tab | Setting | Values | Default | Key in Spielstand.json |
|---|---|---|---|---|
| Steuerung | Blickempfindlichkeit (touch and mouse) | 50–200 %, step 10 | 100 % | `EinstBlickProzent` |
| Steuerung | Feiner im Anschlag (look follows the narrower field of view) | Aus / An | An | `EinstFeinImAnschlag` |
| Steuerung | Blick umkehren (Y) | Aus / An | Aus | `EinstBlickUmkehren` |
| Steuerung | Touch-Steuerung (Mac only, same as key T) | Aus / An | – | `TouchSteuerung` |
| Anzeige | Knöpfe abblenden (after 4 s without touch) | Aus / An | An | `EinstKnoepfeAbblenden` |
| Anzeige | Akku sparen (max. 30 fps, 75 % screen percentage) | Aus / An | Aus | `EinstAkkuSparen` |
| Ton | Gesamtlautstärke (`SetTransientPrimaryVolume`) | 0–100 %, step 10 | 100 % | `EinstLautGesamt` |
| Ton | Umgebung (field and river loops) | 0–100 %, step 10 | 100 % | `EinstLautUmgebung` |
| Spiel | Missionsreihe zurücksetzen (two steps: "Zurücksetzen", then "Wirklich zurücksetzen") | – | – | `KampagneStand` |
| Spiel | Spielername (read only, change in Mehrspieler) and version | – | – | `SpielerName` |

The "Standard" button sets all settings back to the defaults. It does not change the mission series or the player name.

## Code

- New: `SakuraSettings.h/.cpp`. Namespace `SakuraSettings` (values, `Apply()`, `ResetDefaults()`) and widget `SSakuraSettings` (argument `Overlay`, event `OnClose`).
- `SakuraTouch.cpp`: `LookBy` uses `LookScale`, `FineWhenAiming` and `InvertY`. The fade of the buttons uses `HudFade`.
- `SakuraCharacter.cpp`: `Turn` and `LookUp` (mouse) use the same values.
- `SakuraPlayerController`: new `ShowSettings()` and `ApplySettings()` (ambient volume). `BeginPlay` calls `SakuraSettings::Apply()`. The pause menu has the button.
- `SakuraScreens`: new page `EPage::Settings`.
- Backup before the change: `_sicherung/Source_2026-12-04_vor_Einstellungen`.

## Build procedure used

- The Unreal Editor was open. Thus the compile check used the game target `OperationSakura Mac Development` (Build.sh, log `Sakura/build_log_game_mac.txt`), not the editor script. The editor script closes the editor without save.
- iPad: `Gelaende/scripts/ipad_build_nur.sh` (does not close the editor), started from Blender-MCP with nohup.

## Not verified

- Akku sparen: whether `t.MaxFPS` and `r.ScreenPercentage` have an effect on the iPad (mobile renderer). The values are set with `ECVF_SetByCode`.
- Layout and touch targets on the real iPad.

## Not included (from the mockup, board 11)

Gyro aiming, stick dead zone, left-handed mirror, HUD layout editor, haptics. These need new functions in the game first.
