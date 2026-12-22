# HUD icons, inventory and joystick (04.12.2026)

Request from Christian: the touch HUD must look like PUBG Mobile, with icons for weapons, postures and the two fire buttons. Also an inventory like PUBG, with pick up and drop. Feedback from the iPad: the joystick loses control, the figure stops, and the player must grip the stick again. A sprint lock ("Dauersprint") like PUBG is necessary.

Decisions (Christian, 04.12.2026):
- Inventory: show and select, **plus pick up and drop** (no attachments).
- Weapon icons: **rendered from our own 3D models** (no PUBG graphics).

Status: compiled on the Mac (game target and editor module). Inventory and HUD checked with screenshots. Joystick and sprint lock compiled, **not tested on the iPad** (iPad build started 04.12.2026, 23:30).

## Icons

- All icons are white PNGs with transparency in `Sakura/Content/Sakura/Icons`. The game tints them by state (Paper, Sakura, Amber, Red). Staged as UFS (`DefaultGame.ini`).
- Weapons `W_<id>.png` (512 × 192): `Gelaende/scripts/250_waffen_icons.py` renders each model from `export/waffen_community` (else `export/waffen`) in the open Blender, in its own scene, side view, muzzle right. Raw images: `export/waffen_icons_roh`. Then `251_icons_bauen.py <roh> <ziel>` makes the silhouettes.
- Buttons `I_<name>.png` (256 × 256), drawn in `251_icons_bauen.py`: feuer (cartridge), anschlag, laden, knien, liegen, stehen, klettern, sprint, rucksack, aufnehmen, ablegen, munition, schliessen, schloss.
- New weapon: put the model in `export/waffen_community`, add the ID to `GUNS` or `THROW` in script 250, run 250 and 251.
- Code: `SakuraStyle::Icon(Name)`, `SakuraStyle::WeaponIcon(Id)` (all smoke colours use `W_rauch`, M134 uses `W_pkm`), `FSakuraPainter::Image()`, `TextRight()`.

## Touch HUD (on foot)

| Button | Change |
|---|---|
| FEUER left and right | Cartridge icon. Left button radius 76 (was 70). |
| Weapon slots, bottom centre | Two slots side by side like PUBG: rounds/reserve on the left, silhouette on the right. The weapon in the hand has a Sakura border. Tap = take this weapon. Pistols and further weapons: small slots above. Fire mode above the active slot. |
| ANSCHLAG, LADEN, KLETTERN, KNIEN, LIEGEN | Icons instead of text. |
| GRANATE | Silhouette of the first fragmentation grenade. |
| Rucksack, bottom left | New. Opens the inventory. |
| AUFNEHMEN (amber pill) | New. Shows when a fallen figure or a drop is in 3.5 m. Opens the inventory. |
| Sprint mark above the stick | Running figure icon. |

## Inventory

- Opens with the backpack button, AUFNEHMEN or key **I**. The world continues. Panel on the right (640 pt). The left half of the screen stays usable (stick, look) with touch. On the Mac with mouse, look and fire stop while the inventory is open.
- Right: own weapons as cards (name, ammunition, calibre, silhouette, class and origin). The first two are large, more weapons are half cards. Throwables are tiles with count. Mass in kg at the top.
- Tap own weapon = take it in the hand and mark it. ABLEGEN drops the marked item at the feet.
- Left "In der Nähe": items of fallen figures and drops (name of the source above). Tap = pick up.
- Pick-up rules: same weapon = only the ammunition (a full magazine in the weapon counts as one magazine). Slot occupied (primary, pistol, launcher) = swap, the own weapon stays in the source. Throwables always add.
- Not possible: in a vehicle, at a mounted weapon, during reload or weapon change.
- Closes when the figure falls or enters a vehicle, and when map, planner or a screen opens.
- Code: `SakuraInventory.h/.cpp` (`SSakuraInventory`), `SakuraLoot.h/.cpp` (`ASakuraLootPile`, replicated, shows the model of the first item, removes itself when empty). `USakuraArmory`: `LootItems`, `FindLootSources`, `CanChangeItems`, `TakeFrom`, `DropIndex` (server RPCs `Server_TakeFrom`, `Server_Drop`, check of the weapon index). Controller: `ToggleInventory`, `CloseInventory`, `IsInventoryOpen`, layer 30. `SakuraStyle::ScaleToViewportPassThrough`.
- Test on the Mac: drop and pick up checked with the log (swap stgw90 ↔ ak74 correct).

## Joystick (iPad feedback)

Causes found and fixes:
1. **Reset after a frame hitch.** The touch surface released all fingers when there was more than 0.25 s between two frames. On the iPad this happens when the world streams. The figure stopped and the stick needed a new grip. Now only after 1.5 s (map, pause).
2. **Stale stick finger.** If the iPad lost the "finger up" event, a new finger in the stick area became a look finger. Now a new finger in the stick area always takes over the stick.
3. **Buttons in the stick area.** Buttons in the stick area (backpack, SICHT, edge of FEUER left) caught the thumb with 8 pt extra. In the stick area only an exact hit counts now.
4. **Fixed centre.** When the thumb went far outside the ring, the way back to the centre was long and the figure reacted late. Now the centre follows the thumb (1 radius, forward up to 2.5 radii).
- Dead zone 0.10 (was 0.14).

## Sprint lock (Dauersprint, like PUBG)

- Push the stick forward. A lock appears above the stick (2.15 radii). Over the lock it says LOSLASSEN and lights amber. Release = sprint lock.
- The figure runs forward in the look direction (steer with the look). The stick shows the lock and "DAUERSPRINT".
- Ends when: the stick is touched again, ANSCHLAG, FEUER, KNIEN, LIEGEN, aiming, or a posture other than standing.
- Code: `SSakuraTouch::bSprintLock`, `InLockZone()`, constants `SprintReach`, `LockMark`, `LockReach`, `StickMaxForward`.

## Developer help (?Foto)

`?FotoTouch=1` (touch HUD for this run, not saved), `?FotoAblegen=<s>`, `?FotoAufnehmen=<s>` (log before/after), `?FotoInventar=<s>`. Example: `ue_foto.sh hud_inventar "Mission=z1_uebungsplatz?FotoTouch=1?FotoUI=1?FotoAussen=1?FotoInventar=3"`.

## Open

- Test joystick and sprint lock on the iPad (multi-finger, hitch behaviour, size of the lock zone).
- Inventory on the iPad: card sizes, reach 3.5 m.
- Drops stay in the world until empty (no time limit). Multiplayer not tested.
- Backup: `_sicherung/Source_2026-12-04_vor_HUD_Icons_Inventar` (with DefaultGame.ini, DefaultInput.ini).
