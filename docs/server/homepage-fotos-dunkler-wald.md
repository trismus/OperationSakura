# Homepage: new photos from the map Dunkler Wald (2026-12-21, 02:00 to 03:10, online at 03:08)

Status: online. Christian gave the order at 03:07 («ja mach die Updates»). The new photos are in `Server/site-src/img` and on `https://zentralesakura.systems/` since 03:08.

Request of Christian (01:59): make all photos for the homepage new. Use the map Dunkler Wald and the mission Dunkler Wald. Show the new details (farms, shrubs).
Addition of Christian (02:31): also use the solo mission "Willkommen im Wald".

## New pictures

| File | Size | Content | Source photo | Mission |
|---|---|---|---|---|
| `hero` | 1920 × 1080 | Karin at the farm Litzibuch at sunset, Pinzgauer at the house | `f_a_fz` | scene `hp_a_fz` |
| `taktikkarte` | 1180 × 820 | tablet with the map of the Dunkler Wald | `f_tablet` | `dw1_willkommen_im_wald` |
| `g_sengelen` | 1600 × 900 | tank battle: three Piranha burn, Leopard behind them, team with anti-tank weapon | `f_g3_4` | scene `hp_g3` (cast of mission 2) |
| `g_nebel` | 1200 × 900 | rebel with Spike in the morning fog, firs and reeds | `f_e_60` | `dw1_willkommen_im_wald`, start |
| `g_litzibuch` | 1200 × 900 | arrival at Litzibuch, the Pinzgauer of the mission | `f_w_litz` | `dw1_willkommen_im_wald` |
| `g_hof` | 1200 × 900 | farm Chüewald with silos, Eagle on the road | `f_b` | scene `hp_b` |
| `g_panzer` | 1200 × 900 | Leopard on the village road below the high-voltage line | `f_c_leo` | scene `hp_c_leo` |
| `g_fahrt` | 1600 × 900 | the Pinzgauer drives through Litzibuch | `f_w_fahrt` | `dw1_willkommen_im_wald` |
| `g_landung` | 1200 × 900 | Little Bird in the reeds of the moor near Fronwald | `f_f_st2` | scene `hp_f` (cast of mission 2) |
| `g_leitung` | 1200 × 900 | village road at sunset, lattice tower | `f_c` | scene `hp_c` |
| `g_kampagne` | 1280 × 720 | Little Bird above the forest | `f_f_38` | `dw2_stahl_bei_sengelen`, flight to the moor |
| `karte_dunkler_wald` | 800 × 500 | farm Litzibuch in the morning | `f_a_morgen` | scene `hp_a_morgen` |

Each picture is there as JPG and as WebP.

Not changed:

- The boards `alpha` and `bravo` (portraits, no game photos).
- The map cards of Geisshöfe, Brückenkopf and Reusstal. They must show their own maps.

## Changes in `Server/build_site.py`

- `IMG_VERSION` = `20261221b`.
- Alt text of the hero and of the campaign picture.
- Gallery: 8 pictures with new names and captions (before: 5). The old files `g_hinterhalt`, `g_heli`, `g_boot`, `g_leopard`, `g_gefecht` are no longer in use.
- One CSS rule for the gallery on a phone: the last picture uses the full width.
- The file of the other work session (01:04) did not change before the upload. The four changes are now in `Server/build_site.py`. A copy of the draft stays in `Server/_neu_dw_fotos/`.

A test build in the Linux VM (`$HOME/sitetest2`) succeeded. All picture files of the start page are there. A screenshot of the built page (Chrome, 1440 px) shows the hero, the gallery and the campaign section correctly.

## How the photos were made

- Game process from the Mac editor binaries: `Gelaende/scripts/hp2_fotos.sh` with the list `hp2_liste.txt`. Third-person view (`FotoAussen=1`).
- Image size: `-ResX=2560 -ResY=1440 -ForceRes`. Without `-ForceRes` the window gives only 1280 × 720.
- Three times the window had only 1512 × 949. The script now makes a second attempt when the width is not correct.
- Scenes: missions `hp_*.json` in `Sakura/Saved/Missionen` (not in the app). They put the squads of the campaign at the places of the campaign. Generator: `Gelaende/scripts/hp2_werkzeug/szenen.py` and `szenen3.py`.
- Positions: `spots.py` finds road points near a group of buildings with a free view. `geo.py` gives the ground height from the height map and the tree height.
- Crosshair: the third-person view shows the crosshair. `bilder.py` removes it with inpainting (OpenCV), cuts the picture and writes JPG and WebP.
- 17 scout photos (`s_*.png`) and 27 scene photos (`f_*.png`) are in `Sakura/Saved/Fotos`.

## Observations

- The other work session built the editor module at 02:24. During that time 7 scout photos failed (the game did not start).
- The members of the player squad lie down or kneel after the start. Thus most pictures show only the team leader.
- Squads with the behaviour `ziel` in a Leopard destroyed the three Piranha in 4 seconds. Thus `ziel` does not stop tank crews from shooting.
- The Blackhawk did not show at Stierenwald in three attempts (crew or parked). The cause is not known. There is no picture of the collection by helicopter.
- A scene with the player on the Government side (`hp_g2`) showed a grey area without terrain. The cause is not known.

## Upload (03:08)

- Before the upload: a new build from the sources was the same as `Server/site`, and `Server/site` was the same as the live pages. Thus the upload changed only the homepage and its pictures.
- Changed files: `index.html`, `assets/site.css` and 24 picture files. No other page changed.
- rsync of `Server/site/` to `/opt/sakura/site/` without `--delete`, then `chmod` on the VPS.
- Examined after the upload: the live `index.html` is the same as the local file. All 24 picture files give 200 with the correct size. `/datenschutz`, `/wiki/`, `/planer/`, `/missionen/`, `/konto/` and `/admin/` give 200.
- Backup of the old state: `_sicherung/Server_site_2026-12-21_vor_dw_fotos/` (`build_site.py`, the four replaced pictures, the old `index.html`).

## Not done

- No picture with the full squad in view.
- No test of the page on a phone.
