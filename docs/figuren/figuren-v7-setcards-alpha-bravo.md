# Figures v7: 14 own characters from setcards (Squad Alpha, Squad Bravo)

Date: 2026-12-12 (21:00 to 21:50)
Status: The 14 figures are in Unreal on the Mac. The photo parade and one mission test on the Mac are good. No iPad build contains these changes. The briefing, the HUD and the lobby were not examined in the game.

## Request and decisions of Christian

- Christian made 14 character setcards (`Operation_Sakura_14_Setcards.zip`, 1536 × 1024 px each): Squad Alpha (SAK-001 to SAK-007) and Squad Bravo (BRV-001 to BRV-007).
- 3D models: Claude generates them in Meshy (Chrome on the Mac). Cost: 35 credits for each figure, 490 credits total.
- The 14 figures replace the 12 figures of v5.
- Squad Alpha is the rebel squad. Squad Bravo is the government squad.
- The squads have 7 members. The game has a new seventh role.

## Roles and figures

The role index gives the figure. Claude made this assignment. Christian did not confirm it.

| Index | Role in the game | Key in missions | Alpha (rebels) | Asset id | Bravo (government) | Asset id |
|---|---|---|---|---|---|---|
| 0 | Teamleiter | `teamleiter` | Karin (Gruppenführerin, 172 cm) | A1_Karin | Friedrich (Gruppenführer, 188 cm) | B1_Friedrich |
| 1 | Schütze | `schuetze` | Martin (Infanterist, 186 cm) | A2_Martin | Boris (Infanterist, 180 cm) | B2_Boris |
| 2 | MG-Schütze | `mg` | Beat (Stv. Gruppenführer, 183 cm) | A3_Beat | Alice (Stv. Gruppenführerin, 170 cm) | B3_Alice |
| 3 | Scharfschütze | `scharfschuetze` | Marco (Aufklärer, 176 cm) | A4_Marco | Ulrich (Aufklärer, 184 cm) | B4_Ulrich |
| 4 | Sanitäter | `sanitaeter` | Ignazio (Sanitäter, 178 cm) | A5_Ignazio | Heidi (Technische Spezialistin, 170 cm) | B5_Heidi |
| 5 | Spezialist | `spezialist` | Elisabeth (Kommunikation, 166 cm) | A6_Elisabeth | Lars (Kommunikation, 185 cm) | B6_Lars |
| 6 | Fahrzeugführer (new) | `fahrer` | Albert (Fahrzeugführer, 185 cm) | A7_Albert | Markus (Fahrzeugführer, 188 cm) | B7_Markus |

- Squad Bravo has no medic on the setcards. Heidi has the medic role because the game needs a medic on each side.
- Women: Karin, Elisabeth, Alice, Heidi (`IsFemaleFigure()`).
- The role Fahrzeugführer has the properties of the Schütze (rifle and pistol). It has no special function in vehicles.

## Pipeline

1. `Charaktere/Skripte/v7_freistellen.py` (cloud session, rembg): cuts the large A-pose figure from each setcard and puts it on a grey 1024 × 1024 image. Result: `Charaktere/v7/eingabe/`.
2. Meshy, Image to 3D: model Meshy 7.5, resolution Ultra 2K, texture 2K, pose A-Pose, license private. Each result has 1.1 to 1.4 million triangles. All 14 results are in an A-pose, also Boris and Ulrich (their setcards show the arms down).
3. Download as GLB to `~/Downloads`. Copy to `Charaktere/v7/glb/<ID>.glb`. The Meshy file names are random ("Iron Sentinel"), therefore the download sequence gives the assignment.
4. `Charaktere/Skripte/v7_prep.py` (Blender, background, copy of `v5_prep.py`): game mesh with 30,000 triangles, new UV, baked color, normal map and ORM, joints. Result: `Charaktere/v7/neu/<ID>/`. Time: 4 minutes for 14 figures.
5. `Charaktere/Skripte/v7_rig.py` (copy of `v5_rig.py`): result `Charaktere/UE_Export_v7/<ID>/SK_<ID>.fbx`. 25 vertex groups, no points without weight.
6. `Charaktere/Skripte/v7_posetest.py`: overview `Charaktere/v7/pruef/posetest_alle.jpg`.
7. `Gelaende/scripts/163_figuren_v7.py` (commandlet, copy of `162`): 14 meshes on `SK_Mannequin`, 4 LOD levels each (approximately 30,000 / 9,600 / 5,400 / 3,000 points), materials `MI_<ID>`. The material `M_SakuraFigur` is not built again.
8. `Charaktere/Skripte/v7_portraits.py` (cloud session): portraits from the setcards in the comic style of the old portraits. Result: `Content/Sakura/Portraits/P_R1..P_R7.png` (Alpha) and `P_G1..P_G7.png` (Bravo), 512 × 512.

### Changes in the copies

