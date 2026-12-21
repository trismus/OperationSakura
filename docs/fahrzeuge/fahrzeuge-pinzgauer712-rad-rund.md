# Pinzgauer 712: wheels did not run true (2026-12-13, 03:11)

## Symptom

Christian reported: the Pinzgauer shakes in the animation and the wheels do not run true.

## Cause

- The game used the wheel mesh and the body mesh of the first import (2026-12-05, 02:35).
- That wheel was cut with the incorrect radius 0.626 m. Its origin was 62.6 cm above the ground and it included parts of the mudguard.
- On 2026-12-05 at 03:06, the wheel was cut again with the radius 0.455 m. The code was changed to `WheelRadius` 45.5 cm. But the import script `640_pinz712_import.py` did not run.
- Result: the code turned the old wheel mesh around a point that was 17 cm above the hub. The wheels moved in a circle and the mudguard parts turned with them.

## Correction

- `603_meshy_fahrzeug.py` has the new option `MESHY_RAD_RUND=1` (other vehicles do not use it):
  1. Before the decimation, the script fits a circle to the tread of the wheel (largest radius in each 10-degree sector, outliers removed).
  2. The origin of the wheel moves to the centre of this circle.
  3. Points that are more than 15 % outside the circle are deleted (22 loose points of other wheels, 0 faces).
  4. Points outside the circle move onto the circle (307 points).
- Measured values of the front left wheel: hub offset 4.8 mm in x and 0.4 mm in z, radius 0.4546 m, deviation of the tread -5.6 mm to +3.3 mm.
- Run: `MESHY_RAD_RUND=1 sh meshy_pinz712_rad.sh`, then `ue_py.sh 640_pinz712_import.py` (the Unreal Editor must be closed).
- Unreal import: `SM_Pinz712M_Rad` has 9000 triangles, centre (0.0, 7.4, 0.0) cm, extent 45.45 x 25.25 x 45.44 cm. `SM_Pinz712M_Karosserie` has 59 999 triangles.
- No code change. `WheelRadius` 45.5 cm agrees with the new wheel.
- Backup: `_sicherung/2026-12-13_pinz712_rad/` (old `.uasset` files, old FBX files, `603_meshy_fahrzeug.py`, `SakuraVehicle.cpp`).

## Checks

- Blender preview `_log/meshy/pinz712/fertig_seite.png`: the six wheels are in the centres of the wheel arches.
- Game on the Mac, mission `bk_test_pinz712`: photos `Saved/Fotos/pz_rund_steht.png` (vehicle stopped) and `pz_rund_faehrt.png` (37 km/h to 51 km/h). The wheels are round and in the wheel arches in the two photos.
- iPad development build: built, installed and started at 03:11.

## Not examined

- A photo does not show movement. Claude did not see the wheels turn. Christian must do this check.
- The suspension code (`UpdateVisuals`) sets the height of each wheel from the ground without a filter. If the vehicle continues to shake on rough ground, this is the next item to examine.
- TestFlight build .57 and the game server contain the old wheel.
