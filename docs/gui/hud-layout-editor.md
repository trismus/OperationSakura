# Touch controls: adjust position and size (HUD layout editor, 13.12.2026)

Request from a tester (via Christian, 13.12.2026): the player wants to set the buttons and the joystick better. He wants to change their position and size in the game options.

This was planned as "HUD-Layout-Editor" in the GUI mockup (`ipad-steuerung-und-gui`, board 11).

Status: compiled on the Mac. The editor and a custom layout are checked with screenshots on the Mac. iPad build started 13.12.2026, 03:27. Not tested on the iPad with fingers.

## Operation

Settings › tab **Anzeige**:

| Row | Function |
|---|---|
| Knöpfe anpassen | Opens the editor on the game screen. The game pauses (single player). |
| Grösse aller Knöpfe | 70 % to 150 % in steps of 10. All buttons and the stick together. |
| Anordnung zurücksetzen | All buttons back to the standard position and size. |

In the editor:
- The screen is darker. All buttons on foot are visible, also the buttons that usually only show when necessary (Medipack, Tür, Einsteigen, Squad auf, Aufnehmen, weapon slots, Visier).
- Drag a button or the stick = move it.
- Tap a button, then **–** / **+** in the bar = size of this button (60 % to 180 %, steps of 10 %).
- **Alle – / +** = size of all buttons (70 % to 150 %).
- **STANDARD** (tap two times, "WIRKLICH?") = reset everything.
- **FERTIG** saves and goes back to the settings (pause or main menu).
- The pink area "Feld des Sticks" shows where a thumb sets the floating stick. It moves and grows with the stick.

## Groups

Some buttons move and grow together:

| Name | Contains |
|---|---|
| Waffen | Both weapon slots, the small slots (pistol) and the fire mode |
| Visier | Visier + and – |
| Kontext | Tür, Einsteigen, Squad auf, Aufnehmen (the pills right of the centre) |

All other buttons are single: Stick, FeuerLinks, FeuerRechts, Anschlag, Laden, Klettern, Knien, Liegen, Granate, Rucksack (Inventar), Sicht, Karte, Pause, Befehl, Wechsel, Medipack.

## Vehicle

The editor changes the layout on foot. In a vehicle (driver, passenger, helicopter) only "Grösse aller Knöpfe" applies. Positions in the vehicle are the standard positions.

## Storage

- `Saved/Spielstand.json`, key `HudLayout`, as text: `G=1.10;Stick=90,-60,1.30;FeuerRechts=-70,-40,1.35`. `G` = size of all buttons. Each entry = offset x, offset y (points, reference 1180 × 820), size.
- The values stay after an app update (same file as the other settings).
- The settings button "Standard" also resets the layout.

## Code

- `SakuraSettings.h/.cpp`: namespace `SakuraHudLayout` (`Get`, `Set`, `GlobalScale`, `SetGlobalPercent`, `IsCustom`, `ToText`, `FromText`, `Save`, `Reset`). Three new rows in the tab Anzeige. `SSakuraSettings::bOverlay`.
- `SakuraTouch.h/.cpp`:
  - `Layout()` = `LayoutBase()` (standard positions) + `ApplyCustom()` (offset and size, groups grow around a fixed anchor, buttons stay on the screen).
  - `ItemId()` maps keys to the names above. `StickCenter()`, `StickR()`, `InStickZone()` use the custom stick (the knob grows too).
  - Edit mode: `IsEditing()`, `EditTools()`, `EditDown/Move/Up()`, `PaintEdit()`. In edit mode `LayoutBase()` shows all buttons on foot (placeholders for the weapon slots).
- `ASakuraPlayerController`: `BeginHudEdit(bFromMenu)`, `EndHudEdit()`, `IsHudEditing()`. The touch surface is visible during editing, also on the Mac without touch control. Pause only in single player.
- `SSakuraMenu::OpenSettings()`: back to the settings page after editing from the main menu.
- Developer help: `?FotoHudLayout=<text>` (not saved), `?FotoHudEdit=1` (opens the editor without pause, for the screenshot).
- Backup: `_sicherung/Source_2026-12-13_vor_HUD_Editor`.

## Tested on the Mac (screenshots)

- `hud_edit`: editor with all buttons, the bar and the stick area.
- `hud_eigen`: layout `G=1.10;Stick=90,-60,1.30;FeuerRechts=-70,-40,1.35;Waffen=0,-10,0.85;Karte=-80,0,1.00` in the game. All values apply.

## Open

- Test on the iPad: drag with a finger, size of the − / + buttons, multiplayer (no pause).
- Buttons can overlap. The editor does not prevent it (the mockup asked for a minimum distance of 12 pt).
- No left-hand mirroring, no pinch to resize, no layout for the vehicle.