- `v7_prep.py`, joints: the v5 procedure looks for arm points at |x| > 0.27 × height. The Meshy A-pose is steep (arms 55 to 66 degrees below the horizontal), and the procedure found no points on 9 of 14 figures. New procedure: body size S = 0.97 × height; the arm axis goes from the hand tip to the shoulder; the shoulder height stays between 0.775 S and 0.835 S.
- `v7_rig.py`: the new figures have no v3 skeleton. The template is the skeleton of `R1_Rabe`. All joints come from `gelenke.json`.

## Source code and data

Backup: `Sakura/_sicherung/Source_2026-12-12_vor_Figuren_v7/` (source, `Ausruestung.json`, missions, old portraits).

- `SakuraTypes.h`: `ESakuraRole::Fahrer`, name "Fahrzeugführer".
- `SakuraWeapons.cpp`: `FigureName()` has the 14 names. `BuiltInLoadout()` has 7 entries for each team.
- `SakuraCharacter.cpp`: `GetFigureName()` calls `SakuraWeapons::FigureName()`. `FigureAssetId()` gives `A<n>_<name>` or `B<n>_<name>`. The exchange of the medic models (v5) is removed.
- `SakuraMission.h/.cpp`: `MaxMembersPlayable = 7`, `StandardSquad()` has 7 roles, role key `fahrer`, default squad names "Alpha" and "Bravo".
- 7 in place of 6: `SakuraStyle.cpp` (short name "Fahrer", portrait), `SakuraTelemetry.cpp`, `SakuraLobbyRoom.cpp`, `SakuraLobbyScreen.cpp`, `SakuraMultiplayerScreen.cpp`, `SakuraPlayerController.cpp` (`Select7`), `SakuraTablet.cpp`, `SakuraPlanner.cpp`, `SakuraSquadCards.cpp/.h`, `SakuraHudWidget.cpp`, `SakuraFotoParade.cpp` (2 × 7 figures, 5 rows).
- `Config/DefaultInput.ini`: `Select7` = key 7.
- `Content/Sakura/Daten/Ausruestung.json`: keys are the 14 new names. Albert and Markus have rifle, pistol and smoke.
- `Content/Missionen/*.json`: squad name "Moorkrähen" → "Alpha", "Falke" → "Bravo" (names and references, not the story texts). Each squad with the 6 standard roles gets a seventh member `fahrer` (15 squads in 6 missions). `z1_uebungsplatz` keeps 6 members because it has a fixed equipment list.

## Tests

| Test | Result |
|---|---|
| Mac build (editor closed) | Successful |
| Unreal import | 14 figures "ok", skeleton `SK_Mannequin`, 4 LOD levels |
| Photo parade "stehen" | 14 figures stand with the weapon. Textures and faces are correct. No crash. |
| Photo parade "lauf" | 14 figures run with the weapon. No holes are visible. No crash. |
| Mission `dw_waldgefecht` | Loads with 17 figures (7 + 6 + 4). No error. |
| Briefing, HUD, tablet, lobby with 7 members | Not examined |
| iPad | Not built, not tested |

Photos: `Sakura/Saved/Fotos/v7_stehen_Reihe*`, `v7_lauf_Reihe*`, `v7_mission.png`. Overviews: `Charaktere/v7/pruef/parade_*.jpg`.

## Learned

- If the Unreal Editor is open during `mac_build.sh`, the build writes `libUnrealEditor-OperationSakura-0001.dylib`. A `-game` run then loads the old library. Close the editor, build again, then test.
- Text input into the Unreal Editor in the background does not arrive (the click selected an object in the viewport).
- The level list in Finder moves when a file is added. Start `dw_lauf.command` with "Go to Folder" (the file is then selected at the bottom of the window).

## Open items

- Christian must confirm the role assignment, specially Beat and Alice as machine gunners and Heidi as medic.
- Examine the briefing cards, the HUD row, the tablet and the lobby with 7 members.
- Make an iPad build and measure the memory (14 figures in place of 12, same texture sizes).
- The old figure assets (`R1_Rabe` to `G6_Lang`) are still in `/Game/Sakura/Characters`. Remove them when the new figures are approved.
- The story texts of the campaign and the older project documents use the old names (Moorkrähen, Falke, Jonas, Brand).
- The web mission planner, the multiplayer server and `Server/wiki` do not know the role `fahrer` and the new names.
- The uniforms look darker in the game than in Meshy. Adjust "Helligkeit" in `MI_<ID>` if necessary.
- The left hand position on the rifle was examined only in the overview photos.
- Dunkler Wald: the mission test shows 14,738 `SM_Schilf` instances in the level. The reduced reed data (4,290) is not in the level. Run `743_dw_veg_level.py` again and examine the count.
- A wrong double-click opened `dw_foto.sh` in Xcode. A copy of `dw_lauf.command` is in the folder `Sakura`. Both have no effect on the project.
